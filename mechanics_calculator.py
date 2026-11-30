def calculate_mechanics(
    calc_type: str, mass: float, velocity: float, height: float, accel: float, time: float
) -> dict:
    # 계산 모드별 설명 및 기준 상수(중력가속도 g = 9.8 m/s^2)
    mode_info = {
        "운동에너지": "물체가 움직이면서 뿜어내는 에너지 (E_k = 0.5 * m * v^2)",
        "위치에너지": "높이 올라간 물체가 품고 있는 에너지 (E_p = m * g * h)",
        "등가속도": "일정한 가속도로 밀어붙일 때 나중 속도와 이동거리 계산",
    }
    clean_mode = calc_type.strip()
    if clean_mode not in mode_info:
        raise ValueError("계산 유형은 '운동에너지', '위치에너지', '등가속도' 중 하나여야 한다.")

    if mass <= 0:
        raise ValueError("질량(kg)은 0보다 커야 한다.")
    if velocity < 0:
        raise ValueError("속도(m/s)는 0 이상이어야 한다.")
    if height < 0:
        raise ValueError("높이(m)는 0 이상이어야 한다.")
    if time < 0:
        raise ValueError("시간(s)은 0 이상이어야 한다.")

    g = 9.8
    kinetic_energy = round(0.5 * mass * (velocity ** 2), 2)
    potential_energy = round(mass * g * height, 2)
    final_velocity = round(velocity + accel * time, 2)
    displacement = round(velocity * time + 0.5 * accel * (time ** 2), 2)

    return {
        "mode": clean_mode,
        "description": mode_info[clean_mode],
        "kinetic_energy": kinetic_energy,
        "potential_energy": potential_energy,
        "final_velocity": final_velocity,
        "displacement": displacement,
    }


def run_physics_calculator() -> None:
    try:
        calc_type = input("계산 유형 입력 (운동에너지 / 위치에너지 / 등가속도) : ")
        mass = float(input("질량 입력 (kg) : "))
        velocity = float(input("초기/현재 속도 입력 (m/s) : "))
        height = float(input("높이 입력 (m) : "))
        accel = float(input("가속도 입력 (m/s^2) : "))
        time = float(input("시간 입력 (s) : "))

        res = calculate_mechanics(calc_type, mass, velocity, height, accel, time)
        print(f"\n[{res['mode']} | {res['description']}]")
        print(f"[운동에너지: {res['kinetic_energy']} J | 위치에너지: {res['potential_energy']} J]")
        print(f"[나중 속도: {res['final_velocity']} m/s | 이동거리: {res['displacement']} m]")
    except ValueError as e:
        print(f"입력값 다시 잡아라. 숫자랑 범위 똑바로 넣어야 한다. ({e})")


if __name__ == "__main__":
    run_physics_calculator()

# 역학적 에너지 합계(운동에너지 + 위치에너지) 계산 추가
    total_mechanical_energy = round(kinetic_energy + potential_energy, 2)
