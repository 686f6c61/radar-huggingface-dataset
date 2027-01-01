# SUSSYEATING/SD-2.1-Base-ConvRot

## Resumen

SD-2.1-Base-ConvRot es un conjunto de checkpoints cuantizados en un solo archivo de Stable Diffusion 2.1 Base, distribuidos por el usuario SUSSYEATING. El modelo es una derivacion cuantizada de `sd2-community/stable-diffusion-2-1-base` (el peso `v2-1_512-ema-pruned`), orientada a ejecucion nativa en ComfyUI mediante los kernels de `comfy-kitchen`.

El problema que resuelve es el coste de memoria del modelo de difusion original: ofreciendo versiones en INT8, INT6 e INT4 se reduce el peso desde los 2,61 GB del FP16 (5,21 GB en FP32) hasta 2,31 GB, 2,25 GB y 2,18 GB respectivamente, manteniendo la compatibilidad con el nodo `Load Checkpoint` estandar de ComfyUI (version 0.45.0 o superior). En la capa Conv2d, el codificador de texto OpenCLIP ViT-H/14 y el VAE se mantienen en FP16.

Su relevancia practica radica en que permite ejecutar un pipeline text-to-image de 512 px en GPUs de consumo con 12 GB de VRAM con tiempos de aproximadamente 1,8-3,1 s por imagen, sin necesidad de nodos adicionales ni de reescritura de los flujos de trabajo existentes. El repositorio ocupa 6,8 GB e incluye las tres variantes y sus metricas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + codificador de texto OpenCLIP ViT-H/14), cuantizada con ConvRot |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; resolucion de imagen 512 px, con ejemplo a 512x768) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | No disponible (prompts en ingles segun el modelo base) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors single-file (diffusion-single-file) |
| Modelo base | sd2-community/stable-diffusion-2-1-base (`v2-1_512-ema-pruned`, prediccion epsilon) |
| Tamano de cada checkpoint | INT8: 2,31 GB; INT6: 2,25 GB; INT4: 2,18 GB (frente a 2,61 GB en FP16) |
| Libreria | diffusion-single-file (ComfyUI >= v0.45.0, kernels comfy-kitchen) |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion 2.1 Base en su configuracion de 512 px (`v2-1_512-ema-pruned`), un pipeline de difusion latente con UNet, VAE y codificador de texto OpenCLIP ViT-H/14, con prediccion epsilon. No se ha reentrenado: la cuantizacion ConvRot se aplica sobre los pesos FP32 del modelo original y las capas conv2d, el codificador de texto y el VAE permanecen en FP16.

Cada tier esta empaquetado con un unico ancho de bits, sin capas de reserva mixtas en INT8. INT8 usa cuantizacion tensorwise de 8 bits; INT6 usa el esquema `w6a8_int8` (pesos de 6 bits, activaciones de 8 bits en int8); e INT4 usa `asym_w4a8_int8` (pesos asimetricos de 4 bits, activaciones de 8 bits en int8). Todos se cargan con el nodo estandar `Load Checkpoint` de ComfyUI y kernels nativos `comfy-kitchen`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a 512 px en formato cuadrado, con soporte para resoluciones no cuadradas (ejemplo disponible en 512x768).
- Inicializacion y transformacion de imagenes (image-to-image) evaluada en dos casos fotorrealistas.
- Compatibilidad directa con ComfyUI mediante checkpoints single-file y el nodo `Load Checkpoint`.
- Tres niveles de cuantizacion seleccionables segun el equilibrio entre fidelidad y memoria.
- No se han documentado capacidades de tool calling, agentes, vision de entrada ni audio.
- Capacidades multilingues no documentadas; el modelo base esta orientado a prompts en ingles.

## Casos de uso

- Generacion de ilustraciones en estaciones de trabajo con GPU de consumo: con 2,18-2,31 GB por checkpoint, el modelo carga y se ejecuta con holgura en tarjetas de 12 GB como la usada en las pruebas (RTX 5070), reduciendo el coste de memoria frente a FP16 sin cambiar el flujo de trabajo.
- Iteracion rapida de prompts en prototipado artistico: con tiempos de 1,78 s por imagen en INT8 y 3,10 s en INT6/INT4 sobre la RTX 5070, es adecuado para ciclos cortos de prueba y error.
- Despliegue en entornos ComfyUI existentes: al cargarse con el nodo estandar `Load Checkpoint` desde la version 0.45.0, no requiere nodos personalizados ni migraciones de grafo.
- Previsualizacion en equipos con presupuesto de memoria ajustado: el tier INT4 (2,18 GB) permite ejecutar el pipeline en GPUs con menos VRAM que las necesarias para FP16, con la contrapartida de perdida de fidelidad.
- Evaluacion comparativa de cuantizacion: el repositorio incluye metricas (coseno, SSIM, PSNR, LPIPS) y comparaciones visuales cuatro vias que sirven como referencia para decidir el tier segun el caso de uso.
- Generacion de variedad de conceptos base (retrato, naturaleza, macro, urbano) para bancos de imagenes internos o prototipos de productos digitales.

## Benchmarks y rendimiento

Resultados medidos en RTX 5070 de 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados y 2 I2I fotorrealistas), comparados con la FP16 sin cuantizar (`sd2-community/stable-diffusion-2-1-base`):

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio | Tiempo tibio por imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,64 s |
| BF16 (referencia) | 0,99587 / 0,97486 | 0,92357 / 0,69071 | 30,94 / 18,69 dB | 0,0502 | 1,59 s |
| INT8 ConvRot | 0,99677 / 0,99154 | 0,93576 / 0,85527 | 29,21 / 22,67 dB | 0,0327 | 1,78 s |
| INT6 ConvRot | 0,99360 / 0,97303 | 0,87281 / 0,55707 | 25,87 / 16,00 dB | 0,0634 | 3,10 s |
| INT4 ConvRot | 0,97856 / 0,96461 | 0,70469 / 0,56239 | 19,25 / 16,52 dB | 0,1838 | 3,10 s |

Los tres tiers se comparan entre si y con dos referencias; el repositorio incluye los informes `sd_v2_1_base_int8.json`, `sd_v2_1_base_int6.json` y `sd_v2_1_base_int4.json`, ademas de comparaciones visuales a 30 pasos con `euler` / `normal`. No se han publicado resultados frente a otros modelos de la competencia.

## Requisitos de hardware

- VRAM: el checkpoint en INT8 ocupa 2,31 GB, el INT6 2,25 GB y el INT4 2,18 GB, frente a 2,61 GB en FP16. No se detalla el pico de VRAM total durante la inferencia, pero las pruebas se realizaron en una GPU de 12 GB.
- GPU recomendadas: RTX 5070 de 12 GB es la tarjeta de referencia de las mediciones. Se requiere GPU CUDA para los kernels `comfy-kitchen`.
- GPUs de consumo: si, con 12 GB o mas segun las pruebas; no se documenta el comportamiento en tarjetas con menos de 12 GB.
- Despliegue: ComfyUI >= v0.45.0 mediante el nodo `Load Checkpoint` (no requiere nodos extra). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de esta clase.
- Latencia y throughput: 1,78 s por imagen en INT8 y 3,10 s en INT6 e INT4 (medidas tibias, 30 pasos, RTX 5070, 10 casos).

## Comparativa con modelos similares

| Modelo | Cuantizacion / formato | Tamano de pesos | Resolucion | Licencia |
|---|---|---|---|---|
| SD-2.1-Base-ConvRot (este) | INT8 / INT6 / INT4, single-file safetensors | 2,18-2,31 GB | 512 px (ejemplo 512x768) | OpenRAIL++-M |
| sd2-community/stable-diffusion-2-1-base | FP16 / FP32 | 2,61 GB / 5,21 GB | 512 px | OpenRAIL++-M |
| SUSSYEATING/SD-2.0-Base-ConvRot | ConvRot (INT8/6/4) | no disponible | 512 px | OpenRAIL++-M |
| SUSSYEATING/SD-2.1-768-ConvRot | ConvRot (INT8/6/4) | no disponible | 768 px | OpenRAIL++-M |

No se han proporcionado datos de benchmarks comparativos frente a terceros (modelos no emparentados con SD 2.x), por lo que la comparativa se limita a los modelos de la misma familia y al modelo base.

## Limitaciones y advertencias

- Riesgo de degradacion visual: en INT4 el SSIM minimo baja a 0,56239 y el LPIPS medio sube a 0,1838 (frente a 0,0327 en INT8), lo que implica perdida perceptible de detalle y artefactos en algunos casos.
- Menor velocidad en los tiers INT6 e INT4 (3,10 s/imagen frente a 1,78 s en INT8 en la RTX 5070), por lo que el ahorro de ~0,07-0,13 GB no compensa el coste computacional en la mayoria de escenarios.
- Dependencia de ComfyUI >= v0.45.0 y de una GPU CUDA con silicio `comfy-kitchen`: no hay ruta de ejecucion documentada fuera de ese entorno.
- Sesgos del modelo base: Stable Diffusion 2.1 hereda sesgos de sus datos de entrenamiento; no se documenta analisis de sesgo especifico.
- Alucinacion visual y fallos compositivos characteristicos de SD 2.1 Base, especialmente con prompts complejos o de texto en imagen.
- El idioma de los prompts no esta declarado; el modelo base esta orientado a ingles y no se garantiza el rendimiento en castellano.
- Licencia CreativeML Open RAIL++-M: uso comercial permitido con restricciones de uso basadas en la licencia (Attachment A). Cualquier redistribucion debe acompanar `LICENSE.md` y `NOTICE`, y los modelos derivados deben mantener las mismas restricciones.
- El VAE, el codificador de texto y las convoluciones permanecen en FP16, de modo que el ahorro de memoria es parcial respecto a una cuantizacion completa.
- Sin likes registrados y con 306 descargas en el momento de la consulta: adopcion limitada, lo que reduce la validacion comunitaria.
- Ultima actualizacion del repositorio: 31 de diciembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- SD-2.0-Base-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- SD-2.0-768-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
- SD-2.1-768-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Licencia (dentro del repositorio): https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/LICENSE.md
- Atribuciones (dentro del repositorio): https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/NOTICE
