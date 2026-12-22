---
original_title: "Queue_interface"
original_path: "07_Archive/자바의 정석/컬렉션프레임워크/Queue_interface.md"
moved_to: "90_보관/기존보관/자바의 정석/컬렉션프레임워크/Queue_interface.md"
---
- FIFO(First In First)- 양방향(넣고 빼는곳이 다르다)
- 데이터를 꺼낼때 항상 첫번째로 저장된 데이터를 삭제하므로 \빈공간이 생긴다
	이때 배열의 arraylist를 사용하면 데이터의 복사로 비효율적이므로
	데이터 추가/삭제가 쉬운 LinkedList로 구현했다.

- 예시: 최근사용문서, 인쇄작업대기목록,버퍼
- [PriorityQuee](PriorityQuee)
- [BlockingQueue](BlockingQueue)
- [Deque_interface](Deque_interface.md): queue의 자손
#list 