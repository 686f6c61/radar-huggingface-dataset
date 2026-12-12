# Thox-ai/ThoxEdge-4B

## Resumen

ThoxEdge-4B es un paquete de configuracion publicado por Thox-ai sobre los pesos del modelo Qwen3-4B de Alibaba Qwen. No se trata de un modelo entrenado por THOX: el repositorio contiene unicamente el Modelfile de Ollama, un manifiesto de release y un Knowledge Pack (8 entradas verificadas en JSONL), mientras que los pesos reales se descargan del modelo base fijado por digest. THOX declara explicitamente que no ha entrenado estos pesos.

El modelo resuelve el problema de desplegar un asistente local-first en equipos de gama consumer, con un perfil de sistema preconfigurado y respuestas ancladas a un conjunto de conocimiento cerrado. Su propuesta de valor es la reproducibilidad (base fijada por hash, perfil versionado) y la ejecucion offline mediante Ollama, no una mejora de capacidades respecto al Qwen3-4B original.

Con 4.000 millones de parametros y una huella de 3,89 GB en RAM durante la inferencia en CPU, esta pensado para portatiles sin GPU dedicada. El contexto de evaluacion declarado es de 8.192 tokens. La relevancia actual es limitada: se publica como listado de configuracion dentro de la familia de dispositivos THOX, sin benchmarks propios ni datos de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; no se detalla en la model card) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de evaluacion declarado); contexto nativo del base no especificado en la card |
| Tipos de cuantizacion | Build de Ollama de 2,50 GB (tag por defecto), clase Q4; no se detallan otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada del base; elementos propios de THOX: perfil de sistema, knowledge pack y empaquetado) |
| Formato de pesos | Modelfile de Ollama; pesos descargados del base fijado (digest 359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7) |

## Arquitectura y entrenamiento

No hay entrenamiento por parte de THOX. El modelo es una configuracion sobre Qwen/Qwen3-4B, obtenido mediante el tag `qwen3:4b` de Ollama y fijado en el manifiesto por digest SHA-256. La personalizacion consiste en el perfil de sistema incluido en el Modelfile y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con 8 entradas publicas verificadas para respuestas con recuperacion (retrieval-grounded).

La model card no documenta la arquitectura interna del base (tipo de atencion, composicion del dataset de preentrenamiento, tokens vistos, uso de RLHF o DPO) ni innovaciones tecnicas propias. El repositorio incluye tres ficheros: `Modelfile` (745 B), `manifest.json` (384 B) y `thox-knowledge-v0.1.jsonl` (4.652 B), todos con hash SHA-256 publicado.

## Capacidades

- Generacion de texto en ingles, con respuestas largas y cortas.
- Respuestas ancladas al Knowledge Pack v0.1 cuando se le suministra el pasaje correspondiente (8/8 temas respondidos con los hechos del pack en la evaluacion del autor).
- Rechazo de premisas fabricadas: en la prueba de "trampa de topologia fabricada" el modelo declino confirmar la topologia inexistente.
- Respuestas de enrutamiento etiquetadas como recomendacion (local primero, nube solo con consentimiento explicito), sin presentarlas como estado en vivo.
- Ejecucion local y offline mediante Ollama, sin dependencia de red.
- Descubrimiento MeshStack y ejecucion autorizada solo si se usa el runtime opcional de THOX; los pesos por si solos no proporcionan enrutamiento ni acceso a la malla.
- No se declaran capacidades de vision, audio, tool calling nativo, modo thinking ni razonamiento multi-paso mas alla de lo que aporte el base.

## Casos de uso

- Asistente local en portatil sin GPU: el build de 2,50 GB y la huella de 3,89 GB en RAM permiten ejecutarlo en equipos de 8 GB clase consumer mediante `ollama run Thox-ai/thoxedge-4b`, sin conexion a internet.
- Atencion de consultas sobre un dominio cerrado: con el Knowledge Pack v0.1 suministrado como contexto, el modelo responde con los hechos del pack y evita inventar especificaciones de THOX cuando no hay contexto, segun la evaluacion declarada.
- Despliegue reproducible en flotas: la base queda fijada por digest y el perfil por version, lo que permite reconstruir exactamente la misma configuracion en distintos equipos con `ollama create`.
- Prototipado de asistentes con requisitos de soberania de datos: al ejecutarse en local y offline, el texto no sale del dispositivo, adecuado para entornos con restricciones de confidencialidad.
- Evaluacion de pipelines de retrieval: el Knowledge Pack en JSONL y la prueba de grounding 8/8 sirven como banco de pruebas minimo para validar un flujo de recuperacion antes de escalar a un modelo mayor.
- Base para experimentos de empaquetado: util para equipos que quieran estudiar como se compone un Modelfile con perfil de sistema y manifiesto versionado antes de aplicar el mismo patron a otros modelos.
- Filtro de seguridad en respuestas: la prueba de topologia fabricada muestra un comportamiento de rechazo ante premisas falsas, aplicable a asistentes que deban declinar confirmaciones no verificadas.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion de texto largo | 15,19 tok/s | CPU x86_64, 4 vCPU / 8 GB, contexto 8.192, banco de 1.024 tokens, 2026-11-01 |
| Respuestas cortas | 14,9–16,0 tok/s | mismo host, conjunto de smoke tests |
| Huella de memoria | 3,89 GB RAM (0 GB VRAM) | ejecucion en CPU |
| Smoke tests de fabrica | 3/3 respondidos de forma coherente y segun perfil | mismo host |
| Grounding del Knowledge Pack v0.1 | 8/8 temas con los hechos del pack | pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | rechazada | mismo host |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuracion medida (ejecucion en CPU); el build de Ollama ocupa 2,50 GB en disco.
- RAM: 3,89 GB en carga sobre un host de 8 GB clase consumer; se recomienda al menos 8 GB para margen.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU. Cualquier GPU consumer con 4 GB o mas de VRAM podria alojar el build Q4, aunque no hay mediciones publicadas en GPU.
- Cabe en GPU consumer: si, por tamano (build de 2,50 GB), aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: Ollama (via publicada y build propio desde el repositorio); no se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 15,19 tok/s en generacion larga y 14,9–16,0 tok/s en respuestas cortas, medidos en CPU x86_64 de 4 vCPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxEdge-4B | 4B | 8.192 (evaluacion) | 15,19 tok/s en CPU; grounding 8/8 en pack propio | Apache-2.0 | Ollama y Hugging Face (empaquetado) |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face |
| ThoxEdge-0.8B | 0,8B | no disponible | no disponible | no disponible | familia THOX (modelo entrenado, segun la card) |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada. Respecto al base Qwen3-4B, la diferencia es de empaquetado y perfil, no de pesos.

## Limitaciones y advertencias

- Modelo de 4B: razonamiento y recall materialmente limitados; el propio autor recomienda tratar sus respuestas en consecuencia.
- El conocimiento esta limitado al pack suministrado y a la recuperacion; sin contexto debe decir que no lo sabe en lugar de inventar especificaciones de THOX.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- Las acciones externas requieren autorizacion del runtime; los pesos por si solos no dan enrutamiento ni acceso a la malla.
- Solo declara ingles como idioma soportado.
- No es el modelo insignia entrenado ThoxEdge-0.8B y no comparte pesos con el mas alla de la familia Qwen upstream.
- Licencia Apache-2.0 heredada: obligacion de conservar el aviso de Apache; los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen su propia titularidad.
- Riesgo de alucinacion presente como en cualquier modelo de 4B; la puntuacion de grounding 8/8 corresponde a una evaluacion con pasaje suministrado, no a uso sin contexto.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: sin validacion independiente de la comunidad.
- El repositorio no contiene pesos: quien lo descargue debe obtener el base mediante Ollama segun el digest fijado.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-4B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxedge-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Familia THOX (imagen referenciada en la card): https://huggingface.co/Thox-ai/ThoxWave-8B
