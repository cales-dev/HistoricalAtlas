export class ZoomService{
    
    updateZoomLevel(map: any, zoomLevel: number): void {
        const zoom = map.getZoom();
        const container = map.getContainer();

        container.classList.remove(
            'zoom-level-1',
            'zoom-level-2',
            'zoom-level-3'
        );

        if(zoom<6){
            container.classList.add(`zoom-level-1`);
        } else if(zoom<8){
            container.classList.add(`zoom-level-2`);
        }else{
            container.classList.add(`zoom-level-3`);
        }
    }
}