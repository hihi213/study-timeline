---
type: 생각조각
status: inbox
source: 
creation_date: 2025-09-09
original_title: "@Bean과 @Component의 차이"
original_path: "02_Inbox/@Bean과 @Component의 차이.md"
moved_to: "20_지식/Java·Spring/@Bean과 @Component의 차이.md"
original_paths:
  - "02_Inbox/@Bean과 @Component의 차이.md"
  - "02_Inbox/@Bean과 @Component의 차이 1.md"
---

## 📜 원본 맥락
![](../%EB%84%A4%ED%8A%B8%EC%9B%8C%ED%81%AC%C2%B7%EB%B3%B4%EC%95%88/%EC%9D%B8%EC%A6%9D.md#^5bc0c7)

---
## 정리
- @Bean과 @Componet는 둘다 스프링빈으로 등록해라
- @Componet: 스프링이 컴포넌트 스캔을 하는 .java소스파일에 붙임
- Bean: 외부에서 이미 컴파일이 완료된 외부라이브러리 클래스(.class파일)에는 @component로 스프링빈 추가 못하니 이 메소드가 반환하는 객체를 스프링 빈으로 등록해줘

---
## 💭 나의 추가적 생각/질문
-