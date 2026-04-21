from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
import asyncio
import json
from backend.core.redis import get_redis

router = APIRouter()

@router.websocket("/kds")
async def websocket_kds(websocket: WebSocket, restaurant_id: int):
    await websocket.accept()
    redis = await get_redis()
    pubsub = redis.pubsub()
    channel = f"kds_restaurant_{restaurant_id}"
    await pubsub.subscribe(channel)

    # Background task to listen to redis
    async def redis_listener():
        try:
            async for message in pubsub.listen():
                if message['type'] == 'message':
                    await websocket.send_text(message['data'])
        except Exception:
            pass

    listener_task = asyncio.create_task(redis_listener())

    try:
        while True:
            data = await websocket.receive_text()
            if data == "ping":
                await websocket.send_text(json.dumps({"event": "pong"}))
    except WebSocketDisconnect:
        listener_task.cancel()
        await pubsub.unsubscribe(channel)
