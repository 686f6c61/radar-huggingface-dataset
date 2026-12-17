# SUSSYEATING/Pony-Diffusion-V1-ConvRot

## Resumen

Pony Diffusion V1 ConvRot es una familia de checkpoints cuantizados en un solo archivo (single-file) del modelo de difusion texto-a-imagen AstraliteHeart/pony-diffusion, derivado a su vez de Waifu-Diffusion y Stable Diffusion v1.4. El autor, SUSSYEATING, aplica cuantizacion ConvRot en tres niveles (INT8, INT6 y INT4) para reducir el peso de los pesos FP32 originales manteniendo la ejecucion nativa en ComfyUI mediante kernels comfy-kitchen.

El modelo resuelve el problema del consumo de VRAM y de tamano en disco de los checkpoints de difusion: frente a los 4.27 GB en FP32 o 2.13 GB en FP16, los archivos cuantizados ocupan entre 1.75 GB (INT4) y 1.87 GB (INT8). Las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE se mantienen en FP16, de modo que solo se cuantizan los pesos del UNet.

Es relevante para usuarios de ComfyUI con GPUs de gama media (por ejemplo, RTX 5070 de 12 GB) que quieren ejecutar Pony Diffusion V1 con menor huella de memoria sin instalar nodos adicionales, aceptando una perdida de fidelidad creciente a medida que baja el ancho de bits. La licencia es CreativeML Open RAIL-M, con restricciones de uso basadas en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (SD 1.4 / Waifu-Diffusion), cuantizacion ConvRot; CLIP ViT-L/14 y VAE en FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no LLM) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible (prompts en texto; el autor no declara idiomas) |
| Licencia | creativeml-openrail-m (CreativeML Open RAIL-M) |
| Formato de pesos | safetensors single-file para ComfyUI (`diffusion-single-file`) |
| Tamano de archivo | INT8: 1.87 GB; INT6: 1.82 GB; INT4: 1.75 GB |
| Repositorio | 5.4 GB |
| Modelo base | AstraliteHeart/pony-diffusion (relacion: quantized) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo base es un UNet de difusion de la familia Stable Diffusion 1.4, fine-tuneado sobre Waifu-Diffusion para generar imagenes de estilo Pony Diffusion. Esta ficha no es un entrenamiento nuevo: es una cuantizacion post-entrenamiento (PTQ) de los pesos FP32 de AstraliteHeart/pony-diffusion mediante el metodo ConvRot. La cuantizacion se aplica al UNet, mientras que las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE permanecen en FP16.

Los tres niveles son estrictamente de un solo ancho de bits, sin capas de respaldo en INT8 mezcladas: INT8 usa cuantizacion tensorwise simetrica; INT6 usa el esquema `w6a8_int8` (pesos de 6 bits, activaciones de 8 bits); INT4 usa `asym_w4a8_int8` (pesos asimetricos de 4 bits, activaciones de 8 bits). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el proceso de calibracion de la cuantizacion.

## Capacidades

- Generacion de imagenes texto-a-imagen (T2I) en formato cuadrado y no cuadrado (por ejemplo, 768x512 y 512x768).
- Edicion imagen-a-imagen (I2I) sobre renders reales, segun los casos de evaluacion declarados por el autor.
- Compatible con el nodo nativo `Load Checkpoint` de ComfyUI (version >= v0.45.0) sin nodos adicionales.
- Ejecucion mediante kernels nativos comfy-kitchen en GPU CUDA.
- Tres niveles de compresion seleccionables segun el equilibrio calidad/memoria deseado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje natural: es un modelo de difusion de imagenes.
- No se declaran capacidades multilingues ni de audio.

## Casos de uso

- Generacion de ilustraciones en ComfyUI con VRAM limitada: cargar el checkpoint INT8 en una GPU de 12 GB permite ejecutar Pony Diffusion V1 con una huella de 1.87 GB en disco y una calidad casi identica a FP16 (coseno medio 0.99659, SSIM medio 0.95947).
- Despliegue en equipos con poca memoria: la variante INT4 (1.75 GB) reduce el peso un 59% respecto a FP32 y es adecuada cuando el objetivo es encajar el modelo junto a otros componentes en GPUs consumer.
- Flujos de trabajo con nodos nativos de ComfyUI: al usar el nodo `Load Checkpoint` estandar, el modelo se integra en pipelines existentes sin instalar extensiones.
- Prototipado rapido de prompts y estilos: la variante INT8 mantiene un tiempo de generacion de 1.62 s por imagen en RTX 5070, ligeramente inferior al baseline FP16 (1.68 s), lo que la hace apta para iteracion.
- Generacion de imagenes en formatos no cuadrados: el autor evalua casos de 768x512 y 512x768, utiles para banners, fondos y composiciones panoramicas o verticales.
- Edicion imagen-a-imagen sobre renders reales: los casos I2I evaluados permiten usar el modelo para retoques o variaciones de imagenes existentes.
- Distribucion de checkpoints en entornos con ancho de banda limitado: los archivos de 1.75-1.87 GB son mas faciles de compartir que los 4.27 GB en FP32.

## Benchmarks y rendimiento

Evaluacion declarada por el autor en RTX 5070 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I sobre renders reales), comparada con el baseline FP16 sin cuantizar:

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio | Tiempo por imagen |
|---|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | referencia | 1.68 s |
| BF16 referencia | 0.99262 / 0.97104 | 0.94451 / 0.79428 | 33.99 / 21.23 dB | 0.0317 | 1.67 s |
| INT8 ConvRot | 0.99659 / 0.98711 | 0.95947 / 0.82780 | 35.78 / 22.69 dB | 0.0227 | 1.62 s |
| INT6 ConvRot | 0.99351 / 0.97468 | 0.92867 / 0.75269 | 31.34 / 20.54 dB | 0.0410 | 2.66 s |
| INT4 ConvRot | 0.98208 / 0.95378 | 0.83018 / 0.53914 | 24.94 / 15.60 dB | 0.1108 | 2.58 s |

Los datos provienen del informe del autor en la model card; no se han publicado resultados independientes. No hay benchmarks de MMLU, HumanEval o GSM8K porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor evalua en una RTX 5070 de 12 GB con resoluciones de hasta 768x512 y 512x768. El peso del checkpoint es de 1.75-1.87 GB, a lo que hay que sumar activaciones, CLIP y VAE en FP16.
- GPU recomendadas: cualquier GPU CUDA compatible con ComfyUI >= v0.45.0 y kernels comfy-kitchen. El autor usa RTX 5070 12 GB.
- GPU consumer: cabe en GPUs consumer de 12 GB o superiores; no se declara compatibilidad con GPUs de 8 GB ni con Apple Silicon.
- Opciones de despliegue: ComfyUI nativo (nodo `Load Checkpoint`), con kernels comfy-kitchen. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion single-file).
- Latencia y throughput: 1.62 s/imagen (INT8), 2.66 s/imagen (INT6), 2.58 s/imagen (INT4) y 1.68 s/imagen (FP16) en RTX 5070, medidos en 30 pasos con sampler `euler` y scheduler `normal`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pony Diffusion V1 ConvRot INT8 (este) | SD 1.4 cuantizado | 1.87 GB | hasta 768x512 / 512x768 en evaluacion | CreativeML Open RAIL-M | Hugging Face |
| Pony Diffusion V1 ConvRot INT6 (este) | SD 1.4 cuantizado | 1.82 GB | idem | CreativeML Open RAIL-M | Hugging Face |
| Pony Diffusion V1 ConvRot INT4 (este) | SD 1.4 cuantizado | 1.75 GB | idem | CreativeML Open RAIL-M | Hugging Face |
| AstraliteHeart/pony-diffusion (FP16) | SD 1.4 | 2.13 GB | idem | CreativeML Open RAIL-M | Hugging Face |
| AstraliteHeart/pony-diffusion (FP32) | SD 1.4 | 4.27 GB | idem | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada notablemente la fidelidad: SSIM medio 0.83018 y minimo 0.53914, PSNR medio 24.94 dB y LPIPS 0.1108, frente a 0.95947 / 0.82780, 35.78 dB y 0.0227 en INT8.
- INT6 e INT4 son mas lentos que FP16 e INT8 en la evaluacion del autor (2.66 s y 2.58 s frente a 1.62-1.68 s), por lo que la ganancia de memoria no se traduce en velocidad.
- Requiere ComfyUI >= v0.45.0 y una GPU CUDA con kernels comfy-kitchen; no se declara compatibilidad con otras interfaces ni con CPU.
- Licencia CreativeML Open RAIL-M: incluye restricciones de uso basadas en el modelo original (Attachment A) y obliga a propagar `LICENSE.md` y `NOTICE` en cualquier redistribucion.
- El modelo base es un fine-tune de Waifu-Diffusion / Stable Diffusion v1.4 orientado a contenido de estilo Pony; puede heredar sesgos y sesgos de representacion del dataset original, no documentados en la informacion disponible.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion de la familia SD 1.4, no cuantificados en la model card.
- No se declaran idiomas soportados ni evaluaciones multilingues de los prompts.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- El autor no documenta el proceso de calibracion de ConvRot ni el dataset empleado.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V1-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion
- Licencia (en el repositorio): ./LICENSE.md
- Atribuciones (en el repositorio): ./NOTICE
- Informes de metricas (en el repositorio): ./metrics/pony_v1_int8.json, ./metrics/pony_v1_int6.json, ./metrics/pony_v1_int4.json
- Comparativas visuales (en el repositorio): ./comparisons/pony_v1_p0_pony_meadow_4way.png, ./comparisons/pony_v1_p1_pegasus_sky_4way.png, ./comparisons/pony_v1_p2_anthro_mage_4way.png, ./comparisons/pony_v1_p6_wide_ponies_4way.png, ./comparisons/pony_v1_p7_tall_alicorn_4way.png
