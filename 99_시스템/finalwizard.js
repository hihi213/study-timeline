// Create a separate note with provenance; never modify the source study record.
module.exports = async ({ quickAddApi: qa, app }) => {
    const source = app.workspace.getActiveFile();
    if (!source) { new Notice("먼저 원본 노트를 열어주세요."); return; }
    const isPdf = source.extension === "pdf";
    const answer = isPdf ? `{S} ${source.basename}` : await qa.inputPrompt("새 노트 제목 (원본은 그대로 보존합니다)");
    if (!answer) return;
    const title = answer.trim();
    if (!title || /[\\/\[\]#|\r\n]/.test(title) || title === "." || title === "..") {
        new Notice("제목에 경로 구분자나 링크 제어 문자를 사용할 수 없습니다."); return;
    }
    const folder = isPdf ? "30_원문/자료메모" : "00_일단넣기";
    const path = `${folder}/${title}.md`;
    if (app.vault.getAbstractFileByPath(path)) {
        await app.workspace.openLinkText(path, "", false); return;
    }
    let parent = "";
    for (const part of folder.split("/")) {
        parent = parent ? `${parent}/${part}` : part;
        if (!app.vault.getAbstractFileByPath(parent)) await app.vault.createFolder(parent);
    }
    const fm = app.metadataCache.getFileCache(source)?.frontmatter ?? {};
    const link = app.fileManager.generateMarkdownLink(source, path);
    const content = [
        "---",
        `original_title: ${JSON.stringify(fm.original_title ?? source.basename)}`,
        `original_path: ${JSON.stringify(fm.original_path ?? source.path)}`,
        `moved_to: ${JSON.stringify(path)}`,
        `source_note: ${JSON.stringify(link)}`,
        "---", "", `# ${title}`, "", "## 원본", link, "", "## 기록", ""
    ].join("\n");
    await app.vault.create(path, content);
    await app.workspace.openLinkText(path, "", "split");
    new Notice("원본을 보존하고 출처를 기록한 새 노트를 만들었습니다.");
};
