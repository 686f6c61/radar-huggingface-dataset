# SLM-Records/BananaMind__MiniBananaMind-v3-9M

## Resumen

MiniBananaMind-v3-9M es un modelo de lenguaje causal de 8.884.992 parámetros entrenado desde cero por el usuario SLM-Records (etiquetado en el Hub bajo el espacio de nombres SLM-Records/BananaMind) sobre los conjuntos FineWeb-Edu y FineMath. Se trata de un modelo base, no de un asistente ajustado por instrucciones, pensado para investigación sobre modelos de lenguaje de escala reducida y para experimentación con arquitecturas y tokenizadores personalizados.

Su rasgo diferencial es un tokenizador BPE a nivel de byte de 8.192 tokens con tokenización "digit-aware": los dígitos 0-9 se mantienen como tokens separados (IDs 9 a 18), de modo que los números no se colapsan en tokens numéricos grandes. La arquitectura es un decodificador estilo Llama de 9 capas con tamaño oculto 256, 8 cabezas de atención y solo 2 cabezas KV, con una ventana de contexto limitada a 1.024 tokens.

Es relevante ahora porque documenta un pipeline completo reproducible (tokenizador, mezcla de datos con 30% de texto matemático, hiperparámetros e infraestructura de entrenamiento en una única GPU RTX 5070 Ti) y porque su licencia Apache 2.0 permite reutilización y estudio sin restricciones comerciales, algo poco habitual en modelos pequeños de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador causal estilo Llama, personalizado (9 capas, hidden size 256, intermediate size 768, 8 cabezas de atencion, 2 cabezas KV) |
| Parametros totales | 8.884.992 (aproximadamente 8,9 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (solo se documenta entrenamiento en BF16); el repositorio incluye safetensors en BF16, sin versiones GGUF publicadas |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 8.192 tokens (BPE byte-level con tokenizacion digit-aware) |
| Embeddings | Atados (input/output tied) |
| Precisión de entrenamiento | BF16 |
| Checkpoint utilizado | "latest mixed checkpoint" |

## Arquitectura y entrenamiento

La arquitectura es un transformer decodificador causal de inspiración Llama con 9 capas, dimensión oculta de 256, dimensión intermedia de 768, 8 cabezas de atención y 2 cabezas KV, lo que sugiere atención por grupos (GQA) con una relación de 4 cabezas de consulta por cada cabeza de clave/valor. La vocabulario de 8.192 tokens es un BPE a nivel de byte entrenado específicamente con dígitos aislados (IDs 9-18), un diseño orientado a no fragmentar ni agrupar cifras durante la tokenización, relevante en textos matemáticos. Los embeddings de entrada y salida están atados. El código de la arquitectura es personalizado, por lo que la carga requiere `trust_remote_code=True`.

El entrenamiento se realizó desde cero sobre dos datasets: FineWeb-Edu (muestra `sample-10BT`), re-tokenizado con el tokenizador digit-aware, con 12.047.375.481 tokens disponibles, y FineMath (`finemath-4plus`), re-tokenizado igualmente, con 1.500.000.000 tokens. La mezcla de muestreo fue del 70% para FineWeb-Edu y el 30% para FineMath. Los hiperparámetros documentados son: secuencia de 1.024 tokens, batch size 72 con acumulación de gradientes 16 (1.179.648 tokens por paso de optimizador), 11.471 pasos, aproximadamente 13.531.742.208 tokens vistos, learning rate máximo 5e-4, mínimo 5e-5, 500 pasos de warmup y weight decay 0,1. El hardware fue una única NVIDIA RTX 5070 Ti. No se documenta ninguna fase de RLHF, DPO ni ajuste por instrucciones, ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de texto en inglés en modalidad de continuación de prompt (modelo base, sin formato instruct).
- Continuación de texto educativo: la mezcla de entrenamiento prioriza texto web educativo procedente de FineWeb-Edu.
- Procesamiento de texto con componente matemático: el 30% de la mezcla proviene de FineMath y el tokenizador aísla cada dígito, lo que favorece la manipulación de cifras a nivel de token.
- Tokenización numérica granular: dígitos 0-9 como tokens individuales (IDs 9-18), por ejemplo "18" se tokeniza como [9, 16] y "227" como [10, 10, 15].
- Modo de generación determinista (greedy, `do_sample=False`) y muestreo con temperatura 0,6 y top_p 0,9, ambos con `repetition_penalty=1.1`.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking" (no se mencionan etiquetas think en la model card).
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Experimentación académica con modelos de menos de 10 M de parámetros: sirve como línea base reproducible para comparar curvas de pérdida, tokenizadores y mezclas de datos en un presupuesto de una sola GPU consumer.
- Investigación sobre tokenización numérica: permite medir el efecto de un vocabulario digit-aware frente a tokenizadores BPE estándar en tareas aritméticas y de formato numérico, aislando la variable del tokenizador con un modelo de tamaño controlado.
- Generación de continuaciones de texto educativo en inglés: el modelo puede completar fragmentos de texto divulgativo o académico simple, adecuado para prototipos de sistemas de autocompletado de bajo coste con prompts cortos y `max_new_tokens` de 64 a 128.
- Validación de pipelines de despliegue: por su tamaño (unos 18 MB en BF16), es útil para probar integraciones con Transformers, servidores de inferencia y flujos de CI que necesitan un modelo mínimo con `trust_remote_code=True`.
- Docencia y formación en entrenamiento de LLM: el detalle completo de hiperparámetros, presupuesto de tokens y hardware permite replicar el entrenamiento de principio a fin como ejercicio práctico.
- Pruebas de tokenización y preprocesado en aplicaciones con carga numérica: válido para verificar cómo se comportan los pipelines propios ante entradas con cifras, usando el propio tokenizador del modelo como referencia.
- Evaluación comparativa de coste/rendimiento en inferencia: sirve como modelo de referencia de latencia mínima en CPU o GPU integrada para estudios de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas formales de evaluación para este checkpoint no están incluidas todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 MB en BF16 para los pesos; con el contexto de 1.024 tokens y la caché KV (2 cabezas KV por capa, 9 capas) el consumo total se mantiene en el orden de decenas o pocos cientos de MB, muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con soporte de BF16 o FP16 funciona; el entrenamiento se realizó en una NVIDIA RTX 5070 Ti, por lo que GPUs de gama consumer como RTX 3060, 4070 o 4090 son sobradas para inferencia.
- Cabe holgadamente en GPU consumer e incluso en CPU (la inferencia en CPU es viable dado el tamaño; no se publican cifras de latencia).
- Opciones de despliegue: la model card solo documenta el uso con la librería Transformers (`AutoTokenizer` y `AutoModelForCausalLM`) con `trust_remote_code=True`, junto con safetensors y torch. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI; llama.cpp, Ollama o GGUF requerirían una conversión propia de la arquitectura personalizada al no publicarse pesos en ese formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniBananaMind-v3-9M | 8,9 M | 1.024 | 8.192 (digit-aware) | Apache 2.0 | Safetensors en el Hub, requiere `trust_remote_code=True` |
| Modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de listado de alternativas equivalentes en la informacion proporcionada, por lo que no se han incluido resultados comparativos.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene formatos conversacionales sin ajuste posterior.
- Capacidad muy limitada por escala: con 8,9 M de parámetros y un contexto de 1.024 tokens, la coherencia de las generaciones es baja más allá de continuaciones cortas (la propia model card recomienda entre 64 y 128 tokens nuevos).
- Riesgo de alucinación elevado: un modelo entrenado con aproximadamente 13.500 millones de tokens en formato de modelado causal sin fase de alineación tiende a producir afirmaciones no verificables y repeticiones.
- Idioma: solo inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente, también por la ausencia de multilingüismo en los datasets.
- Contexto reducido: 1.024 tokens hacen inviable el procesamiento de documentos largos o conversaciones multi-turno extensas.
- Sesgos: los datos de FineWeb-Edu y FineMath pueden arrastrar sesgos de contenido web y matemático; no se documenta ninguna mitigación.
- Licencia Apache 2.0: permisiva y sin restricciones para uso comercial, siempre que se conserve la atribución y el aviso de licencia; el repositorio no publica pesos cuantizados ni código de inferencia alternativo.
- Advertencia técnica de seguridad: la carga exige `trust_remote_code=True`, lo que implica ejecutar código Python incluido en el repositorio; conviene auditar los archivos de definición de la arquitectura antes de usarlo en producción.
- El identificador de la model card (`BananaMind/MiniBananaMind-v3-9M`) difiere del ID del Hub (`SLM-Records/BananaMind__MiniBananaMind-v3-9M`), un detalle a tener en cuenta al cargar el modelo en scripts.
- No se ha publicado ninguna evaluación formal, por lo que no hay garantías cuantitativas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__MiniBananaMind-v3-9M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Papers, blogs, repositorios de código y demos adicionales: no disponible en la informacion proporcionada.
