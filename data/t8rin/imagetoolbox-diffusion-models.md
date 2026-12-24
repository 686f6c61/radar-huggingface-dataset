# T8RIN/imagetoolbox-diffusion-models

## Resumen

`T8RIN/imagetoolbox-diffusion-models` es un repositorio de empaquetado y distribucion de modelos de difusion para texto-a-imagen convertidos a ONNX y cuantizados en INT8 e INT4, pensados para su ejecucion local en Android mediante la aplicacion Image Toolbox y el runtime de ONNX. No contiene un modelo entrenado por el autor: agrupa adaptaciones de pesos abiertos de terceros (familia SD 1.5, SDXL, modelos DiT como FLUX, Z-Image, Krea y Qwen-Image) reorganizadas como archivos ZIP listos para importar desde la aplicacion.

El repositorio resuelve un problema operativo concreto: llevar generacion e edicion de imagenes de calidad a dispositivos moviles sin dependencia de servidores, reduciendo los pesos a formatos cuantizados de entre 848 MB (SD 1.5 INT8) y 11,39 GB (FLUX.2 [klein] 9B INT4). La seleccion cubre text-to-image, image-to-image, inpainting, outpainting y edicion por instrucciones, ademas de un clasificador NSFW opcional y un complemento BrushNet (PowerPaint v2.1).

Publicado el 20 de diciembre de 2026, el repositorio ocupa 78,1 GB y acumula 2 likes y 0 descargas en el momento de la consulta. Su relevancia es practica: documenta un catalogo ordenado de modelos con su base arquitectonica, tamano de descarga y numero de pasos de muestreo, algo poco habitual en integraciones ONNX para movil. Las licencias no se detallan de forma global, sino dentro de cada archivo ZIP y en carpetas `licences/` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion: UNet (SD 1.5, SDXL) y DiT (FLUX, Z-Image, Krea, Qwen-Image), exportados a grafos ONNX |
| Parametros totales | No disponible de forma agregada; los paquetes se identifican por base (SD 1.5, SDXL, BrushNet, DiT) y por tamano de archivo entre 848 MB y 11,39 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica; el prompt se limita a la longitud del tokenizador incluido en cada ZIP (no se especifica) |
| Tipos de cuantizacion | INT8 (familia SD 1.5/SDXL) e INT4 (paquetes DiT para Android) |
| Idiomas soportados | No disponibles a nivel de modelo; los prompts de los modelos base son predominantemente en ingles |
| Licencia | No disponible como licencia unica del repositorio. Licencias por modelo dentro de cada ZIP: Qwen-Image 2.1 solo para investigacion y evaluacion no comercial; Krea 2 bajo Krea 2 Community License; FLUX bajo las licencias de Black Forest Labs incluidas en cada ZIP |
| Formato de pesos | ONNX con pesos externos y tokenizador incluido; distribucion en archivos ZIP con la estructura esperada por Image Toolbox |

Catalogo de paquetes incluido en la model card:

| Modelo | Base | Cuantizacion | Tamano | Pasos |
|---|---|---|---|---|
| Realistic Vision 5.1 Inpainting | SD 1.5 | INT8 | 848 MB | no disponible |
| epiCRealism | SD 1.5 | INT8 | 849 MB | no disponible |
| DreamShaper 8 | SD 1.5 | INT8 | 851 MB | no disponible |
| Anything V5 | SD 1.5 | INT8 | 853 MB | no disponible |
| AbsoluteReality 1.8.1 | SD 1.5 | INT8 | 846 MB | no disponible |
| ChilloutMix Ni | SD 1.5 | INT8 | 952 MB | no disponible |
| QteaMix Omega | SD 1.5 | INT8 | 850 MB | no disponible |
| CuteYukiMix Kemiaomiao | SD 1.5 | INT8 | 848 MB | no disponible |
| SDXL-Lightning 4-step | SDXL | INT8 | 3,67 GB | 4 |
| SDXL Inpainting 0.1 | SDXL | INT8 | 3,67 GB | no disponible |
| PowerPaint v1 | SD 1.5 | INT8 | 851 MB | no disponible |
| PowerPaint v2.1 | BrushNet add-on | INT8 | 743 MB | no disponible |
| FLUX.2 [klein] 4B | DiT | INT4 | 5,03 GB | 4 |
| FLUX.2 [klein] 9B | DiT | INT4 | 11,39 GB | 4 |
| FLUX.3 Image [klein] | DiT | INT4 | 7,48 GB | 16 |
| Z-Image Turbo | DiT | INT4 | 6,59 GB | 8 |
| Krea 2 Turbo | DiT | INT4 | 11,28 GB | 8 |
| Qwen-Image 2.1 | DiT | INT4 | 9,47 GB | 20 |
| Qwen-Image 2.1 Turbo | DiT | INT4 | 9,47 GB | 8 |

Ademas, el repositorio distribuye un filtro NSFW independiente en ONNX (`nsfw_vit_tiny_384_int8.onnx`) para la variante Market de la aplicacion.

## Arquitectura y entrenamiento

No hay entrenamiento propio: los pesos provienen de los modelos base citados y el trabajo del repositorio es la conversion a ONNX, la cuantizacion a INT8 o INT4 y el empaquetado de grafo, pesos externos y tokenizador en un ZIP importable. El catalogo mezcla dos familias arquitectonicas. La primera son modelos de difusion con UNet latente clasicos: ocho variantes SD 1.5 (incluidas las especializadas en inpainting y outpainting, y el modelo Realistic Vision 5.1 Inpainting) y dos variantes SDXL, entre ellas SDXL-Lightning de 4 pasos y SDXL Inpainting 0.1. La segunda son modelos de difusion con backbone DiT, todos en INT4: FLUX.2 [klein] en versiones de 4B y 9B, FLUX.3 Image [klein], Z-Image Turbo, Krea 2 Turbo y Qwen-Image 2.1 en versiones estandar y Turbo.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO, preferencias) no se detallan en la informacion disponible y corresponden, en todo caso, a las fichas originales de cada modelo base. La innovacion tecnica destacable es la reduccion del coste de inferencia: SDXL-Lightning y FLUX.2 [klein] operan con 4 pasos, Z-Image Turbo y Krea 2 Turbo con 8 y Qwen-Image 2.1 Turbo con 8 (frente a 20 en la version no turbo). PowerPaint v2.1 actua como complemento BrushNet que se anade a siete de los modelos SD 1.5 (de epiCRealism a CuteYukiMix), lo que permite reutilizar un mismo backbone con distintas cabeceras de edicion.

## Capacidades

- Text-to-image a partir de un prompt, en los paquetes SD 1.5, SDXL y DiT.
- Image-to-image con imagen de referencia, disponible en los paquetes DiT (Z-Image Turbo, Krea 2 Turbo) y en el flujo de creacion de imagen de la aplicacion.
- Edicion por instrucciones sobre una foto de entrada, soportada por FLUX.2 [klein] 4B y 9B, FLUX.3 Image [klein], Qwen-Image 2.1 y Qwen-Image 2.1 Turbo.
- Inpainting: Realistic Vision 5.1 Inpainting (SD 1.5) y SDXL Inpainting 0.1.
- Outpainting (extension de imagen): PowerPaint v1 y SDXL Inpainting 0.1, importados desde la seccion Process images.
- Edicion con mascara mediante BrushNet: PowerPaint v2.1 como complemento sobre los modelos SD 1.5 de epiCRealism a CuteYukiMix.
- Filtrado de contenido NSFW opcional mediante un clasificador ViT independiente en ONNX INT8 para la build Market.
- Ejecucion local en Android con ONNX Runtime, sin llamadas a red.
- Generacion de baja latencia por numero reducido de pasos: 4 pasos en SDXL-Lightning 4-step y FLUX.2 [klein]; 8 pasos en Z-Image Turbo, Krea 2 Turbo y Qwen-Image 2.1 Turbo.
- No hay soporte de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Edicion de fotos en el propio dispositivo: la aplicacion importa un paquete INT8 de SD 1.5 (848-853 MB) y permite reescribir una imagen a partir de una instruccion o de un prompt, sin enviar la foto a un servidor, algo relevante para fotos personales.
- Retoque y eliminacion de objetos: Realistic Vision 5.1 Inpainting (848 MB) o SDXL Inpainting 0.1 (3,67 GB) permiten reconstruir zonas enmascaradas con coherencia de iluminacion, sin salir del telefono.
- Ampliacion de encuadre (outpainting): PowerPaint v1 (851 MB) y SDXL Inpainting 0.1 extienden la imagen mas alla de los bordes originales, util para adaptar una foto a formatos de redes sociales.
- Edicion guiada por instrucciones en lenguaje natural: los paquetes FLUX.2 [klein] 4B (5,03 GB, 4 pasos) y Qwen-Image 2.1 Turbo (9,47 GB, 8 pasos) aceptan una foto y una orden de edicion, lo que evita construir mascaras manuales.
- Generacion rapida de borradores de imagen publicitaria o de concepto: SDXL-Lightning 4-step (3,67 GB) produce una imagen en 4 pasos, adecuado para iterar bocetos en un dispositivo de gama alta.
- Generacion de fondos, texturas y material grafico para apps o presentaciones: los paquetes SDXL para estilos realistas; los DiT (FLUX, Z-Image) para mayor fidelidad en prompts complejos y capacidad de seguimiento de instrucciones.
- Flujos de edicion en dos fases con PowerPaint v2.1: seleccionar un modelo SD 1.5 en Process images activar PowerPaint e importar el complemento BrushNet de 743 MB, lo que permite reutilizar un backbone ya descargado en lugar de almacenar otro paquete completo.
- Moderacion previa en entornos gestionados: el clasificador `nsfw_vit_tiny_384_int8.onnx` se usa como filtro independiente en la variante Market.
- Evaluacion y pruebas en CI o pipelines de investigacion: los grafos ONNX con pesos externos permiten ejecutar inferencia reproducible (la model card documenta muestras generadas con semilla fija `415` y el mismo prompt) usando ONNX Runtime en escritorio o Android.

## Benchmarks y rendimiento

La model card anuncia una seccion de "Prompt and Android benchmarks" con muestras generadas usando la semilla `415` y el mismo prompt, pero en la informacion disponible solo aparece el inicio del prompt y no se publican tablas de metricas ni de rendimiento. Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible como cifra oficial. Como orden de magnitud, los paquetes INT8 de SD 1.5 ocupan entre 846 MB y 952 MB de pesos, los SDXL INT8 3,67 GB y los DiT INT4 entre 5,03 GB (FLUX.2 [klein] 4B) y 11,39 GB (FLUX.2 [klein] 9B); la memoria en ejecucion debe cubrir ademas las activaciones y la carga de pesos externos.
- Destino principal: dispositivos Android con ONNX Runtime; el repositorio etiqueta los paquetes DiT INT4 explicitamente como "for Android". No se detalla el minimo de RAM por dispositivo.
- GPU de escritorio: no se especifican modelos recomendados. Los paquetes ONNX son ejecutables sobre ONNX Runtime, pero la informacion no documenta proveedores de ejecucion ni optimizaciones CUDA/TensorRT concretas.
- Posibilidad en GPU de consumo: probable para los paquetes SD 1.5 INT8 y SDXL INT8 por tamano de pesos (por debajo de 4 GB), y ajustada para los DiT INT4 a partir de 9 GB; no hay datos oficiales de consumo real que lo confirmen.
- Opciones de despliegue: la aplicacion Image Toolbox (importacion de ZIP desde "Import model" en la lista de modelos) es el flujo documentado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, habituales en modelos de texto pero no aplicables aqui; si se asume ejecucion fuera de la app, el formato ONNX permite usar ONNX Runtime.
- Latencia y throughput: no disponibles. Solo se documenta el numero de pasos de muestreo (4 para SDXL-Lightning 4-step y FLUX.2 [klein]; 8 para Z-Image Turbo, Krea 2 Turbo y Qwen-Image 2.1 Turbo; 16 para FLUX.3 Image [klein]; 20 para Qwen-Image 2.1), dato relacionado con el coste pero sin tiempos medidos.
- Almacenamiento: el repositorio completo ocupa 78,1 GB, por lo que la descarga selectiva de ZIP individuales es imprescindible.

## Comparativa con modelos similares

| Aspecto | Este repositorio (T8RIN/imagetoolbox-diffusion-models) | Modelos base originales (PU, solo texto/imagen, no disponible) | [T8RIN/imagetoolbox-models](https://huggingface.co/T8RIN/imagetoolbox-models) |
|---|---|---|---|
| Funcion | Difusion texto-a-imagen, edicion, inpainting y outpainting en ONNX | Difusion texto-a-imagen y edicion con pesos originales | Upscaling, eliminacion de fondo, OCR y otras herramientas |
| Formato | ONNX INT8 / INT4 empaquetado en ZIP | Safetensors / diffsusers, segun el modelo base | ONNX para herramientas de imagen |
| Tamano | 78,1 GB de repositorio; paquetes de 846 MB a 11,39 GB | No disponible en esta ficha | No disponible en la informacion proporcionada |
| Contexto | No aplica (prompt limitado por el tokenizador) | No aplica | No aplica |
| Rendimiento | Sin benchmarks numericos publicados | No recogido como ficha independiente en esta fuente | No disponible en la informacion proporcionada |
| Licencia | Variable por modelo base, no unificada | Aqui solo: Qwen-Image 2.1 no comercial; Krea 2 Community License; FLUX segun BFL | No disponible en esta fuente |
| Disponibilidad | Hugging Face, 0 descargas y 2 likes (consulta) | No aplica | En Hugging Face, referencia de la propia model card |

No se dispone de datos comparativos de rendimiento entre estos paquetes y las versiones originales en este conjunto de informacion; las comparaciones por licencia y por formato son las unicas verificables.

## Limitaciones y advertencias

- Licencias heterogeneas y no unificadas: los paquetes Qwen-Image 2.1 se limitan a investigacion y evaluacion no comercial; Krea 2 exige aceptar la Krea 2 Community License; los modelos FLUX quedan sujetos a las licencias de Black Forest Labs incluidas en cada ZIP. No hay licencia global del repositorio, por lo que hay que revisar la del paquete concreto antes de uso comercial.
- Los paquetes agregan modelos de terceros: el autor no publica datos de entrenamiento, conjuntos de datos ni procedencia de los pesos originales, por lo que la trazabilidad depende de las fichas base.
- Calidad de salida limitada por cuantizacion: todos los paquetes consultados son INT8 o INT4, lo que introduce degradacion frente a los pesos originales en precision completa; no se documenta cuantizacion de los errores ni evaluaciones comparativas.
- Resolucion reducida en los ejemplos de los paquetes DiT: las muestras publicadas van de 320 x 224 a 512 x 352, lo que indica compromisos de calidad y memoria en movil.
- Alucinacion y artefactos: no hay metricas de fidelidad al prompt ni de tasa de fallos; los modelos de difusion pueden generar anatomias, manos y textos incorrectos, y los especializados en estilos realistas (Realistic Vision, epiCRealism, ChilloutMix Ni) pueden reproducir sesgos presentes en sus datos originales.
- Contenido sensible: el conjunto incluye modelos propensos a contenido suave/NSFW (ChilloutMix Ni entre otros) y el filtro NSFW es una descarga separada solo en la build Market; sin ese filtro no hay moderacion integrada documentada.
- Idioma: los prompts no constan como multilingues; la informacion no confirma soporte de castellano en los modelos SD/SDXL ni en los DiT, y los prompts de ejemplo de la model card estan en ingles.
- Recurso de almacenamiento: el repositorio completo suma 78,1 GB; en dispositivos moviles es necesario seleccionar ZIP concretos y prever espacio adicional para la app.
- Compatibilidad: los paquetes estan atados al formato esperado por Image Toolbox y a ONNX Runtime; no se documenta funcionamiento con otros frontales de difusion.
- Datos de la consulta muy recientes: 0 descargas y 2 likes; no hay validacion comunitaria significativa ni benchmarks independientes.
- Cifras de VRAM y latencia no documentadas: cualquier dimensionamiento en produccion exige medicion propia.

## Enlaces

- Repositorio principal: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models
- Repositorio de herramientas relacionadas: https://huggingface.co/T8RIN/imagetoolbox-models
- Filtro NSFW: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/diffusion/nsfw_vit_tiny_384_int8.onnx
- Licencia Qwen-Image 2.1 (no comercial): https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/blob/main/licences/qwen-image-2.1/LICENSE
- Licencia Krea 2 Community License: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/blob/main/licences/krea-2/LICENSE.pdf
- Ejemplos de los paquetes DiT:
  - https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/samples/flux-2-klein-4b.png
  - https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/samples/flux-2-klein-9b.png
  - https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/samples/flux-3-image-klein.png
  - https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/samples/z-image-turbo.png
  - https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/samples/krea-2-turbo.png
  - https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/samples/imagetoolbox-qwen-image-2.1.png
  - https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/resolve/main/samples/imagetoolbox-qwen-image-2.1-turbo.png
