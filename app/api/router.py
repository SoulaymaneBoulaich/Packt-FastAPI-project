
from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, status
from app.database.models import Shipment
from app.api.schemas.shipment import ShipmentCreate, ShipmentRead, ShipmentUpdate
from app.services.shipment import ShipmentService


router = APIRouter(prefix="/shipment",tags=["Shipment"])

ServiceDep = Annotated[ShipmentService, Depends()]


@router.get("/", response_model=ShipmentRead)
async def get_shipment(id: int, service: ServiceDep):
    shipment = await service.get(id)

    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Given id does not exist"
        )
    return shipment


@router.post("/")
async def submit_shipment(body: ShipmentCreate, service: ServiceDep) -> Shipment:
    return await service.add(body)

@router.patch("/",response_model=Shipment)
async def update_shipment(id: int, shipment_update: ShipmentUpdate, service: ServiceDep):
    update = shipment_update.model_dump(exclude_none=True)

    if not update:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one field must be provided for update"
        )

    return await service.update(id, shipment_update)


@router.delete("/")
async def delete_shipment(id: int, service: ServiceDep) -> dict[str, Any]:
    await service.delete(id)
    
    return {"detail": f"shipment with id {id} has been deleted"}
