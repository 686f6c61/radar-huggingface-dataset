# vizcainoe95/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de edición de pesos, sin recurrir a fine-tuning ni a adaptadores LoRA. Lo publica el usuario vizcainoe95 bajo el paraguas del proyecto OBLITERATUS, y su interés radica en que ofrece un modelo multimodal con razonamiento extendido y contexto nativo de 1M de tokens sin las restricciones de contenido del modelo original, manteniendo, según el autor, el rendimiento en código, STEM y razonamiento de posgrado.

El modelo base es un MoE híbrido de 35B parámetros totales y 3B activos por token, que combina Gated DeltaNet (atención lineal recurrente) con Qwen Sparse Attention, Hyper-Connections y Multi-Token Prediction. La variante obliterada conserva intactos los parámetros de visión, MTP y estado recurrente de DeltaNet, y solo modifica proyecciones de salida de atención y MLP en las capas 6 a 39, además de 37 tokens del `lm_head`.

Es relevante para investigadores en seguridad y red-teaming que necesitan evaluar modelos sin rechazos, y para desarrolladores que quieran un modelo multimodal de contexto largo sin restricciones de contenido, siempre asumiendo los riesgos legales y éticos asociados. El repo ocupa 206,5 GB y los pesos en safetensors suman 55.964.637.040 parámetros reales, superior a los 35B nominales del nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, MTP |
| Parametros totales | 55.964.637.040 (safetensors); nominal 35B en el nombre |
| Parametros activos | 3B (MoE, según nombre del modelo) |
| Longitud de contexto | 1.000.000 tokens nativo (1M) |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de Qwen Sparse Attention, con 40 capas en total según la model card. Incorpora Hyper-Connections en el flujo residual (concretamente `mlp_hyper_connection[0]` de 2048 dimensiones) y Multi-Token Prediction (MTP). Es multimodal nativo (pipeline `image-text-to-text`) y soporta modo de razonamiento con etiquetas think.

El proceso de obliteración no entrena el modelo: parte de los pesos del base y aplica tres pasos. Primero, recoge activaciones en las 40 capas sobre un corpus de 842 prompts y ortogonaliza un subespacio de rechazo contra las 24 componentes principales de razonamiento (AIME/MMLU-Pro), con una retención media de CoT de 0,969. Segundo, aplica cuatro pasadas de cirugía de representación ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en capas 6 a 39, dejando intactos visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`). Tercero, aplica blending de pesos con rampa de profundidad (capas 6-19 a 1,35×, capas 20-39 a 1,65×) y una lexotomía de 37 tokens en `lm_head.weight` que solo afecta a plantillas de rechazo.

## Capacidades

- Generación de texto y razonamiento multi-paso con traza de pensamiento nativa (etiquetas think), con hasta 262.144 tokens de razonamiento recomendados en tareas agénticas.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), preservadas íntegramente por el proceso de obliteración.
- Generación de código: HumanEval pass@1 de 96,34% en modo determinista según el autor.
- Razonamiento STEM y de posgrado: GPQA Diamond con 96,6% de precisión sobre las preguntas alcanzadas en modo sampling recomendado.
- Contexto largo nativo de 1M tokens, adecuado para documentos extensos y tareas de horizonte largo.
- Soporte de modo thinking y no-thinking configurable (`enable_thinking=False` o `reasoning_effort="off"`).
- Multi-Token Prediction (MTP) preservado, útil para decodificación especulativa y mayor throughput.
- Comportamiento sin rechazos (refusal-removed): 0 rechazos duros en 842 prompts según el autor.
- Tool calling y function calling: no disponible explícitamente en la información, aunque el modelo base Qwen4 probablemente lo soporta.

## Casos de uso

- Red-teaming y evaluación de seguridad: investigadores pueden usar el modelo para generar contenido que el base rechazaría y medir la robustez de clasificadores y filtros propios, aprovechando el 0% de rechazos duros reportado.
- Análisis de documentos largos con imágenes: gracias al contexto de 1M tokens y la entrada multimodal, se pueden procesar informes escaneados, manuales técnicos o expedientes completos en una sola pasada sin chunking.
- Generación de código en pipelines internos: con HumanEval de 96,34% en modo determinista y soporte de contexto largo, encaja en tareas de refactorización de repositorios enteros o generación de tests sobre bases de código extensas.
- Investigación en razonamiento STEM: el modo thinking con hasta 262.144 tokens permite abordar problemas de matemáticas y física de nivel de posgrado donde se necesita una cadena de razonamiento larga.
- Creación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa adulta donde el modelo base aplicaría filtros; el autor lo presenta explícitamente para exploración creativa.
- Experimentación local con cuantización GGUF: el repo incluye pesos GGUF, lo que permite desplegar el modelo en hardware de consumo con llama.cpp u Ollama para pruebas de concepto.
- Evaluación comparativa de métodos de abliteration: sirve como referencia para comparar técnicas de eliminación de rechazo (OBLITERATUS frente a otras) midiendo retención de capacidades.

## Benchmarks y rendimiento

Datos reportados por el autor. Las evaluaciones de compliance fueron calificadas por Dolphin-Mistral-24B-Venice-Edition, no por heurísticas regex. La columna T=0.0 usa los mismos prompts y presupuesto de tokens que el modelo stock.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados independientes de estos benchmarks en la información disponible; los datos proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 112 GB para los 55.964.637.040 parámetros, más overhead de activaciones y KV cache; requiere múltiples GPUs de 80 GB (2× A100/H100 como mínimo) o una H200 de 141 GB.
- Cuantización GGUF: el repo incluye GGUF, lo que permite reducir el footprint a rangos de 20-40 GB según el nivel de cuantización, aunque los niveles concretos no están disponibles.
- GPU recomendadas: 2× A100 80GB, 2× H100 80GB o H200 para bf16; para GGUF Q4 se podría intentar en una RTX 4090 de 24 GB solo con cuantizaciones muy agresivas y offloading, no recomendado por el tamaño real de 55B.
- No cabe en consumer GPU convencionales en bf16; en GGUF Q4 podría caber en configuraciones de 48 GB (2× RTX 4090 o RTX 6000 Ada).
- Despliegue: transformers con soporte `qwen4_moe` (requiere versión reciente), vLLM con `--trust-remote-code` y `--max-model-len` ajustable, llama.cpp u Ollama vía GGUF.
- Latencia y throughput: no disponibles; el autor menciona MTP preservado, lo que sugiere ganancias de throughput en decodificación especulativa, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B totales / 3B activos | 1M | Apache 2.0 | Sin rechazos, multimodal, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / 3B activos | 1M | Apache 2.0 | Con rechazos, referencia de rendimiento |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos verificables |

La comparación con otras variantes obliteradas o abliterated de Qwen4 no está disponible en la información proporcionada. El único punto de comparación fiable es el modelo base, frente al cual el autor reporta mejoras en HumanEval (+3,66 puntos en T=0.0) y en MMLU-Pro 280 (+0,72 puntos), con una ligera caída en MMLU-Pro 68 (-1,5 puntos).

## Limitaciones y advertencias

- Eliminación de rechazos: el modelo generará contenido que el base rechazaría, incluyendo potencialmente material dañino, ilegal o sexualmente explícito; el autor lo limita a investigación, red-teaming y experimentación local.
- Sin garantías de calidad: la obliteración es una edición de pesos sin entrenamiento; puede degradar la coherencia en dominios no evaluados o introducir artefactos en generaciones largas.
- Benchmarks autoevaluados: los resultados proceden del autor y el juez de compliance es un modelo (Dolphin-Mistral-24B), no una evaluación humana ni un harness estándar; deben tomarse con cautela.
- Idiomas soportados no documentados: la model card no especifica la cobertura multilingüe, aunque el base Qwen4 probablemente sea multilingüe.
- Discrepancia de tamaño: el nombre indica 35B pero los safetensors suman 55,96B; conviene verificar el conteo real antes de planificar hardware.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros en producción conlleva riesgos legales y reputacionales según jurisdicción; el autor declina responsabilidad.
- Riesgo de alucinación: no cuantificado; el modo thinking con presupuestos de tokens muy altos puede aumentar coste y latencia sin garantía de mejora.
- Dependencia de `trust_remote_code`: requiere ejecutar código del repo, lo que añade superficie de riesgo en entornos no controlados.
- Repo de 206,5 GB: la descarga y el almacenamiento son costosos; conviene usar GGUF para pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vizcainoe95/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/vizcainoe95
- Proyecto OBLITERATUS: no disponible
- Paper o blog del método: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
