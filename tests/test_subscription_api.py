async def test_create_subscription(api_client, seed_user, seed_skin):
    """Test that the route can successfully create a subscription."""
    response = await api_client.post(
        "/subscriptions/",
        json={
            "user_id": seed_user.discord_id,
            "skin_id": seed_skin.id,
        },
    )

    assert response.status_code == 201, response.text

    data = response.json()
    assert data["userId"] == seed_user.discord_id
    assert data["skinId"] == seed_skin.id
    assert isinstance(data["id"], int)
