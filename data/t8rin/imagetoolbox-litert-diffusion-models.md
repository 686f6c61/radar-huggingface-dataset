# T8RIN/imagetoolbox-litert-diffusion-models

## Resumen

T8RIN/imagetoolbox-litert-diffusion-models es una coleccion de modelos de difusion para generacion y edicion de imagenes empaquetados en formato LiteRT (TFLite), orientados a ejecucion en Android. La mantiene el desarrollador T8RIN como parte del ecosistema de la aplicacion Image Toolbox, y no es un modelo entrenado desde cero, sino una redistribucion cuantizada (INT8 e INT4) de modelos base de terceros: variantes de Stable Diffusion 1.5 y SDXL, modelos DiT como FLUX.2 [klein] 4B y 9B, FLUX.3 Image [klein], Z-Image Turbo, Krea 2 Turbo y Qwen-Image 2.1, junto con un filtro de contenido NSFW.

El repositorio tiene un tamano total de 79,3 GB y se distribuye como archivos ZIP autocontenidos que incluyen los grafos LiteRT, el tokenizer, notas de origen y avisos de licencia. Cada paquete corresponde a un modelo Base concreto: los modelos SD 1.5 INT8 ocupan entre 847 MB y 955 MB, los SDXL INT8 unos 3,50 GB, y los modelos DiT INT4 entre 4,70 GB y 9,85 GB. La relevancia actual reside en que permite desplegar difusion de imagenes (incluida edicion por instrucciones o image-to-image) en dispositivos Android sin servidor, con requisitos de memoria muy contenidos.

Conviene destacar que este repositorio no contiene resultados de benchmarks ni especificaciones detalladas de arquitectura o entrenamiento de los modelos base; la informacion disponible se limita a la tabla de paquetes, pasos de inferencia recomendados y enlaces a las licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos base de terceros: UNet (Stable Diffusion 1.5 y SDXL), DiT (FLUX.2 [klein], FLUX.3 Image [klein], Z-Image Turbo, Krea 2 Turbo, Qwen-Image 2.1), BrushNet como add-on de PowerPaint v2.1 y ViT-tiny para el filtro NSFW |
| Parametros totales | no disponible (los modelos base oscilan entre ~0,9B en SD 1.5 y 4B/9B en FLUX.2 [klein]); no se publican recuentos por paquete |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (modelos SD 1.5 y SDXL), INT4 (modelos DiT) |
| Idiomas soportados | no disponible (los prompts se procesan con el tokenizer CLIP/T5 propio de cada modelo base) |
| Licencia | No especificada a nivel de repositorio; cada paquete hereda la licencia de su modelo base (ver tabla de licencias del model card): Qwen-Image 2.1 solo para investigacion y evaluacion no comerciales; Krea 2 Turbo bajo Krea 2 Community License; FLUX bajo las licencias de Black Forest Labs incluidas en cada ZIP; Z-Image Turbo y NSFW Image Detection bajo Apache 2.0; Stable Diffusion segun los avisos de origen |
| Formato de pesos | Paquetes ZIP con grafos LiteRT (TFLite) y tokenizer; filtro NSFW en archivo .tflite |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: agrupa exportaciones cuantizadas a LiteRT de modelos de difusion publicados por terceros. La coleccion se organiza en tres bloques. El primero agrupa siete modelos SD 1.5 (Realistic Vision 5.1 Inpainting, epiCRealism, DreamShaper 8, Anything V5, AbsoluteReality 1.8.1, ChilloutMix Ni, QteaMix Omega y CuteYukiMix Kemiaomiao) mas SDXL-Lightning 4-step y SDXL Inpainting 0.1, todos cuantizados a INT8; PowerPaint v1 y v2.1 se distribuyen aparte, este ultimo como add-on BrushNet que se combina con uno de los modelos SD 1.5 anteriores. El segundo bloque contiene modelos DiT cuantizados a INT4 (FLUX.2 [klein] 4B y 9B, FLUX.3 Image [klein], Z-Image Turbo, Krea 2 Turbo, Qwen-Image 2.1 y su variante Turbo). El tercero es un componente de filtrado de contenido: Marqo NSFW, exportado a INT8 en formato TFLite.

Para cada paquete el model card indica el numero de pasos recomendado, que refleja el tipo de modelo: 4 pasos para FLUX.2 [klein], 8 pasos para Z-Image Turbo, Krea 2 Turbo y Qwen-Image 2.1 Turbo, 16 pasos para FLUX.3 Image [klein] y 20 pasos para Qwen-Image 2.1. No se documentan en el repositorio detalles de composicion del dataset, uso de RLHF/DPO ni innovaciones de entrenamiento; las notas de origen incluidas en cada ZIP son el unico material de trazabilidad disponible.

## Capacidades

- Generacion texto-a-imagen con los modelos SD 1.5 y SDXL (incluida la variante SDXL-Lightning de 4 pasos).
- Inpainting: Realistic Vision 5.1 Inpainting, SDXL Inpainting 0.1, PowerPaint v1 y PowerPaint v2.1 con BrushNet.
- Edicion de imagen por instrucciones (instruction editing) con FLUX.2 [klein] 4B/9B, FLUX.3 Image [klein], Qwen-Image 2.1 y Qwen-Image 2.1 Turbo.
- Image-to-image con Z-Image Turbo y Krea 2 Turbo.
- Filtrado de contenido NSFW mediante el clasificador ViT-tiny Marqo incluido como componente independiente.
- Ejecucion local en Android mediante grafos LiteRT/TFLite; los ZIP se cargan directamente en la aplicacion Image Toolbox.
- No se documentan capacidades de video, audio, tool calling ni agentes; el repositorio es exclusivamente de difusion de imagen.

## Casos de uso

- Edicion de fotos en movil sin conexion: usar FLUX.2 [klein] 4B (4,70 GB, 4 pasos) o Qwen-Image 2.1 Turbo (8,85 GB, 8 pasos) dentro de la aplicacion para aplicar cambios por instrucciones en lenguaje natural sobre una imagen del dispositivo, sin enviar datos a la nube.
- Eliminacion de objetos y relleno creativo: employing PowerPaint v1 combinado con uno de los modelos SD 1.5, o BrushNet sobre PowerPaint v2.1 para rellenar zonas enmascaradas con mayor coherencia de contexto.
- Generacion de imagenes artisticas para apps Android: DreamShaper 8 o epiCRealism en INT8 (~850 MB) permiten ofrecer generacion de imagenes integrada en una app ligera con requisitos de almacenamiento reducidos.
- Retoque fotografico realista: AbsoluteReality 1.8.1 (849 MB) y Realistic Vision 5.1 Inpainting (847 MB) cubren retratos y correcciones de zonas concretas en flujos de edicion rapida.
- Filtrado de seguridad en contenido generado: integrar el clasificador Marqo NSFW (6,6 MB, INT8) en el pipeline de la app para descartar imagenes antes de mostrarlas o guardarlas, con un coste de memoria minimo.
- Prototipado y evaluacion en investigacion: los cerebros de Qwen-Image 2.1 y su variante Turbo estan explicitamente limitados a investigacion y evaluacion no comerciales, por lo que son utiles para experimentar con edicion por instrucciones en movil sin licencia comercial.
- Pipelines de edicion por lotes en Android con SDXL-Lightning: la variante de 4 pasos reduce el coste de inferencia frente a SDXL estandar, facilitando tareas de variacion image-to-image en dispositivos de gama alta.
- Redimensionado y estilizado con image-to-image: Z-Image Turbo (6,04 GB, 8 pasos) y Krea 2 Turbo (9,85 GB, 8 pasos) sirven para transformaciones con guia de imagen en apps de diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los modelos SD 1.5 INT8 (~850 MB por ZIP) son los mas ligeros: caben en dispositivos Android actuales con 6-8 GB de RAM y en GPUs de consumo con 4-6 GB de VRAM para pruebas con LiteRT.
- Los modelos SDXL INT8 (3,50 GB) requieren del orden de 4-6 GB de RAM/VRAM adicionales para ejecutar la UNet y el VAE; en Android se recomiendan dispositivos con 8 GB o mas.
- Los modelos DiT INT4 oscilan entre 4,70 GB (FLUX.2 [klein] 4B) y 9,85 GB (Krea 2 Turbo). En Android necesitan dispositivos de gama alta con 12-16 GB de RAM; en escritorio equivalen a una RTX 3090/4090 o mayor. No hay datos de VRAM pico publicados.
- No se proporcionan cifras de latencia ni throughput; el unico indicador indirecto es el numero de pasos recomendado por paquete (4 pasos en FLUX.2 [klein], 8-20 en el resto).
- Despliegue: el runtime objetivo es LiteRT/TFLite en Android a traves de Image Toolbox. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni se documentan scripts de ejecucion fuera de Android.
- El filtro NSFW Marqo (6,6 MB, INT8) es practicamente despreciable en coste de memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (T8RIN) | Coleccion de difusion cuantizada (SD 1.5, SDXL, DiT) | LiteRT INT8/INT4 en ZIP | 0,85-9,85 GB por modelo | Heredada por modelo base (no exclusiva) | Hugging Face (77 descargas, 0 likes) |
| Repositorio anterior T8RIN/imagetoolbox-diffusion-models | Modelos de difusion completos en versiones anteriores | No especificado | no disponible | Segun modelos base | Hugging Face |
| T8RIN/imagetoolbox-litert-models | Modelos de utilidad (upscaling, eliminacion de fondo, OCR) | LiteRT | no disponible | no disponible | Hugging Face |
| Modelos base originales (FLUX, Qwen-Image, Z-Image, Krea, SD) | Difusion completas en precision original | Safetensors/otros | 4B-9B+ en DiT | Licencias originales de cada autor | Hugging Face (repositorios oficiales) |

La ventaja diferencial de este repositorio frente a los modelos base originales es la cuantizacion INT4/INT8 y el empaquetado en LiteRT para ejecucion en Android; frente a los modelos base, no publica metricas de calidad que permitan cuantificar la perdida por cuantizacion.

## Limitaciones y advertencias

- No existen benchmarks ni evaluaciones de calidad en la informacion disponible; la perdida de fidelidad por cuantizacion INT8/INT4 frente a los modelos base no esta documentada.
- Licencia a nivel de repositorio no disponible. La licencia final depende del modelo base elegido: Qwen-Image 2.1 esta restringido a investigacion y evaluacion no comercial; Krea 2 Turbo exige aceptar la Krea 2 Community License; los modelos FLUX quedan sujetos a las licencias de Black Forest Labs incluidas en cada ZIP; los modelos SD 1.5 y SDXL estan sujetos a los avisos de origen que hay dentro de cada paquete.
- Es necesario revisar el LICENSE y el README de cada ZIP antes de un uso comercial, porque la cuantizacion y redistribucion puede anadir condiciones.
- El filtro NSFW Marqo esta pensado como componente auxiliar; no se documentan tasas de falsos positivos ni su comportamiento en distintos dominios de imagen.
- Los modelos SD 1.5 y SDXL derivan de checkpoints de la comunidad (ChilloutMix Ni, QteaMix Omega, CuteYukiMix Kemiaomiao, Anything V5) con sesgos de dominio conocidos en generacion de retratos estilizados; no se aportan evaluaciones de sesgo en este repositorio.
- No se especifican idiomas de prompt soportados ni longitud de contexto textual; dependen del tokenizer de cada modelo base.
- El repositorio ocupa 79,3 GB: descargar el conjunto completo exige espacio de almacenamiento considerable y solo se recomienda bajar los ZIP necesarios.
- La ejecucion esta orientada a LiteRT en Android; no hay documentacion, scripts ni garantias de funcionamiento en otros entornos.
- La fecha de creacion del repositorio es muy reciente (21 de diciembre de 2026) y el recuento de descargas es bajo, por lo que el mantenimiento y la estabilidad de los enlaces no estan contrastados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/T8RIN/imagetoolbox-litert-diffusion-models
- Repositorio de modelos de utilidad LiteRT (upscaling, fondo, OCR): https://huggingface.co/T8RIN/imagetoolbox-litert-models
- Repositorio anterior de modelos de difusion: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models
- Licencia Qwen-Image 2.1: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/blob/main/licences/qwen-image-2.1/LICENSE
- Licencia Krea 2 Community: https://huggingface.co/T8RIN/imagetoolbox-diffusion-models/blob/main/licences/krea-2/LICENSE.pdf
- Z-Image Turbo (Tongyi-MAI): https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Licencia Apache 2.0: https://huggingface.co/T8RIN/imagetoolbox-litert-diffusion-models/blob/main/licences/Apache-2.0.txt
- Notice de Z-Image Turbo: https://huggingface.co/T8RIN/imagetoolbox-litert-diffusion-models/blob/main/licences/z-image-turbo/Notice
- NSFW Image Detection (Marqo): https://huggingface.co/Marqo/nsfw-image-detection-384
- Exportacion ONNX de Marqo (kasimtmc): https://huggingface.co/kasimtmc/nsfw-image-detection-384-onnx
- Licencia del filtro NSFW: https://huggingface.co/T8RIN/imagetoolbox-litert-diffusion-models/blob/main/diffusion/LICENSE-nsfw.txt
