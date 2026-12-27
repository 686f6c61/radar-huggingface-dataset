# ThalisAI/Krea-2-Pixel-Art-LoRAs

## Resumen

Krea-2-Pixel-Art-LoRAs es una coleccion de adaptadores LoRA desarrollados por ThalisAI (thalismind) para el modelo base Krea 2, orientados a la generacion de sprites de pixel art para videojuegos. Se distribuyen dos variantes: una de rango completo (218 MB, `pixel_krea_v5.safetensors`) y otra recortada a rango 4 (28 MB, `pixel_krea_v5_rank4.safetensors`). El repositorio ocupa 0,3 GB en total.

El LoRA no es un modelo autonomo, sino un complemento que se aplica sobre Krea 2 Turbo mediante un pipeline text-to-image. La innovacion practica consiste en imponer una rejilla fija: cada pixel de sprite ocupa un bloque de 16x16 pixeles en la imagen generada, de modo que una renderizacion de 512x512 produce un sprite de 32x32 que, reducido con vecino mas cercano y con el fondo magenta eliminado, se convierte en un sprite RGBA real con transparencia.

El proyecto forma parte de un flujo de trabajo mayor junto a Solstice 62M 1.0, un pequeno modelo text-to-sprite que genera pixel art nativo de 32x32 RGBA, y los nodos de postprocesado en ComfyUI publicados en el repositorio `comfyui-pixel-art-nodes`. Resulta relevante para desarrolladores de videojuegos indie que necesitan sprites consistentes a bajo coste y para quienes quieran generar datos sinteticos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA sobre modelo de difusion text-to-image (Krea 2 Turbo) |
| Parametros totales | no disponible (fichero de 218 MB en rango completo; 28 MB en rango 4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el modelo base usa checkpoints `fp8_scaled`) |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License (`krea-2-community-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Krea 2 Turbo (`krea2_turbo_fp8_scaled`) con el codificador de texto `qwen3vl_4b_fp8_scaled` de tipo `krea2` y el VAE `qwen_image_vae`. El mecanismo principal es una regla de rejilla aprendida: el LoRA fue entrenado con la plantilla de prompt `pixel art 32x32 game icon, <subject>, dark outline, plain magenta background`, sin palabra gatillo, de forma que la relacion entre el tamano de render y la resolucion del sprite queda fijada (512x512 para 32x32 y 256x256 para 16x16).

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; se trata de un LoRA de ajuste fino visual, no de un modelo de lenguaje. La configuracion recomendada es fuerza 0,7 (rango usable 0,5-1,0), 8 pasos con sampler Euler y scheduler simple, CFG 1,0 con condicionamiento negativo a cero. El postprocesado previsto en ComfyUI encadena `Connected Corner Chroma Key`, `Grid Downsample (NumPy)` con factor 16 y `Sprite Border Repair` opcional para el contorno oscuro.

## Capacidades

- Generacion de sprites de pixel art en resolucion nativa de 16x16 o 32x32 pixeles logicos mediante render a 256 o 512 pixeles.
- Produccion de personajes, iconos y objetos con contorno oscuro sobre fondo plano magenta, clave para recortar transparencia con chroma key.
- Control preciso de la rejilla de pixel por bloque de 16x16 al fijar el tamano de render.
- Reduccion y limpieza del resultado a RGBA real mediante nodos de ComfyUI (chroma key, downsampling por voto de color o centro, reparacion de contorno).
- Integracion en pipelines text-to-image de Krea 2 Turbo con 8 pasos de muestreo.
- Generacion de lotes por prompt (batch 2 por prompt en los ejemplos publicados).
- Capacidad de servir como generador de datos sinteticos para entrenar Solstice 62M 1.0 tras revision y descripcion manual.
- Multilingue y tool calling / function calling: no disponibles; es un modelo de imagen, no de texto.

## Casos de uso

- Generacion de sprites de personajes para roguelikes y RPG 2D: un prompt descriptivo con la plantilla fija produce un sprite de 32x32 con transparencia en unos 8 pasos, listo para importar en Unity, Godot o GameMaker.
- Creacion de iconos de inventario y objetos del mundo: el prompt de icono de juego de 32x32 con fondo magenta permite producir sets homogeneos de pociones, armas o armaduras.
- Prototipado rapido de arte en fase de produccion temprana: sustituye la necesidad de contratar arte pixel art para mockups jugables con decenas de personajes antes de invertir en arte final.
- Generacion de datos de entrenamiento para modelos text-to-sprite: el elevado numero de variantes por prompt permite armar datasets para Solstice 62M 1.0 u otros modelos de pixel art nativo.
- Bibliotecas de assets para tiendas o packs: los lotes de batch 2 por prompt facilitan generar variantes con el mismo sujeto y seleccionar la mejor.
- Integracion en herramientas de ComfyUI con automatizacion por lote: el pipeline de nodos permite convertir cientos de renders en sprites 32x32 RGBA sin intervencion manual.
- Generacion consistente con control de semilla: al fijar seed y prompt, la rejilla y los contornos resultan reproducibles para iterar sobre un mismo personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye ejemplos visuales (17 sprites de muestra en `v5/showcase` y comparativa 512 px frente a 256 px).

## Requisitos de hardware

- VRAM estimada para inferencia: dependiente del modelo base Krea 2 Turbo, no publicado en la informacion disponible; el fichero LoRA en si ocupa 218 MB (rango completo) o 28 MB (rango 4).
- GPU recomendadas: no publicadas; al depender del modelo base, es necesario consultar los requisitos de Krea 2 Turbo.
- Consumer GPU: el LoRA es ligero (28-218 MB) pero la inferencia completa con el codificador Qwen3VL 4B y el VAE Qwen Image exige VRAM propia de un modelo de difusion de gran tamano; no hay confirmacion publicada.
- Despliegue: ComfyUI con los nodos `comfyui-pixel-art-nodes` es el flujo documentado; vLLM, llama.cpp, Ollama y TGI no aplican (modelo de imagen).
- Latencia y throughput: no disponibles; con 8 pasos Euler CFG 1 y batch 2 por prompt, la configuracion es de baja latencia tipica de modelos turbo, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Pixel-Art-LoRAs (ThalisAI) | LoRA sobre Krea 2 Turbo | 218 MB / 28 MB | no aplica | Krea 2 Community License | Hugging Face |
| Solstice 62M 1.0 (ThalisAI) | text-to-sprite nativo 32x32 RGBA | 62M | no disponible | no disponible en la informacion | Hugging Face |
| Krea 2 Turbo (Krea) | modelo base text-to-image | no disponible | no disponible | Krea 2 Community License | Hugging Face (`krea/Krea-2-Raw`) |

No se dispone de otros adaptadores LoRA de pixel art ni modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere Krea 2 y su utilidad depende de las capacidades y limitaciones del base.
- Licencia Krea 2 Community: restringe el uso comercial y exige atender el texto completo en `LICENSE`, la atribucion en `NOTICE` y las condiciones publicadas en `https://krea.ai/krea-2-licensing`.
- El resultado bruto no tiene transparencia: llega sobre fondo magenta y requiere postprocesado con chroma key y downsampling para ser un sprite real.
- La rejilla es sensible al tamano de render: 512 px da 32x32 y 256 px da 16x16; otros tamanos rompen la correspondencia.
- La fuerza del LoRA es sensible: por debajo de 0,5 o por encima de 1,0 la calidad de la rejilla puede degradarse.
- Etiquetado con `not-for-all-audiences`: el pipeline puede producir contenido sensible y no se recomienda su uso directo en entornos no filtrados.
- Riesgo de alucinacion visual: como modelo de difusion, puede producir detalles anatomicos o de objetos incoherentes en sprites pequenos.
- No hay informacion sobre sesgos, idiomas ni rendimiento cuantitativo publicado.
- Repositorio con 0 descargas y 4 likes en el momento de la consulta; proyecto joven, sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos ComfyUI Pixel Art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia Krea 2: https://krea.ai/krea-2-licensing
