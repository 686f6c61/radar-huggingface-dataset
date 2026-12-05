# SUSSYEATING/SDXL-Refiner-1.0-ConvRot

## Resumen

SDXL Refiner 1.0 ConvRot es una cuantizacion del modelo de difusion Stability AI SDXL Refiner 1.0, publicada por el usuario SUSSYEATING en Hugging Face. El modelo original es el refinador de la pipeline SDXL, encargado de la fase final de refinado (image-to-image) sobre las latentes generadas por el modelo base SDXL, mejorando el detalle fino y la coherencia de la imagen a 1024x1024. Esta version cuantizada reduce el peso del UNet de 6,08 GB en FP16 a entre 4,02 y 4,64 GB segun el nivel de precision, manteniendo los text encoders (CLIP-L y OpenCLIP-G), las capas Conv2d y el VAE en FP16.

La relevancia practica de esta ficha radica en que los checkpoints se cargan directamente en ComfyUI estandar (version 0.45.0 o superior) mediante el nodo `Load Checkpoint`, sin nodos adicionales ni desempaquetado, usando kernels CUDA nativos de `comfy-kitchen`. Esto facilita el despliegue en entornos de generacion de imagenes con VRAM limitada, a costa de una perdida de fidelidad que el autor cuantifica con metricas objetivas (coseno, SSIM y PSNR) frente al modelo FP16 de referencia.

El repositorio tiene 13,0 GB de tamano total (incluye los tres checkpoints, comparativas visuales, scripts y metricas), 110 descargas y 0 likes en el momento de la consulta. La licencia es CreativeML Open RAIL++-M, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SDXL Refiner 1.0), transformer convolucional con atencion; cuantizacion post-entrenamiento del UNet |
| Parametros totales | no disponible (el modelo base SDXL Refiner 1.0 tiene aproximadamente 2,6 mil millones en el UNet; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; resolucion de imagen 1024x1024) |
| Tipos de cuantizacion | INT8 (W8A8), INT6 (W6A8) e INT4 asimetrico (W4A8), con escalas de grupo FP8, codebooks Lloyd-Max y GPTQ con compensacion de error Hessiano |
| Idiomas soportados | no disponible (modelo de imagen; los prompts dependen de los text encoders CLIP-L y OpenCLIP-G, que se mantienen en FP16) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base es el UNet del SDXL Refiner 1.0 de Stability AI, un modelo de difusion latente que opera como segunda etapa de la pipeline SDXL: recibe las latentes parcialmente ruidosas del modelo base (con handoff tipico en el paso 0,8) y aplica los pasos finales de denoising para refinar la imagen. Esta version no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento sobre las capas lineales del UNet.

La tecnica de cuantizacion combina cuatro componentes: rotacion de Hadamard por bloques (ConvRot), compensacion de error Hessiano mediante GPTQ con ordenacion de activaciones (Act-Order), busqueda de escalas de grupo FP8 a traves de la rejilla con codebooks Lloyd-Max, y correccion de sesgo por calibracion. Se cuantizan 484 capas lineales del UNet (483 en las variantes INT6 e INT4, mas una capa INT8 con K=640 que se mantiene por deteccion de arquitectura). Las capas Conv2d, los text encoders CLIP-L y OpenCLIP-G y el VAE permanecen en FP16. No hay datos sobre el dataset de calibracion ni sobre el numero de pasos de entrenamiento, ya que no se trata de un modelo entrenado sino de una conversion.

## Capacidades

- Refinado de imagenes image-to-image en la pipeline SDXL, a resolucion 1024x1024.
- Mejora de detalle fino, texturas y coherencia global sobre las latentes del modelo base SDXL.
- Carga directa en ComfyUI estandar mediante `Load Checkpoint` (ComfyUI >= v0.45.0).
- Tres niveles de precision intercambiables: INT8, INT6 e INT4, con distintos compromisos de tamano y fidelidad.
- Compatibilidad con los text encoders CLIP-L y OpenCLIP-G sin cuantizar, por lo que la interpretacion de prompts se mantiene en FP16.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de difusion de imagen.
- Capacidades multilingues: no disponibles como tales; la cobertura de idiomas depende de los text encoders del modelo base.

## Casos de uso

- Refinado de alta resolucion en pipelines SDXL: el modelo se usa como segunda etapa tras el modelo base con handoff en 0,8; su funcion es recuperar detalle en rostros, manos y texturas que el base deja suavizados.
- Despliegue en GPUs con VRAM limitada: la variante INT4 (4,02 GB) permite cargar el refinador en tarjetas donde el FP16 de 6,08 GB no cabe junto al modelo base y el VAE.
- Prototipado rapido en ComfyUI: al cargarse con el nodo nativo `Load Checkpoint`, se integra en flujos existentes sin instalar nodos personalizados ni convertir pesos.
- Generacion de imagenes por lotes en produccion: el autor reporta 0,53-0,57 s por imagen en caliente para el refinador, lo que permite procesar volumenes moderados con coste de memoria reducido.
- Investigacion sobre cuantizacion de modelos de difusion: los scripts `verify_sdxl_quant.py` y los informes JSON de metricas permiten reproducir la comparacion coseno/SSIM/PSNR frente al FP16.
- Evaluacion de compromiso precision-calidad: las tres variantes permiten medir en un mismo flujo cuanto detalle se pierde al bajar de INT8 a INT4 antes de decidir el tier de despliegue.
- Integracion en entornos de demostracion o notebooks con GPU consumer: el menor peso del checkpoint acelera la carga inicial y reduce el uso de disco frente al FP16.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo FP16 sin cuantizar, sobre 8 prompts a 1024x1024 en ComfyUI v0.45.3. La referencia BF16 sin cuantizar obtiene coseno 0,99991 (minimo 0,99987), SSIM 0,99072 (minimo 0,98573) y PSNR 42,85 dB (minimo 39,97 dB).

| Nivel de precision | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | Velocidad en caliente |
|---|---|---|---|---|
| Full INT8 ConvRot | 0,99992 / 0,99985 | 0,99280 / 0,98939 | 43,72 / 41,02 dB | 0,53 s/imagen |
| Full INT6 ConvRot | 0,99985 / 0,99973 | 0,99041 / 0,98686 | 42,08 / 40,52 dB | 0,56 s/imagen |
| Full INT4 ConvRot | 0,99904 / 0,99849 | 0,97662 / 0,96690 | 37,68 / 35,40 dB | 0,57 s/imagen |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. Las metricas anteriores miden similitud pixel a pixel y estructural frente a la salida FP16, no calidad absoluta de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 4,02-4,64 GB en disco; en ejecucion hay que sumar el modelo base SDXL, los text encoders FP16 y el VAE, por lo que el consumo total de la pipeline supera ampliamente el tamano del refinador. No se dispone de cifras de VRAM pico publicadas.
- GPU recomendadas: no disponibles en la informacion. Por el tamano del UNet cuantizado, es razonable esperar que quepa en GPUs consumer de 8-12 GB junto al resto de la pipeline, pero el autor no lo confirma.
- Cabe en GPU consumer: probable en tarjetas de 12 GB o mas para la pipeline completa; no confirmado.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels `comfy-kitchen` (unico soportado oficialmente). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: 0,53 s/imagen (INT8), 0,56 s/imagen (INT6) y 0,57 s/imagen (INT4) en caliente, medidos por el autor en ComfyUI v0.45.3. No se especifica la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL Refiner 1.0 ConvRot (este) | no disponible | 1024x1024 | safetensors single-file cuantizado | Open RAIL++-M | Hugging Face, 110 descargas |
| stabilityai/stable-diffusion-xl-refiner-1.0 | no disponible | 1024x1024 | safetensors FP16 (6,08 GB) | Open RAIL++-M | Hugging Face, oficial |
| SUSSYEATING/SDXL-Base-1.0-ConvRot | no disponible | 1024x1024 | safetensors single-file cuantizado | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SDXL-Lightning-ConvRot | no disponible | 1024x1024 | safetensors single-file cuantizado | Open RAIL++-M | Hugging Face |

La comparativa directa mas relevante es con el refinador FP16 original: este checkpoint reduce el tamano entre un 23,6 % (INT8) y un 33,9 % (INT4) con perdida de fidelidad creciente segun el tier. Los otros repositorios ConvRot del mismo autor cubren el modelo base, Lightning y Turbo, no el refinador. No se dispone de comparaciones con otras tecnicas de cuantizacion de SDXL (por ejemplo, variantes GGUF o diffusers) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: en INT4 el SSIM cae a 0,97662 de media y el PSNR a 37,68 dB, con minimos de 0,96690 y 35,40 dB, lo que puede manifestarse como perdida de detalle fino en algunas imagenes.
- Solo se soporta ComfyUI >= v0.45.0 con kernels `comfy-kitchen`; no hay garantia de compatibilidad con otras herramientas (A1111, diffusers, Forge) ni con versiones anteriores.
- El modelo es un refinador, no un generador autonomo: requiere el modelo base SDXL y una pipeline completa para producir imagenes.
- Licencia CreativeML Open RAIL++-M: incluye restricciones de uso (prohibicion de usos daninos descritos en la licencia) y obliga a redistribuir `LICENSE.md` y `NOTICE` con cualquier copia o derivado.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base SDXL Refiner 1.0; no se documentan evaluaciones de sesgo en esta ficha.
- No hay informacion sobre el dataset de calibracion ni sobre el impacto de la cuantizacion en dominios especificos (retratos, paisajes, texto en imagen).
- El repositorio tiene muy poca traccion (110 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validacion independiente de las metricas publicadas.
- Los idiomas soportados no estan documentados; la calidad con prompts en castellano depende de los text encoders del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- SDXL Base 1.0 ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- SDXL Lightning ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- SDXL Turbo ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Turbo-ConvRot
- Licencia: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot/blob/main/LICENSE.md
- Aviso de atribuciones: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot/blob/main/NOTICE
- Script de verificacion: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot/blob/main/scripts/verify_sdxl_quant.py
