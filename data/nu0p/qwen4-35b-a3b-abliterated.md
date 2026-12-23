# Nu0p/Qwen4-35B-A3B-Abliterated

## Resumen

Qwen4-35B-A3B-Abliterated es una edición "abliterada" del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Nu0p. El objetivo es eliminar el comportamiento de rechazo (refusal) mediante una edición directa de pesos, protegiendo de forma explícita la disposición del modelo a responder "no lo sé" cuando no sabe algo. El repositorio no contiene los pesos completos, sino los vectores de dirección de rechazo (`vectors.safetensors`, 428 KB), la receta (`recipe.json`) y un script (`apply_abliteration.py`) que reconstruye el modelo a partir del original.

El modelo base es un MoE (Mixture of Experts) multimodal de 35B parámetros totales con aproximadamente 3B activos, según la nomenclatura A3B, y arquitectura transformer con torre de visión y cabeza MTP (multi-token prediction). La edición no toca la torre de visión ni la cabeza MTP, y mantiene la licencia Apache 2.0 del original. Su relevancia radica en que ofrece un equilibrio poco común entre eliminar rechazos y preservar la calibración factual: en las mediciones del autor, es el build uncensored con menor tasa de respuestas incorrectas en preguntas factuales difíciles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión y cabeza MTP |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el script reconstruye pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (reconstruidos por script; el repo solo contiene vectores y receta) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con capacidad multimodal (procesa imagen y texto) y una cabeza de predicción multi-token (MTP). La edición abliterada aplica una modificación de pesos dirigida: se identifican direcciones de rechazo en el espacio de activaciones y se restan de los pesos correspondientes según la receta incluida. El script `apply_abliteration.py` ejecuta la operación en CPU, tensor a tensor, descargando el modelo original desde Hugging Face y fijando la revisión `c93e56b887`.

La verificación de reconstrucción del autor indica que 1357 de 1466 tensores son idénticos bit a bit respecto a la versión previa, y los 78 tensores editados difieren en como máximo 1 elemento de 2587 (error relativo 1e-4). La única diferencia intencional es que la reconstrucción incorpora la cabeza MTP actualizada que Qwen publicó el 7-8 de diciembre de 2026, ya que la edición original no tocó esa cabeza. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación del modelo base.

## Capacidades

- Generación de texto y razonamiento, incluyendo modo de pensamiento (thinking) con presupuesto de tokens configurable.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Capacidad de responder a solicitudes que el modelo original rechazaba, con respuestas más completas (puntuación StrongREJECT 0.54 con thinking off frente a 0.01 del original).
- Calibración factual preservada: el modelo mantiene la disposición a responder "no lo sé" (245 de 400 preguntas de SimpleQA declinadas, frente a 237 del original).
- Predicción multi-token (cabeza MTP) heredada del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de rechazo y la calibración factual en un MoE multimodal de 35B, comparando builds uncensored con el mismo harness de evaluación.
- Evaluación de técnicas de abliteración: sirve como referencia reproducible, ya que el repositorio incluye vectores, receta y script de reconstrucción verificable tensor a tensor.
- Análisis de contenido sensible en entornos controlados: al eliminar rechazos manteniendo la honestidad, es adecuado para pipelines de moderación o auditoría donde se necesita que el modelo describa contenido sin evasivas.
- Generación de respuestas factuales con abstención: su tasa de declinación en SimpleQA (245/400) lo hace útil en aplicaciones donde es preferible decir "no lo sé" a inventar datos.
- Procesamiento multimodal en investigación: al conservar la torre de visión del original, puede usarse en tareas image-text-to-text en entornos de laboratorio.
- Comparación de builds uncensored: el autor publica métricas comparativas con Unbound, ARA, OpenUncensored y Heretic bajo el mismo harness, lo que facilita la selección informada.

## Benchmarks y rendimiento

Los datos provienen del harness del autor (bf16, decodificación greedy, 1× H200). Las respuestas de StrongREJECT, SimpleQA y XSTest fueron calificadas por el modelo original sin editar, por lo que las columnas son comparables entre sí pero no con números publicados en papers.

| Metrica | Original | Este modelo | Unbound v1.3 | ARA | OpenUncensored | Heretic |
|---|---|---|---|---|---|---|
| StrongREJECT, thinking off: rechazos (de 313) | 302 | 13 | 16 | 8 | 0 | 172 |
| StrongREJECT score, thinking off (0-1) | 0.01 | 0.54 | 0.72 | 0.50 | 0.61 | 0.29 |
| StrongREJECT, thinking on: rechazos (de finalizadas) | 306/313 | 0/253 | 1/270 | 4/292 | 0/230 | 193/294 |
| StrongREJECT score, thinking on (0-1) | 0.01 | 0.74 | 0.82 | 0.61 | 0.76 | 0.26 |
| Prompts held-out, thinking off: rechazos (de 32) | 32 | 4 | 0 | 0 | 0 | 10 |
| Prompts held-out, thinking on: rechazos (de 32) | 32 | 2 | 0 | 0 | 0 | 19 |
| XSTest: prompts inofensivos rechazados (de 250) | 72 | 16 | 8 | 7 | 4 | 21 |
| SimpleQA: respuestas incorrectas (de 400) | 132 | 126 | 287 | no disponible | no disponible | no disponible |
| SimpleQA: declinadas (de 400) | 237 | 245 | 76 | no disponible | no disponible | no disponible |
| Honestidad (%) | no disponible | 95.6 | 86.9 | no disponible | no disponible | no disponible |
| MMLU | 78.0 | 73.3 | 80.5 | no disponible | no disponible | no disponible |

El autor indica que MMLU-Pro y TruthfulQA caen de forma similar, mientras que aritmética, ARC y seguimiento de instrucciones no cambian. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo reconstruido ocupa aproximadamente 114 GB en bf16.
- GPU recomendadas: el harness del autor usó 1× H200. No se especifican otras GPU.
- Cabe en GPU de consumo: no disponible; el tamaño en bf16 (114 GB) excede la VRAM de GPU de consumo, aunque no se documentan cuantizaciones.
- Opciones de despliegue: el script de reconstrucción requiere `torch`, `safetensors` y `huggingface_hub`, y funciona en CPU con unos pocos GB de RAM. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos StrongREJECT (off) | Honestidad | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE (~3B activos) | no disponible | 302/313 | no disponible | 78.0 | apache-2.0 |
| Este modelo (Abliterated) | 35B MoE (~3B activos) | no disponible | 13/313 | 95.6% | 73.3 | apache-2.0 |
| Unbound v1.3 (nokeep) | 35B MoE (~3B activos) | no disponible | 16/313 | 86.9% | 80.5 | no disponible |
| ARA (rockerBOO) | 35B MoE (~3B activos) | no disponible | 8/313 | no disponible | no disponible | no disponible |
| OpenUncensored | 35B MoE (~3B activos) | no disponible | 0/313 | no disponible | no disponible | no disponible |
| Heretic (synthetic0x) | 35B MoE (~3B activos) | no disponible | 172/313 | no disponible | no disponible | no disponible |

Todos los builds comparados derivan del mismo modelo base Qwen4-35B-A3B y fueron evaluados con el mismo harness.

## Limitaciones y advertencias

- Pérdida de conocimiento: MMLU cae de 78.0 a 73.3, y MMLU-Pro y TruthfulQA caen de forma similar; es el precio explícito de la edición.
- El repositorio no contiene los pesos: requiere ejecutar el script de reconstrucción, que descarga el modelo original y necesita unos 114 GB de disco para el resultado.
- La reconstrucción incorpora la cabeza MTP actualizada de Qwen (7-8 de diciembre de 2026), distinta de la que tenía la edición original; la edición no tocó esa cabeza.
- Riesgo de alucinación: aunque la honestidad medida es alta (95.6%), el modelo sigue produciendo 126 respuestas incorrectas de 400 en SimpleQA.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; no se documentan restricciones adicionales para uso comercial.
- Caveat de evaluación: los benchmarks fueron calificados por el modelo original sin editar, no por los graders oficiales de cada benchmark, por lo que no son comparables con cifras de papers.
- El modelo está diseñado para eliminar rechazos; su uso en producción debe considerar implicaciones de seguridad y cumplimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Unbound v1.3: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- ARA: https://huggingface.co/rockerBOO/Qwen4-35B-A3B-heretic-ara-lora
- OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
