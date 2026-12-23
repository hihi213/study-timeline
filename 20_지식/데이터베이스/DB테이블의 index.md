---
type: 생각조각
status: inbox
source: 
creation_date: 2025-08-19
original_title: "DB테이블의 index"
original_path: "02_Inbox/DB테이블의 index.md"
moved_to: "20_지식/데이터베이스/DB테이블의 index.md"
original_paths:
  - "02_Inbox/DB테이블의 index.md"
  - "02_Inbox/DB테이블의 index 1.md"
---

## 📜 원본 맥락

![](../../90_%EB%B3%B4%EA%B4%80/%EB%B3%B5%EC%9B%90%EC%9B%90%EB%B3%B8/515d68a811/%7BS%7D%20%EC%A1%B8%ED%94%84%20MVP1_ver2(%EC%9C%A0%EC%A0%80%20%EB%83%89%EC%9E%A5%EA%B3%A0)%20DB%20%EB%B6%84%EC%84%9D.md#^qwwkv7)

---
## 정리
- 인덱스는 세로줄이지만 테이블 안에 추가되는 열이라고 부르진 않는다 . 실제로는 테이블과는 별개의 공간에 생성되는, 테이블의 행을 가리키는 참조변수같은존재이기 때문이다 그니까 테이블 모형에 같이있다고 착각 ㄴㄴ
- 기본 키(PK)를 만들면 데이터베이스가 그 규칙을 효율적으로 지키기 위해 자동으로 해당 컬럼에 고유한 인덱스를 생성

---
## 💭 나의 추가적 생각/질문