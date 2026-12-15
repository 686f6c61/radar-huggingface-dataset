# SUSSYEATING/SD-2.0-768-ConvRot

## Resumen

SD-2.0-768-ConvRot es un conjunto de checkpoints cuantizados de Stable Diffusion 2.0 768 (`768-v-ema`, con predicción v) publicados por el usuario SUSSYEATING en Hugging Face. Empaqueta los pesos en tres niveles de precisión —INT8, INT6 y INT4— mediante una técnica de cuantización denominada ConvRot, manteniendo las capas Conv2d, el codificador de texto OpenCLIP ViT-H/14 y el VAE en FP16.

El objetivo es reducir el peso de los ficheros para ejecución nativa en ComfyUI (a través de `comfy-kitchen`) sin necesidad de nodos adicionales. Los tres ficheros son single-file safetensors de entre 2,18 GB y 2,31 GB, frente a los 2,61 GB del FP16 de referencia y los 5,21 GB del FP32 original.

Es relevante porque permite ejecutar Stable Diffusion 2.0 a resolución nativa 768×768 en GPUs con poca VRAM manteniendo un formato compatible con el flujo estándar de ComfyUI, aunque la degradación de calidad crece de forma apreciable al bajar de INT8 a INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (Stable Diffusion 2.0 768, `768-v-ema`, predicción v); UNet con capas Conv2d, codificador OpenCLIP ViT-H/14 y VAE |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imagen) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, text encoder y VAE en FP16 |
| Idiomas soportados | No disponible (prompts en inglés por herencia del modelo base) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | Safetensors single-file (`diffusion-single-file`) |
| Resolucion nativa | 768×768 (y relaciones de aspecto equivalentes como 640×960 / 960×640) |
| Tamano de ficheros | INT8: 2,31 GB; INT6: 2,25 GB; INT4: 2,18 GB |
| Requisitos de ejecucion | ComfyUI >= v0.45.0 con GPU CUDA y kernels `comfy-kitchen` |

## Arquitectura y entrenamiento

Se trata de una cuantización del modelo base `sd2-community/stable-diffusion-2` (Stable Diffusion 2.0 768, variante `768-v-ema` con predicción v), no de un entrenamiento nuevo. La cuantización ConvRot se aplica sobre los pesos FP32 originales y produce checkpoints estrictamente de un solo ancho de bit, sin capas de respaldo en INT8 mezcladas en los niveles INT6 e INT4.

Las capas Conv2d, el codificador de texto OpenCLIP ViT-H/14 y el VAE se mantienen en FP16. El modelo conserva la detección automática de predicción v en ComfyUI, de modo que el nodo `Load Checkpoint` estándar reconoce el checkpoint sin configuración extra. No se documenta en la información disponible ningún reentrenamiento, ajuste fino ni proceso de RLHF/DPO; el trabajo es exclusivamente de cuantización y empaquetado.

## Capacidades

- Generación de imagen texto-a-imagen (text-to-image) a resolución nativa 768×768 y relaciones de aspecto equivalentes (640×960, 960×640).
- Conversión imagen-a-imagen (I2I), evaluada en los casos de prueba del autor.
- Ejecución nativa en ComfyUI mediante el nodo `Load Checkpoint`, con detección automática de predicción v.
- Tres niveles de cuantización seleccionables según el compromiso entre tamaño/VRAM y fidelidad.
- Compatibilidad con el ecosistema Stable Diffusion 2.x (mismo pipeline que el modelo base).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto: es un modelo de difusión de imagen.

## Casos de uso

- Generación de ilustraciones a 768×768 en equipos con VRAM limitada: el tier INT8 (2,31 GB) reduce el peso un 11,4 % frente al FP16 y mantiene una fidelidad alta (coseno medio 0,99715), adecuado para estaciones con GPUs de 8-12 GB.
- Prototipado rápido de pipelines de difusión en ComfyUI: al cargarse con el nodo estándar y detectar la predicción v automáticamente, se integra sin nodos personalizados en flujos existentes de SD 2.x.
- Edición imagen-a-imagen en producción ligera: los casos I2I del autor muestran que el tier INT8 conserva SSIM medio de 0,92883 frente al FP16, suficiente para tareas de retoque y variaciones.
- Despliegue en entornos con almacenamiento restringido: el tier INT4 (2,18 GB) reduce el tamaño un 16,4 % respecto al FP16 y un 58,2 % respecto al FP32, útil cuando el espacio en disco o el ancho de banda de descarga es crítico.
- Evaluación comparativa de técnicas de cuantización: los informes JSON incluidos (`metrics/sd_v2_0_768_int8.json`, `int6`, `int4`) permiten reproducir y comparar métricas de fidelidad (coseno, SSIM, PSNR, LPIPS) frente al FP16.
- Generación de fondos y assets a resolución 768×768 en flujos creativos: el modelo base SD 2.0 768 está orientado a resolución nativa 768, por lo que los tiers cuantizados sirven para producir imágenes de mayor resolución que SD 1.5 sin reescalado.
- Investigación sobre cuantización de modelos de difusión: la ausencia de capas de respaldo INT8 mezcladas en INT6/INT4 lo convierte en un punto de referencia para estudiar el impacto de anchos de bit puros en UNets de difusión.

## Benchmarks y rendimiento

Evaluación del autor en RTX 5070 de 12 GB sobre 10 casos nativos a 768 px (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotográficos), comparados contra el FP16 sin cuantizar (`sd2-community/stable-diffusion-2`):

| Tier | Coseno medio / mínimo | SSIM medio / mínimo | PSNR medio / mínimo | LPIPS medio | Tiempo en caliente por imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 3,11 s |
| BF16 (referencia) | 0,99740 / 0,99048 | 0,94853 / 0,81448 | 32,27 / 20,16 dB | 0,0314 | 3,09 s |
| INT8 ConvRot | 0,99715 / 0,99441 | 0,92883 / 0,86643 | 29,60 / 18,86 dB | 0,0398 | 2,94 s |
| INT6 ConvRot | 0,98818 / 0,97360 | 0,85442 / 0,70953 | 25,07 / 17,81 dB | 0,0912 | 4,60 s |
| INT4 ConvRot | 0,96400 / 0,91462 | 0,69940 / 0,53449 | 19,72 / 12,96 dB | 0,2214 | 4,52 s |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible; las métricas anteriores son de fidelidad frente al FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta mediciones en una RTX 5070 de 12 GB ejecutando los tres tiers a 768 px.
- GPU recomendadas: cualquier GPU CUDA compatible con ComfyUI >= v0.45.0 y kernels `comfy-kitchen`; el autor valida en RTX 5070 de 12 GB.
- Cabe en GPU de consumo: sí, según la validación del autor en una GPU de 12 GB; no se documenta el comportamiento en GPUs de 8 GB o menos.
- Opciones de despliegue: ComfyUI (nodo `Load Checkpoint` estándar, con `comfy-kitchen`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este formato).
- Latencia y throughput: en RTX 5070, 2,94 s/imagen para INT8, 4,60 s/imagen para INT6 y 4,52 s/imagen para INT4 (tiempo en caliente, 30 pasos, `euler`/`normal`); referencia FP16 3,11 s/imagen.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-2.0-768-ConvRot (este) | No disponible; ficheros de 2,18-2,31 GB | 768×768 nativo | Fidelidad frente a FP16 medida (coseno 0,997 en INT8; 0,964 en INT4) | CreativeML Open RAIL++-M | Hugging Face, ComfyUI >= v0.45.0 |
| sd2-community/stable-diffusion-2 (FP16) | 2,61 GB (FP16), 5,21 GB (FP32) | 768×768 nativo | Referencia sin cuantizar | CreativeML Open RAIL++-M | Hugging Face |
| SUSSYEATING/SD-2.0-Base-ConvRot | No disponible | 512×512 nativo (SD 2.0 Base, predicción épsilon) | No disponible | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de datos de otros modelos comparables (por ejemplo, cuantizaciones GGUF o de terceros de SD 2.0) en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad creciente: el tier INT4 pierde fidelidad de forma notable (SSIM medio 0,69940, LPIPS 0,2214), por lo que no es adecuado para producción cuando la calidad visual es crítica; el tier INT8 es el más cercano al FP16.
- Requiere ComfyUI >= v0.45.0, GPU CUDA y kernels `comfy-kitchen`; no se documenta compatibilidad con otros backends (A1111, Diffusers, etc.).
- Resolución nativa fija en 768×768 (o relaciones equivalentes); no se documenta comportamiento fuera de esa resolución.
- Idiomas no disponibles en la ficha; el modelo base SD 2.0 está orientado a prompts en inglés.
- Licencia CreativeML Open RAIL++-M: incluye restricciones de uso basadas en el uso (Use-Based Restrictions) y obliga a propagar `LICENSE.md` y `NOTICE` en cualquier redistribución; es un derivado del modelo original de Stability AI.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base SD 2.0; no se documentan evaluaciones de sesgo específicas para esta cuantización.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de los resultados reportados por el autor.
- Los tiempos de INT6 (4,60 s) y INT4 (4,52 s) son superiores a los de INT8 (2,94 s) en la medición del autor, lo que sugiere que la ganancia de tamaño no se traduce en menor latencia en ese hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2
- Checkpoint relacionado (SD 2.0 Base ConvRot): https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- Ficheros de pesos: `sd-v2-0-768-int8-convrot.safetensors`, `sd-v2-0-768-int6-convrot.safetensors`, `sd-v2-0-768-int4-convrot.safetensors` (en el repositorio)
- Informes de métricas: `metrics/sd_v2_0_768_int8.json`, `metrics/sd_v2_0_768_int6.json`, `metrics/sd_v2_0_768_int4.json` (en el repositorio)
- Licencia y atribuciones: `LICENSE.md` y `NOTICE` (en el repositorio)
