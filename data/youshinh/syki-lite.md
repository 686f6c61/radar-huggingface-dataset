# youshinh/syki-lite

## Resumen

syki-lite es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B, publicado por el usuario youshinh y distribuido en formato GGUF para su uso con llama.cpp. Está diseñado como un asistente local en japonés para edición de texto, reescritura, resumen y estructuración en Markdown, con un enfoque explícito en la inferencia rápida en CPU y GPU de consumo sin conexión a la nube. La versión actual del repositorio es la v6, cuantizada en Q4_K_M con un tamaño de 1,20 GiB.

El modelo se presenta como un especialista ultraligero: según la model card, alcanza unos 39,9 tok/s en CPU con 4 hilos y unos 241,8 tok/s en una RTX 4070 con Vulkan, y obtiene un 96,7% (58/60) en un conjunto de evaluación de 60 prompts. El repositorio incluye además una versión v5 basada en Qwen3 (2,33 GiB), orientada a conocimiento general en japonés y seguimiento estricto de instrucciones, mientras que la v6 prioriza estabilidad de formato y ausencia de mezcla de chino simplificado y bucles de repetición.

Su relevancia radica en ofrecer un asistente japonés completamente offline con requisitos de memoria muy bajos (≥ 2,5 GB de RAM libre), licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp, lo que facilita su integración en aplicaciones de escritorio y entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 2048 en CPU y 4096 en GPU según los ejemplos de llama-server; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (v6 y v5); no se listan otras cuantizaciones |
| Idiomas soportados | Japonés (ja) y inglés (en) según la model card; el tag del Hub solo indica ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

syki-lite v6 es un ajuste fino del modelo Qwen/Qwen3.5-2B, según los metadatos del Hub (`base_model_relation: finetune`). La model card no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento: no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se documenta ninguna innovación técnica propia más allá del ajuste fino y la cuantización Q4_K_M realizada por youshinh.

La información disponible se centra en el resultado del ajuste: la v6 reduce el tamaño a 1,20 GiB frente a los 2,33 GiB de la v5, elimina la mezcla de chino simplificado y los bucles de repetición observados en versiones anteriores, y mejora la puntuación en el conjunto de evaluación de 60 prompts (96,7% frente a 88,3%). La model card menciona que el conjunto de evaluación tiene cero coincidencias exactas y cero solapamiento de 15-gramas con los datos de entrenamiento, lo que sugiere un cuidado por evitar contaminación en la evaluación, aunque no se detalla el corpus de entrenamiento.

## Capacidades

- Generación de texto en japonés e inglés, orientada a respuestas concisas y directas.
- Reescritura en línea (inline rewriting) y resumen de notas.
- Estructuración de contenido en Markdown.
- Generación de notas técnicas concisas.
- Seguimiento estricto de instrucciones (la v5 se describe como más fuerte en este aspecto que la v6).
- Modo de razonamiento (thinking) desactivable mediante `--reasoning off` y `--chat-template-kwargs '{"enable_thinking":false}'`; la model card recomienda desactivarlo para respuestas limpias y concisas.
- Compatibilidad con la API de chat de llama-server (`/v1/chat/completions`), con endpoints compatibles.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Edición y reescritura de notas en japonés: el modelo está ajustado específicamente para reescritura en línea y respuestas concisas, por lo que puede integrarse en editores de texto o aplicaciones de notas para reformular párrafos sin salir del equipo local.
- Estructuración de documentos en Markdown: la v6 prioriza la estabilidad de formato y la ausencia de bucles, lo que la hace adecuada para convertir notas desordenadas en listas, tablas o secciones Markdown de forma fiable.
- Asistente de escritorio offline: con un tamaño de 1,20 GiB y un requisito de ≥ 2,5 GB de RAM libre, puede ejecutarse en portátiles sin GPU dedicada mediante llama-server con 4 hilos de CPU, manteniendo los datos del usuario en local.
- Resumen de documentación técnica: el modelo puede condensar notas técnicas en japonés en puntos clave, aprovechando su ajuste hacia respuestas breves y directas.
- Servicio local compatible con OpenAI: al exponer llama-server en `127.0.0.1:8080` con el endpoint `/v1/chat/completions`, puede conectarse a clientes que esperan la API de OpenAI para tareas de generación de texto en japonés.
- Integración en la aplicación syki: la model card indica que la v6 se descarga desde la interfaz de syki (Ajustes → AI Models), con modo thinking desactivado automáticamente y liberación de memoria en reposo, lo que facilita su uso como asistente integrado en escritorio.
- Procesamiento por lotes en CPU: con ~40 tok/s en 4 hilos, es viable para tareas de reescritura o resumen de lotes moderados de texto en entornos sin GPU.

## Benchmarks y rendimiento

La model card incluye una comparativa entre la v6 y la v5 medida con `llama-bench` (b12818) en una RTX 4070 (12 GB VRAM, Vulkan) y CPU de 4 hilos:

| Metrica | v6 (Q4_K_M) | v5 (Q4_K_M) |
|---|---|---|
| Tamano del modelo | 1,20 GiB | 2,33 GiB |
| CPU 4T (`-ngl 0 -t 4`) | 39,9 tok/s | 16,4 tok/s |
| GPU Vulkan (`-ngl 99`) | 241,8 tok/s | 145,3 tok/s |
| Evaluacion de 60 prompts | 96,7% (58/60) | 88,3% (53/60) |
| Mezcla de chino / bucles | 0 / 0 | 0 / 1 |

La model card también menciona que la v5 obtiene JMMLU 60,1% y M-IFEval-Ja 44,0%, significativamente por delante de la v6 en conocimiento general y seguimiento de instrucciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para la v6 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica; el archivo Q4_K_M ocupa 1,20 GiB, y la model card indica un requisito de ≥ 2,5 GB de RAM libre para uso en CPU.
- GPU recomendadas: la model card cita una RTX 4070 (12 GB VRAM) con Vulkan para las pruebas de rendimiento; no se enumeran otras GPU concretas.
- Cabe en GPU de consumo: sí, con 1,20 GiB de pesos en Q4_K_M es viable en GPU de consumo con al menos ~2 GB de VRAM disponible; la model card no detalla el mínimo exacto.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench), integración en la aplicación syki; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ~39,9 tok/s en CPU con 4 hilos (`-ngl 0 -t 4`) y ~241,8 tok/s en RTX 4070 con Vulkan (`-ngl 99`), según `llama-bench` b12818.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-lite v6 | 1.881.825.088 | 2048 (CPU) / 4096 (GPU) segun ejemplos | 96,7% en eval de 60 prompts; ~40 tok/s CPU 4T | Apache 2.0 | GGUF en Hugging Face |
| syki-lite v5 | no disponible | no disponible | 88,3% en eval de 60 prompts; JMMLU 60,1%; M-IFEval-Ja 44,0% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- La v6 prioriza estabilidad de formato sobre conocimiento general: la propia model card recomienda la v5 para conocimiento general en japonés y seguimiento estricto de instrucciones, ya que la v6 queda por detrás en JMMLU y M-IFEval-Ja.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; al ser un modelo de 2B ajustado, la fiabilidad factual en conocimiento general es limitada.
- Idiomas: el soporte se limita a japonés e inglés según la model card; el tag del Hub solo declara japonés. No se garantiza un rendimiento adecuado en otros idiomas.
- Contexto: los ejemplos de llama-server usan 2048 tokens en CPU y 4096 en GPU; no se especifica el contexto nativo máximo del modelo base.
- Modo thinking: la model card recomienda desactivarlo para respuestas limpias; si se deja activado, el comportamiento puede no ser el esperado.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.5-2B, cuya licencia no se detalla en la información disponible.
- Cuantización: solo se ofrece Q4_K_M; no hay versiones de mayor precisión (Q8, FP16) en el repositorio, lo que limita la evaluación de pérdida de calidad por cuantización.
- Uso en producción: el modelo está orientado a edición de texto y resumen en japonés; no se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para pipelines que requieran esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/youshinh/syki-lite
- Repositorio GitHub de syki: https://github.com/youshinh/syki
- Releases de syki (Windows x64): https://github.com/youshinh/syki/releases/latest
- Vídeo de presentación (JA): https://youtu.be/Oflt-sd5Lps
- Product Film (EN): https://youtu.be/EKQ3n2gvK8s
- Descarga directa v6 (Q4_K_M): https://huggingface.co/youshinh/syki-lite/resolve/main/syki-lite-qwen35-2b-edama-Q4_K_M.gguf
- Descarga directa v5 (Q4_K_M): https://huggingface.co/youshinh/syki-lite/resolve/main/syki-lite-v5-qwen3-Q4_K_M.gguf
- Checksums: https://huggingface.co/youshinh/syki-lite/blob/main/SHA256SUMS.txt
- Conjunto de evaluación: https://huggingface.co/youshinh/syki-lite/blob/main/eval_prompts_60.jsonl
- README en japonés: https://huggingface.co/youshinh/syki-lite/blob/main/README.ja.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
