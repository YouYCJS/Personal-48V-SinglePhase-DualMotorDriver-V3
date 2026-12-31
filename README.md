# 48V-SinglePhase-DualMotorDriver-V3 (2026.11.27~12.07)
**48V 단상 듀얼 모터 드라이버 V3 — 로터·스테이터 통합 파워보드 (KiCad 10)**

> 이전 버전: [V2 (2-Layer, Altium)](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V2) · [V1 (4-Layer, Altium)](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver)
> 제어보드: [Nucleo Carrier V1](https://github.com/YouYCJS/Personal-MotorDriver-NucleoCarrier-V1)
>
> V2 를 KiCad 로 옮겨 다시 설계한 버전입니다. 보호회로를 넣고(V3.1~3.2), 디버깅 헤더를 달고(V3.3),
> 로터·스테이터 보드 두 장을 한 장으로 합친 뒤(V3.4), "제어부가 실수해도 보드가 스스로 안 죽는" 보호를 더했습니다(V3.5).

<img src="images/V3.5_3D_앞면.jpg" alt="V3.5 3D 앞면" width="70%">

## 개요
로터와 스테이터를 각각 풀브리지 2개로 구동하는 48V 단상 듀얼 모터 드라이버입니다.
V2 까지는 로터·스테이터용 보드를 따로 썼는데, V3.4 에서 두 세트를 **200×135mm 4층 보드 한 장**에 넣고
배터리 입력과 12V 제어 전원을 하나로 합쳤습니다.

- **설계 조건**: 납산 48V(12V×4, 42~58.8V), 권선 0.42Ω → 기동·구속 시 브리지당 약 100~125A
- **설계 툴**: KiCad 10 (배치·검사 일부는 KiCad 파이썬 스크립트 + Freerouting)

## 구성 (V3.5 기준)
- **게이트 드라이버**: A89500 ×8 (로터 4 + 스테이터 4)
- **파워 MOSFET**: IRFB4115 ×16 (풀브리지 4개)
- **프리차지(돌입 전류 제한)**: 47Ω 5W + 우회 MOSFET IRFB4110 ×4 (병렬, 배터리 − 쪽)
- ⚠ **배터리 역접 보호 없음**: V3.4 까지 있던 역접 보호 FET 를 V3.5 에서 프리차지 우회용으로 바꿨습니다. 배터리 극성을 꼭 확인하세요.
- **전류 센서**: ACS37220LEZATR-100B3 ×8 (±100A, 코일 양쪽에 하나씩, 과전류 하드웨어 차단 약 100A)
- **보호 회로**: 과전압 차단(62V, TLV3011) · 과열 차단(85°C, NTC + TLV3011 ×2) · 켤 때 지연(TPS3808, 0.57초) · TVS SMDJ60A
- **벌크 커패시터**: 390µF 100V ×8, 다리마다 세라믹 보강(2.2µF·1µF·0.1µF), RC 스너버 빈 자리
- **입력**: 배터리 Würth REDCUBE M6 (250A) ×2, 모터 출력 XT90 ×4
- **제어 연결**: JST XH 10P ×2 (스테이터·로터 PWM·전류), JST PH 5P (48V·온도·차단 상태), Mini-Fit Jr 4P (12V·3.3V)
- **기판**: 4-layer, 바깥 2oz · 안쪽 1oz, 200×135mm, 부품 약 380개

## 버전별 변경 내용

| 버전 | 날짜 | 무엇을 바꿨나 | 보드 |
|---|---|---|---|
| **V3.1** | 11-27 | V2 를 KiCad 로 옮기고 **보호회로 추가**: 역접 보호 FET, 12V TVS, 3V3 ESD, 신호선 ESD, 게이트 입력 RC 필터, 게이트 G–S 제너. PCB 를 양면 배치로 다시 해 220×160 → **170×125mm (−40%)** | 1장(스테이터용) |
| **V3.2** | 11-30 | **켤 때 지연 회로**(TPS3808, 3V3 들어오고 0.57초 동안 드라이버 꺼둠 → ESP 부팅 중 오동작 방지), **48V 방전 저항**(배터리 뺀 뒤 약 35초면 10V 아래). ACS37220 풋프린트를 데이터시트 권장 치수로 수정, SS54 → MBRS540T3G 교체 | 1장 |
| **V3.3** | 12-02 | **디버깅 헤더 8개**(드라이버마다 칩 핀을 2.54mm 헤더로 빼서 프로브로 찍기 쉽게). 회로도를 상(phase)별 시트로 나눔 | 1장 |
| **V3.4** | 12-02 | **로터·스테이터 두 장을 한 장으로 통합**(200×135mm). 배터리 입력을 REDCUBE 단자 하나로, 12V 입력도 하나로 합침. 회로도를 계층형 7장으로 재구성. 파일 이름 `V2_MotorDriver` → `RotorStator_V3.4` | **통합 1장** |
| **V3.5** | 12-07 | **보드 자체 보호**: 하드웨어 데드타임(게이트 입력 1kΩ + 쇼트키), 과전류 차단 약 100A(ACS -100B3) · 반대쪽 다리에도 센서를 더해 출력 단락 감지, 과전압 62V·과열 85°C 차단, 프리차지 회로(대신 **역접 보호는 없어짐**), 다리별 세라믹 보강·스너버 자리, 테스트 포인트 17개, ESP 용 센서 출력(48V·온도·차단 상태) 커넥터, 전원 LED, 3D 모델 | 통합 1장 |

<details>
<summary>버전별 보드 그림 보기</summary>

| V3.1 (170×125) | V3.2 |
|:---:|:---:|
| <img src="images/V3.1_윗면.jpg" alt="V3.1 윗면" width="100%"> | <img src="images/V3.2_윗면.jpg" alt="V3.2 윗면" width="100%"> |

| V3.3 앞면 | V3.3 뒷면 (디버깅 헤더) |
|:---:|:---:|
| <img src="images/V3.3_윗면.jpg" alt="V3.3 앞면" width="100%"> | <img src="images/V3.3_뒷면.jpg" alt="V3.3 뒷면" width="100%"> |

| V3.4 앞면 (통합 200×135) | V3.4 뒷면 |
|:---:|:---:|
| <img src="images/V3.4_윗면.jpg" alt="V3.4 앞면" width="100%"> | <img src="images/V3.4_뒷면.jpg" alt="V3.4 뒷면" width="100%"> |

</details>

## 예전 버전 파일 보는 법
이 저장소는 **버전마다 커밋을 쌓아 둔 구조**라서, 첫 화면에는 최신판(V3.5) 파일만 보입니다.

1. 파일 목록 위 왼쪽의 **`main`** 버튼을 누릅니다.
2. **Tags** 탭에서 `v3.1` ~ `v3.5` 중 하나를 고르면 그 버전 파일로 바뀝니다.
3. 버전을 통째로 받으려면 [Tags 목록](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/tags)에서 **zip** 을 누릅니다.

| 버전 | 파일 보기 | 바로 전 버전과 비교 |
|---|---|---|
| V3.1 | [v3.1](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/tree/v3.1) | — |
| V3.2 | [v3.2](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/tree/v3.2) | [3.1 → 3.2](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/compare/v3.1...v3.2) |
| V3.3 | [v3.3](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/tree/v3.3) | [3.2 → 3.3](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/compare/v3.2...v3.3) |
| V3.4 | [v3.4](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/tree/v3.4) | [3.3 → 3.4](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/compare/v3.3...v3.4) |
| V3.5 | [v3.5](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/tree/v3.5) | [3.4 → 3.5](https://github.com/YouYCJS/Personal-48V-SinglePhase-DualMotorDriver-V3/compare/v3.4...v3.5) |

> 비교 화면은 KiCad 파일을 글자로 비교해서 "어느 줄이 바뀌었나"만 보입니다. 실제 모양은 zip 으로 받아 KiCad 로 열어 확인합니다.

## 설계 포인트
- **역접 보호를 FET 로 (V3.1~V3.4)**: 다이오드 대신 IRFB4110 을 배터리 − 쪽에 넣어 양방향 도통 → 회생 전류가 배터리로 돌아가 48V 가 튀지 않음. 4병렬 약 0.9mΩ
- **역접 보호 → 프리차지 (V3.5)**: 같은 FET 4개의 방향을 뒤집어, 47Ω 으로 벌크 캡을 충전한 뒤 켜지는 우회 스위치로 사용. 48V 에 꽂는 순간 전류 1,388A → 3.2A (시뮬레이션). 배터리를 뺐다면 30초 기다렸다가 다시 꽂아야 프리차지가 동작함
- **보호는 보드가 스스로**: 과전압·과열 신호를 이미 있던 지연 IC(TPS3808)의 MR 핀에 묶어, 차단 경로를 새로 만들지 않고 4브리지를 한 번에 끄고 0.57초 재시동 지연까지 얻음
- **하드웨어 데드타임**: 게이트 입력마다 "켜짐만 늦추는" RC(1kΩ ∥ 쇼트키) → 제어부가 데드타임 없이 PWM 을 바꿔도 0.66~1.0µs 늦게 켜짐
- **과전류 문턱 재선정**: ACS -150B3 은 문턱 최저 75A(±18A)라 동시 구속 83A 를 확실히 못 잡음 → -100B3 으로 바꾸고 처음엔 60A 로 설계. 이후 센서 측정 범위 끝(±100A)에 맞춰 **최종 약 100A** 로 올림(RVOC 39.2k → 66.5k). 그 아래 전류(동시 구속 83A 포함)는 펌웨어가 제한해야 함
- **검증**: 버전마다 ERC/DRC 오류 0·미연결 0·회로도↔PCB 불일치 0, 이전 버전 대비 기존 핀 연결 변화 0 을 확인. 전류 길(동박 저항·온도)·게이트 루프 길이는 스크립트로 계산

## 완성된 보드 (V3.5)

| 앞면 (3D) | 뒷면 (3D) |
|:---:|:---:|
| <img src="images/V3.5_3D_앞면.jpg" alt="V3.5 3D 앞면" width="100%"> | <img src="images/V3.5_3D_뒷면.jpg" alt="V3.5 3D 뒷면" width="100%"> |

| 동박 4층 (V3.4 배선, V3.5 도 같은 큰 전류 동박) |
|:---:|
| <img src="images/V3.4_동박4층.jpg" alt="동박 4층" width="90%"> |

## 폴더
| 위치 | 내용 |
|---|---|
| `RotorStator_V3.5.kicad_pro` | KiCad 10 으로 여는 프로젝트 파일 |
| `*.kicad_sch` | 회로도 (루트 → stator / rotor → 상별 시트) |
| `RotorStator_V3.5.kicad_pcb` | PCB |
| `MD_V3.kicad_sym`, `MD_V3.pretty/` | 직접 만든 심볼(A89500, ACS37220)·풋프린트(ACS37220, REDCUBE) |
| `3dmodels/` | XT90, Mini-Fit Jr, REDCUBE 3D 모델(STEP) |
| `docs/` | V3.4 배치 계획, V3.5 보호 설계안 (초기 안이라 과전류 문턱 등이 최종 회로도와 다름) |
| `images/` | 이 README 그림 |

## 회고
- 보드 두 장을 한 장으로 합치며 면적은 줄이고 입력부를 하나로 정리했지만, 방열판 한 줄에 FET 가 몰려 발열 관리가 새 과제가 됨
- "제어 펌웨어가 실수해도 안 죽는 보드"를 목표로 데드타임·과전류·과전압·과열 보호를 하드웨어로 넣음
- 470µF 벌크 캡이 바이폴라 구동 리플(정격의 3~5배)을 못 버틴다는 시뮬 결과로 캡 수를 늘리고 PWM 엇갈림을 펌웨어 과제로 남김
- 다음: 제작 후 게이트 파형·발열·프리차지 동작 실측
