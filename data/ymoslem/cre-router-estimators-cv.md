# ymoslem/cre-router-estimators-cv

## Resumen

CRE-Router estimators es un conjunto de clasificadores de calidad publicados por Yasmin Moslem y colaboradores como artefacto del sistema *Cluster, Route, Escalate* (CRE), un enrutador y cascada de LLM disenado para hardware autoalojado. Cada estimador es un fine-tuning de ModernBERT-base que recibe una pregunta junto con la respuesta de un modelo concreto y devuelve la probabilidad de que esa respuesta sea correcta. El enrutador escala la consulta al modelo fuerte solo cuando esa probabilidad no supera 0,5.

El repositorio no contiene un unico modelo, sino 16 checkpoints independientes, cada uno entrenado sobre las respuestas de un modelo especifico (VibeThinker-1.5B, Gemma4-26B, Gemma4-E2B, Gemma4-E4B, Qwen3-4B-Instruct) a los conjuntos de entrenamiento de tres benchmarks (AIME, TeleMath y TeleQnA). La relevancia practica esta en que permite implementar cascadas de inferencia con ahorro de latencia y coste: las consultas faciles se resuelven con el modelo pequeno y solo las dudosas pasan al grande.

Arquitectura transformer encoder (ModernBERT-base), contexto de hasta 4096 tokens en los estimadores de AIME y TeleMath y 512 en los de TeleQnA, licencia MIT y pesos en safetensors. El repositorio ocupa 9,6 GB por acumular los 16 checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (hereda el tamano de ModernBERT-base; el autor no lo declara) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (AIME y TeleMath); 512 tokens (TeleQnA) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (probabilidad de respuesta correcta) |
| Modelo base | answerdotai/ModernBERT-base |
| Numero de checkpoints | 16 subcarpetas independientes |
| Tamano del repositorio | 9,6 GB |

## Arquitectura y entrenamiento

Cada estimador es un ModernBERT-base adaptado a clasificacion binaria mediante `AutoModelForSequenceClassification`. La entrada combina la pregunta, la respuesta candidata y la longitud de la respuesta en tokens, formateada por la funcion `format_qe_input` del paquete `cre_router.qe`; la clase `QEClassifier` encapsula el paso completo. El modelo base es un encoder transformer con atencion eficiente y soporte de secuencias largas, lo que permite procesar respuestas de razonamiento extensas dentro de los 4096 tokens de entrada.

El entrenamiento se realizo por separado para cada combinacion de benchmark y modelo evaluado. Se uso tasa de aprendizaje 2e-5, hasta 10 epocas y tamano de lote 64 con acumulacion de gradiente 4, sobre 1 o 2 GPU A100 segun la configuracion. La seleccion del numero de epocas se hizo mediante validacion cruzada de 5 particiones agrupadas por pregunta con semilla 42, y el modelo final se reentreno sobre todas las respuestas de entrenamiento. Cada carpeta incluye el checkpoint, su tokenizer, `cv.json` con los ajustes de validacion cruzada y la epoca elegida, y `oof.jsonl` con las puntuaciones out-of-fold. No se documenta en la informacion disponible el volumen total de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a un clasificador de este tipo.

## Capacidades

- Estimacion de calidad: devuelve la probabilidad de que una respuesta generada por un modelo concreto sea correcta.
- Enrutamiento y cascada: integrado en CRE-Router para decidir si una consulta se resuelve con el modelo pequeno o se escala al fuerte segun un umbral de 0,5.
- Clasificacion de texto binaria sobre pares pregunta-respuesta con contexto largo (hasta 4096 tokens).
- Procesamiento de respuestas de razonamiento extensas, incluyendo las generadas con modo de razonamiento activado (variantes `think`).
- Especializacion por modelo evaluado: cada checkpoint esta calibrado para las respuestas de un modelo concreto, no es un estimador generico.
- Dominios cubiertos: matematicas de competicion (AIME) y telecomunicaciones (TeleMath, TeleQnA).
- Solo ingles.
- No soporta tool calling, generacion de texto, vision ni audio; es exclusivamente un clasificador.

## Casos de uso

- Cascada de inferencia en produccion: desplegar un modelo pequeno (por ejemplo Gemma4-E2B) como primera linea y usar el estimador `tm1x_e2b` para decidir si la respuesta se acepta o se escala a Gemma4-26B, reduciendo latencia media en consultas faciles.
- Enrutamiento con presupuesto de latencia: en un servicio autoalojado con GPUs limitadas, usar las probabilidades del estimador como senal para cumplir objetivos de tiempo de respuesta sin degradar la precision.
- Evaluacion automatica de respuestas: emplear el checkpoint correspondiente para puntuar la calidad de las salidas de un modelo en dominios matematicos o de telecomunicaciones sin intervencion humana.
- Filtrado de datos sinteticos: descartar respuestas de baja probabilidad de correccion antes de incorporarlas a un conjunto de entrenamiento o a un pipeline de destilacion.
- Control de calidad en asistentes tecnicos: en un asistente de soporte de telecomunicaciones, usar `tq1x_q4bi` para marcar respuestas de Qwen3-4B-Instruct que conviene revisar o escalar.
- Investigacion en routing de LLM: reproducir los experimentos del paper CRE con los mismos estimadores y las puntuaciones publicadas en `ymoslem/cre-decision-scores`.
- Monitorizacion de deriva: comparar la distribucion de probabilidades del estimador sobre trafico real para detectar cuando el modelo pequeno empieza a fallar mas de lo esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las puntuaciones de decision sobre respuestas de test en el dataset `ymoslem/cre-decision-scores` y al paper arXiv:2606.27457 para los resultados de enrutamiento, pero no incluye cifras de MMLU, HumanEval, GSM8K ni metricas de clasificacion (AUROC, precision, recall) en el propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al derivar de ModernBERT-base (encoder de aproximadamente 150 millones de parametros), cada checkpoint individual cabe holgadamente en una GPU consumer, pero el autor no publica cifras.
- GPU de entrenamiento documentadas: 1 o 2 A100 por estimador, segun la configuracion.
- GPU recomendadas para inferencia: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para un checkpoint individual; para servir varios estimadores en paralelo conviene una GPU con mas memoria.
- Cabe en GPU consumer: si, para un checkpoint individual; el repositorio completo de 9,6 GB requiere planificacion de almacenamiento.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification` y `subfolder` para cargar cada checkpoint; el paquete `cre-router` envuelve el paso en `cre_router.qe.QEClassifier`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|---|
| CRE-Router estimators (este) | Encoder clasificador | no disponible (base ModernBERT-base) | 4096 / 512 | Estimar calidad de respuestas para routing | MIT |
| ModernBERT-base | Encoder | no disponible en la informacion | no disponible | Modelo base generalista | no disponible |
| RouteLLM (enrutadores) | Diversos | no disponible | no disponible | Enrutamiento entre modelos fuerte y debil | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La diferencia principal de CRE-Router frente a enrutadores genericos es que sus estimadores estan especializados por modelo evaluado y por benchmark, y que el sistema esta pensado para hardware autoalojado con objetivos de latencia.

## Limitaciones y advertencias

- Cada checkpoint solo es valido para las respuestas del modelo concreto con el que fue entrenado; usarlo con otro modelo invalida la calibracion.
- Cobertura de dominios limitada: matematicas de competicion (AIME) y telecomunicaciones (TeleMath, TeleQnA); no hay evidencia de generalizacion a otros dominios.
- Solo ingles; no se documenta soporte multilingue.
- Riesgo de falsos positivos y negativos en la estimacion: aceptar una respuesta incorrecta o escalar innecesariamente una correcta; el umbral de 0,5 es fijo en el diseno del sistema y no se documenta su sensibilidad.
- Los benchmarks son pequenos y especializados, por lo que las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento.
- No se publican metricas de calibracion ni de rendimiento de clasificacion en el repositorio.
- El repositorio acumula 16 checkpoints (9,6 GB); desplegar solo el subdirectorio necesario para evitar cargas innecesarias.
- Licencia MIT permite uso comercial, pero el modelo base ModernBERT-base tiene su propia licencia que conviene verificar antes de un despliegue en produccion.
- No apto para generacion de texto, tool calling ni tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ymoslem/cre-router-estimators-cv
- Dataset de puntuaciones de decision: https://huggingface.co/datasets/ymoslem/cre-decision-scores
- Repositorio GitHub de CRE-Router: https://github.com/ymoslem/CRE-Router
- Paper (arXiv): https://arxiv.org/abs/2606.27457
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
