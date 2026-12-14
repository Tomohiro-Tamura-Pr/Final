"""同時刻のVPN不通申告と発報を、障害前の経路で照合する。"""


def classify(
    alarm: dict[str, str],
    reported_at: str,
    routes_observed_at: str,
    route: str | None,
) -> tuple[str, str]:
    """発報したゲートウェイの調査に申告を含めるか判定する。

    INPUT
        alarm（dict[str, str]）: 発報ID、ゲートウェイ、受信時刻。
        reported_at（str）: 申告の受信時刻。判定時点にも使う。
        routes_observed_at（str）: 経路の確認時刻。全時刻はUTCの秒単位で
            YYYY-MM-DDTHH:MM:SSZ に統一する。
        route（str | None）: 経由する唯一のゲートウェイ。不明なら None。
    OUTPUT
        判定 status（str）と根拠 reason（str）を (status, reason) で返す。
    """

    # 申告受信と同時刻の発報だけを対象にし、後の記録は判定に使わない。
    if alarm["received_at"] != reported_at:
        return "未判定", "申告と同時刻の発報なし"

    gateway = alarm["gateway"]
    evidence = f'発報 {alarm["alarm_id"]}（{gateway}）'

    # 発報より前に経路を確認できなければ、対象外とせず確認待ちにする。
    if routes_observed_at >= reported_at or route is None:
        return "未判定", f"{evidence}、事前の依存先が不明で確認待ち"

    # 申告の経路が発報元を通る場合は共通の調査候補として返す。
    if route == gateway:
        return "調査候補", f"{evidence}、依存先 {route} が発報元と一致"

    # 確認済みの別経路なら、発報元の調査から外す理由を返す。
    return "調査対象外", f"{evidence}、{route} 経由で {gateway} を通らない"
