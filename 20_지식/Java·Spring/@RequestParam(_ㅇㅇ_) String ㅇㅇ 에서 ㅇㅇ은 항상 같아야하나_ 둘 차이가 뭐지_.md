---
type: 생각조각
status: inbox
source: 
creation_date: 2025-07-04
original_title: "@RequestParam(_ㅇㅇ_) String ㅇㅇ 에서 ㅇㅇ은 항상 같아야하나_ 둘 차이가 뭐지_"
original_path: "02_Inbox/@RequestParam(_ㅇㅇ_) String ㅇㅇ 에서 ㅇㅇ은 항상 같아야하나_ 둘 차이가 뭐지_.md"
moved_to: "20_지식/Java·Spring/@RequestParam(_ㅇㅇ_) String ㅇㅇ 에서 ㅇㅇ은 항상 같아야하나_ 둘 차이가 뭐지_.md"
original_paths:
  - "02_Inbox/@RequestParam(_ㅇㅇ_) String ㅇㅇ 에서 ㅇㅇ은 항상 같아야하나_ 둘 차이가 뭐지_.md"
  - "02_Inbox/@RequestParam(_ㅇㅇ_) String ㅇㅇ 에서 ㅇㅇ은 항상 같아야하나_ 둘 차이가 뭐지_ 1.md"
---

## 📜 원본 맥락
![](../../30_%EC%9B%90%EB%AC%B8/%EA%B0%95%EC%9D%98/%EA%B8%B0%EC%A1%B4Inbox/%7BS%7D%20%EC%8A%A4%ED%94%84%EB%A7%81%20%EC%9E%85%EB%AC%B8%20-%20%EC%BD%94%EB%93%9C%EB%A1%9C%20%EB%B0%B0%EC%9A%B0%EB%8A%94%20%EC%8A%A4%ED%94%84%EB%A7%81%20%EB%B6%80%ED%8A%B8,%20%EC%9B%B9%20MVC,%20DB%20%EC%A0%91%EA%B7%BC%20%EA%B8%B0%EC%88%A0.md#^150704120105)

---
## 정리
- **@RequestParam("name") String name에서 각각의 의미:**
- "name": 클라이언트가 보낸 **요청 파라미터의 키 이름**
    - 예: /hello-mvc?name=승현 에서 name=승현
- String name: 이 값을 **자바 메서드의 변수로 저장할 이름** (컨트롤러에서 써먹기위해 저장할 변수이름)
- 작동 문제 없음. 단, 키("name")와 변수(userName)가 달라서 처음엔 헷갈릴 수 있음.

----

## 💭 나의 생각/질문
짧게 말하면 **네—초기엔 엔티티를 먼저 쓰고(Hibernate가 스키마를 만들어 보게 한 뒤), 스키마를 확인·수정해서 확정**합니다.

그리고 **확정된 스키마는 마이그레이션 도구(Flyway/Liquibase)로 고정**해요. 실무에선 이 흐름이 가장 흔합니다.

---
