# Spinglespangle/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Spinglespangle bajo licencia Apache 2.0. El modelo base es un Mixture-of-Experts (MoE) de 35B parametros totales y 3B activos, con arquitectura hibrida que combina Gated DeltaNet (atención lineal recurrente) con Qwen Sparse Attention, Hyper-Connections y un contexto nativo de 1M tokens, ademas de capacidades de vision.

La modificacion se ha realizado sin LoRA ni fine-tuning, mediante una tecnica propietaria denominada OBLITERATUS: cirugia iterativa de representaciones en cuatro pasadas sobre subespacios de rechazo, mezcla de pesos con rampa de profundidad y una "lexotomia" quirurgica de 37 tokens en `lm_head.weight`. Segun la model card, el proceso deja intactos al 100% los parametros de vision, Multi-Token Prediction y el estado recurrente de Gated DeltaNet.

La relevancia de esta ficha es doble: por un lado documenta un caso de modificacion post-entrenamiento sobre un modelo de gran tamano con contexto extremo; por otro, advierte de que los datos de rendimiento publicados proceden exclusivamente del autor y no han sido verificados de forma independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publico el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal (image-text-to-text) |
| Parametros totales | 55.964.637.040 (segun safetensors); el autor declara 35B |
| Parametros activos | 3B (segun el autor) |
| Longitud de contexto | 1.000.000 tokens nativo (segun el autor) |
| Tipos de cuantizacion | GGUF disponible en el repo; no se detallan niveles concretos (Q4, Q8, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Libreria | transformers (requiere version reciente con soporte `qwen4_moe`) |
| Clase de modelo | `Qwen4MoeForConditionalGeneration` |
| Tamano del repo | 206,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |

Nota: existe una discrepancia entre los 55.964.637.040 parametros reportados por safetensors y los "35B totales" que declara el autor en la model card. No se dispone de informacion que permita resolverla.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con dos mecanismos de atencion combinados: Gated DeltaNet, un estado recurrente lineal con parametros `A_log`, `dt_bias` y `conv1d`, y Qwen Sparse Attention. Incorpora ademas Hyper-Connections, cuyo flujo residual mezclado de 2048 dimensiones en `mlp_hyper_connection[0]` es el punto sobre el que actua la cirugia de representaciones. El modelo es multimodal (procesa imagen y texto) y soporta Multi-Token Prediction (MTP).

El proceso de "obliteracion" descrito por el autor consta de tres fases. Primero, una cosecha de activaciones en las 40 capas del modelo sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento extraidas de trazas de tipo think en AIME y MMLU-Pro, con una retencion media de CoT declarada de 0,969. Segundo, cuatro pasadas de ortogonalizacion de subespacios ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas L6-L39. Tercero, mezcla de pesos con rampa de profundidad (L6-L19 a 1,35x y L20-L39 a 1,65x) y una lexotomia de solo salida de 37 tokens sobre `lm_head.weight`, ademas de un ajuste de 1,03x en el token de salida del bloque think.

No se especifica el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documenta el proceso de alineacion original de Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de hasta 1M tokens.
- Razonamiento explicito en modo thinking, con trazas internas de tipo think que el autor recomienda no truncar (asignar `max_tokens >= 8192`).
- Generacion de codigo, con soporte declarado para HumanEval y tareas de codigo ejecutable.
- Razonamiento STEM y de nivel graduate (MMLU-Pro, GPQA Diamond).
- Capacidades de vision: el pipeline es image-text-to-text y los parametros de vision se declaran intactos.
- Multi-Token Prediction (MTP), preservado segun el autor.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Soporte de tool calling y function calling: no se menciona explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: la model card menciona tareas agenticas de horizonte largo dentro de la ventana de 1M, con hasta 262.144 tokens de razonamiento y 131.072 de respuesta final.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo esta disenado para eliminar rechazos, por lo que sirve para probar la robustez de filtros y clasificadores de contenido en pipelines propios, comparando respuestas frente al modelo base.
- Investigacion sobre alineacion y mecanismos de rechazo: la tecnica de cirugia de representaciones documentada permite estudiar como se codifica el rechazo en un MoE multimodal de 40 capas y que subespacios lo representan.
- Analisis de documentos extensos con imagenes: la ventana de 1M tokens y el pipeline image-text-to-text permiten procesar informes, manuales tecnicos o expedientes completos con figuras intercaladas en una sola pasada.
- Generacion de codigo en entornos controlados: el modo determinista (`T=0.0`) y el soporte de HumanEval lo hacen utilizable para prototipado y generacion de tests en pipelines internos, siempre con revision humana.
- Experimentacion creativa sin restricciones de estilo: escritura de ficcion, guiones o contenido de genero que los modelos alineados suelen rechazar, en entornos de laboratorio.
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia para medir la perdida de capacidades (retencion de CoT, MMLU-Pro, GPQA) frente a otros metodos de eliminacion de rechazo.
- Procesamiento batch de razonamiento STEM: con `max_tokens` de 16K o superior y despliegue en vLLM, puede emplearse para resolver problemas de matematicas y ciencia a gran escala en entornos de investigacion.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor. No han sido verificados de forma independiente. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition, segun el autor.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS Gauntlet 842 prompts | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198 = 71,2%) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Advertencia: el "OBLITERATUS Gauntlet" es un benchmark propio del autor y no es comparable con evaluaciones estandar. Los resultados de GPQA Diamond mezclan metricas de precision sobre respuestas alcanzadas con tasas de acierto absolutas, lo que dificulta la comparacion directa.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el repo ocupa 206,5 GB, por lo que se necesita un nodo multi-GPU. Con 55.964.637.040 parametros, en bf16 se requieren aproximadamente 112 GB solo para pesos, mas KV cache y activaciones.
- GPU recomendadas: H100 80 GB (2 unidades minimo para bf16), A100 80 GB (2-3 unidades), o configuraciones multi-GPU equivalentes. Para cuantizacion GGUF agresiva (Q4) podria caber en una sola GPU de 80 GB o en combinaciones de 48 GB.
- GPU consumer: no cabe en RTX 4090 (24 GB) en bf16. Solo seria viable con cuantizaciones GGUF muy agresivas y offloading parcial a CPU/RAM, con latencia alta.
- Opciones de despliegue: vLLM (comando documentado con `--max-model-len 131072` y `--trust-remote-code`), transformers con `Qwen4MoeForConditionalGeneration` y `device_map="auto"`, llama.cpp u Ollama mediante los GGUF del repo.
- Latencia y throughput: no disponible. El autor recomienda `max_tokens >= 8192` para thinking y hasta 262.144 tokens de razonamiento en tareas agenticas, lo que implica sesiones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (declarado) | 1M | Apache 2.0 | Variante sin rechazos, multimodal, MoE hibrido |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original alineado, con rechazos |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores con la misma tecnica y tamano en la documentacion consultada.

## Limitaciones y advertencias

- El modelo ha eliminado deliberadamente sus mecanismos de rechazo. Puede generar contenido danino, ilegal o inapropiado sin filtro. El autor declara explicitamente que no asume responsabilidad por el uso.
- Los benchmarks publicados son del autor, no verificados de forma independiente, y algunos usan un benchmark propio (OBLITERATUS Gauntlet) no comparable con estandares externos.
- Discrepancia entre los 55.964.637.040 parametros de safetensors y los 35B declarados: conviene verificar el conteo real antes de dimensionar infraestructura.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- El modelo requiere una version reciente de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la eliminacion de rechazos, que puede reducir la cautela en respuestas inciertas.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo puede incumplir normativas sectoriales (salud, finanzas, menores) y las politicas de las plataformas de despliegue.
- El contexto de 1M tokens y las recomendaciones de 262.144 tokens de razonamiento implican costes de computo y latencia muy elevados en produccion.
- Los pesos de vision y MTP se declaran intactos, pero no hay evaluacion independiente que lo confirme.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spinglespangle/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio referenciado en la model card: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (mencionado en el codigo de ejemplo; no verificado)
