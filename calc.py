"""OD 계산 로직. 웹 서버와 분리해 두어 다른 입력 방식(예: OpenCV)에서도 재사용할 수 있다."""

LINEAR_LIMIT = 1.0  # 이 값을 넘는 측정 OD는 분광광도계 직선 구간을 벗어날 수 있다


def calculate(measured_od, dilution=1.0, target_od_units=1.0, cells_per_od_ml=None):
    """측정 OD값으로부터 목표 OD unit에 필요한 균액 양을 계산한다.

    measured_od      분광광도계에 찍힌 값
    dilution         측정할 때 희석한 배수 (희석 안 했으면 1)
    target_od_units  얻고 싶은 OD unit (1 OD = OD 1.0 배양액 1 mL)
    cells_per_od_ml  OD 1.0일 때 mL당 세포 수 (선택)
    """
    if measured_od <= 0:
        raise ValueError("OD값은 0보다 커야 합니다.")
    if dilution < 1:
        raise ValueError("희석 배수는 1 이상이어야 합니다.")
    if target_od_units <= 0:
        raise ValueError("목표 OD unit은 0보다 커야 합니다.")

    actual_od = measured_od * dilution
    volume_ml = target_od_units / actual_od

    result = {
        "measured_od": measured_od,
        "dilution": dilution,
        "actual_od": actual_od,
        "volume_ml": volume_ml,
        "volume_ul": volume_ml * 1000,
        "warning": None,
    }
    if measured_od > LINEAR_LIMIT:
        result["warning"] = f"측정값이 {LINEAR_LIMIT:g}을 넘습니다. 희석 후 재측정을 권장합니다."
    if cells_per_od_ml:
        result["total_cells"] = target_od_units * cells_per_od_ml
    return result
