# Yahya308/Mini-Intelligence

## Resumen

Mini Intelligence v2 es un modelo enrutador de consultas (query router) de pequeno tamano desarrollado por Yahya308 en el marco de un trabajo de fin de master sobre enrutamiento de LLM. Dada una consulta en ingles, estima para cada uno de 20 modelos de lenguaje abiertos de aproximadamente 7-9B parametros la probabilidad de responderla correctamente, selecciona el candidato con mayor estimacion y devuelve las 20 puntuaciones para que el sistema llamante derive la consulta al modelo elegido.

Tecnicamente es un fine-tune completo del encoder ingles Laya (ModernBERT-large, 28 capas, unos 395M parametros) al que se anade una cabeza de prediccion de 20 salidas. No genera texto: es un modelo de clasificacion multietiqueta que actua como capa de decision en pipelines multi-modelo, permitiendo ahorrar coste y latencia al no enviar cada consulta al modelo mas grande disponible.

La version 2.0.0 sustituye el adaptador LoRA de la v1 por un ajuste completo de todos los parametros del encoder y se distribuye como checkpoint ModernBERT estandar, eliminando la dependencia del paquete `laya` y funcionando solo con transformers. Es relevante para equipos que construyen sistemas de enrutamiento LLM y necesitan un componente ligero, verificable y ejecutable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer bidireccional) con cabeza de clasificacion MLP |
| Parametros totales | 394.781.696 (encoder 394.781.696; cabeza 135.828) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 425 tokens de entrada (CLS + hasta 423 tokens de consulta + SEP); consultas largas se representan por sus primeros 211 y ultimos 212 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el paquete soporta bfloat16 en CUDA) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (encoder float32, 1,58 GB) + head.safetensors |
| Modelo base | convaiinnovations/laya (revision e333cb7c823cd1787276228260f56d02fbf5180b) |
| Pipeline | text-classification |
| Tamano del repositorio | 1,6 GB |
| Dimension oculta | 1024 |
| Numero de salidas | 20 (una por modelo candidato) |
| Funcion de activacion de salida | sigmoid (probabilidad independiente por candidato) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder ModernBERT-large de Laya (28 capas, representacion CLS de 1024 dimensiones tras la normalizacion final) y le anade una cabeza secuencial compuesta por LayerNorm, una capa lineal de 1024 a 128, GELU, dropout de 0,1 y una capa lineal de 128 a 20, seguida de sigmoid. La entrada es unicamente el texto de la consulta: el token de mascara del tokenizer se sustituye por un espacio, se antepone CLS y se anade SEP, truncando las consultas largas a una vista de cabeza y cola (211 + 212 tokens).

El entrenamiento se realizo sobre resultados registrados por LLMRouterBench, un benchmark de enrutamiento de LLM, con el objetivo de predecir el exito de cada uno de los 20 modelos candidatos. La v2.0.0 es un fine-tune completo de todos los parametros del encoder, incluidas las embeddings (394.917.524 parametros aprendidos frente a 165.012 en la v1, que usaba LoRA de rango 8 sobre una unica matriz). No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO; al tratarse de una tarea de clasificacion supervisada con etiquetas de exito/fallo, lo esperable es entrenamiento supervisado con perdida de entropia cruzada binaria por candidato.

La innovacion principal es el propio planteamiento: un router de 395M parametros que estima el rendimiento de modelos 20 veces mayores, con politicas de seleccion `raw` (mayor probabilidad predicha) y `gated` (fallback a Qwen3-8B salvo que el candidato supere un margen, fijado en 0,0 para este checkpoint). El paquete oficial verifica el SHA-256 de cada fichero descargado antes de cargarlo.

## Capacidades

- Clasificacion multietiqueta: devuelve 20 probabilidades independientes de exito, una por modelo candidato.
- Enrutamiento de consultas: selecciona el modelo con mayor probabilidad estimada de respuesta correcta.
- Puntuacion de confianza por candidato, util para politicas de fallback y umbrales.
- Inferencia en CPU o GPU, en float32 por defecto y bfloat16 opcional en CUDA.
- Integracion directa con transformers como `ModernBertModel` estandar, sin dependencias propietarias.
- Verificacion de integridad criptografica de los pesos mediante SHA-256.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un componente de decision.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutamiento coste-eficiente en produccion: ante cada consulta de usuario, el router estima que modelo de 7-9B la resolvera correctamente y evita invocar modelos mayores cuando uno pequeno basta, reduciendo coste por token y latencia.
- Pasarela multi-modelo (LLM gateway): integrado como primer paso en un proxy de inferencia, decide a que backend derivar la peticion entre los 20 candidatos, con las 20 puntuaciones disponibles para auditoria y logging.
- Enrutamiento por dificultad de la tarea: consultas de codigo, matematicas o razonamiento pueden dirigirse a los modelos con mayor probabilidad predicha para esa categoria, aprovechando que el router aprende patrones de exito por tipo de consulta.
- Control de calidad con fallback: usando la politica `gated`, el sistema puede recurrir a un modelo de referencia cuando la confianza del candidato no supera un umbral, limitando el riesgo de respuestas incorrectas.
- Investigacion en enrutamiento de LLM: sirve como baseline reproducible para experimentos de model routing, con pesos completos, configuracion y herramientas de verificacion publicadas.
- Despliegue en entornos sin GPU: al ejecutarse en float32 sobre CPU con 395M parametros, puede incorporarse a servicios modestos o a entornos de borde donde no hay acelerador disponible.
- Filtrado previo en pipelines de evaluacion: clasificar consultas por modelo recomendado antes de lanzar baterias de pruebas o comparativas entre modelos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas internas del propio router, no benchmarks de conocimiento general:

| Metrica | v1.0.0 | v2.0.0 |
|---|---|---|
| Media sobre las 5 particiones oficiales, Sample-Avg | 70,10 % | 70,78 % |
| Media sobre las 5 particiones oficiales, Dataset-Avg | 71,35 % | 72,40 % |
| ARC-Challenge (held out, checkpoint publicado) | 93,69 % | 94,03 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un generador de texto y esas metricas no aplican directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en float32 (pesos del encoder) mas overhead de activaciones; en bfloat16 en CUDA, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090 y tambien en GPUs de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante); tambien en CPU.
- Opciones de despliegue: paquete oficial `mini-intelligence` (pip), transformers con `ModernBertModel` y `attn_implementation="sdpa"`, y text-embeddings-inference segun los tags del repositorio. No se mencionan vLLM, llama.cpp ni Ollama, y al no ser un modelo generativo no son la via natural de despliegue.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder de 395M parametros sobre entradas de como maximo 425 tokens, la inferencia es de un unico paso hacia adelante, sin decodificacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini Intelligence v2 | 394,8M | 425 tokens | Enrutamiento entre 20 LLM | Apache 2.0 | Hugging Face + GitHub |
| Mini Intelligence v1 | 165.012 aprendidos (LoRA) + base Laya | 425 tokens | Enrutamiento entre 20 LLM | Apache 2.0 | Tag v1.0.0 en GitHub |
| Laya (base) | ~395M | no disponible en la informacion | Encoder ingles de proposito general | no disponible en la informacion | Hugging Face (convaiinnovations/laya) |
| Routers generativos tipo RouteLLM | no disponible | no disponible | Enrutamiento coste/calidad | no disponible | no disponible |

La comparacion con alternativas de la misma categoria (routers de LLM) no puede completarse con datos verificables en la informacion proporcionada; los enrutadores basados en clasificadores binarios coste/calidad no son equivalentes funcionalmente, ya que Mini Intelligence estima exito por modelo concreto en un pool de 20.

## Limitaciones y advertencias

- Solo ingles: el modelo base es un encoder ingles y el entrenamiento se realizo sobre consultas en ingles; el rendimiento en otros idiomas no esta garantizado.
- Dependencia del pool de candidatos: las 20 salidas corresponden a un conjunto fijo de modelos de 7-9B; si el pool cambia, el modelo deja de ser valido y requiere reentrenamiento.
- Ventana de contexto corta (425 tokens): las consultas largas se truncan a cabeza y cola, perdiendo el contenido intermedio.
- Riesgo de calibracion: las probabilidades son estimaciones aprendidas de resultados de benchmark y pueden no transferirse a dominios o distribuciones de consulta distintos de los de entrenamiento.
- No genera texto: no puede usarse como modelo de chat ni de razonamiento; es unicamente un componente de decision.
- La politica `gated` de este checkpoint tiene margen 0,0, por lo que equivale a `raw` y no aporta proteccion adicional frente a selecciones erroneas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los 20 modelos candidatos, que son independientes de la del router.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al entrenarse sobre resultados de benchmark, puede heredar sesgos de cobertura de esos datos.
- Madurez: 68 descargas y 2 likes en el momento de la consulta, con un unico autor y procedencia academica; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yahya308/Mini-Intelligence
- Repositorio GitHub (codigo, CLI y herramientas de verificacion): https://github.com/yahya308/Mini-Intelligence
- Tag v2.0.0 del repositorio: https://github.com/yahya308/Mini-Intelligence/tree/v2.0.0
- Tag v1.0.0 del repositorio: https://github.com/yahya308/Mini-Intelligence/tree/v1.0.0
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- LLMRouterBench: https://github.com/ynulihao/LLMRouterBench
- Paper referenciado en los tags (arxiv:2601.07206): https://arxiv.org/abs/2601.07206
