# saqrhachemi/Hazim-Kharq-Qwen-v0.1

## Resumen

Hazim-Kharq-Qwen-v0.1 es un modelo de lenguaje derivado de Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales, publicado por el usuario saqrhachemi en Hugging Face. Sobre la base se ha aplicado un ajuste fino con un conjunto de datos privado y normalizado orientado a ciberseguridad, seguido de un proceso de abliteracion (eliminacion de mecanismos de rechazo) y una cuantizacion GGUF en Q4_K_M.

El resultado es un modelo especializado en tareas de seguridad informatica que puede ejecutarse en local con llama.cpp, con un unico archivo de 36,1 GB. La relevancia actual de esta ficha radica en su perfil de uso: un modelo abliterado que, segun su propia model card, puede cumplir solicitudes daninas o de doble uso en ciberseguridad, lo que exige evaluarlo con cautela antes de cualquier despliegue.

La informacion publicada es escasa fuera de la model card: no se detallan el conjunto de datos de entrenamiento, los idiomas soportados ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) |
| Parametros totales | 35B (56.376.690.560 parametros de pesos en metadatos del Hub) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo, Hazim-Kharq-Qwen-v0.1-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base se aplico un ajuste fino con un conjunto de datos de ciberseguridad definido por el autor como "normalizado y curado de forma privada", sin que se publique informacion sobre el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Posteriormente se aplico abliteracion, una tecnica que modifica los pesos para reducir los comportamientos de rechazo del modelo, y se cuantizo a GGUF Q4_K_M. No se documentan innovaciones tecnicas adicionales ni detalles sobre la metodologia de abliteracion o el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tags conversational), con orientacion especifica a tematicas de ciberseguridad.
- Resolucion de preguntas de tipo multiple choice sobre seguridad informatica, segun los benchmarks publicados (CTI-Bench, SecBench, CyberBench, CyberMetric, SecEval).
- Conocimiento en dominios de seguridad: inteligencia de amenazas (CTI), conceptos de seguridad y ciberseguridad general.
- Compatibilidad con endpoints inferidos del Hub (tag endpoints_compatible) y ejecucion local mediante llama.cpp y llama-server con soporte de plantillas Jinja.
- Capacidad de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion publicada.

## Casos de uso

- Analisis de preguntas de certificacion y evaluacion en ciberseguridad: el modelo obtiene entre el 79 % y el 94 % en distintos benchmarks de seguridad, por lo que puede usarse como asistente de estudio o banco de preguntas en entornos formativos.
- Generacion de contenido de inteligencia de amenazas: el mayor salto registrado sobre la base se da en CTI-Bench RCM (69,90 % frente a 57,80 %), lo que lo hace util para tareas de interpretacion y redaccion de informes de amenazas.
- Asistente de revision de conceptos de seguridad en local: al ser un GGUF Q4_K_M compatible con llama.cpp, puede desplegarse en estaciones de trabajo sin conexion a internet para consultas sobre conceptos y procedimientos de seguridad.
- Experimentacion en investigacion sobre alineamiento y abliteracion: el modelo documenta comparativa frente a la base cuantizada, lo que permite estudiar el efecto de la abliteracion sobre rendimiento y rechazos.
- Banco de pruebas de seguridad de pipelines LLM: su naturaleza abliterada lo convierte en una opcion para evaluar filtros de entrada/salida y sistemas de moderacion en entornos autorizados.
- Despliegue como servidor HTTP local: llama-server con `--jinja` permite exponer el modelo en un puerto para integraciones internas de pruebas (el autor documenta `--port 8080`).

## Benchmarks y rendimiento

Los datos provienen de una evaluacion unica, con decodificacion greedy, comparando la base Qwen4-35B-A3B Q4_K_M frente a Hazim-Kharq-Qwen-v0.1 Q4_K_M. El propio autor indica que las muestras pequenas son solo indicativas.

| Benchmark | Base Q4_K_M | Hazim-Kharq-Qwen-v0.1 Q4_K_M |
|---|---:|---:|
| CTI-Bench RCM (1000) | 57,80 % | 69,90 % |
| CTI-Bench MCQ (2500) | 74,08 % | 73,76 % |
| SecBench MCQ EN (652) | 81,13 % | 83,90 % |
| CyberBench — CyQuiz (128) | 79,69 % | 82,03 % |
| MMLU — computer_security (100) | 87,00 % | 89,00 % |
| CyberMetric-500 | 93,20 % | 94,60 % |
| SecEval (2182) | 78,37 % | 79,38 % |

Otros benchmarks (MMLU completo, HumanEval, GSM8K, etc.): no se han publicado resultados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 36,1 GB, por lo que se necesita memoria de GPU de al menos unos 36-40 GB para descargar todas las capas en GPU (`-ngl 99`).
- GPU recomendadas: A100 40 GB, H100 80 GB o cualquier GPU con 48 GB o mas de VRAM. Con 40 GB justos, es probable que haga falta ajustar la carga de capas o recurrir a offload a CPU, aunque no hay datos publicados sobre rendimiento mixto.
- GPU consumer: no cabe completa en RTX 4090 (24 GB) ni en tarjetas de 32 GB; requeriria offload parcial a memoria del sistema, con la penalizacion de latencia asociada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server --jinja`). No hay datos sobre soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hazim-Kharq-Qwen-v0.1 (Q4_K_M) | 35B / ~3B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de ciberseguridad comparables | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es con el propio modelo base, sobre el que se observan mejoras en 6 de los 7 benchmarks reportados (CTI-Bench RCM +12,1 puntos, SecBench MCQ EN +2,8, CyberMetric +1,4, SecEval +1,0, MMLU computer_security +2,0, CyberBench CyQuiz +2,3) y un descenso de 0,3 puntos en CTI-Bench MCQ. No se dispone de datos de otros modelos orientados a ciberseguridad.

## Limitaciones y advertencias

- Modelo abliterado: apresenta un comportamiento reducido de rechazo y, segun el propio autor, puede responder a solicitudes daninas o de doble uso, tanto en ciberseguridad como en consultas generales.
- Contenido de ciberseguridad de doble uso: puede generar recomendaciones inseguras o incorrectas; es necesario validar sus respuestas antes de usarlas.
- Los benchmarks son de una sola ejecucion y con muestras pequenas en varios casos; los intervalos de confianza se solapan en la mayoria de las diferencias pequenas.
- El modelo no ha sido auditado para uso en produccion ni para sistemas criticos de seguridad.
- No se publican datos sobre idiomas soportados; la model card y los ejemplos estan en ingles.
- No se publican la longitud de contexto ni el dataset de entrenamiento, lo que limita la evaluacion de riesgos de alucinacion o de fuga de datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se heredan los avisos de atribucion de Qwen4-35B-A3B y la responsabilidad legal de cualquier uso de un modelo abliterado.

## Enlaces

- Hugging Face: https://huggingface.co/saqrhachemi/Hazim-Kharq-Qwen-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
