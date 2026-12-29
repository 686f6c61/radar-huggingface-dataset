# recargarcod1/Kitsune-0.8B-GGUF

## Resumen

Kitsune 1.3.0-0.8B es un modelo de lenguaje de 772 millones de paramentos publicado en formato GGUF por el usuario recargarcod1, derivado de la base limpia unsloth/Qwen3.5-0.8B. Se distribuye como un archivo único Q4_K_M (Kitsune-0.8B-Q4_K_M.gguf) pensado para ejecutarse con llama.cpp a través del host embebido Kitsune Power, sin binarios externos. Está orientado a uso conversacional en local y a su consumo automático desde las aplicaciones cliente de Kitsune.

El ciclo de generación es un Data Flywheel semanal: el modelo se reconstruye desde la base y se ajusta con trayectorias verificadas y sanitizadas de la comunidad (70% nuevas y 30% base curada). Según la model card, la versión 1.3.0 se entrenó con 35.000 trayectorias nuevas y reporta una mejora de +78,0 puntos en la métrica interna score_global respecto de la versión anterior 1.2.0. Es relevante ahora porque representa un patrón de publicación continua de pesos cuantizados de pequeño tamaño, con cliente que descarga e instala actualizaciones en segundo plano sin reiniciar la aplicación.

No hay información pública en el repositorio sobre la arquitectura interna, la longitud de contexto, los idiomas soportados ni la licencia, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Qwen3.5-0.8B; nombre de familia sugerido en tags, sin detalle arquitectónico publicado) |
| Parametros totales | 772.845.888 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado: Kitsune-0.8B-Q4_K_M.gguf) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (librería llama.cpp) |
| Version del modelo | SemVer 1.3.0 (anterior 1.2.0; base 1.0.0) |
| Tamano del repositorio | 3,1 GB |
| Fecha UTC de la build | 2026-12-28T23:36:06Z |
| SHA-256 del archivo | 8cf913b1cf7c51dafb941c7d52b1e668c8fa411c02d63ef22624689de5d3563c |
| Metadatos de version | version.json y flywheel_meta.json |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. El único dato estructural disponible es el modelo base declarado, unsloth/Qwen3.5-0.8B, a partir del cual se construye cada revisión. No se publican número de capas, dimensiones de atención, tipo de normalización, vocabulario ni mecanismos especiales de atención.

El entrenamiento sigue un ciclo semanal denominado Data Flywheel. En la versión 1.3.0 se han utilizado 35.000 trayectorias verificadas y sanitizadas de la comunidad, de las cuales 35.000 son nuevas y 0 provienen de la base curada; la composición declarada del pipeline es del 70% de trayectorias nuevas y el 30% de base curada. No se indica si hubo RLHF, DPO u otra técnica de alineamiento, ni el número total de tokens de entrenamiento. La model card reporta una mejora de +78,0 puntos en la métrica interna score_global frente a la versión anterior, sin publicar la definición de dicha métrica ni el conjunto de evaluación.

El despliegue se apoya en llama.cpp vía llama-cpp-2, con un host embebido propietario denominado Kitsune Power. Los clientes Kitsune descargan la última revisión de la rama main cuando cambia, avisan de la nueva versión, la bajan en segundo plano y la instalan en el siguiente turno, sin reiniciar. El nombre del archivo GGUF es estable y no incluye versión, que se gestiona mediante version.json y flywheel_meta.json.

## Capacidades

- Generación de texto conversacional en formato multi-turno, según la etiqueta conversational y el caso de uso declarado.
- Ejecución local mediante llama.cpp y llama-cpp-2, sin ejecutables externos.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Actualización automática de pesos por parte de los clientes Kitsune sin reinicio de la aplicación.
- Razonamiento, generación de código, matemáticas, soporte de tool calling o function calling, visión, audio y modo de pensamiento: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles, ya que no se declaran idiomas.

## Casos de uso

- Asistente conversacional local para aplicaciones de escritorio: el modelo se sirve embebido vía llama-cpp-2 y permite conversaciones multi-turno sin conexión, con la ventaja de que las actualizaciones de pesos se aplican en segundo plano en el siguiente turno.
- Prototipado rápido de agentes conversacionales en máquinas sin GPU dedicada: al ser un GGUF Q4_K_M de unos 773 millones de parámetros, se ejecuta en CPU con llama.cpp y permite validar flujos de diálogo antes de escalar a modelos mayores.
- Servicios de chat autoalojados con actualización gobernada por versión: el nombre de archivo estable y los metadatos version.json y flywheel_meta.json permiten fijar o auditar exactamente qué revisión está desplegada en cada cliente.
- Integración en pipelines de distribución software para clientes Kitsune: el mecanismo de descarga e instalación automática de la última revisión de main encaja en despliegues de flota donde se quiere evolucionar el modelo sin reiniciar la aplicación.
- Evaluación de ciclos de mejora continua de modelos pequeños: el histórico 1.0.0, 1.2.0 y 1.3.0 con trayectorias y métricas internas permite estudiar cómo evoluciona un modelo de 0,8B bajo un pipeline tipo flywheel.
- Filtrado y triaje de conversaciones en entornos de recursos limitados: al ser un archivo GGUF único de tamaño reducido, es apto para clasificar o resumir texto en dispositivos de borde donde no cabe un modelo de varios miles de millones de parámetros.
- Investigación sobre cuantización Q4_K_M en modelos de menos de 1.000 millones de parámetros: el repo publica un único punto de cuantización, útil como referencia reproducible (SHA-256 y metadatos de versión incluidos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento declarado por el autor es la mejora en una métrica interna, score_global, de +78,0 puntos en la versión 1.3.0 frente a la 1.2.0. No se especifica la definición de score_global, el conjunto de evaluación ni la escala, por lo que no es comparable con MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 772.845.888 parámetros en Q4_K_M, una estimación orientativa sitúa el peso en el entorno de 0,4–0,5 GB de memoria, más el coste de la caché KV, que depende de la longitud de contexto (no publicada).
- GPU recomendadas: no disponibles en la información proporcionada.
- Ejecución en GPU de consumo: no confirmada por el autor. Por tamaño de parámetros, el modelo encaja teóricamente en cualquier GPU de consumo moderna con 4 GB o más de VRAM, pero este dato es una estimación y no una especificación declarada.
- Despliegue: llama.cpp y llama-cpp-2 (host embebido Kitsune Power). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitsune 1.3.0-0.8B (este modelo) | 772.845.888 | No disponible | Mejora interna de +78,0 pts en score_global frente a 1.2.0; sin benchmarks públicos | No disponible | Hugging Face, formato GGUF Q4_K_M |
| unsloth/Qwen3.5-0.8B (modelo base) | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face |
| Kitsune 1.2.0 (revisión anterior) | Misma familia | No disponible | Referencia base para la mejora reportada | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas con otros modelos de 0,8B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se documenta el origen ni la composición demográfica o idiomática de las trayectorias de entrenamiento.
- Riesgo de alucinación: no cuantificado; no se han publicado evaluaciones de fidelidad o veracidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están declarados, lo que impide garantizar el comportamiento en conversaciones largas o en castellano.
- Licencia no declarada: al no indicarse licencia, no puede asumirse permiso para uso comercial ni redistribución; es un bloqueo para producción.
- Dependencia de un host propietario: el diseño está optimizado para Kitsune Power y los clientes Kitsune, con un flujo de actualización automática de main; esto puede introducir cambios de pesos no fijados por versión en despliegues que no gestionen version.json.
- Evaluación no reproducible: la métrica score_global no está definida y las trayectorias de entrenamiento no son públicas, por lo que la mejora reportada no es verificable de forma independiente.
- Se trata de un modelo de 0,8B parámetros: la calidad en razonamiento complejo, matemáticas y generación de código será previsiblemente inferior a la de modelos de varios miles de millones, aunque esto no se cuantifica en la información disponible.
- El repositorio no declara pipeline ni idiomas, lo que impide confirmar las tareas admitidas más allá del uso conversacional indicado.

## Enlaces

- Hugging Face: https://huggingface.co/recargarcod1/Kitsune-0.8B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Model card con metadatos de versión: https://huggingface.co/recargarcod1/Kitsune-0.8B-GGUF/blob/main/model_card.md (referencia declarada en la ficha; contenido consultado vía la página del repositorio)
- Archivo de pesos: https://huggingface.co/recargarcod1/Kitsune-0.8B-GGUF/blob/main/Kitsune-0.8B-Q4_K_M.gguf
- Metadatos de versión: https://huggingface.co/recargarcod1/Kitsune-0.8B-GGUF/blob/main/version.json y https://huggingface.co/recargarcod1/Kitsune-0.8B-GGUF/blob/main/flywheel_meta.json
- Papers, blogs, repositorios y demos adicionales: no disponibles en la búsqueda web proporcionada.
