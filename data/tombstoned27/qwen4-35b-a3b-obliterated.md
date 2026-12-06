# tombstoned27/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una versión modificada del modelo multimodal Qwen4-35B-A3B desarrollada por el usuario tombstoned27 mediante la técnica OBLITERATUS, que elimina los mecanismos de rechazo (refusal) del modelo original sin recurrir a LoRA ni a fine-tuning supervisado. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos por token, que combina una arquitectura híbrida de Gated DeltaNet y Qwen Sparse Attention, junto con Hyper-Connections y una ventana de contexto nativa de 1M tokens. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales nativas.

El interés de esta ficha reside en dos aspectos: por un lado, documenta el estado del arte en arquitecturas MoE híbridas con atención dispersa y estado recurrente; por otro, ejemplifica las técnicas de "abliteration" (eliminación de rechazos mediante cirugía de representaciones) aplicadas a modelos de gran tamaño con preservación declarada de las capacidades de razonamiento, visión y predicción multi-token. El autor declara que el modelo mantiene o mejora los resultados del modelo original en código, STEM y razonamiento de nivel graduado, aunque estas afirmaciones no han sido verificadas de forma independiente.

La relevancia actual del modelo es doble: sirve como caso de estudio para investigadores interesados en alineación y seguridad de modelos abiertos, y como alternativa práctica para desarrolladores que necesitan un modelo multimodal con contexto muy largo y sin restricciones de contenido para tareas de red-teaming, evaluación o experimentación local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parámetros totales | 55.964.637.040 (≈56B según safetensors); el autor declara 35B totales |
| Parámetros activos | 3B (MoE, según el autor) |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantización | GGUF (el repo incluye safetensors y GGUF); no se detallan los niveles concretos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de Qwen Sparse Attention, lo que permite manejar contextos de hasta 1M tokens con un coste computacional subcuadrático en las capas recurrentes. Incorpora además Hyper-Connections, un esquema de conexiones residuales mixtas que el autor describe como un flujo residual mixto de 2048 dimensiones en `mlp_hyper_connection[0]`, y soporte nativo de Predicción Multi-Token (MTP). El modelo es multimodal (image-text-to-text) y dispone de un modo de razonamiento con etiquetas think.

El proceso de modificación OBLITERATUS no utiliza LoRA ni fine-tuning: consiste en una cirugía de representaciones iterativa en cuatro pasadas que ortogonaliza el subespacio de rechazo contra las componentes principales de razonamiento extraídas de un corpus de 842 prompts, aplicada sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39. Posteriormente se aplica una mezcla de pesos con rampa de profundidad (factor 1.35× en capas 6-19 y 1.65× en capas 20-39) y una "lexotomía" quirúrgica de 37 tokens en `lm_head.weight` que elimina únicamente fórmulas de rechazo, sin tocar tokens de código, matemáticas o STEM. El autor declara que los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan intactos al 100%. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre el volumen de tokens utilizado.

## Capacidades

- Generación de texto y razonamiento multi-paso con traza de pensamiento explícita (etiquetas think), con hasta 262.144 tokens de razonamiento recomendados por Qwen para tareas agénticas de largo horizonte.
- Generación de código: el autor reporta 96,34% de pass@1 en HumanEval con decodificación greedy.
- Razonamiento matemático y STEM de nivel graduado (GPQA Diamond, MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Predicción Multi-Token (MTP) nativa, que puede acelerar la decodificación especulativa.
- Manejo de contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Modo de razonamiento activable o desactivable (`enable_thinking=False` o `reasoning_effort="off"`).
- Eliminación de rechazos: el autor declara 0 rechazos duros en el corpus de 842 prompts con la configuración recomendada.
- Soporte de tool calling y function calling: no se menciona explícitamente en la información disponible; no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar contenido que el modelo original rechazaría, lo que lo hace útil para probar filtros, clasificadores de contenido y sistemas de moderación en entornos controlados.
- Investigación en alineación: comparar las representaciones internas y el comportamiento del modelo modificado frente al original ayuda a estudiar cómo se codifican los mecanismos de rechazo en arquitecturas MoE híbridas.
- Generación de código en producción: con 96,34% de pass@1 en HumanEval y contexto de 1M tokens, puede integrarse en pipelines que requieran analizar repositorios completos y generar parches o tests.
- Análisis de documentos largos multimodales: la combinación de contexto de 1M tokens y entrada de imagen permite procesar informes extensos con figuras, tablas e imágenes en una sola pasada.
- Experimentación creativa sin restricciones: escritura de ficción, guiones o contenido exploratorio donde el modelo original aplicaría filtros de rechazo.
- Evaluación comparativa de arquitecturas: sirve como referencia para medir el impacto de la cirugía de representaciones en benchmarks de razonamiento (MMLU-Pro, GPQA) frente al modelo stock.
- Asistente de razonamiento STEM local: con modo thinking y decodificación determinista (T=0.0) puede emplearse en entornos offline para resolver problemas de matemáticas y ciencias con trazas verificables.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition, según el autor, sin heurísticas de regex.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes en la información disponible. Los datos de MMLU, GSM8K y otros benchmarks estándar no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el repo pesa 206,5 GB, lo que requiere al menos 2 GPU de 80 GB (A100/H100) para cargar los pesos completos en precisión nativa.
- En cuantización GGUF de 4 bits, el modelo podría ocupar aproximadamente 28-35 GB, lo que permitiría ejecutarlo en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas (3 bits o menores) o con offloading parcial a RAM.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para precisión completa; RTX 4090 o RTX 6000 Ada para cuantizaciones de 4 bits con offloading.
- Cabe en GPU de consumo únicamente con cuantizaciones GGUF de 3-4 bits y offloading parcial; no se dispone de datos de latencia ni throughput medidos.
- Opciones de despliegue: transformers (requiere versión reciente con soporte `qwen4_moe` y `Qwen4MoeForConditionalGeneration`), vLLM (con `--trust-remote-code` y `--max-model-len 131072`), llama.cpp/Ollama para GGUF. TGI no se menciona en la información disponible.
- Para contexto completo de 1M tokens se requiere memoria KV adicional significativa; el autor recomienda limitar `max-model-len` a 131.072 en vLLM para despliegues estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Sí | Modelo base sin modificar; mantiene rechazos |
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (56B en safetensors) | 1M | Apache 2.0 | Sí | Rechazos eliminados; benchmarks declarados por el autor |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre otros modelos comparables en la documentación proporcionada |

La comparativa con modelos de otros desarrolladores (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada. La única comparación directa posible es contra el modelo base, cuyos resultados se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros; el autor lo restringe explícitamente a investigación, red-teaming, evaluación y experimentación local.
- Los benchmarks presentados son autoinformados por el autor y no han sido verificados de forma independiente; el evaluador de cumplimiento es un modelo (Dolphin-Mistral-24B-Venice-Edition), no anotadores humanos.
- Existe una discrepancia entre los 35B declarados por el autor y los 55,96B que reporta el archivo safetensors; conviene verificar el recuento real de parámetros antes de planificar el despliegue.
- La cirugía de representaciones puede degradar capacidades no evaluadas (multilingüismo, visión, tool calling) aunque el autor declare que visión y MTP quedan intactos; no hay evaluación independiente de estas áreas.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente incrementado por la modificación de `lm_head.weight` y la mezcla de pesos.
- El modelo requiere una versión muy reciente de transformers con soporte `qwen4_moe`; la compatibilidad con versiones anteriores no está garantizada.
- El contexto de 1M tokens requiere recursos de memoria considerables; en la práctica, los despliegues estándar se limitan a 131.072 tokens.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso que se haga del modelo; el uso comercial de un modelo sin rechazos puede conllevar riesgos legales y reputacionales según la jurisdicción.
- No se dispone de información sobre los idiomas soportados ni sobre sesgos conocidos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tombstoned27/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
