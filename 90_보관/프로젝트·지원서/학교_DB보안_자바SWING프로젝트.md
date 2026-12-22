---
type: 소스
status: inbox
topics:
source_url: "{{SOURCE}}"
author:
creation_date: 2025-11-24
original_title: "학교_DB보안_자바SWING프로젝트"
original_path: "06_Output/학교_DB보안_자바SWING프로젝트.md"
moved_to: "90_보관/프로젝트·지원서/학교_DB보안_자바SWING프로젝트.md"
---
카페 키오스크 프로그램

|**기능 (Action)**|**목적**|**사용 UI 요소**|
|---|---|---|
|**C: 등록 (Create)**|새로운 메뉴 정보(ID, 이름, 카테고리, 가격)를 DB에 **추가**합니다.|`JTextField`, `JComboBox`, '등록' 버튼|
|**R: 조회 (Read)**|DB에 저장된 **전체 메뉴 목록**을 불러와 화면에 **표시**합니다.|`JTable`|
|**U: 수정 (Update)**|기존 메뉴 항목을 선택하여 이름, 카테고리, 가격 정보를 **변경**합니다.|`JTable`, 입력 필드, '수정' 버튼|
|**D: 삭제 (Delete)**|`JTable`에서 선택된 메뉴 항목을 DB에서 **제거**합니다.|`JTable`, '삭제' 버튼|

1. **데이터베이스(DB) 구축:** 데이터를 담을 그릇 만들기 🗄️
2. **Java UI 디자인:** 뼈대(프레임, 패널, 버튼) 만들기 🖼️
3. **DB 연결:** 자바와 오라클이 대화할 수 있게 연결하기 🔗
4. **기능 구현 (CRUD):** 등록, 조회, 수정, 삭제 기능 하나씩 완성하기 ⚙️

[[20_지식/데이터베이스/ORACLE의 제약, 프로시저, 함수, 뷰, 인덱스, 암호화, 트리거 총정리.md|ORACLE의 제약, 프로시저, 함수, 뷰, 인덱스, 암호화, 트리거 총정리]]
## 💭 생각의 인큐베이터 (My Thoughts & Connections) ^01yja5
