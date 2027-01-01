# SLM-Records/SupraLabs__Supra2-Nano

## Resumen
Supra2-Nano es un modelo de lenguaje de 800.000 parámetros (0,8 M) entrenado desde cero por SupraLabs y distribuido en el repositorio SLM-Records de Hugging Face. Emplea la arquitectura Qwen3 a escala reducida (dimensión oculta pequeña, pocas cabezas de atención y pocas capas) con atención de consultas agrupadas (GQA) y RMSNorm, y un vocabulario de solo 4.096 tokens para evitar que las capas de embedding y proyección de salida dominen el presupuesto de parámetros.

Forma parte de la familia Supra2, un conjunto de modelos pequeños entrenados en hardware de consumo (2 GPU NVIDIA T4 en Kaggle) para estudiar el comportamiento de escalado en rangos de parámetros extremadamente bajos. Se entrenó durante 7.000 pasos sobre 1.000 millones de tokens (una época, sin repetición), con una mezcla de datos del 99 % FineWeb-Edu y el 1 % Cosmopedia-v2.

Su relevancia es metodológica, no funcional: sirve como línea base para validar el pipeline de entrenamiento (tokenizador, arquitectura y mezcla de datos) antes de escalar a variantes mayores de la familia. El propio autor advierte de que no está pensado para producción ni para generación de texto fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (GQA, RMSNorm) |
| Parametros totales | 799.776 (~800K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Supra2-Nano es un transformer causal de tipo decoder-only que replica el diseño de Qwen3 con dimensión oculta reducida, un número bajo de cabezas de atención y pocas capas, todo dentro de un presupuesto de 800K parámetros. Mantiene dos elementos característicos de Qwen3: atención de consultas agrupadas (GQA) y normalización RMSNorm. El vocabulario se limita a 4.096 tokens, decisión explícita para que las capas de embedding y proyección de salida no acaparen la mayor parte de los parámetros, un problema habitual al aplicar tokenizadores de modelos grandes a modelos mínimos.

El entrenamiento consistió en predicción del siguiente token (causal LM estándar) durante 7.000 pasos sobre 1.000 millones de tokens en una sola época sin repetición, con una mezcla del 99 % FineWeb-Edu y el 1 % Cosmopedia-v2 (texto sintético de estilo instructivo). Se ejecutó en precisión bfloat16 sobre 2 GPU NVIDIA T4 en Kaggle. No hay datos de RLHF, DPO ni ajuste por instrucciones: es un modelo base. Tampoco se menciona un conjunto de validación reservado más allá de la evaluación en benchmarks.

## Capacidades
- Generación de texto autoregresiva básica mediante predicción del siguiente token.
- Capacidad de continuación de prompts cortos en inglés; el autor indica que las salidas serán con frecuencia repetitivas, agramaticales o incoherentes.
- No dispone de ajuste por instrucciones ni alineación, por lo que no sigue instrucciones de forma fiable.
- No hay soporte documentado de tool calling ni de function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- Multilingüe: no; solo inglés, con fragmentación alta fuera de ese idioma por el vocabulario de 4.096 tokens.
- No se documentan capacidades de visión, audio ni modo de razonamiento (etiquetas think).

## Casos de uso
- Estudio de escalado en modelos sub-1M: el modelo permite medir curvas de pérdida y comportamiento de benchmarks con un coste de entrenamiento mínimo (7.000 pasos en 2 T4), útil para investigar umbrales de fluidez.
- Validación de pipelines de entrenamiento: sirve para comprobar que el tokenizador, la configuración de la arquitectura y la mezcla de datos funcionan antes de lanzar variantes mayores de la familia Supra2.
- Ablaciones de arquitectura: al ser un Qwen3 reducido con GQA y RMSNorm, permite probar variaciones de dimensión oculta, número de capas o tamaño de vocabulario con ciclos de entrenamiento muy cortos.
- Experimentos de tokenización: el vocabulario de 4.096 tokens lo convierte en un banco de pruebas para estudiar el efecto de vocabularios pequeños en la fragmentación y en la pérdida de los embeddings.
- Docencia y formación en IA: reproduce de extremo a extremo un entrenamiento desde cero (dataset, tokenizador, bucle de entrenamiento, evaluación) en hardware gratuito o de consumo.
- Línea base de referencia: comparar modelos pequeños propios contra Supra2-Nano en PIQA, HellaSwag y ARC para calibrar qué margen de mejora aporta cada cambio.
- No es adecuado para generación de texto en producción, atención al cliente, código ni tareas que requieran coherencia más allá de unas pocas decenas de tokens.

## Benchmarks y rendimiento
Evaluación zero-shot sobre benchmarks estándar de modelos pequeños, comparada con otros dos modelos de menos de 1M/1M parámetros del mismo laboratorio:

| Benchmark | Supra2-Nano (0,8M) | Supra-Mini-v6 (1M) | Supra-Mini-v3 (0,5M) |
|---|---|---|---|
| PIQA (acc_norm) | 0,53 | 0,54 | 0,50 |
| HellaSwag (acc_norm) | 0,27 | 0,27 | 0,25 |
| ARC-Easy (acc_norm) | 0,31 | 0,30 | 0,28 |
| ARC-Challenge (acc_norm) | 0,21 | 0,20 | 0,23 |

Todas las puntuaciones se sitúan cerca de las líneas base aleatorias o de la clase mayoritaria, algo esperado en este rango de parámetros. PIQA es la señal más fuerte, coherente con lo observado habitualmente en modelos sub-1M, ya que requiere menos profundidad de razonamiento. Supra2-Nano rinde de forma comparable a Supra-Mini-v6 con un 20 % menos de parámetros y supera a Supra-Mini-v3 en tres de las cuatro tareas.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 2 MB para los pesos en bfloat16 (799.776 parámetros), más el coste de activaciones y caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU NVIDIA (T4, RTX 4090, A100, H100), además de CPU. El entrenamiento original se hizo en 2 T4 de Kaggle.
- Cabe en cualquier GPU de consumo e incluso en CPU; también es viable en dispositivos con restricciones de memoria muy severas.
- Opciones de despliegue: la model card proporciona un ejemplo con `transformers` (`AutoModelForCausalLM` en `bfloat16`) y `LlamaTokenizerFast`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un checkpoint safetensors de arquitectura Qwen3 podría requerir conversión previa (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de carga: el ejemplo de la model card descarga el repositorio con `snapshot_download`, corrige `extra_special_tokens` en `tokenizer_config.json` si es una lista y elimina `token_type_ids` de las entradas antes de generar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PIQA | HellaSwag | ARC-Easy | ARC-Challenge | Licencia |
|---|---|---|---|---|---|---|---|
| Supra2-Nano | 0,8M | no disponible | 0,53 | 0,27 | 0,31 | 0,21 | Apache 2.0 |
| Supra-Mini-v6 | 1M | no disponible | 0,54 | 0,27 | 0,30 | 0,20 | no disponible |
| Supra-Mini-v3 | 0,5M | no disponible | 0,50 | 0,25 | 0,28 | 0,23 | no disponible |

Alternativas externas de la misma categoría (modelos sub-1M o de muy pocos millones de parámetros) no están documentadas en la información disponible; el propio laboratorio indica que las puntuaciones de los tres modelos están cerca de las líneas base aleatorias.

## Limitaciones y advertencias
- 800K parámetros está muy por debajo del umbral en el que un transformer produce texto fluido; las salidas serán con frecuencia repetitivas, agramaticales o incoherentes.
- Vocabulario de 4.096 tokens: aumenta la fragmentación fuera de vocabulario en palabras raras y en textos que no sean inglés.
- Solo inglés; el rendimiento en castellano u otros idiomas no está soportado y previsiblemente será pobre.
- Entrenamiento de una sola época sobre 1B de tokens y sin conjunto de validación reservado más allá de la evaluación en benchmarks.
- Sin ajuste por instrucciones ni alineación: es un modelo base, no un asistente conversacional, pese a la etiqueta `conversational` del Hub.
- Sesgos conocidos: no documentados por el autor; al derivar de FineWeb-Edu y Cosmopedia-v2 hereda los sesgos de esos corpus, no evaluados.
- Riesgo de alucinación: alto y difícil de medir porque el modelo no genera texto factual coherente a esta escala.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor indica explícitamente que no está destinado a producción ni a aplicaciones que requieran generación de texto fiable.
- Longitud de contexto no documentada: no se recomienda asumir ventanas largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el modelo se distribuye bajo el repositorio SLM-Records y la model card referencia `SupraLabs/Supra2-Nano` como nombre para `from_pretrained`, lo que puede requerir ajustar el identificador.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra2-Nano
- Organización SupraLabs en Hugging Face: https://huggingface.co/SupraLabs
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia-v2 (subconjunto): https://huggingface.co/datasets/semran1/cosmopedia-v2-subset
- Arquitectura Qwen3 (referencia): https://huggingface.co/Qwen
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/68df176c403a7bf9e8ae85a8/dpPsyU4A_nMql2tSmuvD-.png
- Imagen de benchmarks: https://cdn-uploads.huggingface.co/production/uploads/697f2832c2c5e4daa93cece7/cBxISzV_Th0FPbNf-WEC-.png
