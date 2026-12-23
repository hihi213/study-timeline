// Four explicit creation roles. Existing study records are never edited.
module.exports = async ({ quickAddApi: qa, app }) => {
    const role = await qa.suggester(
        ['강의 필기 → 30_원문', '진행 노트 → 10_진행중', '개념 노트 → 20_지식', '빠른 메모 → 00_일단넣기'],
        ['lecture', 'progress', 'concept', 'memo']);
    if (!role) return;
    const specs = {
        lecture: ['30_원문/강의', '강의필기.md'],
        progress: ['10_진행중', '프로젝트노트.md'],
        concept: ['20_지식', '개념노트.md'],
        memo: ['00_일단넣기', '메모.md']
    };
    let [folder, templateName] = specs[role];
    const answer = await qa.inputPrompt(role === 'lecture' ? '강의 필기 제목 (예: 스프링 입문 필기)' : '새 노트 제목');
    if (!answer) return;
    const title = answer.trim();
    if (!title || /[\\/\[\]#|\r\n:*?"<>]/.test(title) || title === '.' || title === '..') {
        new Notice('제목에 경로·링크 제어 문자를 사용할 수 없습니다.'); return;
    }
    if (role === 'concept') {
        const folders = app.vault.getAllLoadedFiles().filter(f => f.children && (f.path === '20_지식' || (f.path.startsWith('20_지식/') && f.path.split('/').length === 2 && !f.path.endsWith('/학습지도')))).map(f => f.path).sort();
        folder = await qa.suggester(folders, folders);
        if (!folder) return;
    }
    const path = `${folder}/${title}.md`;
    if (app.vault.getAbstractFileByPath(path)) {
        new Notice('같은 위치의 기존 노트를 엽니다. 덮어쓰지 않습니다.');
        await app.workspace.openLinkText(path, '', false); return;
    }
    // Explicit selection prevents an unrelated open tab becoming the source.
    let source = null;
    if (role !== 'memo') {
        const files = app.vault.getFiles().filter(f => {
            if (role === 'progress') return f.extension === 'md' && f.path.startsWith('30_원문/');
            return ['md', 'pdf'].includes(f.extension) && !f.path.startsWith('99_시스템/');
        }).sort((a,b) => a.path.localeCompare(b.path));
        source = await qa.suggester(['출처 없이 만들기', ...files.map(f => f.path)], ['none', ...files]);
        if (!source) return;
        if (source === 'none') source = null;
    }
    const template = app.vault.getAbstractFileByPath(`99_시스템/Templates/${templateName}`);
    if (!template) { new Notice('생성 템플릿을 찾을 수 없습니다.'); return; }
    let content = await app.vault.read(template);
    const replacements = {
        '<% JSON.stringify(tp.file.title) %>': JSON.stringify(title),
        '<% JSON.stringify(tp.file.path(true)) %>': JSON.stringify(path),
        '<% tp.file.title %>': title
    };
    for (const [token, value] of Object.entries(replacements)) content = content.split(token).join(value);
    if (content.includes('<%')) { new Notice('지원하지 않는 템플릿 표현식입니다.'); return; }
    if (source) {
        const fm = app.metadataCache.getFileCache(source)?.frontmatter ?? {};
        const link = app.fileManager.generateMarkdownLink(source, path);
        const fields = {source_note: link, source_original_title: fm.original_title ?? source.basename, source_original_path: fm.original_path ?? source.path};
        // New note provenance describes the new note; source provenance is separate.
        content = content.replace('\n---\n', '\n' + Object.entries(fields).map(([k,v]) => `${k}: ${JSON.stringify(v)}`).join('\n') + '\n---\n');
        const heading = role === 'progress' ? '## 공부 자료' : '## 출처';
        content = content.replace(heading + '\n', heading + '\n\n' + link + '\n');
    }
    let parent = '';
    for (const part of folder.split('/')) {
        parent = parent ? `${parent}/${part}` : part;
        if (!app.vault.getAbstractFileByPath(parent)) await app.vault.createFolder(parent);
    }
    await app.vault.create(path, content);
    await app.workspace.openLinkText(path, '', false);
    new Notice('새 노트를 만들었습니다. 기존 원본은 그대로 유지됩니다.');
};
