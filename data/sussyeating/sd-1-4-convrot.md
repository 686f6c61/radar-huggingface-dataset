# SUSSYEATING/SD-1.4-ConvRot

## Resumen
SD-1.4-ConvRot es una familia de checkpoints cuantizados de Stable Diffusion 1.4 (CompVis/stable-diffusion-v1-4) publicada por el usuario SUSSYEATING en Hugging Face. Se trata de derivados del modelo original generados mediante la técnica de cuantización ConvRot, con variantes en INT8, INT6 (w6a8_int8) e INT4 (asym_w4a8_int8), pensadas para ejecutarse de forma nativa en ComfyUI a través del nodo estándar Load Checkpoint y de los kernels comfy-kitchen.

El objetivo es reducir el peso de los checkpoints (de 2,13 GB en FP16 a entre 1,75 y 1,87 GB según el nivel de cuantización) manteniendo la mayor fidelidad posible respecto al modelo original. Las capas Conv2d, el codificador de texto CLIP y el VAE se mantienen en FP16, por lo que la cuantización afecta únicamente a los bloques de atención/lineales del UNet.

Es relevante porque permite ejecutar Stable Diffusion 1.4 en GPUs con menos VRAM y con menor huella en disco, con métricas de fidelidad publicadas (SSIM, PSNR, LPIPS y similitud coseno) medidas frente a la línea base FP16 en una RTX 5070 de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet + CLIP text encoder + VAE (difusión latente, base Stable Diffusion 1.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generación de imagen) |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (prompts en inglés por herencia de SD 1.4) |
| Licencia | creativeml-openrail-m (CreativeML Open RAIL-M) |
| Formato de pesos | safetensors (single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Stable Diffusion 1.4: un autoencoder VAE que comprime la imagen a un espacio latente de 4 canales, un UNet de difusión que predice el ruido y un codificador de texto CLIP ViT-L/14 que condiciona la generación. No se ha entrenado desde cero: es un proceso de cuantización post-entrenamiento (PTQ) aplicado sobre los pesos del modelo base CompVis/stable-diffusion-v1-4.

La técnica ConvRot combina rotaciones aplicadas a los pesos con cuantización de enteros de ancho fijo, lo que reduce el error de cuantización respecto a enfoques ingenuos. En las variantes INT6 e INT4 se emplea cuantización de pesos con activaciones en 8 bits (w6a8 y w4a8), y cada tier es estrictamente de un único ancho de bit, sin capas de reserva en INT8 mezcladas. Los detalles exactos del algoritmo ConvRot (formulación matemática, número de iteraciones de calibración y dataset de calibración) no están disponibles en la información proporcionada.

## Capacidades
- Generación de imágenes texto-a-imagen (text-to-image) heredada de SD 1.4, con resolución nativa de 512x512 y soporte para formatos no cuadrados (768x512, 512x768).
- Imagen-a-imagen (I2I) y flujos de foto a foto, según se refleja en la evaluación del autor (2 casos I2I).
- Ejecución nativa en ComfyUI mediante el nodo Load Checkpoint (ComfyUI >= v0.45.0) con kernels comfy-kitchen.
- Compatibilidad con el ecosistema de checkpoints single-file de Stable Diffusion (samplers estándar como euler/normal, 30 pasos en las comparativas).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües avanzadas: es un modelo de difusión de imagen, no un LLM.
- No dispone de modo thinking, visión ni audio.

## Casos de uso
- **Generación de ilustraciones en local con VRAM limitada**: gracias a la variante INT4 (1,75 GB), el modelo puede cargarse en GPUs consumer de gama media con 6-8 GB de VRAM, manteniendo la compatibilidad con el nodo Load Checkpoint de ComfyUI.
- **Prototipado rápido de pipelines de difusión**: al ser un único archivo safetensors y cargarse con el nodo estándar, permite iterar sobre workflows de ComfyUI sin instalar nodos adicionales.
- **Reducción de huella en disco en entornos de despliegue**: los checkpoints INT6 e INT4 ahorran entre un 14,9 % y un 18,0 % frente a FP16 (y hasta un 59 % frente a FP32), útil en contenedores o nodos edge con almacenamiento restringido.
- **Generación de assets para videojuegos o diseño gráfico**: SD 1.4 sigue siendo adecuado para generar texturas, fondos y conceptos a 512x512, y las variantes cuantizadas permiten desplegarlo en estaciones de trabajo sin GPU de gama alta.
- **Evaluación comparativa de técnicas de cuantización**: el repositorio publica métricas (SSIM, PSNR, LPIPS, similitud coseno) frente a FP16, lo que lo convierte en un caso de estudio útil para investigar el impacto de INT8/INT6/INT4 en modelos de difusión.
- **Flujos de imagen-a-imagen en ComfyUI**: los casos I2I evaluados por el autor indican que el modelo puede emplearse en tareas de restilización o edición ligera manteniendo la fidelidad estructural (SSIM medio de 0,954 en INT8).
- **Integración en pipelines de generación por lotes**: el tiempo por imagen medido en RTX 5070 (1,84 s en INT8, 2,97 s en INT6, 3,13 s en INT4) permite estimar throughput para producción a pequeña escala.

## Benchmarks y rendimiento
Métricas publicadas por el autor frente a FP16 (CompVis/stable-diffusion-v1-4), medidas en RTX 5070 de 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I):

| Tier | Coseno medio / mín. | SSIM medio / mín. | PSNR medio / mín. (dB) | LPIPS medio | Tiempo cálido/img |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,77 s |
| BF16 (referencia) | 0,99465 / 0,98838 | 0,92303 / 0,77204 | 28,23 / 18,30 | 0,0415 | 1,75 s |
| INT8 ConvRot | 0,99737 / 0,99061 | 0,95417 / 0,87059 | 31,00 / 22,72 | 0,0208 | 1,84 s |
| INT6 ConvRot | 0,99573 / 0,99188 | 0,89864 / 0,76801 | 25,86 / 19,85 | 0,0505 | 2,97 s |
| INT4 ConvRot | 0,98462 / 0,96940 | 0,76012 / 0,57324 | 20,49 / 16,70 | 0,1424 | 3,13 s |

Observaciones: la variante INT8 supera incluso a la referencia BF16 en todas las métricas de fidelidad, mientras que INT4 muestra una degradación notable (SSIM medio 0,76, LPIPS 0,1424). No se han publicado resultados de benchmarks estándar de generación de imagen (FID, CLIP score) en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: no se publica una cifra exacta; el autor reporta mediciones en una RTX 5070 de 12 GB. Con checkpoints de 1,75-1,87 GB más el VAE y CLIP en FP16, es razonable esperar que quepa en GPUs consumer de 6-8 GB, aunque no está confirmado en la información disponible.
- **GPU recomendadas**: RTX 5070 (12 GB) es la GPU de referencia de las mediciones. Requiere GPU CUDA para los kernels comfy-kitchen.
- **Compatibilidad consumer**: sí, previsiblemente en GPUs NVIDIA con CUDA de gama media; no hay datos publicados para AMD/ROCm ni Apple Silicon.
- **Opciones de despliegue**: ComfyUI >= v0.45.0 con el nodo Load Checkpoint y kernels comfy-kitchen. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión).
- **Latencia y throughput**: 1,84 s/img (INT8), 2,97 s/img (INT6) y 3,13 s/img (INT4) en RTX 5070, 30 pasos, sampler euler/normal, resolución 512x512.

## Comparativa con modelos similares

| Modelo | Tipo | Peso en disco | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.4-ConvRot (este) | SD 1.4 cuantizado | 1,75-1,87 GB | INT8 / INT6 / INT4 | CreativeML Open RAIL-M | Hugging Face (84 descargas) |
| CompVis/stable-diffusion-v1-4 | SD 1.4 original | 2,13 GB FP16 / 4,27 GB FP32 | FP16 / FP32 | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.5-ConvRot | SD 1.5 cuantizado | no disponible | ConvRot (INT8/INT6/INT4) | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.3-ConvRot | SD 1.3 cuantizado | no disponible | ConvRot (INT8/INT6/INT4) | CreativeML Open RAIL-M | Hugging Face |

La comparativa con otras técnicas de cuantización de SD 1.4 (por ejemplo, variantes GGUF o de otros autores) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- **Riesgo de alucinación visual**: como todo modelo de difusión, puede generar artefactos, anatomías incorrectas o contenido incoherente con el prompt; la cuantización INT4 agrava esta degradación (SSIM medio 0,76, LPIPS 0,1424).
- **Degradación en INT4**: la pérdida de fidelidad es sustancial frente a FP16 e INT8; para producción se recomienda INT8 o, como mínimo, INT6.
- **Sesgos heredados**: SD 1.4 arrastra sesgos de su dataset de entrenamiento (LAION), no mitigados por la cuantización.
- **Idioma**: los prompts funcionan mejor en inglés; el soporte multilingüe no está garantizado.
- **Restricciones de licencia**: CreativeML Open RAIL-M impone restricciones de uso basadas en el uso (Use-Based Restrictions, Attachment A). Cualquier redistribución debe incluir LICENSE.md y NOTICE. El uso comercial está permitido salvo en los casos prohibidos por la licencia.
- **Dependencia de ComfyUI**: requiere ComfyUI >= v0.45.0 y kernels comfy-kitchen con GPU CUDA; no es un checkpoint utilizable directamente en otros backends sin conversión.
- **Fecha de creación futura**: el repositorio figura como creado el 2026-12-13, lo que puede indicar un error de metadatos o una subida programada; conviene verificar la integridad de los archivos antes de usarlos.
- **Sin benchmarks estándar**: no hay FID ni CLIP score publicados; las métricas de fidelidad no garantizan calidad estética.

## Enlaces
- Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-4
- Repositorio relacionado SD-1.5-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Repositorio relacionado SD-1.3-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
- Repositorio relacionado SD-1.2-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot
- Repositorio relacionado SD-1.1-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Licencia CreativeML Open RAIL-M: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot/blob/main/LICENSE.md
- Aviso de atribución: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot/blob/main/NOTICE
