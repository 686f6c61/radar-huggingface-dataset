# Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es una cuantización de precisión mixta no uniforme del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs y distribuida en formato GGUF para su uso con llama.cpp. El modelo base es un transformer híbrido de tipo Mixture-of-Experts (MoE) con 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, diseñado por el equipo Qwen para inferencia eficiente en entornos locales y autoalojados.

La relevancia de esta publicación radica en que reduce el peso del backbone a entre 13,4 GB (IQ2_S, 2,75 bpw) y 16,6 GB (IQ3_S, 3,50 bpw), lo que permite ejecutar un modelo de 35B en GPU de consumo con pérdidas de calidad medidas y acotadas (KL media de 0,098 a 0,197 frente a BF16). Además, la cuantización se acompaña de tablas n-gram compartidas y de la cabeza MTP (multi-token prediction) del modelo, que habilita decodificación especulativa y acelera la generación entre 1,14x y 1,28x según el dominio.

El modelo base emplea una arquitectura híbrida de atención lineal y atención dispersa con ventana de contexto nativa de 1.000.000 de tokens, y soporta entrada de imagen y texto (pipeline image-text-to-text) mediante un proyector de visión cuantizado a Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + atención dispersa, cabezas MTP y embeddings n-gram |
| Parametros totales | 35.896.231.808 (modelo base); el backbone GGUF cuantizado ocupa entre 13,4 y 16,6 GB |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, según la nomenclatura del modelo) |
| Longitud de contexto | 1.000.000 de tokens (nativa, según la model card del modelo base) |
| Tipos de cuantizacion | GSQ-RCO en precisión mixta no uniforme: IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); tablas n-gram en Q8_0 e IQ4_NL; proyector de visión en Q8_0 |
| Idiomas soportados | No disponible (etiqueta de idiomas vacía en el Hub; la model card cita evaluaciones en inglés y coreano) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (llama.cpp), con ficheros separados para backbone, tablas n-gram y proyector de visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts construido sobre una combinación de atención lineal y atención dispersa. Esta hibridación reduce el coste de caché KV y acelera la inferencia en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. La arquitectura incorpora además embeddings n-gram, que mejoran la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador, y una cabeza MTP (multi-token prediction) destinada a decodificación especulativa.

Sobre el modelo base, Xylolabs aplica una cuantización de precisión mixta no uniforme denominada GSQ-RCO, con asignaciones por tensor documentadas en el directorio `tensor-allocation/`. La cuantización se acompaña de tablas n-gram cuantizadas compartidas (Q8_0 de 21,76 GB o IQ4_NL de 11,52 GB) y de un proyector de visión Q8_0 de 0,61 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat (`--jinja` en llama-server).
- Razonamiento y matemáticas, con calidad evaluada mediante KL frente a BF16 en WikiText-2, chat y texto reservado.
- Generación de código: la model card reporta una aceleración de 1,28x con MTP en tareas de código.
- Capacidades multilingües: se reportan evaluaciones en inglés y coreano (aceleración MTP de 1,14x y 1,20x respectivamente); el conjunto completo de idiomas no está disponible.
- Entrada de imagen y texto (image-text-to-text) mediante el proyector de visión Q8_0 y `llama-mtmd-cli`.
- Decodificación especulativa mediante la cabeza MTP integrada en los GGUF (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Soporte de agentes de largo horizonte y tareas de productividad sostenidas, según la model card del modelo base.
- Compatibilidad con endpoints y despliegue en llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`).

## Casos de uso

- Asistente conversacional local en GPU de consumo: con IQ3_XXS (15,5 GB) o Q2_K_XL (14,5 GB) el modelo cabe en tarjetas de 16-24 GB y gestiona conversaciones multi-turno con contexto muy largo gracias a la ventana de 1.000.000 de tokens.
- Generación de código en pipelines de desarrollo: la aceleración de 1,28x con MTP en código y la compatibilidad con llama-server permiten integrarlo como backend local en herramientas de autocompletado o revisión de código.
- Análisis de documentos extensos: la atención lineal y dispersa reduce el coste de caché KV, lo que hace viable procesar contratos, informes o expedientes de cientos de miles de tokens en hardware modesto.
- Atención al cliente autoalojada: el modelo puede mantener conversaciones multi-turno con contexto largo y desplegarse con llama-server en infraestructura propia sin depender de APIs externas.
- Procesamiento de imagen y texto: con el proyector Q8_0 (0,61 GB) y `llama-mtmd-cli` se pueden describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas.
- Agentes de largo horizonte: la cabeza MTP y el contexto nativo de 1M tokens facilitan tareas multi-paso con planificación sostenida, como automatización de flujos de trabajo documentales.
- Evaluación comparativa de cuantizaciones: los ficheros de precisión mixta y las tablas de KL publicadas permiten a investigadores medir el compromiso entre tamaño y calidad en un MoE de 35B.

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL frente a BF16 medidas en NVIDIA H200 con llama.cpp (`59b7165`, `-ngl 99`) y las tablas n-gram Q8_0, sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | bpw | Wiki KL | Chat KL | Held KL | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 16,613 GB | 3,50 | 0,110589 | 0,056566 | 0,127860 | 0,098338 | 6/7 |
| GSQ-RCO IQ3_XXS | 15,537 GB | 3,25 | 0,136445 | 0,069670 | 0,161984 | 0,122700 | 6/7 |
| GSQ-RCO Q2_K_XL | 14,462 GB | 3,00 | 0,177519 | 0,090303 | 0,202761 | 0,156861 | 6/7 |
| GSQ-RCO IQ2_S | 13,386 GB | 2,75 | 0,220928 | 0,113916 | 0,257617 | 0,197487 | 6/7 |

Aceleración con decodificación especulativa MTP (IQ3_XXS, H200): 1,14x en inglés, 1,20x en coreano, 1,28x en código y 1,20x en chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el backbone: entre 13,4 GB (IQ2_S) y 16,6 GB (IQ3_S); añadir 21,76 GB si se usa la tabla n-gram Q8_0 o 11,52 GB con IQ4_NL, más 0,61 GB del proyector de visión.
- GPU recomendadas: NVIDIA H200 para las mediciones publicadas; por tamaño, el backbone cabe en RTX 4090 (24 GB) con IQ2_S, Q2_K_XL o IQ3_XXS, y en tarjetas de 16 GB solo con IQ2_S y tabla n-gram IQ4_NL.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con holgura para IQ3_S; en GPUs de 16 GB con cuantizaciones de 2,75-3,00 bpw.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`) con `-ngl 99`; el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, aunque esta publicación concreta es GGUF.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo las aceleraciones relativas con MTP (1,14x-1,28x) en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,9B totales, ~3B activos | 1.000.000 | GGUF (GSQ-RCO, 2,75-3,50 bpw) | Apache-2.0 | Cuantización mixta con MTP y proyector de visión Q8_0 |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales, ~3B activos | 1.000.000 | Safetensors (Transformers) | Apache-2.0 | Modelo original en BF16; requiere más VRAM |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Modelo insignia ultra-disperso de la serie Qwen4, orientado a agentes de largo horizonte |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw están pensadas para entornos con memoria limitada y presentan mayor divergencia KL (hasta 0,197 de media en IQ2_S).
- La salida con decodificación codiciosa (greedy) puede diferir de la decodificación estándar al activar MTP.
- La cabeza MTP está desactivada por defecto en llama-server; hay que habilitarla explícitamente con `--spec-type draft-mtp`.
- El conjunto de idiomas soportados no está documentado en el Hub; las evaluaciones publicadas solo cubren inglés y coreano.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas específicas para esta cuantización.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar el fichero LICENSE y las asignaciones por tensor en `tensor-allocation/`.
- El repositorio ocupa 93,9 GB en total; es necesario descargar selectivamente el fichero de cuantización y la tabla n-gram adecuados.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
