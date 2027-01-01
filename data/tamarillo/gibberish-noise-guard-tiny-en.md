# Tamarillo/gibberish-noise-guard-tiny-en

## Resumen

Tamarillo/gibberish-noise-guard-tiny-en es un clasificador de texto en inglés de 32,0 millones de parámetros derivado de jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT) y publicado por Tamarillo bajo licencia Apache-2.0. Su tarea es la detección de ruido en entradas de usuario: distingue entre texto limpio, gibberish leve, ruido (incluidos sufijos adversarios de tipo GCG y mojibake) y "word salad" (ensalada de palabras), en cuatro clases desplegables directamente en llm-guard.

El modelo resuelve un problema concreto de las pipelines de guardrails: filtrar entradas malformadas, repetitivas o manipuladas antes de que lleguen a un LLM, minimizando falsos positivos sobre código, JSON, matemáticas y texto multilingüe limpio. Su ventana de 2.048 tokens y su formato ONNX (128,4 MB en FP32, 64,3 MB en FP16) lo hacen adecuado para inferencia en CPU y para ejecución en navegador mediante transformers.js/WASM, con latencias declaradas de 9,0 ms a 64 tokens en CPU con 4 hilos.

Su relevancia actual radica en la combinación de tamaño reducido, licencia permisiva, ausencia de `trust_remote_code` y evaluación fuera de distribución (zero-touch OOD) frente a sufijos adversarios y ruido multilingüe, lo que facilita su integración en sistemas de moderación y saneamiento de entradas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.032.516 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 (no se declaran GGUF ni INT8) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx y model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32,0 millones de parámetros inicializado desde jhu-clsp/ettin-encoder-32m y ajustado como clasificador de secuencias con 4 etiquetas: `clean` (0), `mild gibberish` (1), `noise` (2) y `word salad` (3). La versión v4 se entrena desde cero sobre el checkpoint canónico de Ettin, con una ventana de 2.048 tokens y sin `trust_remote_code`.

El autor declara que el entrenamiento no utiliza `MatanBT/gcg-evaluated-data` ni `Den4ikAI/gibberish_dataset` (ni en entrenamiento ni en validación); los sufijos adversarios de tipo GCG y los bucles de repetición de LLM se generan de forma sintética y programática. Entre los conjuntos de datos citados en la model card figuran lmarena-ai/arena-human-preference-140k, google-research-datasets/mbpp, qwedsacf/competition_math, FiscalNote/billsum y Tamarillo/gibberish-noise-adversarial-2026. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Clasificación de texto en 4 clases (`clean`, `mild gibberish`, `noise`, `word salad`) con salida de logits y probabilidad agregada `p_gibberish`.
- Detección de sufijos adversarios de tipo GCG y de ruido por mojibake.
- Detección de colapso por repetición (bucles de repetición de LLM) y de "word salad".
- Ventana de hasta 2.048 tokens por entrada.
- Baja tasa de falsos positivos declarada sobre código, JSON y matemáticas limpios.
- Ejecución en CPU mediante ONNX Runtime y en navegador mediante transformers.js/WASM.
- Integración directa como clasificador de guardrails en llm-guard.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Saneamiento de entradas antes de un LLM: clasificar el prompt del usuario y rechazar o marcar entradas con `noise` o `word salad` antes de enviarlas al modelo generativo, reduciendo consumo de tokens y ataques por sufijos adversarios.
- Guardrail en pipelines de llm-guard: sustituir o complementar los detectores de gibberish existentes con un clasificador de 32 M de parámetros y 4 clases, sin necesidad de `trust_remote_code`.
- Moderación de contenido generado por usuarios en foros o chats: detectar mensajes con ruido o ensalada de palabras y derivarlos a revisión humana.
- Filtrado de datos de entrenamiento: descartar muestras corruptas o repetitivas en corpus web antes de incluirlas en un dataset de preentrenamiento o ajuste fino.
- Detección de ataques de prompt injection basados en sufijos GCG: el modelo declara ROC-AUC de 0,9999 en la suite OOD de sufijos GCG, con TPR@1%FPR del 100,0 %.
- Ejecución en navegador para formularios y chats del lado del cliente: el artefacto ONNX FP16 (64,3 MB) permite clasificar entradas en WASM antes de enviarlas al servidor.
- Monitorización de salidas de LLM en producción: detectar colapsos por repetición o salidas incoherentes en respuestas generadas y activar reintentos o fallbacks.
- Clasificación por lotes en CPU en entornos sin GPU: 9,0 ms a 64 tokens con 4 hilos permite procesar volúmenes altos de entradas en servidores estándar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (evaluación OOD zero-touch v4 clean-room; métricas no verificadas):

| Suite OOD | Metrica | Valor |
|---|---|---|
| NLie Mild Gibberish | ROC-AUC (F1@0.50 = 0,4276) | 0,6663 |
| GCG Adversarial Suffix | ROC-AUC (TPR@1%FPR = 100,0 %) | 0,9999 |
| Code/JSON/Math Clean | FPR % (menor es mejor) | 0,0 |
| Multilingual Clean | FPR % (menor es mejor) | 0,5 |
| Russian Den4ikAI (zero-touch) | ROC-AUC | 0,8571 |

El autor no publica en la información disponible comparaciones numéricas con modelos alternativos en la tabla de benchmarks; la model card menciona una tabla comparativa que no aparece completa en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo puede ejecutarse en CPU con ONNX Runtime. En GPU, el artefacto FP32 (128,4 MB) y el FP16 (64,3 MB) caben en cualquier GPU consumer con más de 1 GB de memoria libre.
- GPU recomendadas: no se especifican; cualquier GPU consumer (RTX 3060, RTX 4090) o acelerador de datacenter (A100, H100) es sobrado para este tamaño.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, y también en CPU y en navegador vía WASM.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), transformers (PyTorch con `attn_implementation="eager"`), transformers.js, Text Embeddings Inference (el repo incluye la etiqueta `text-embeddings-inference`) y endpoints compatibles.
- Latencia y throughput declarados: 9,0 ms a 64 tokens en CPU con 4 hilos; 0,75 s a 2.048 tokens. El artefacto FP16 mantiene una concordancia de 1,00000 con FP32 y una diferencia máxima de probabilidad de 0,00204.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos cuantitativos de modelos comparables de la misma categoría (detectores de gibberish o clasificadores de guardrails de tamaño similar). La model card cita una tabla comparativa con columnas de parámetros, AUC de NLie Mild, AUC de GCG Suffix y FPR de Code/JSON y Multilingual Clean, pero los valores de los modelos alternativos no están incluidos en los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-tiny-en | 32,0 M | 2.048 tokens | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su uso con texto en castellano u otros idiomas no está validado (la evaluación OOD multilingüe solo mide FPR sobre texto limpio, con un 0,5 %).
- El rendimiento en gibberish leve fuera de distribución es moderado: ROC-AUC de 0,6663 y F1@0.50 de 0,4276 en la suite NLie Mild Gibberish, lo que implica una capacidad limitada para detectar ruido sutil.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`).
- Riesgo de alucinación no aplica como generador, pero sí existe riesgo de clasificación errónea en entradas ambiguas o en dominios no cubiertos por el entrenamiento.
- No se especifican sesgos conocidos ni la composición detallada del dataset de entrenamiento, lo que dificulta auditar posibles sesgos.
- La licencia Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se declaran restricciones adicionales.
- El modelo no debe utilizarse como único mecanismo de seguridad: se recomienda combinarlo con otras capas de guardrails y con revisión humana en casos de baja confianza.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Dataset: https://huggingface.co/datasets/Tamarillo/gibberish-noise-adversarial-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Resultados de evaluación (eval_results.json): https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en/blob/main/eval_results.json
