# Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA

## Resumen

Krea 2 Sint Pixel Sprites es un adaptador LoRA para el modelo de difusion text-to-image Krea 2 Turbo, desarrollado por Sapiensinteticos. Su proposito es forzar la salida del modelo base a una rejilla de pixel art real: cada pixel del resultado cae en una celda de 8 px, de modo que la imagen generada es pixel art autentico y no una ilustracion con estetica retro. Esta orientado a la produccion de assets para videojuegos: sprites de personajes, iconos de objetos, props, tiles y mapas con vista cenital.

El adaptador se activa con la palabra disparadora `sintpixel` y esta pensado para usarse sobre Krea 2 Turbo a 1024x1024, 10 pasos, sampler euler y CFG 1. Segun la model card, al reducir el render 1024x1024 por un factor de 8 con interpolacion nearest neighbor se obtiene un sprite real de 128x128, y en personajes e iconos menos de 1 de cada 100 pixeles cambia en ese proceso de reduccion. El repositorio ocupa 0,2 GB y el archivo de pesos pesa 218 MB.

Es relevante porque resuelve un problema concreto del pipeline de arte de videojuegos: la coherencia de rejilla. Un modelo generativo convencional produce bordes suavizados y ruido subpixel que obliga a retocar manualmente cada asset; este LoRA entrega la imagen ya alineada a la rejilla, lo que reduce el trabajo de limpieza antes de integrar el asset en un motor o en un atlas de sprites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea 2 Turbo |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se detalla en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | sint-fyi-model-license (license_name: sint-fyi-model-license, license_link: LICENSE.md) |
| Formato de pesos | safetensors (`krea-2-sint-pixel-sprites_krea-1-0.safetensors`, 218 MB) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo. Se aplica sobre Krea 2 Turbo, el modelo base de difusion text-to-image de Krea, y modifica sus pesos mediante matrices de bajo rango para sesgar la generacion hacia pixel art alineado a rejilla. El archivo de pesos es un unico safetensors de 218 MB, compatible con la libreria diffusers y con ComfyUI (se deposita en `models/loras` y se carga encima de Krea 2).

La informacion disponible no detalla el dataset de entrenamiento, el numero de imagenes, los pasos de entrenamiento ni si se uso regularizacion o captions automaticos. Tampoco se especifican hiperparametros de entrenamiento. La innovacion tecnica declarada por el autor es la alineacion a una rejilla fija de 8 px medida a 1024x1024 cuadrados: el modelo produce la imagen ya cuantizada espacialmente, de forma que el downsample 8x con nearest neighbor conserva la practica totalidad de los pixeles en personajes e iconos (menos de 1 de cada 100 cambia) y deja solo algunos pixeles sueltos en mapas, que son mas densos visualmente.

## Capacidades

- Generacion de sprites de personajes en pixel art con pose, orientacion y colores de equipo controlables por prompt.
- Generacion de iconos de objetos e inventario (pociones, llaves, monedas, etc.) centrados y sobre fondo plano.
- Generacion de props y decorados (cofres, barriles, muebles) en vista de tres cuartos.
- Generacion de tiles y mapas con vista cenital para overworlds de RPG.
- Alineacion a rejilla de 8 px a 1024x1024, con downsample limpio a 128x128 por nearest neighbor.
- Control de fondo plano mediante prompt (fondos solidos tipo sage green, slate blue, dark teal, pale cream), util para recorte y transparencia posterior.
- Estetica 16-bit retro consistente entre assets generados con la misma receta.
- No dispone de tool calling, function calling ni capacidades de agente: es un modelo de imagen.
- Capacidades multilingues: no documentadas; los ejemplos de la model card estan en ingles.

## Casos de uso

- Produccion de sprites para juegos 2D: generar el sprite de un personaje con `sintpixel, pixel art game sprite of..., facing right, full body, flat ... background`, reducirlo 8x a 128x128 y meterlo directamente en el atlas de sprites sin retoque de rejilla.
- Creacion de sets de iconos de inventario: generar pociones, armas y monedas con fondo plano y vista centrada, lo que facilita el recorte por color y la conversion a PNG con alfa para la UI del juego.
- Prototipado rapido de mapas de nivel: producir mapas top-down de aldeas, mazmorras o zonas de overworld para validar la direccion artistica antes de encargar el tileset definitivo al artista.
- Generacion de props y decorados de escenario: cofres, barriles y muebles en vista de tres cuartos para poblar escenas sin encargar cada asset por separado.
- Iteracion de direccion artistica con seeds fijas: la model card documenta recetas con seed concreta (101, 202) y parametros fijos (10 pasos, euler, CFG 1), lo que permite reproducir y variar un asset manteniendo el estilo.
- Integracion en pipelines automatizados via API: el autor ofrece un endpoint (`krea-2-sint-pixel`) a 0,05 USD por imagen y un endpoint x402 con pago por llamada en USDC sobre Base, apto para agentes que generen assets bajo demanda sin GPU propia.
- Generacion de material para game jams: con 10 pasos y CFG 1 el coste por imagen es bajo, lo que permite producir un set completo de sprites e iconos en una sesion corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una metrica cualitativa de fidelidad a la rejilla: en personajes e iconos, menos de 1 de cada 100 pixeles cambia al reducir el render 1024x1024 a 128x128 con nearest neighbor; en mapas se conservan algunos pixeles sueltos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea 2 Turbo, no del LoRA. El adaptador en si anade 218 MB de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser un modelo de difusion a 1024x1024, se requiere una GPU con VRAM suficiente para el modelo base; el dato concreto no consta.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI (cargando el safetensors en `models/loras` sobre Krea 2), libreria diffusers, y API hospedada del autor (sin GPU) a 0,05 USD por imagen o via x402 con pago en USDC sobre Base.
- Latencia y throughput: no disponibles. La configuracion recomendada es 10 pasos, sampler euler y CFG 1, lo que reduce el coste frente a configuraciones de 20-50 pasos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros LoRA de pixel art ni de modelos comparables en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia es `sint-fyi-model-license` (license: other), no una licencia open source estandar; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial o de redistribucion.
- El modelo solo se ha medido a 1024x1024 cuadrados; no hay garantia de alineacion de rejilla en otras resoluciones o relaciones de aspecto.
- En mapas la fidelidad es menor que en personajes e iconos: quedan pixeles sueltos tras el downsample, por lo que requieren revision manual.
- Depende del modelo base Krea 2 Turbo; los resultados pueden degradarse con otros modelos base o con otros valores de CFG, sampler o numero de pasos.
- No hay informacion sobre sesgos del modelo base ni sobre sesgos introducidos por el dataset de entrenamiento del LoRA.
- Riesgo de alucinacion visual: el modelo puede generar detalles incoherentes en la estructura del sprite (extremidades duplicadas, simetrias rotas) que en pixel art son especialmente visibles por la baja resolucion final.
- Idiomas soportados no documentados; los prompts de referencia estan en ingles y no se ha verificado el comportamiento en castellano.
- El repositorio tiene un volumen de descargas muy bajo (17) y 0 likes, lo que implica poca validacion por parte de la comunidad.
- No dispone de tool calling ni capacidades de agente; cualquier integracion agentica debe hacerse a traves de la API del autor, no del modelo en si.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Pixel-Sprites-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina en Civitai: https://civitai.com/models/3050706
- API y precios de Sapiens Sinteticos: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-pixel
