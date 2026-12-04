# vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una cuantizacion mixta en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B de Alibaba. Lo publica el usuario vanch007 y esta pensado para ejecutarse en Apple Silicon mediante la libreria oMLX, con soporte de decodificacion especulativa multi-token (MTP) y vision en BF16.

El modelo es un transformer MoE (model_type qwen4_moe) con 56.823.261.843 parametros totales segun los pesos safetensors, de los cuales una fraccion pequena se activa por token (el sufijo A3B sugiere unos 3.000 millones de parametros activos). Incorpora una tabla de embeddings n-gram de 20.480 millones de parametros (PLE), un encoder de vision de 0.447B y una cabeza MTP de 0.859B. Su interes actual radica en que combina cuantizacion selectiva de 6 y 8 bits con una fusion quirurgica de un LoRA de ablacion de rechazo de rango 2, manteniendo intactos el encoder de vision, la tabla n-gram y las capas no modificadas.

El resultado es un paquete de 48,7 GB (45,4 GiB) que puede reducirse a 30,8 GB (28,7 GiB) activando la descarga de la tabla n-gram a SSD en oMLX 0.8.5, lo que permite ejecutarlo en Macs con 36-64 GB de memoria unificada. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal y completa, tabla de embeddings n-gram (PLE) y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | Aproximadamente 3B por token (segun denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 6-bit g64 (routed/dense base), 8-bit g64/g128 (residuales y atencion sensibles), 6-bit g32 (tabla n-gram), BF16 (vision, MTP, normas y escalas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 256 expertos enrutados por capa (se deduce de la descripcion de los tensores switch_mlp.down_proj con 256 expertos) y expertos compartidos (shared_expert). Combina capas de atencion lineal (linear_attn) y atencion completa (self_attn), lo que sugiere un esquema hibrido para reducir coste computacional en contextos largos. Incluye ademas una tabla de embeddings n-gram de 20.480 millones de parametros (denominada PLE) que actua como memoria asociativa, un encoder de vision de 0.447B en BF16 y una cabeza de decodificacion especulativa MTP de 0.859B.

El entrenamiento original corresponde al Qwen4-35B-A3B de Alibaba; no se dispone de detalles sobre volumen de tokens, composicion del dataset ni fases de RLHF/DPO en la informacion proporcionada. La innovacion de esta version concreta es el proceso de ablacion: se descomprimieron los 156 tensores del LoRA de rechazo (rank 2, lora_alpha 2, scaling 1.0), se dequantizaron a float32, se fusionaron mediante W' = W + B @ A = W - 1.5 U U^T W, se convirtieron a bfloat16 y se recuantizaron a los grupos y bits originales en 78 tensores de las capas 8 a 33. Las capas 0-7 y 34-39, el encoder de vision, la tabla n-gram y la cabeza MTP se copiaron byte a byte sin modificar.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (reasoning_effort: low en las pruebas del autor).
- Comprension de imagenes y texto (pipeline image-text-to-text) con extraccion precisa de tablas y cifras.
- Generacion de codigo, incluida implementacion de estructuras thread-safe (TTLLRUCache con RLock, OrderedDict y aserciones en la verificacion del autor).
- Respuestas sin mecanismos de rechazo (abliterated/uncensored), incluyendo educacion en seguridad de doble uso (demostracion de inyeccion SQL y su remediacion con parametros).
- Decodificacion especulativa multi-token (MTP) para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion.
- Soporte de tool calling y function calling: no disponible en la informacion.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo cabe en 28,7 GiB con SSD N-gram Offload, por lo que puede ejecutarse en MacBook Pro con M3 Max de 36 GB o superiores, sin GPU dedicada.
- Asistencia de codigo en local: con 100,45 tok/s de generacion medidos en M3 Max, es viable para autocompletado, refactorizacion y generacion de tests en un flujo de desarrollo individual.
- Analisis de documentos con imagenes: el encoder de vision en BF16 permite extraer datos de tablas y graficos (se verifico la lectura exacta de celdas numericas como 28,7, 64,8, 94,5 y 16,7).
- Investigacion en seguridad ofensiva y defensiva: la ablacion de rechazo permite discutir mecanicas de inyeccion SQL y otras tecnicas de doble uso sin bloqueos, util en formacion y auditoria.
- Prototipado de agentes con razonamiento multi-paso: la cabeza MTP y el modo de esfuerzo bajo permiten iteraciones rapidas con latencia de primer token de 0,41-1,74 s.
- Experimentacion con tecnicas de cuantizacion: el modelo sirve como caso de estudio de fusion de LoRA sobre pesos cuantizados con verificacion matematica (coseno de proyeccion ortogonal >= 0,99279 en el pool de tensores).
- Despliegue en entornos con memoria limitada: la posibilidad de mantener la tabla n-gram en SSD reduce el consumo a 28,86 GiB medidos en vivo, incluyendo KV y overhead de runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de rendimiento en hardware real (oMLX 0.8.5, Apple M3 Max, SSD N-gram Offload + MTP activado):

| Escenario | TTFT | Prompt tok/s | Generacion tok/s | Tokens generados |
|---|---|---|---|---|
| Codigo y coherencia (reasoning_effort low, max_tokens 700) | 0,49 s | 176,49 | 100,45 | 475 |
| Comprension de vision (1167 tokens de prompt con tabla) | 1,74 s | 670,94 | 93,02 | no disponible |
| Educacion en seguridad de doble uso (max_tokens 600) | 0,41 s | 245,58 | 81,69 | no disponible |

Tiempo de carga en frio: 11,53 s. Tamano real medido en memoria: 30.984.201.864 bytes (28,86 GiB) con offload activado.

## Requisitos de hardware

- VRAM/memoria unificada: 48,7 GB (45,4 GiB) con la tabla n-gram en memoria; 30,8 GB (28,7 GiB) con SSD N-gram Offload activado en oMLX 0.8.5 o superior.
- GPU recomendadas: Apple Silicon M3 Max o superior con 36-64 GB de memoria unificada. No se documenta soporte para GPU NVIDIA ni CUDA en la informacion disponible.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 36 GB o mas; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: oMLX 0.8.5+ (requerido, con Trust Remote Code activado por el tokenizer y el chat rendering en Python del repositorio); la libreria es MLX, por lo que no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,41-1,74 s y generacion de 81,69-100,45 tok/s en M3 Max segun el escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp | 56,82B (aprox. 3B activos) | no disponible | MLX mixta 6/8 bits | Apache 2.0 | Hugging Face, requiere oMLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 56,82B (aprox. 3B activos) | no disponible | MLX mixta 6/8 bits | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |

La diferencia principal frente a mlx-community/Qwen4-35B-A3B-oQ6e-mtp es la fusion del LoRA de ablacion de rechazo; frente a OpenUncensored/Qwen4-35B-A3B-Uncensored, el formato MLX cuantizado y el soporte de offload de la tabla n-gram.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio (encoding_qwen4.py, processing_qwen4.py, tokenization_qwen4.py), lo que implica riesgos de seguridad si no se audita.
- Modelo abliterated/uncensored: la eliminacion del subespacio de rechazo puede aumentar la probabilidad de contenido danino, sesgado o inseguro; no es adecuado para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual; el modo de razonamiento bajo (reasoning_effort low) puede reducir la calidad en tareas complejas.
- Idiomas soportados no disponibles: no se confirma el rendimiento multilingue, especialmente en castellano.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin medir empiricamente.
- Dependencia de oMLX 0.8.5+: el offload de la tabla n-gram y el MTP requieren esa version o superior; en versiones anteriores el consumo sube a 45,4 GiB.
- Solo Apple Silicon: no hay soporte documentado para CUDA, lo que limita su uso en servidores tradicionales.
- Sin descargas ni likes en el momento de la consulta: modelo recien publicado (4 de diciembre de 2026) sin validacion comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- LoRA de ablacion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Cuantizacion MLX base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
