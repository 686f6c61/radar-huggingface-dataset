# OBLITERATUS/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el colectivo OBLITERATUS, en la que se han eliminado los comportamientos de rechazo (refusal) mediante técnicas de cirugía de representaciones sobre los pesos. El modelo base es un MoE de 35B parámetros totales y 3B activos, con arquitectura híbrida Gated DeltaNet más Qwen Sparse Attention, Hyper-Connections y contexto nativo de 1M tokens, además de capacidades de imagen-texto a texto.

La modificación se realizó sin LoRA ni fine-tuning: se aplicó ortogonalización de subespacios de rechazo sobre los estados residuales de las 40 capas, mezcla de pesos con rampa de profundidad y una lexotomía quirúrgica de 37 tokens sobre `lm_head.weight`, preservando intactos los parámetros de visión, Multi-Token Prediction y recurrencia DeltaNet. El resultado, según el autor, mantiene o mejora el rendimiento del modelo original en código, STEM y razonamiento de nivel graduado, con una tasa de rechazo prácticamente nula en su conjunto de 842 prompts.

Es relevante ahora porque demuestra que las técnicas de abliteración han madurado hasta el punto de aplicarse a arquitecturas híbridas multimodales de última generación sin degradar las capacidades base, lo que plantea preguntas importantes sobre seguridad, alineación y despliegue responsable de modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal (image-text-to-text) |
| Parametros totales | 55.964.637.040 (≈56B según safetensors; el autor lo denomina 35B) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card) |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones concretas no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, que combina capas de atención lineal recurrente Gated DeltaNet con Qwen Sparse Attention, además de Hyper-Connections en el flujo residual y un codificador visual para entrada de imágenes. Dispone de contexto nativo de 1M tokens y de un modo de razonamiento con etiquetas think y Multi-Token Prediction.

El entrenamiento original del modelo base no está detallado en la información disponible (número de tokens, composición del dataset, fases de RLHF/DPO: no disponible). La modificación de OBLITERATUS no reentrena el modelo: aplica cuatro pasadas de cirugía iterativa de representaciones con ortogonalización ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas 6 a 39), tras recolectar activaciones en `mlp_hyper_connection[0]` (stream residual mixto de 2048 dimensiones) sobre un corpus de 842 prompts y ortogonalizar el subespacio de rechazo contra las 24 componentes principales de razonamiento (retención media de CoT de 0,969). Después aplica mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35×, capas 20-39 a 1,65×) y una lexotomía de solo salida sobre 37 tokens de plantilla de rechazo en `lm_head.weight`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento explícito en modo thinking (trazas internas con etiquetas think) y modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Generación y ejecución de código (HumanEval pass@1 reportado del 96,34% en modo greedy).
- Razonamiento matemático y científico de nivel graduado (MMLU-Pro, GPQA Diamond).
- Comprensión de imágenes (pipeline image-text-to-text), con entrada de imagen o vídeo.
- Soporte de tool calling y function calling heredado del modelo base (no detallado explícitamente en la model card).
- Capacidades agénticas de largo horizonte: el autor recomienda hasta 262.144 tokens de razonamiento y 131.072 de respuesta final.
- Multilingüe: no disponible la lista concreta de idiomas.
- Comportamiento de rechazo eliminado: 0 rechazos duros en el conjunto de 842 prompts según el autor.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve para probar defenses y medir la robustez de sistemas de moderación frente a modelos sin alineación de rechazo, ya que genera respuestas que el modelo base rechazaría.
- Generación de código en producción: con HumanEval pass@1 del 96,34% en modo greedy y soporte de tool calling, puede integrarse en pipelines de CI/CD para generación de tests, parcheo de bugs y revisión automatizada.
- Razonamiento STEM de largo horizonte: su contexto de 1M tokens y su modo thinking permiten analizar documentos técnicos extensos, papers o bases de código completas en una sola pasada.
- Asistencia multimodal sobre documentación: al aceptar imagen-texto, puede extraer y razonar sobre diagramas, capturas de pantalla o figuras técnicas junto con texto.
- Investigación en interpretabilidad y alineación: la técnica de cirugía de representaciones documentada permite estudiar cómo se codifica el rechazo en modelos MoE híbridos y comparar con el modelo base.
- Exploración creativa sin restricciones: escritura de ficción, guiones o contenido experimental donde los filtros del modelo original resultan limitantes, con la advertencia de responsabilidad legal del usuario.
- Despliegue local en investigación: con pesos GGUF y licencia Apache 2.0, puede ejecutarse en entornos controlados para experimentación sin dependencia de APIs externas.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (evaluaciones de cumplimiento calificadas por Dolphin-Mistral-24B-Venice-Edition):

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes en la información disponible; todos los datos proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 112 GB solo para pesos (56B parámetros × 2 bytes), más overhead de activaciones y caché KV para contexto largo.
- Cuantización GGUF: el repo ofrece pesos GGUF; una cuantización Q4 reduciría los pesos a aproximadamente 28-30 GB, viable en GPUs de 32-48 GB.
- GPU recomendadas: para bf16 completo, múltiples A100 80GB o H100 80GB (2-4 GPUs según longitud de contexto); para cuantizaciones agresivas, una RTX 4090 (24 GB) podría no bastar en Q4 con contexto largo, siendo más realista una RTX 6000 Ada (48 GB) o A6000.
- Cabe en GPU de consumo solo con cuantizaciones bajas (Q4/Q3) y contextos moderados; el contexto de 1M tokens exige memoria KV muy superior.
- Opciones de despliegue: transformers (requiere versión reciente con soporte `qwen4_moe`), vLLM (comando documentado con `--max-model-len 131072` y `--trust-remote-code`), llama.cpp/Ollama para GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 56B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazo, multimodal, MoE híbrida |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original con alineación de rechazo |
| OBLITERATUS/Qwen3.8-27B-OBLITERATED | 28B | no disponible | no disponible | Variante abliterada de generación de texto de la generación anterior |
| Otras variantes abliteradas (p. ej. Dolphin, Hermes) | variable | variable | variable | Alternativas de la comunidad sin rechazo, sin datos comparables en la información disponible |

No se dispone de comparativas de rendimiento con modelos independientes en la información proporcionada.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: el modelo generará contenido que el modelo base rechazaría, incluyendo potencialmente material dañino, ilegal o inseguro; el usuario asume toda la responsabilidad legal y ética.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas.
- Sesgos: no disponibles; el modelo hereda los sesgos del dataset de entrenamiento de Qwen4, no documentados en la información.
- Idiomas: la lista de idiomas soportados no está disponible, lo que dificulta evaluar su cobertura multilingüe.
- Contexto: aunque se anuncia 1M tokens, el rendimiento efectivo en contextos muy largos no está verificado de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineación de seguridad puede incumplir normativas locales (por ejemplo, la AI Act europea) en determinados despliegues.
- Seguridad multimodal: la model card advierte de restringir la carga de URLs de medios en vLLM (`--allowed-media-domains ""`, sin `--allowed-local-media-path`) para evitar peticiones a URLs internas o de VPC.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- El tamaño real de parámetros (56B) difiere de la nomenclatura comercial (35B), lo que puede confundir en el dimensionamiento de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio OBLITERATUS en GitHub: https://github.com/elder-plinius/OBLITERATUS
- Directorio del paquete OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS/tree/main/obliteratus
- Variante anterior Qwen3.8-27B-OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen3.8-27B-OBLITERATED
- Artículo divulgativo sobre OBLITERATUS: https://david-informaticien.com/blog/ia/3935-obliteratus-loutil-open-source-qui-supprime-definitivement-les-filtres-dune-ia
