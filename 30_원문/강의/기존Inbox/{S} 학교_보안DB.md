---
type: 소스
status: inbox
topics: 
source_url: "{{SOURCE}}"
author: 
creation_date: 2025-09-08
original_title: "{S} 학교_보안DB"
original_path: "02_Inbox/{S} 학교_보안DB.md"
moved_to: "30_원문/강의/기존Inbox/{S} 학교_보안DB.md"
original_paths:
  - "02_Inbox/{S} 학교_보안DB.md"
  - "05_Sources/{S} 학교_보안DB.md"
---

## 📖 소스 요약 (Summary) ^7q8mkl
## **2025-09-08 — 최종(1~3교시 통합)**

1. **하루 TL;DR (5줄)**
오늘은 `DB` 보안의 이론과 실제를 아우르는 하루였습니다. 먼저, 보안 정책을 수립하는 **프레임워크의 전체 수명주기(기획-설계-구축-운영)**를 이해했습니다. 체계적인 **위험 평가**를 통해 보안의 우선순위를 정하는 방법을 배웠고, 이를 바탕으로 **인증, 권한 관리, 암호화** 등 `DBMS` 내 핵심 보안 기능을 구현하는 기술을 학습했습니다. 특히 데이터 무결성을 보장하는 **트랜잭션(ACID)**의 중요성을 확인했으며, 다음 주 진행될 사용자 관리 및 감사 설정 등 주요 실습 내용을 예습했습니다.

---
1. **🔥 필수 질문 Top-5**
* **[Q1] 데이터 무결성을 보장하기 위해 트랜잭션이 가져야 할 ACID 속성이란 무엇인가요? | 태그: 트랜잭션, 무결성, ACID**
    * **정석체크(면접 30초)**: ACID는 데이터베이스 트랜잭션의 신뢰성을 보장하는 4가지 핵심 속성입니다. **원자성(Atomicity)**은 'All or Nothing', **일관성(Consistency)**은 유효한 데이터만 기록, **고립성(Isolation)**은 트랜잭션 간의 독립성, **영속성(Durability)**은 `COMMIT` 후 결과의 영구 보장을 의미합니다.
* **[Q2] 정보 침해 위험을 평가하는 구체적인 절차는 어떻게 되나요? | 태그: 위험 평가, 자산 식별, 영향도 분석**
    * **정석체크(면접 30초)**: 위험 평가는 먼저 보호할 **자산(Asset)을 식별하고 등급을 부여**하는 것에서 시작합니다. 이후 해당 자산의 **취약점(Vulnerability)**을 악용할 수 있는 **위협(Threat)**을 분석하여 위험 시나리오를 정의하고, **발생 가능성과 영향도**를 평가하여 최종 위험 수준을 결정합니다.
* **[Q3] 여러 사용자가 동시에 동일 데이터를 수정할 때 어떤 문제가 발생하며, 이를 어떻게 방지하나요? | 태그: 트랜잭션, 병행 제어, 무결성**
    * **정석체크(면접 30초)**: 동시성 문제는 **갱신 손실(Lost Update)**이나 **현황 파악 오류(Dirty Read)** 등을 유발하여 데이터 무결성을 훼손합니다. 이를 방지하기 위해 `DBMS`는 **락(Locking)** 기법을 사용하여 트랜잭션의 공유 데이터 접근을 제어합니다. 하지만 락을 과도하게 사용하면 **교착상태(Deadlock)**가 발생할 수 있으므로 주의해야 합니다.
* **[Q4] 사용자 계정의 비밀번호 정책(예: 유효기간, 실패 횟수)은 어떻게 강제할 수 있나요? | 태그: 계정 관리, 프로파일, 비밀번호 정책**
    * **정석체크(면접 30초)**: `CREATE PROFILE` 명령어로 패스워드 정책을 정의하고, `ALTER USER ... PROFILE` 구문을 통해 사용자에게 해당 프로파일을 할당합니다. 예를 들어 `ALTER PROFILE app_user_profile LIMIT FAILED_LOGIN_ATTEMPTS 5 PASSWORD_LIFE_TIME 90;` 처럼 설정할 수 있습니다. `DEFAULT` 프로파일을 그대로 사용하면 보안에 취약할 수 있습니다.
* **[Q5] 사용자에게 테이블의 모든 정보가 아닌 특정 컬럼에 대한 `SELECT` 권한만 부여하는 등, 세분화된 권한 설정이 가능한가요? | 태그: 권한(GRANT/REVOKE), 객체 권한, 최소 권한 원칙**
    * **정석체크(면접 30초)**: **객체 권한(Object Privilege)**을 통해 세분화된 통제가 가능합니다. 예를 들어, `GRANT SELECT (emp_name, salary) ON employees TO analyst_role;` 과 같이 특정 컬럼에 대한 조회 권한만 부여할 수 있습니다. 이는 **최소 권한 원칙(Principle of Least Privilege)**을 준수하는 중요한 방법입니다.

---
1. **📚 핵심 개념 3개**
* **보안 프레임워크 수명주기**: 보안을 일회성 구축이 아닌, 기획-설계-구축-운영으로 이어지는 지속적인 관리 활동으로 정의하는 모델.
* **위험 평가 (Risk Assessment)**: 자산, 위협, 취약점을 분석하여 위험 수준을 결정하고 보안 대책의 근거를 마련하는 체계적 절차.
* **트랜잭션과 ACID**: 데이터 무결성을 보장하는 논리적 작업 단위(트랜잭션)와 그것이 반드시 지켜야 할 4가지 핵심 원칙(ACID).
* **연결맵**: 보안 프레임워크 수명주기 (기획 단계) → 위험 평가 (보안 대책 수립 근거) → 트랜잭션과 ACID (데이터 무결성 보장 구현)

---
1. **💻 주요 실습 요약**
* **[S1] 사용자 계정 및 권한 관리 — 역할 기반 접근 제어(RBAC) 구현** / 단계요약: 1) `CREATE USER`로 계정 생성 2) `GRANT`로 권한 부여 3) `REVOKE`로 권한 회수
* **[S2] 프로파일(Profile)을 이용한 비밀번호 정책 관리 — 계정 보안 강화** / 단계요약: 1) `CREATE PROFILE`로 정책 정의 2) `ALTER USER`로 프로파일 적용 3) 정책 위반 확인
* **[S4] 감사(Auditing)를 통한 사용자 활동 추적 — 보안 모니터링** / 단계요약: 1) `AUDIT`으로 감사 설정 2) 작업 수행 3) 감사 로그 조회
* **[S5] 컬럼 데이터 암호화 — 중요 정보 저장 시 보호** / 단계요약: 1) 암호화 컬럼으로 테이블 생성 2) `DBMS_CRYPTO.ENCRYPT`로 데이터 삽입 3) `DECRYPT`로 복호화 조회

끝.

## **2025-09-15 — 최종(1~2교시 통합)**

### 하루 TL;DR (5줄)

데이터베이스 보안 이론 복습을 시작으로, 실무의 첫 단계인 **사용자 계정 생성**과 **Role 기반 권한 부여** 실습을 진행했습니다. 이후 데이터 조회의 핵심인 `SELECT` 문의 심화 학습에 집중하여, `WHERE` 절의 다양한 조건 연산자(`NULL`, `BETWEEN`, `IN`, `LIKE`)를 익혔습니다. 또한, 데이터를 의미 있는 단위로 묶고 분석하는 **`GROUP BY`**와 **`HAVING`** 절의 개념 및 실행 순서를 이해하고, **`ORDER BY`**를 통한 결과 정렬까지 학습하며 데이터 분석의 기초를 다졌습니다.

---

### 🔥 필수 질문 Top-5

1. **[Q1] SQL 쿼리에서 `WHERE` 절과 `HAVING` 절의 기능적 차이와 올바른 사용법은 무엇인가?**
    
    - `WHERE`는 그룹화 전 개별 행을 필터링하고, `HAVING`은 그룹화 후의 집계 결과에 대한 조건을 필터링합니다. `WHERE`에는 집계 함수를 쓸 수 없지만 `HAVING`에서는 가능합니다.
        
2. **[Q2] 새로운 데이터베이스 사용자를 생성하고, 실습에 필요한 기본 권한을 부여하는 절차는 무엇인가?**
    
    - `SYSTEM` 계정에서 `CREATE USER`로 사용자를 생성한 뒤, 접속 권한(`CONNECT` Role)과 객체 생성 권한(`RESOURCE` Role)을 `GRANT` 명령어로 부여합니다.
        
3. **[Q3] `NULL` 값을 조회할 때 = 연산자 대신 `IS NULL`을 사용해야 하는 이유는 무엇인가?**
    
    - `NULL`은 '값이 없는 상태'이므로, 특정 값과 비교하는 = 연산자로는 결과를 반환하지 않습니다. `NULL` 상태 자체를 검사하는 `IS NULL` 또는 `IS NOT NULL`을 사용해야 합니다.
        
4. **[Q4] `COUNT(*)`와 `COUNT(컬럼명)`의 차이점은 무엇이며, 언제 각각 사용해야 하는가?**
    
    - `COUNT(*)`는 `NULL`을 포함한 모든 행의 수를 계산하여 테이블의 전체 크기를 파악할 때 사용하고, `COUNT(컬럼명)`은 해당 컬럼에 `NULL`이 아닌 유효한 값이 있는 행의 수만 계산할 때 사용합니다.
        
5. **[Q5] 오라클의 기본 비밀번호 만료 정책을 비활성화하려면 어떤 명령어를 사용해야 하는가?**
    
    - `SYSTEM` 계정에서 `ALTER PROFILE DEFAULT LIMIT PASSWORD_LIFE_TIME UNLIMITED;` 명령어를 실행하여 기본 프로파일의 비밀번호 만료 기한을 무제한으로 변경합니다.

---

### 📚 핵심 개념 3개

1. **사용자 및 권한 관리 (User & Privilege Management)**: DB 보안의 시작점으로, `CREATE USER`로 사용자를 식별하고 `GRANT`와 `Role`을 통해 최소한의 권한을 부여하는 과정.
2. **데이터 필터링 (Data Filtering)**: `WHERE` 절을 통해 `BETWEEN`, `IN`, `LIKE`, `IS NULL` 등 다양한 연산자를 사용하여 분석에 필요한 원본 데이터 행을 선별하는 작업.
3. **데이터 그룹화 및 집계 (Data Grouping & Aggregation)**: `GROUP BY`로 데이터를 의미 있는 단위로 묶고, 집계 함수(`COUNT`, `AVG` 등)로 요약한 뒤, `HAVING`으로 그룹 결과를 필터링하는 분석 단계.

- **개념 연결맵**: `사용자 및 권한 관리` → `데이터 필터링` → `데이터 그룹화 및 집계`

---

### 💻 주요 실습 요약

- **[S1] 실습용 사용자 계정 생성 및 권한 부여 — 각자 독립된 실습 환경을 구축합니다.**
    - **단계요약**: 1) `SYSTEM` 계정으로 접속 2) GUI로 사용자 생성(비밀번호, 테이블스페이스 지정) 3) `CONNECT`, `RESOURCE` Role 부여 4) 새 계정으로 DB 접속 테스트
- **[S2] 실습용 테이블 데이터 준비 — EMP와 DEPT 테이블을 생성합니다.**
    - **단계요약**: 1) 개인 계정으로 접속 2) `DEPT` 스크립트 실행 3) `EMP` 스크립트 실행 4) 테이블 생성 확인
    - **⚠️ 주의**: `EMP`가 `DEPT`를 참조하므로, 부모 테이블인 `DEPT`를 먼저 생성해야 합니다.
- **[S3] `WHERE` 절 조건 연산자 활용 — 다양한 조건으로 데이터를 정확하게 필터링합니다.**
    - **단계요약**: 1) `IS NOT NULL`로 값이 있는 행 조회 2) `BETWEEN`으로 특정 범위 조회 3) `IN`으로 목록 내 값 조회 4) `LIKE`와 와일드카드(`%`, `_`)로 패턴 검색
- **[S4] 데이터 그룹화 및 필터링 (`GROUP BY`, `HAVING`) — 특정 기준에 따라 데이터를 그룹화하고, 그룹 결과를 필터링합니다.**
    - **단계요약**: 1) `GROUP BY Deptno`로 부서별 사원 수(`COUNT(*)`) 계산 2) `HAVING COUNT(*) >= 5`를 추가하여 인원이 5명 이상인 부서만 조회
    - **⚠️ 주의**: `SELECT` 절에는 `GROUP BY` 기준 컬럼과 집계 함수만 올 수 있습니다.

끝.

## **2025-09-22 — 최종(1~2교시 통합)**

### **하루 TL;DR (5줄)**

오늘은 여러 테이블의 데이터를 결합하는 **조인(Join)** 기법부터 학습했습니다. `INNER JOIN`부터 `OUTER`, `SELF JOIN`까지 다양한 조인을 `WHERE`절과 `JOIN ON` 구문으로 다루었습니다. 이어서 쿼리 내부에 쿼리를 사용하는 **서브쿼리(Subquery)**를 통해 복잡한 필터링을 수행했으며, 특히 성능이 중요한 상황에서 `EXISTS` 연산자를 활용하는 법을 익혔습니다. `GROUP BY`와 `HAVING`을 이용해 데이터를 집계하고 그룹별로 필터링하는 방법을 배웠고, 마지막으로 이 모든 개념을 종합한 실무형 문제 풀이를 진행했습니다.

---

### **🔥 필수 질문 Top-5**

1. **`INNER JOIN`과 `OUTER JOIN`의 근본적인 차이는 무엇인가요?**
    
    - 두 테이블의 교집합만 반환하는지, 한쪽 테이블의 모든 행을 보존하는지의 차이입니다.
        
2. **`WHERE` 절에 `MAX()` 같은 집계 함수를 직접 쓸 수 없는 이유는 무엇이며, 어떻게 해결해야 하나요?**
    
    - SQL 실행 순서상 `WHERE`절이 그룹화보다 먼저 실행되기 때문이며, 서브쿼리로 집계 값을 미리 계산하여 해결합니다.
        
3. **`EXISTS` 연산자는 `IN`과 비교했을 때 어떤 차이가 있으며, 언제 사용하는 것이 유리한가요?**
    
    - `EXISTS`는 존재 여부만 확인하고 멈추므로, 서브쿼리 결과가 매우 클 때 값 목록과 비교하는 `IN`보다 성능에 유리합니다.
        
4. **동일한 문제를 조인과 서브쿼리로 해결할 때, 두 방식의 접근법 차이는 무엇인가요?**
    
    - 조인은 테이블을 하나의 큰 집합으로 합친 후 처리하는 선언적 방식이고, 서브쿼리는 여러 단계로 나누어 처리하는 절차적 방식에 가깝습니다.
        
5. **그룹으로 묶인 데이터에 조건을 적용하려면(예: '사원이 3명 이상인 부서'), `WHERE`가 아닌 `HAVING`을 쓰는 이유는 무엇인가요?**
    
    - `WHERE`는 그룹화 전 개별 행을, `HAVING`은 `GROUP BY`로 그룹화된 결과(집계 값)를 필터링하기 때문입니다.

---

### **📚 핵심 개념 3개**

- **조인(Join)**
    - 둘 이상의 테이블에 나뉘어 저장된 데이터를 공통 컬럼을 기준으로 합쳐 하나의 결과 집합으로 만드는 연산.
- **서브쿼리(Subquery)**
    - 다른 SQL문(메인 쿼리)에 포함되어, 메인 쿼리가 사용할 값을 제공하거나 필터링 조건을 구체화하는 `SELECT`문.
- **그룹화 및 필터링 (`GROUP BY` / `HAVING`)**
    - 특정 기준으로 데이터를 그룹화하고(`GROUP BY`), 집계 함수 결과에 대한 조건을 적용(`HAVING`)하여 요약 정보를 추출하는 기법.

[연결맵]

조인(Join) → 서브쿼리(Subquery) → 그룹화 및 필터링 (GROUP BY/HAVING)

(조인으로 데이터 기반을 마련하고, 서브쿼리로 복잡한 조건을 필터링한 뒤, 그룹화로 최종 요약 보고서를 만듭니다.)

---

### **💻 주요 실습 요약**

- **[S1] 기본 조인 및 OUTER JOIN**
    - **목적**: `WHERE`절 조인, 별칭 사용법을 익히고 `LEFT/RIGHT/FULL OUTER JOIN`의 차이를 이해.
    - **단계요약**: `EMP`/`DEPT` 조인 → `T1`/`T2` 테이블 생성 후 `OUTER JOIN` 3종 실행.
- **[S2] SELF JOIN 및 3중 조인**
    - **목적**: 자기 참조 관계(사원-관리자)를 조회하고, 여러 테이블을 연결하는 다중 조인을 실습.
    - **단계요약**: `EMP` 테이블에 별칭을 부여해 셀프 조인 → `DEPT` 테이블을 추가해 3중 조인.
- **[S3] 종합 문제 해결 (서브쿼리, 그룹화)**
    - **목적**: 주어진 4개 테이블 스키마를 바탕으로, 서브쿼리와 `GROUP BY`/`HAVING`을 활용해 9개의 실무형 문제를 해결.
    - **단계요약**: 테이블 생성 및 데이터 삽입 → 조인/서브쿼리/집계함수/HAVING을 사용해 9개 문제 해결.

끝.

## **2025-09-29 — 최종(1~2교시 통합)**

1. 하루 TL;DR (5줄)

    DDL(CREATE, ALTER, DROP)을 통해 데이터베이스의 기본 구조를 설계하고, PRIMARY KEY와 FOREIGN KEY 같은 제약조건으로 데이터의 무결성을 보장하는 방법을 학습했습니다. 이후, DML(INSERT, UPDATE, DELETE)을 이용해 데이터를 조작하고, 이 과정에서 COMMIT과 ROLLBACK을 사용하는 트랜잭션 제어가 왜 데이터 안정성의 핵심인지 이해했습니다. WHERE 절의 중요성과 하위 질의를 활용한 고급 데이터 처리 기법도 다루었습니다.

2. **🔥 필수 질문 Top-5**

- **Q1. DML 작업 후 `COMMIT`이 필요한 이유와 DDL과의 근본적인 차이는 무엇인가요?**
    - DML은 트랜잭션 단위로 동작하여 `COMMIT`으로 영구 저장, `ROLLBACK`으로 취소가 가능하지만, DDL은 실행 즉시 자동 커밋(Auto-Commit)되어 되돌릴 수 없습니다.
- **Q2. `UPDATE`나 `DELETE` 문에서 `WHERE` 절을 생략하면 왜 치명적인가요?**
    - 작업 범위가 테이블 전체로 확장되어, 의도치 않게 모든 데이터가 수정되거나 삭제되는 대참사를 유발하기 때문입니다.
- **Q3. `PRIMARY KEY`와 `UNIQUE` 제약조건의 가장 큰 차이점은 무엇인가요?**
    - `PRIMARY KEY`는 `NULL`을 허용하지 않는 테이블의 대표 식별자이고, `UNIQUE`는 `NULL`을 허용하는 보조 식별자(대체 키)입니다.
- **Q4. 테이블 데이터를 모두 지울 때 `DELETE`와 `DROP`의 차이는 무엇인가요?**
    - `DELETE`는 데이터만 삭제하여 롤백이 가능한 DML이지만, `DROP`은 테이블 구조까지 완전히 삭제하여 롤백이 불가능한 DDL입니다.
- **Q5. 제약조건에 `CONSTRAINT` 키워드로 이름을 붙여야 하는 실용적인 이유는 무엇인가요?**
    - 이름이 있어야만 나중에 `ALTER TABLE`로 특정 제약조건을 정확히 지정하여 수정하거나 삭제하는 등 유지보수 작업이 가능하기 때문입니다.

1. **📚 핵심 개념 3개**

- **데이터 정의 언어(DDL)**: `CREATE TABLE` 등 데이터의 뼈대와 구조를 생성, 수정, 삭제하는 언어.
- **데이터 무결성 제약조건**: `PRIMARY KEY`, `FOREIGN KEY` 등 DDL로 정의된 구조 안에서 데이터가 지켜야 할 규칙.
- **트랜잭션 제어(TCL/DML)**: 제약조건을 위반하지 않도록 DML(`INSERT` 등) 작업을 `COMMIT`이나 `ROLLBACK`으로 안전하게 처리하는 절차.
- **연결맵**: **DDL로 구조 설계 → 제약조건으로 규칙 부여 → TCL/DML로 안전하게 데이터 조작**

1. **💻 주요 실습 요약**

- **[S1] 제약조건을 포함한 테이블 생성 — 목적: 데이터 무결성 확보**
    - **단계요약**: 1) `my_dpt` 테이블을 `PRIMARY KEY`와 함께 생성한다. 2) `my_emp` 테이블을 생성하며, `my_dpt`를 참조하는 `FOREIGN KEY`를 `ON DELETE SET NULL` 옵션과 함께 설정한다.
- **[S2] 테이블 구조 변경(ALTER TABLE) — 목적: 동적 구조 수정**
    - **단계요약**: 1) `ADD`로 컬럼을 추가한다. 2) `RENAME COLUMN`으로 컬럼명을 바꾼다. 3) `MODIFY`로 데이터 타입을 변경한다. 4) `DROP COLUMN`으로 컬럼을 삭제한다.
- **[S3] DML과 트랜잭션 제어 — 목적: COMMIT/ROLLBACK 동작 원리 이해**
    - **단계요약**: 1) `INSERT` 후 `ROLLBACK`하여 작업이 취소됨을 확인한다. 2) 다시 `INSERT` 후 `COMMIT`하여 변경 내용이 영구적으로 저장됨을 확인한다.
- **[S4] 하위 질의를 이용한 DML — 목적: 고급 데이터 조작**
    - **단계요약**: 1) `INSERT INTO ... SELECT ...` 구문으로 조회 결과를 다른 테이블에 대량 복사한다. 2) `UPDATE` 문의 `WHERE` 절과 `SET` 절에 하위 질의를 사용하여 복잡한 조건으로 데이터를 수정한다.
- 구조변경: ALTER (DDL)
- 데이터를 변경: UPDATE (DML)
끝.

## **2025-10-13 — 최종(1~3교시 통합)**

1. 하루 TL;DR (5줄)

    오늘은 데이터베이스 보안의 프로그래밍 기반이 되는 PL/SQL을 학습했습니다. 실행 흐름을 제어하는 **저장 프로시저(Stored Procedure)**와 값을 반환하여 SQL에 통합되는 **사용자 정의 함수(User-Defined Function)**의 개념과 문법을 익혔습니다. SELECT ... INTO, IF, FOR 루프 등 핵심 구문을 실습했으며, 이를 통해 데이터 접근 제어 로직을 구현하는 기초를 다졌습니다. 특히, 함수를 이용해 JOIN을 대체하는 방법과 그에 따른 장단점을 파악하여 성능과 보안을 고려한 코드 작성의 중요성을 이해했습니다.

---

1. **🔥 필수 질문 Top-5**

- **[Q1] 저장 프로시저(Stored Procedure)와 사용자 정의 함수(User-Defined Function)의 가장 핵심적인 차이점은 무엇인가요?**
    - **핵심**: **반환 값 필수 여부**와 **호출 방식**. 함수는 SQL 쿼리 내에서 `SELECT`로 호출되어 반드시 값을 반환해야 하고, 프로시저는 `EXEC`로 독립 실행되며 값 반환이 선택적입니다.
- **[Q2] 저장 프로시저가 데이터베이스 보안에 왜 중요한가요?**
    - **핵심**: 사용자에게 테이블 직접 접근(`SELECT`, `UPDATE`) 대신 프로시저 실행(`EXECUTE`) 권한만 부여하여 **최소 권한 원칙(Least Privilege)**을 구현할 수 있습니다. 이를 통해 정해진 로직으로만 데이터 조작을 허용하여 보안을 강화합니다.
- **[Q3] `SELECT ... INTO` 구문을 사용할 때 발생할 수 있는 주요 예외(exception)는 무엇인가요?**
    - **핵심**: 조회 결과가 **정확히 한 행**이 아닐 때 발생합니다. 결과가 없으면 `NO_DATA_FOUND`, 2행 이상이면 `TOO_MANY_ROWS` 예외가 발생하므로 `EXCEPTION` 블록 처리가 필수입니다.
- **[Q4] 사용자 정의 함수를 사용해 `JOIN` 연산을 대체할 때의 장점과 잠재적 단점은 무엇인가요?**
    - **핵심**: 쿼리가 간결해지는 **장점**이 있으나, 조회되는 **행마다 함수가 호출**되어 대용량 데이터 처리 시 `JOIN`보다 심각한 **성능 저하**를 유발할 수 있다는 단점이 있습니다.
- **[Q5] PL/SQL에서 정의자 권한(Definer's Rights)의 보안상 위험성은 무엇인가요?**
    - **핵심**: 프로시저가 기본적으로 **생성자(Definer)의 권한**으로 실행되므로, 낮은 권한의 사용자가 프로시저를 실행할 때 의도치 않게 높은 권한을 획득하는 **권한 상승(Privilege Escalation)** 문제가 발생할 수 있습니다.

---

1. **📚 핵심 개념 3개**

- **Stored Procedure**: 특정 로직을 캡슐화한 DB 내 실행 코드 블록.
- **User-Defined Function**: SQL문 내에서 호출되어 반드시 단일 값을 반환하는 코드 블록.
- **PL/SQL Control Flow**: `IF`(조건), `FOR/LOOP`(반복), `EXCEPTION`(예외)을 통해 절차적 로직을 구현하는 제어 구조.
- **연결맵**: **PL/SQL Control Flow**를 사용하여 로직을 구현 → **Stored Procedure**로 캡슐화하여 데이터 조작 로직을 통제 → **User-Defined Function**으로 특정 값을 계산/조회하여 SQL 쿼리를 확장.

---

1. **💻 주요 실습 요약**

- **[S1] 특정 사원 정보 조회 프로시저**: 사원 번호를 `IN` 파라미터로 받아 `SELECT ... INTO` 구문으로 정보를 조회하고 `DBMS_OUTPUT.PUT_LINE`으로 출력하는 기본 프로시저 작성.
- **[S2] 구구단 출력 프로시저**: `FOR` 루프를 사용하여 파라미터로 입력받은 단의 구구단을 동적으로 생성하고 출력.
- **[S3] 조건부 값 반환 함수**: `IF`문을 사용하여 입력된 연봉 값에 따라 'HIGH' 또는 'LOW' 등급을 `RETURN`하는 함수 생성 및 `SELECT` 문으로 테스트.
- **[S4] `JOIN` 대체 함수**: 부서 번호를 받아 부서명을 반환하는 함수를 만든 후, `SELECT` 목록에서 직접 호출하여 `EMP` 테이블 조회 시 `DEPT` 테이블과의 `JOIN` 없이 부서명을 출력.

끝.

## 최종 요약 - DB보안 2025.10.27

### 1) 하루 TL;DR

오늘 수업은 **"DB 내부의 보안 방어 체계 구축"**을 주제로 진행되었습니다.

1. **[1교시]** 프로시저 **소스 코드 자체를 암호화(Wrapping)**하여 로직 유출을 방지했고,
2. **[2교시]** **트리거(Trigger)**를 이용해 몰래 데이터를 변경하는 행위를 **감사(Log)**하거나 **차단(Block)**했으며,
3. **[3교시]** **뷰(View)**를 통해 사용자별로 **볼 수 있는 데이터의 행과 열을 제한**하는 접근 제어(Access Control)를 실습했습니다.
    

### 2) 오늘의 연결고리 (Workflow Context Link)

오늘의 흐름은 "은폐(Hiding) → 감시(Monitoring) → 제어(Controlling)" 단계로 이어집니다.

먼저 해커나 내부자가 소스 코드를 열어보지 못하게 Wrapping 기술로 방어막을 쳤습니다. 하지만 뚫릴 경우를 대비해, 데이터가 변조될 때마다 Trigger로 증적(로그)을 남기고 특정 작업은 강제로 에러를 띄워 막았습니다. 마지막으로, 애초에 민감한 정보(주민번호 등)는 아예 보이지 않도록 View라는 가상의 창문을 만들어 역할별(일반직원/인사팀/관리자)로 제공하는 **다층 방어 전략(Defense in Depth)**을 완성했습니다.

### 3) Key SQL/PLSQL 패턴 (Cheatsheet)

- **소스 코드 암호화**: `DBMS_DDL.CREATE_WRAPPED('CREATE … END;');`
    - _포인트_: 동적 SQL 작성 시 `'` (작은따옴표) 이스케이프 처리에 주의 (`''`로 작성).
- **트리거 가상 레코드**:
    - `:OLD.컬럼명`: 변경 전 값 (`UPDATE`, `DELETE` 시 사용)
    - `:NEW.컬럼명`: 변경 후 값 (`INSERT`, `UPDATE` 시 사용)
- **강제 예외 발생 (방어)**: `RAISE_APPLICATION_ERROR(-20001, '경고메시지');`
- **보안 뷰 생성 (내 정보만 보기)**:
    
    
    
    ```SQL
    CREATE VIEW vw_my_profile AS
    SELECT * FROM employee WHERE id = SUBSTR(USER, 5); -- 접속자 ID 기반 필터링
    ```
    
- **권한 부여**: `GRANT SELECT ON [뷰이름] TO [유저명];`
    

### 4) 오늘의 함정 Top 5

1. **Quotation Hell (따옴표 지옥)**: 1교시 Wrapping 실습 시, 문자열 내부의 따옴표를 `''` 두 개로 처리하지 않아 발생하는 `ORA-01756` 오류.
2. **Trigger Overhead**: 트리거는 모든 트랜잭션마다 동기적으로 실행되므로, 불필요한 트리거를 삭제하지 않고 두면 DB 전체 성능이 급격히 저하됨.
3. **권한 부족 (ORA-01031)**: `CREATE VIEW`는 시스템 권한이므로, 반드시 `SYSTEM` 계정에서 `GRANT CREATE VIEW TO [유저]`를 선행해야 함.
4. **Schema Prefix 누락**: 타 계정(TestUser)이 만든 뷰를 조회할 때 `SELECT * FROM vw_name`이라 하면 오류 발생. 반드시 `SELECT * FROM TestUser.vw_name` 형식을 지켜야 함.
5. **View 수정 제한**: 뷰를 통해 데이터를 `INSERT/UPDATE` 하려면, 뷰가 단순해야 하며(조인/집계 X) 원본 테이블의 `NOT NULL` 제약 조건을 만족해야 함. (보안상 뷰는 **조회 전용(Read-Only)** 사용을 권장)

## 최종 요약 - DB보안 2025.11.10

### 1) 하루 TL;DR

오늘은 **"접근 제어(Role) → 감시(Audit) → 데이터 암호화(Encryption)"**로 이어지는 DB 보안의 3단계 심층 방어 체계를 실습했습니다. 특히 **`AUDIT` 명령어를 통한 사용자 추적**과 **`DBMS_CRYPTO` 패키지를 이용한 AES256 암호화 함수 구현**이 핵심이었습니다. 자동화(Trigger)는 환경 이슈로 개념만 다뤘지만, **"평문 저장 금지"** 원칙은 반드시 기억해야 합니다.

### 2) 오늘의 연결고리 (Workflow Context Link)

- **Role(1차 방어)**: 권한 관리를 그룹화하여 효율적으로 접근을 제어했지만, 권한이 있는 내부자의 악의적 행위는 막을 수 없습니다.
- **Audit(2차 감시)**: 따라서 `AUDIT` 설정을 통해 "누가, 언제, 무엇을 했는지" 로그(`DBA_AUDIT_TRAIL`)를 남겨 사후 추적성을 확보했습니다.
- **Encryption(3차 보호)**: 만약 DB 파일 자체가 탈취되더라도 내용을 볼 수 없도록, 중요 컬럼(주민번호)을 **AES256 알고리즘으로 암호화**하여 저장하는 최종 보호 조치를 수행했습니다.
    

### 3) Key SQL/PLSQL 패턴 (Cheatsheet)

- **감사 활성화 (재시작 필수)**
    ```SQL
    ALTER SYSTEM SET AUDIT_TRAIL=DB,EXTENDED SCOPE=SPFILE;
    -- SHUTDOWN IMMEDIATE; -> STARTUP;
    ```
    
- **감사 정책 설정/해제**
    ```SQL
    AUDIT SELECT ON HR.EMPLOYEES BY HR; -- 설정
    NOAUDIT SESSION; -- 해제
    ```
    
- **암호화 함수 (Core Logic)**

    ```SQL
    DBMS_CRYPTO.encrypt(
        src => UTL_RAW.cast_to_raw(평문),
        typ => DBMS_CRYPTO.encrypt_aes256 + DBMS_CRYPTO.chain_cbc + DBMS_CRYPTO.pad_pkcs5,
        key => UTL_RAW.cast_to_raw('32바이트_길이의_키_필수')
    );
    ```
    
- **데이터 타입 변환**
    - `UTL_RAW.cast_to_raw('문자열')`: VARCHAR2 → RAW (암호화 입력용)
    - `UTL_RAW.cast_to_varchar2('RAW데이터')`: RAW → VARCHAR2 (복호화 출력용)
        

### 4) 오늘의 함정 Top

1. **DB 재시작 누락**: `AUDIT_TRAIL` 파라미터는 `SCOPE=SPFILE` 전용이므로, 변경 후 DB를 껐다 켜지 않으면(`SHUTDOWN`→`STARTUP`) 감사가 작동하지 않음.
2. **데이터 타입 실수 (VARCHAR2 vs RAW)**: 암호화된 결과는 바이너리(`RAW`)입니다. 이를 일반 `VARCHAR2` 컬럼에 억지로 넣으면 데이터가 깨지거나 에러가 발생합니다.
3. **AES256 키 길이**: AES256을 쓴다면 키 길이는 정확히 **32Byte(256bit)**여야 합니다. (1글자라도 틀리면 `ORA-28234` 발생).
4. **권한 부족**: `DBMS_CRYPTO` 패키지는 기본적으로 `SYS` 소유입니다. 일반 계정 사용 시 `SYS`에서 `GRANT EXECUTE ON DBMS_CRYPTO TO 유저명`을 해줘야 합니다.

## 최종 요약 - DB보안 2025.11.17

### 1) 하루 TL;DR

오늘 수업은 **"설계부터 구현까지(End-to-End)"**의 전체 흐름을 관통했습니다. 1교시에는 **SQL Developer Data Modeler**를 사용해 요구사항을 물리적 테이블로 설계하고 DDL로 배포하는 **Forward Engineering**을 수행했으며, 2교시에는 이렇게 구축된 DB를 자바 애플리케이션에서 제어하기 위해 **JDBC 환경(OJDBC Driver, Build Path)**을 구축하고 연결 테스트까지 완료했습니다.

### 2) 오늘의 연결고리 (Workflow Context Link)

> **Design(설계) → Build(구축) → Connect(연동)**

- **Step 1 (Modeler)**: '고객'과 '구매'라는 비즈니스 개념을 **Data Modeler**를 통해 시각적인 **물리 모델(ERD)**로 구체화했습니다.
- **Step 2 (DDL)**: 그림으로 그려진 설계를 `Generate DDL` 기능을 통해 실제 **SQL 코드**로 변환하여 DB에 테이블을 생성했습니다.
- **Step 3 (JDBC)**: 구축된 DB를 외부(Java)에서 사용하기 위해 **OJDBC 드라이버**를 `Build Path`에 등록했습니다.
- **Step 4 (Test)**: Java 코드로 DB에 접속(`Connection`)함으로써, **설계된 데이터가 실제 애플리케이션으로 흐르는 길**을 뚫었습니다.
    

### 3) Key SQL/Java 패턴 (Cheatsheet)

**[Data Modeler]**

- **DDL 생성**: 관계형 모델 캔버스 활성화 → 도구 모음 '원기둥 아이콘(DDL 생성)' 클릭 → `Generate`
- **역공학(Import)**: `파일` → `데이터 모델러` → `임포트` → `데이터 딕셔너리`
    

**[Java JDBC]**

- **드라이버 로딩**:
    ```Java
    Class.forName("oracle.jdbc.driver.OracleDriver");
    ```
    
- **DB 연결 객체 생성**:
    
    
    
    ```Java
    String url = "jdbc:oracle:thin:@localhost:1521:xe"; // 포트/SID 확인
    Connection conn = DriverManager.getConnection(url, "ID", "PW");
    ```
    
- **필수 설정**: 프로젝트 우클릭 → `Build Path` → `Add to Build Path` (단순 파일 복사 X)
    

### 4) 오늘의 함정 Top 4

1. **Build Path 누락 (`ClassNotFoundException`)**
    
    - `lib` 폴더에 `ojdbc.jar`를 복사만 해두고 **Build Path에 추가하지 않아** 드라이버를 못 찾는 경우가 가장 빈번함.
        
2. **복붙 시 따옴표 깨짐 (Syntax Error)**
    
    - 카톡/웹의 코드를 복사할 때 **이중 따옴표(" ")**가 특수문자(Smart Quotes)로 변환되어 들어감. 빨간 줄이 뜨면 지우고 다시 타이핑할 것.
        
3. **접속 정보 불일치 (`ORA-01017`)**
    
    - 예제 코드의 `ID/PW`를 그대로 사용하여 본인의 실습 계정과 맞지 않아 로그인 실패.
        
4. **DDL 생성 시점**
    
    - 모델러에서 `논리 모델`이 아닌 **`관계형 모델(물리)`** 탭이 활성화된 상태여야 DDL 생성 아이콘이 작동함.
## 최종 요약 - DB보안 2025.11.24

### 1) 하루 TL;DR

오늘은 지난 시간의 콘솔 기반 연동을 넘어, **Java Swing(GUI)을 이용한 완전한 DB 관리 프로그램**을 구현했습니다. `JTable`을 통해 데이터를 시각화하고, 버튼 이벤트와 `PreparedStatement`를 연결하여 **CRUD(생성, 조회, 수정, 삭제)**가 실시간으로 DB와 연동되는 **Event-Driven 아키텍처**를 완성했습니다.

### 2) 오늘의 연결고리 (Workflow Context Link)

> **Console Basic → GUI Skeleton → CRUD Logic → Synchronization**

- **Step 1 (Review)**: `Statement`의 보안 취약점(SQL Injection)을 보완하는 **`PreparedStatement`**의 중요성을 재확인했습니다.
- **Step 2 (Structure)**: 교수님이 제공한 `DB_MemTable.java`의 구조(Layout, Listener)를 분석하여 UI와 DB 로직이 어떻게 분리되는지 파악했습니다.
- **Step 3 (Implementation)**: `funSelect`, `funAdd`, `funDel`, `funUpdate` 메서드를 직접 코딩하여 버튼 클릭 시 실제 SQL이 실행되도록 연결했습니다.
- **Step 4 (Sync)**: **"DB에 저장된 데이터"**와 **"화면에 보이는 데이터(JTable)"**의 상태를 일치시키는(동기화) 로직을 중점적으로 다뤘습니다.
    

### 3) Key SQL/Java 패턴 (Cheatsheet)

**[JDBC Logic]**

- **PreparedStatement (보안/성능)**:
    ```Java
    String sql = "INSERT INTO STUDENT VALUES(?, ?, ?)";
    pstmt = con.prepareStatement(sql);
    pstmt.setString(1, "값"); // 1부터 시작
    pstmt.executeUpdate();
    ```
    
- **OracleDataSource (연결)**:

    ```Java
    OracleDataSource ods = new OracleDataSource();
    ods.setURL("jdbc:oracle:thin:@localhost:1521:xe");
    con = ods.getConnection();
    ```
    

**[GUI Sync]**

- **화면 갱신 (DB 성공 후)**:
    
    ```Java
    if (result > 0) {
        model.addRow(new Object[]{id, name, …}); // 조회 없이 즉시 반영
        // 또는 funSelect(); // DB 다시 조회 (데이터 무결성 확실)
    }
    ```
    

### 4) 오늘의 함정 Top 3

1. **선택 없는 삭제/수정 (`ArrayIndexOutOfBounds`)**
    
    - `JTable`에서 행을 클릭하지 않고(`row == -1`) 버튼을 누르면 인덱스 에러 발생. 반드시 `if(row == -1) return;` 처리가 필요함.
        
2. **화면 따로 DB 따로 (동기화 누락)**
    
    - `executeUpdate()`로 DB에는 넣었으나 `model.addRow()`를 안 하면, 사용자는 "왜 버튼을 눌렀는데 안 변하지?"라고 착각함.
        
3. **PK 수정 시도 (`Constraint Violation`)**
    
    - 수정(`Update`) 다이얼로그에서 식별자(PK)인 '학번'을 수정 가능하게 두면 데이터 무결성이 깨짐. 반드시 `setEnabled(false)`로 막아야 함.
## 💭 생각의 인큐베이터 (My Thoughts & Connections)
- [학교DB보안09-08](../%EA%B8%B0%EC%A1%B4Sources/%ED%95%99%EA%B5%90DB%EB%B3%B4%EC%95%8809-08.md)
- [학교DB보안09-15](../%EA%B8%B0%EC%A1%B4Sources/%ED%95%99%EA%B5%90DB%EB%B3%B4%EC%95%8809-15.md) ^2ijc9c
- [학교DB보안09-22](../%EA%B8%B0%EC%A1%B4Sources/%ED%95%99%EA%B5%90DB%EB%B3%B4%EC%95%8809-22.md)
- [[30_원문/강의/기존Sources/학교DB보안09-29.md|학교DB보안09-29]]
- [학교DB보안10-13](../%EA%B8%B0%EC%A1%B4Sources/%ED%95%99%EA%B5%90DB%EB%B3%B4%EC%95%8810-13.md)
---- 기말범위 [[90_보관/학습기록/학교/db보안 기말.md|db보안 기말]]
- [[30_원문/강의/기존Sources/학교DB보안10-27.md|학교DB보안10-27]]
- [[30_원문/강의/기존Sources/학교DB보안11-3.md|학교DB보안11-3]]
- [[30_원문/강의/기존Sources/학교DB보안11-10.md|학교DB보안11-10]]
- [[30_원문/강의/기존Sources/학교DB보안11-17.md|학교DB보안11-17]]
- [[30_원문/강의/기존Sources/학교DB보안11-24.md|학교DB보안11-24]]
--문자열안에서 '를표현할려면'를 2번쓴다 매우중요
- **GRANT:** 권한을 **얹어줄 때** (Plus)
- **ALTER:** 계정의 있는 설정을 **바꿀 때** (Change)

[DB보안 기말 정제](../../../90_%EB%B3%B4%EA%B4%80/%ED%95%99%EC%8A%B5%EA%B8%B0%EB%A1%9D/%ED%95%99%EA%B5%90/DB%EB%B3%B4%EC%95%88%20%EA%B8%B0%EB%A7%90%20%EC%A0%95%EC%A0%9C.md)
[db보안 최종기말 문법만 콜아웃](../../../90_%EB%B3%B4%EA%B4%80/%ED%95%99%EC%8A%B5%EA%B8%B0%EB%A1%9D/%ED%95%99%EA%B5%90/db%EB%B3%B4%EC%95%88%20%EC%B5%9C%EC%A2%85%EA%B8%B0%EB%A7%90%20%EB%AC%B8%EB%B2%95%EB%A7%8C%20%EC%BD%9C%EC%95%84%EC%9B%83.md)
