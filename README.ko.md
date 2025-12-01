# Caravan 예약 시스템 (Caravan Reservation System)

이 프로젝트는 캐러밴 예약 시스템을 관리하기 위한 간단한 애플리케이션입니다.

## 기능

*   새로운 캐러밴 예약 생성
*   기존 예약과의 충돌 확인
*   데이터 지속성을 위해 AWS DynamoDB 사용

## 아키텍처

*   Python 백엔드 (서비스 및 데이터 접근 계층 포함)
*   AWS 상호 작용을 위한 `boto3` 라이브러리 활용

## 설정 및 설치

프로젝트를 실행하려면 다음 단계를 따르세요.

1.  **Python 가상 환경 생성:**
    ```bash
    python3 -m venv .venv
    ```

2.  **가상 환경 활성화:**
    ```bash
    source .venv/bin/activate
    ```

3.  **의존성 설치:**
    ```bash
    pip install boto3
    ```

4.  **AWS CLI 설치 및 구성:**
    아직 설치하지 않았다면, [AWS CLI 설명서](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)를 참조하여 AWS CLI를 설치하십시오.
    AWS 자격 증명을 구성해야 합니다. 다음 명령을 실행하고 프롬프트에 따라 액세스 키, 시크릿 액세스 키, 기본 리전 등을 입력하세요.
    ```bash
    aws configure
    ```
    또는 환경 변수를 설정할 수 있습니다:
    ```bash
    export AWS_ACCESS_KEY_ID="YOUR_ACCESS_KEY"
    export AWS_SECRET_ACCESS_KEY="YOUR_SECRET_ACCESS_KEY"
    export AWS_DEFAULT_REGION="your-aws-region" # 예: us-east-1
    ```

5.  **DynamoDB 테이블 생성:**
    프로젝트 루트에 제공된 `create_table.sh` 스크립트를 사용하여 DynamoDB 테이블을 생성합니다.
    ```bash
    bash create_table.sh
    ```
    이 스크립트는 `CaravanReservations`라는 이름의 테이블을 `reservation_id`를 파티션 키로 사용하여 생성하고, `caravan_id`를 파티션 키로 하는 `CaravanIndex`라는 GSI(글로벌 보조 인덱스)를 추가합니다.

## 실행 방법

모든 설정이 완료되면 다음 명령을 사용하여 애플리케이션을 실행할 수 있습니다:

```bash
.venv/bin/python src/app.py
```

이 스크립트는 캐러밴 예약 시스템의 여러 시나리오를 시연하며, DynamoDB에 데이터를 저장하고 검색하려고 시도합니다.