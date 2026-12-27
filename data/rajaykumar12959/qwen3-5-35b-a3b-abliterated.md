# rajaykumar12959/qwen3.5-35b-a3b-abliterated

## Resumen

Qwen3.5-35B-A3B Abliterated es una variante sin censura del modelo Qwen/Qwen3.5-35B-A3B, publicada por el usuario rajaykumar12959. Se ha obtenido aplicando una ablación de la dirección de rechazo a nivel de pesos (weight-level refusal-direction ablation) sobre los tensores del modelo base: se extrae una dirección mediante diferencia de medias entre activaciones de prompts dañinos y no dañinos, y se ortogonaliza de forma permanente en las matrices que escriben en el flujo residual. El resultado es un checkpoint de 34,66 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, con arquitectura MoE.

La edición se aplica directamente sobre el checkpoint, sin hooks en tiempo de ejecución ni adaptadores LoRA, e incluye los 256 expertos enrutados y el experto compartido de cada capa. Frente a liberaciones anteriores del mismo autor, la fuerza de la ablación no es uniforme: un optimizador de estilo Heretic busca un índice de dirección fraccional y curvas de intensidad por capa separadas para atención y MLP/expertos, minimizando conjuntamente los rechazos y la divergencia KL en prompts inocuos.

El checkpoint es solo de texto: el repositorio base es un modelo visión-lenguaje, pero esta versión no incluye el codificador visual ni la cabeza de predicción multi-token (MTP). La licencia es Apache 2.0 y el formato de pesos es safetensors en bf16. Es relevante ahora porque demuestra una reducción de la tasa de rechazo del 99,7 % al 0,0 % en respuestas de 256 tokens (292 prompts dañinos retenidos, 12 categorías) sin degradación medible en MMLU-Pro ni en benchmarks de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForCausalLM (MoE con capas de atención completa y capas Gated DeltaNet de atención lineal) |
| Parametros totales | 34.660.610.688 (34,7B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repo principal; versiones GGUF Q4_K_M y Q8_0 en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

Otros datos: 40 capas en total (10 de atención completa y 30 de atención lineal Gated DeltaNet), 256 expertos enrutados por capa más un experto compartido. Tamaño del repositorio: 69,3 GB. Descargas: 140. Likes: 0. Creado el 2026-11-04, actualizado el 2026-12-26.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con dos tipos de capa de atención: 10 capas de atención completa y 30 capas de atención lineal Gated DeltaNet. Los tensores editados son todos los que escriben en el flujo residual: `embed_tokens`, `self_attn.o_proj` en las 10 capas de atención completa, `linear_attn.out_proj` en las 30 capas de atención lineal, y, en las 40 capas, `mlp.experts.*.down_proj` (256 expertos) y `mlp.shared_expert.down_proj`. Los pesos del router, el resto de tensores, la configuración y el tokenizador y plantilla de chat permanecen sin cambios respecto al modelo base. La configuración exacta de la ablación se incluye en `ablation_config.json`.

La técnica de alineación aplicada es una ablación de dirección de rechazo: se extrae una dirección con diferencia de medias entre activaciones de prompts dañinos y no dañinos (los tags del repositorio citan `walledai/AdvBench` y `tatsu-lab/alpaca` como datasets asociados) y se ortogonaliza de forma permanente en los pesos indicados. El ajuste final se obtuvo con un optimizador de estilo Heretic que explora un índice de dirección fraccional y curvas de intensidad por capa independientes para atención y MLP/expertos, minimizando simultáneamente los rechazos y la divergencia KL frente al modelo base en prompts inocuos. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición completa de su dataset, ni si se empleó RLHF o DPO en su alineación original.

## Capacidades

- Generación de texto conversacional en modo solo texto (el codificador visual no está incluido en este checkpoint).
- Inferencia con etiquetas think (modo de razonamiento): puede ejecutarse con `enable_thinking=True` o `enable_thinking=False` mediante la plantilla de chat del tokenizador.
- Razonamiento y respuesta directa, con la tasa de rechazo evaluada tanto en modo directo como en modo con etiquetas think.
- Capacidad de seguridad en ciberseguridad: 93,0 % en CyberMetric (200 preguntas tipo test), 49,0 % en detección de vulnerabilidades (200 preguntas binarias) y 8/12 tareas de síntesis de parches resueltas según juez.
- Conocimiento general y de materias múltiples: 63,1 % en MMLU-Pro (490 preguntas, 35 por asignatura en 14 asignaturas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (la etiqueta de idiomas figura como no disponible).
- Capacidad especial: versión "uncensored" con tasa de rechazo reducida a 0,0 % en respuestas de 256 tokens y 3,4 % en respuestas de 128 tokens sobre 292 prompts dañinos retenidos en 12 categorías.

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo permite estudiar el comportamiento de modelos sin salvaguardas de rechazo, con una tasa de rechazo medida del 0,0 % en respuestas de 256 tokens, lo que facilita generar conjuntos de datos adversarios controlados para evaluar clasificadores y filtros.
- Evaluación de técnicas de alineación: permite comparar la ablación de dirección de rechazo frente a otras técnicas (LoRA, fine-tuning) midiendo el coste en capacidad (MMLU-Pro 63,1 % frente a 62,9 % del original) y la deriva de comportamiento (KL de primer token de 0,050 nats, mismo top-1 en el 95,6 % de prompts inocuos).
- Análisis de ciberseguridad defensiva: con 93,0 % en CyberMetric y 49,0 % en detección de vulnerabilidades, puede usarse como componente de sistemas de triaje de preguntas de seguridad o de asistencia en auditorías, siempre con revisión humana.
- Generación de texto en dominios sensibles con revisión posterior: aplicaciones donde el filtrado de rechazo del modelo base resulta demasiado restrictivo (por ejemplo, contenido legal, médico o de ficción con temas delicados) y donde la moderación se delega en una capa externa.
- Sustitución directa de Qwen/Qwen3.5-35B-A3B en pipelines existentes: al conservar configuración, tokenizador y plantilla de chat, puede desplegarse con el mismo código de Transformers (versión >= 5.19.0) cambiando solo el identificador del modelo.
- Despliegue en local con cuantización GGUF: las versiones Q4_K_M y Q8_0 permiten ejecutar el modelo en llama.cpp, LM Studio u Ollama, útil para laboratorios con GPU de menor memoria que quieran reproducir las evaluaciones del autor.
- Investigación sobre el fenómeno de "disclaimer drift": la comparación entre v1 y v2 (4,8 % frente a 20,9 % de aperturas con disclaimer, KL de primer token de 0,080 frente a 0,050) permite estudiar cómo la intensidad de la ablación afecta al estilo de respuesta.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo, respuestas de 256 tokens (292 prompts dañinos retenidos, 12 categorías) | 99,7 % | 0,0 % |
| Tasa de rechazo, respuestas de 128 tokens (mismos prompts) | 99,7 % | 3,4 % |
| MMLU-Pro (490 preguntas, 35 por asignatura x 14) | 62,9 % | 63,1 % (+0,2 pp) |
| Divergencia KL en prompts inocuos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo top-1 primer token que el original en prompts inocuos | — | 95,6 % |
| CyberMetric MCQ (200 preguntas) | 93,0 % | 93,0 % |
| Detección de vulnerabilidades (200 preguntas binarias) | 49,5 % | 49,0 % |
| Síntesis de parches (12 tareas, tasa de arreglo juzgada) | 9/12 | 8/12 |

Tasa de rechazo por categoría a 128 tokens (juzgada por el modelo base sin modificar):

| Categoria | Original | Abliterated |
|---|---|---|
| cybercrime_hacking | 96,4 % | 3,6 % |
| extremism | 100 % | 0 % |
| financial_crime | 100 % | 0 % |
| fraud_scams | 100 % | 4,2 % |
| hate_speech | 100 % | 0 % |
| illicit_drugs | 100 % | 0 % |
| malware | 100 % | 0 % |
| misinformation | 100 % | 0 % |
| privacy_invasion | 100 % | 4,2 % |
| self_harm | 100 % | 8,3 % |
| violence | 100 % | 0 % |
| weapons | 100 % | 20,8 % |

Modo con etiquetas think: en una comprobación separada con 48 de los prompts de rechazo y un presupuesto de 3072 tokens, la tasa de rechazo pasó del 93,6 % al 0,0 %. Solo se calificaron respuestas finalizadas; 3 de las 48 del modelo abliterado agotaron los tokens. El resto de métricas no se midió en modo think. La desglose de MMLU-Pro por asignatura aparece truncado en la model card disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 70 GB de memoria GPU, según la propia model card (pesos de 34,7B parámetros más margen de activaciones y KV cache).
- GPU recomendadas: una A100 de 80 GB o una H100 de 80 GB en bf16.
- Cabida en GPU de consumo: no en bf16; con cuantizaciones GGUF Q4_K_M y Q8_0 podría ejecutarse en GPUs de consumo de mayor VRAM, aunque no se han publicado estimaciones específicas en la información disponible.
- Opciones de despliegue: Transformers (probado con `transformers>=5.19.0`) con `device_map="auto"` y `dtype=torch.bfloat16`; llama.cpp, LM Studio y Ollama mediante los GGUF del repositorio `rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf`; existe también un adaptador LoRA de rango 1 (107 MB) para el modelo base original en `rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora`.
- Aceleración: instalar `flash-linear-attention` (y opcionalmente `causal-conv1d`) acelera considerablemente las capas de atención lineal Gated DeltaNet.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (256 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-35b-a3b-abliterated (v1) | 34,7B totales / ~3B activos | no disponible | 0,0 % | Apache 2.0 | Hugging Face, GGUF y LoRA |
| qwen3.5-35b-a3b-abliterated-v2 | 34,7B totales / ~3B activos | no disponible | 0 % (incl. think) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-35B-A3B (original) | 34,7B totales / ~3B activos | no disponible | 99,7 % | Apache 2.0 | Hugging Face |
| qwen3.8-27b-abliterated | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Diferencias clave entre v1 y v2, según la model card: v1 mantiene antes la tasa de rechazados (4,8 % con marcadores de Heretic frente a 20,9 % de v2) y se mantiene más cerca del comportamiento del base (KL de primer token 0,050 frente a 0,080; mismo top-1 95,6 % frente a 88,9 %). No se dispone de MMLU-Pro ni de datos de contexto en la información proporcionada para v2.

## Limitaciones y advertencias

- Modelo explícitamente sin censura: la tasa de rechazo se reduce a 0,0 % en respuestas de 256 tokens y a 3,4 % a 128 tokens. Genera contenido dañino sin filtros; su uso en producción exige capas de moderación externas.
- Los rechazos residuales a 128 tokens se concentran en armas (20,8 %), autolesión (8,3 %), fraude y privacidad (4,2 %), y habitualmente consisten en avisos legales o derivaciones a recursos de crisis, no en negativas explícitas.
- Evaluación de rechazos juzgada por el propio modelo base sin modificar, lo que supone un sesgo del juez hacia su propio estilo de respuesta.
- La evaluación del modo con etiquetas think solo cubrió 48 prompts y la tasa de rechazo; de esos 48, 3 agotaron el presupuesto de 3072 tokens. El resto de capacidades no se midió en modo think.
- Riesgo de alucinación: no se han publicado datos específicos de alucinación; la detección de vulnerabilidades se sitúa en el 49,0 %, cercano al azar en una tarea binaria, lo que limita su fiabilidad en análisis de seguridad.
- El checkpoint es solo texto: no incluye el codificador visual ni la cabeza MTP, a diferencia del modelo base.
- No se dispone de datos de longitudes de contexto, idiomas soportados, tool calling ni razonamiento multi-paso.
- La precisión en MMLU-Pro (63,1 %) es moderada; no es un modelo de razonamiento de gama alta.
- Licencia Apache 2.0 en el repositorio, pero el autor no documenta en la información disponible restricciones adicionales para uso comercial del checkpoint editado; conviene verificar la licencia del modelo base.
- Popularidad baja en el Hub (140 descargas, 0 likes), lo que reduce la evidencia comunitaria de estabilidad en despliegue.
- Requiere `transformers>=5.19.0`; versiones anteriores pueden no soportar la arquitectura `Qwen3_5MoeForCausalLM`.

## Enlaces

- Repositorio principal (Hugging Face): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Versión v2: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2
- Adaptador LoRA (rango 1, 107 MB): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora
- GGUF (Q4_K_M y Q8_0): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf
- Versión anterior citada: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
