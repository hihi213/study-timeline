---
type: 생각조각
status: inbox
source: 
creation_date: 2025-07-04
original_title: "java와 스프링컨트롤러, 리액트에서의 return의 차이"
original_path: "02_Inbox/java와 스프링컨트롤러, 리액트에서의 return의 차이.md"
moved_to: "20_지식/Java·Spring/java와 스프링컨트롤러, 리액트에서의 return의 차이.md"
original_paths:
  - "02_Inbox/java와 스프링컨트롤러, 리액트에서의 return의 차이.md"
  - "02_Inbox/java와 스프링컨트롤러, 리액트에서의 return의 차이 1.md"
---


## 📜 원본 맥락
![](../../30_%EC%9B%90%EB%AC%B8/%EA%B0%95%EC%9D%98/%EA%B8%B0%EC%A1%B4Inbox/%7BS%7D%20%EC%8A%A4%ED%94%84%EB%A7%81%20%EC%9E%85%EB%AC%B8%20-%20%EC%BD%94%EB%93%9C%EB%A1%9C%20%EB%B0%B0%EC%9A%B0%EB%8A%94%20%EC%8A%A4%ED%94%84%EB%A7%81%20%EB%B6%80%ED%8A%B8,%20%EC%9B%B9%20MVC,%20DB%20%EC%A0%91%EA%B7%BC%20%EA%B8%B0%EC%88%A0.md#^150704121023)

---
## 정리
- java에서의 return: 계산결과를 되돌려주는 행위  
	- ->스프림 mvc프레임워크가 다음동작을 결정
- spring Controller에서 return: 
	->이 요청에 대해 후속처리를 하도록 스프링 프레임워크에게 지시를 내리는 명령
	->스프림 mvc프레임워크가 해석
- 리액트의 `return`은 쉽게 말하면, return의 JSX문법을 자바스크립트 객체로 변환해, 그리고 리액트의 렌더링 엔진에게 전달해서 메모리에 기억해둔 이전 자바스크립트의 객체와 비교해 그리고 변경사항만 실제 DOM에 딱한번 적용해서 업데이트하자 ^y09tv6
	- [jsx, 자바스크립트객체, DOM, 가상DOM를 구별해보자 그리고 전체동작흐름](../%EC%9B%B9%C2%B7JavaScript/jsx,%20%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8%EA%B0%9D%EC%B2%B4,%20DOM,%20%EA%B0%80%EC%83%81DOM%EB%A5%BC%20%EA%B5%AC%EB%B3%84%ED%95%B4%EB%B3%B4%EC%9E%90%20%EA%B7%B8%EB%A6%AC%EA%B3%A0%20%EC%A0%84%EC%B2%B4%EB%8F%99%EC%9E%91%ED%9D%90%EB%A6%84.md)
- 리액트의 return를 정확히 말하자면 아래와 같다.
	- **반환 (Return)**: `return` 문은 UI 설계도인 JSX를 반환합니다. 이 JSX는 **'새로운 가상 DOM'**이라고 불리는 자바스크립트 객체로 변환됩니다. 
    
	- **비교 (Diffing)**: 리액트는 이 **'새로운 가상 DOM'**을, 메모리에 이미 저장해 둔 **'이전 가상 DOM'**과 비교합니다. 이 비교 과정은 실제 브라우저를 건드리지 않고, 오직 자바스크립트 메모리 안에서만 일어나므로 **매우 빠릅니다.**
    
	- **업데이트 (Commit)**: 비교를 통해 찾아낸 **최소한의 변경사항**만을 **실제 DOM**에 딱 한 번 적용하여 화면을 업데이트합니다.

- return 일반 자바: 값을 호출자에게 전달->호출자가 받음
- return 스프링컨트롤러: 뷰이름을 반환->템블릿 엔진이 처리->viewResolver가 받아서 html만들고 응답

---
## 💭 나의 추가적 생각/질문
-