# Vilsol/Molmo3-8B-NVFP4-GPTQ

## Resumen

Molmo3-8B-NVFP4-GPTQ es una cuantización NVFP4 (W4A16) del modelo multimodal allenai/Molmo3-8B, publicada por el usuario Vilsol. El modelo original lo desarrolla el Allen Institute for AI (Ai2) y está orientado a tareas de image-text-to-text con capacidades de grounding: localización de puntos y segmentación de objetos sobre la imagen. Esta versión cuantizada reduce el peso de los pesos de 16,2 GiB a 6,95 GiB, lo que libera memoria para la caché KV y acelera la decodificación.

La cuantización se ha generado con GPTQ a partir de los pesos maestros en fp32 del checkpoint oficial, calibrando con las propias salidas multimodales del modelo, incluyendo pointing y segmentación. Solo se cuantizan las 144 capas lineales del decodificador del modelo de lenguaje; el codificador visual SigLIP2, el conector, las cabezas de grounding, los embeddings, el `lm_head` y las normas permanecen idénticos al checkpoint original. El resultado es un modelo que mantiene la precisión de bf16 en el conjunto de evaluación del autor (81,3%) con una divergencia KL media de 0,0082.

La relevancia de esta ficha es práctica: permite desplegar Molmo3-8B en GPUs Blackwell con menos VRAM y el doble de velocidad de decodificación que bf16, sin renunciar a las capacidades de grounding. Requiere el plugin oficial molmo3-vllm sobre vLLM 0.26.0 y el formato NVFP4 solo está soportado en hardware Blackwell (SM120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual SigLIP2 + decodificador de lenguaje); cuantización GPTQ NVFP4 W4A16 sobre las capas lineales del decodificador |
| Parametros totales | 8.695.178.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens configurados en el comando de servicio (`--max-model-len 16384`); capacidad de caché KV de 484.384 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16) con GPTQ y compressed-tensors; pesos en 4 bits, activaciones en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 10,9 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base Molmo3-8B es un modelo multimodal compuesto por un codificador visual SigLIP2 y un decodificador de lenguaje de 8.700 millones de parámetros, con cabezas específicas para grounding (predicción de puntos y máscaras de segmentación). La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La innovación de esta ficha es la cuantización: GPTQ con calibración sobre salidas multimodales del propio modelo, incluyendo pointing y segmentación, lo que preserva las cabezas de grounding mejor que una calibración genérica. Solo se cuantizan las 144 capas lineales del decodificador; el resto de componentes permanece bit a bit idéntico al checkpoint oficial. El formato NVFP4 usa el kernel `MarlinNvFp4LinearKernel` de vLLM, y las activaciones se mantienen en bf16 (W4A16), por lo que el prefill conserva la velocidad de bf16 mientras la decodificación se acelera.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas visuales (VQA).
- Descripción de imágenes (captioning) y razonamiento sobre contenido visual.
- Grounding: localización de puntos sobre la imagen con salida estructurada.
- Segmentación de objetos con máscaras, preservada con un IoU medio de 0,990 frente a bf16.
- Respuesta a preguntas de sí/no (tipo POPE), conteo de objetos y lectura de texto en imagen (TextVQA, DocVQA, ChartQA).
- Procesamiento multi-imagen y de vídeo (hasta 5 imágenes y 1 vídeo por prompt en la configuración de servicio).
- Modo solo texto, con decodificación a 180,8 tok/s en una RTX PRO 6000 Blackwell.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Grounding visual en producción: el modelo devuelve coordenadas de puntos sobre objetos descritos en lenguaje natural, con una desviación media de 1,3 px frente a bf16, adecuado para anotación automática o interfaces de selección.
- Segmentación asistida: genera máscaras de objetos con IoU de 0,990 frente al modelo de referencia, útil en pipelines de edición de imagen o análisis médico-asistido donde se requiere delimitar regiones.
- Document AI: lectura de documentos y gráficos (DocVQA, ChartQA) con respuestas cortas que coinciden casi perfectamente con bf16 (ChartQA 20/20 en la evaluación del autor).
- Moderación y verificación de imágenes: preguntas de sí/no tipo POPE con veredictos idénticos a bf16 (15/15), apropiado para clasificación binaria sobre contenido visual.
- Análisis de vídeo: con soporte de un vídeo por prompt y decodificación a 145,5 tok/s, permite resumir o responder preguntas sobre clips cortos en servicios interactivos.
- Despliegue de bajo coste en Blackwell: al ocupar 6,95 GiB de pesos y liberar un 16% más de caché KV, permite servir más peticiones concurrentes por GPU (2.240 tok/s agregados a 64 concurrentes) en comparación con bf16.
- Conteo de objetos en imágenes: tarea con coincidencia casi perfecta frente a bf16 (14/15), útil en inventario automatizado o control de calidad visual.

## Benchmarks y rendimiento

Calidad medida sobre un conjunto fijo de 219 elementos (captioning, VQA, POPE, conteo, pointing, segmentación, multi-imagen, TextVQA, DocVQA, ChartQA, vídeo y solo texto), con el checkpoint fp32 oficial como referencia:

| Metrica | bf16 (oficial) | IteraCompute NVFP4 | Este modelo |
|---|---|---|---|
| KL media [IC 95%] | 0,0003 [0,0002; 0,0004] | 0,0185 [0,0165; 0,0206] | 0,0082 [0,0072; 0,0093] |
| KL p99 | 0,003 | 0,168 | 0,087 |
| Tokens con KL > 0,1 | 0,0% | 3,2% | 0,7% |
| Acuerdo top-1 | 99,6% | 95,0% | 96,9% |
| Puntos a menos de 10 px | — | 86,7% | 94,5% |
| Error medio de punto | — | 3,8 px | 1,3 px |
| IoU de máscara | — | 0,961 | 0,990 |
| Precisión contra ground truth | 81,3% | 80,0% | 81,3% |

Rendimiento con vLLM 0.26.0 + molmo3-vllm en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB):

| Metrica | bf16 (oficial) | IteraCompute NVFP4 | Este modelo |
|---|---|---|---|
| Decodificación mono-stream, texto / imagen / vídeo (tok/s) | 82,7 / 76,4 / 73,7 | 180,9 / 153,1 / 143,2 | 180,8 / 154,4 / 145,5 |
| TTFT, prompt de imagen (766 tokens) | 0,077 s | 0,074 s | 0,075 s |
| TTFT, prompt de texto de 7.054 tokens (tok/s de prefill) | 0,441 s (16.010) | 0,481 s (14.662) | 0,485 s (14.546) |
| Throughput agregado, imagen con 256 tokens de salida, a 1 / 8 / 32 / 64 concurrentes (tok/s) | 75 / 511 / 1.374 / 1.914 | 149 / 868 / 1.881 / 2.247 | 148 / 843 / 1.886 / 2.240 |
| Latencia p50 a 1 / 8 / 32 / 64 concurrentes | 3,39 / 3,99 / 5,90 / 8,43 s | 1,72 / 2,34 / 4,29 / 7,17 s | 1,73 / 2,41 / 4,27 / 7,18 s |
| Pesos en memoria GPU | 16,21 GiB | 6,95 GiB | 6,95 GiB |
| Capacidad de caché KV | 416.976 tokens | 484.384 tokens | 484.384 tokens |

## Requisitos de hardware

- VRAM estimada: 6,95 GiB solo para pesos; con caché KV y overhead de vLLM se recomienda al menos 24-32 GB para contexto largo y concurrencia moderada.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) es la plataforma validada. El formato NVFP4 requiere hardware Blackwell (SM120); no está probado en otras arquitecturas.
- GPU de consumo: no hay datos de funcionamiento en GPUs consumer; el soporte NVFP4 depende de la generación Blackwell.
- Despliegue: vLLM 0.26.0 con el plugin oficial molmo3-vllm (commit 8f1c31992391) y transformers 5.27.0, mediante `vllm-omni serve` con la flag `--omni` para salida de grounding. Upstream vLLM no soporta Molmo3 todavía.
- Latencia y throughput: decodificación de 180,8 tok/s en texto y 154,4 tok/s en imagen; TTFT de 0,075 s con prompt de imagen de 766 tokens; prefill de 14.546 tok/s con prompt de texto de 7.054 tokens; latencia p50 de 1,73 s a concurrencia 1 y 7,18 s a concurrencia 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad (KL media) | Velocidad (texto) |
|---|---|---|---|---|---|---|
| Molmo3-8B-NVFP4-GPTQ (este) | 8,7 B | 16.384 | NVFP4 W4A16 | Apache 2.0 | 0,0082 | 180,8 tok/s |
| IteraCompute/Molmo3-8B-NVFP4 | 8,7 B | 16.384 | NVFP4 | Apache 2.0 | 0,0185 | 180,9 tok/s |
| allenai/Molmo3-8B (bf16) | 8,7 B | 16.384 | bf16 | Apache 2.0 | 0,0003 (referencia) | 82,7 tok/s |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma inglés, sin soporte multilingüe verificado.
- El texto generado no es idéntico palabra por palabra a bf16: el 60% de las respuestas coinciden exactamente; las descripciones largas difieren sobre todo en redacción.
- Mayor deriva en VQA libre y multi-imagen (KL media más alta en esas categorías); el grounding es la tarea mejor preservada.
- Requiere el plugin molmo3-vllm y una versión concreta de vLLM y transformers; no funciona con vLLM upstream sin el plugin.
- El formato NVFP4 solo está validado en hardware Blackwell (SM120); no hay datos de funcionamiento en otras GPUs.
- El aviso de conflicto de versiones entre diffusers y huggingface-hub durante la instalación es inocuo según el autor, pero conviene verificar el entorno en producción.
- Riesgo de alucinación inherente a los modelos generativos: no hay evaluación específica de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus pesos derivados deben conservar la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vilsol/Molmo3-8B-NVFP4-GPTQ
- Modelo base: https://huggingface.co/allenai/Molmo3-8B
- Cuantización NVFP4 alternativa: https://huggingface.co/IteraCompute/Molmo3-8B-NVFP4
- Plugin oficial de vLLM para Molmo3: https://github.com/allenai/molmo3-vllm
