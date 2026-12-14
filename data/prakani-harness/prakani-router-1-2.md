# Prakani-Harness/prakani-router-1.2

## Resumen

Prakani Router 1.2 es un enrutador de LLM (LLM router) de código abierto desarrollado por Prakani-Harness (organización artelligence.ai, autor Vijay Mariapan). No es un modelo generativo al uso: su función es decidir, para cada consulta entrante, cuál de los modelos de un pool fijo debe responder, optimizando el equilibrio entre precisión y coste económico. Se distribuye como un adaptador LoRA sobre el modelo base vllm-sr/d3-mini, junto con un conjunto de regresiones ridge entrenadas sobre embeddings de google/embeddinggemma-2.

El modelo resuelve un problema práctico de producción: en lugar de encaminar todas las peticiones a un único modelo grande (caro) o a uno pequeño (menos preciso), el router predice la probabilidad de acierto de cada modelo del pool y selecciona el que maximiza P(correcto) menos un término de coste ponderado. El pool incluye deepseek/deepseek-v4-flash, google/gemma-4-31b-it, deepseek/deepseek-v4.1-flash y google/gemini-3.8-flash, todos accesibles vía API.

Es relevante ahora porque los pipelines de agentes y aplicaciones multi-modelo necesitan mecanismos de enrutamiento baratos y evaluables. El proyecto reporta resultados sobre RouterArena (8.400 consultas), con un 81,40 % de precisión y un coste de 0,617 USD por cada 1.000 consultas (router incluido), y publica la metodología de entrenamiento y los ficheros de pesos de forma abierta bajo licencia Apache 2.0. El adaptador ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 16, alpha 32) sobre el backbone de texto de vllm-sr/d3-mini, con readout entrenado de 255 vías; complementado con regresiones ridge sobre embeddings de google/embeddinggemma-2 |
| Parametros totales | no disponible (el adaptador LoRA y las ridges se distribuyen como safetensors; el recuento total no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter.safetensors, ridges.safetensors) y router.json con configuración |

## Arquitectura y entrenamiento

El router combina dos señales. La primera es un fine-tune LoRA del modelo vllm-sr/d3-mini: para cada modelo del pool se formula una pregunta binaria del tipo "¿responderá correctamente el modelo X a esta consulta?" y el adaptador (r 16, alpha 32, aplicado a todas las proyecciones del backbone de texto) produce una probabilidad de acierto. La segunda señal son regresiones ridge entrenadas sobre embeddings de google/embeddinggemma-2, que estiman tanto la puntuación de acierto como el coste por modelo. La predicción final combina ambas: la probabilidad de acierto es la media de la salida del LoRA y la de la ridge de score, y la selección maximiza P(correcto) − 50,1 × coste predicho, con precios fijados a 2026-12-08.

El entrenamiento se realizó con 5.587 ítems extraídos de benchmarks públicos (opción múltiple, matemáticas, lectura, respuesta corta, traducción) y un conjunto difícil procedente de Omni-MATH, MathArena, TheoremQA, SuperGPQA, BBEH y puzles de Lichess. Cada ítem fue respondido por todos los modelos del pool y calificado. Se eliminaron los ítems que coincidían exacta o casi exactamente con prompts de RouterArena, y todas las decisiones de diseño se tomaron sobre una partición de validación propia. El enrutamiento incluye además una regla determinista previa: las consultas con opciones letradas o con un conjunto fijo de respuestas ("sí o no", "verdadero o falso", "uno de: a, b, c") se envían a typesafe/jev-1.14 y liquid/d1.3-ultra mediante la OpenRouter Decisions API, promediando sus probabilidades de opción.

## Capacidades

- Enrutamiento de consultas hacia un pool fijo de cuatro modelos, con predicción de probabilidad de acierto por modelo.
- Estimación de coste por consulta y por modelo, integrada en la función de decisión.
- Manejo especializado de consultas con opciones letradas o conjuntos de respuesta fijos mediante modelos dedicados y promedio de probabilidades.
- Salida estructurada de probabilidades (formato [n, 4]) consumible por código de orquestación.
- Integración con pipelines Python mediante la clase ArmScorer del repositorio oficial.
- No genera texto: no es un modelo de chat, código, visión ni matemáticas; su única tarea es la selección de modelo.
- No dispone de tool calling, agentes ni modo de razonamiento propios; su papel es el de componente de enrutamiento dentro de un sistema mayor.

## Casos de uso

- Enrutamiento coste-precisión en producción: para cada consulta de usuario, el router elige entre los cuatro modelos del pool el que maximiza P(correcto) − 50,1 × coste, reduciendo el gasto frente a enviar todo a un modelo grande.
- Pasarela multi-modelo en aplicaciones de chat: integrado como capa previa a la llamada a la API, decide qué proveedor responde cada turno y permite mantener conversaciones multi-turno con un coste controlado.
- Preguntas de opción múltiple y exámenes: la regla de step 1 deriva consultas con opciones letradas a typesafe/jev-1.14 y liquid/d1.3-ultra, aprovechando su calibración en ese formato.
- Evaluación y monitorización de pools de modelos: las probabilidades de acierto por modelo permiten detectar qué modelo rinde peor en un dominio concreto y reajustar el pool.
- Optimización de presupuesto en pipelines de agentes: el router puede decidir qué subllamada (clasificación, generación, verificación) merece un modelo caro y cuál puede resolverse con uno flash.
- Investigación en enrutamiento de LLM: al publicarse adaptador, ridges y router.json, sirve como línea base reproducible para experimentos de routing y para comparar con RouterArena.
- Selección de modelo en entornos con restricciones de coste variables: el peso del coste (50,1) está fijado a precios de 2026-12-08; puede reajustarse la ridge de coste para otros precios y reutilizar el resto del sistema.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre RouterArena `full` (8.400 consultas, precios de 2026-12-08):

| Benchmark | Precision | Coste por 1K consultas | Score | Robustez |
|---|---|---|---|---|
| RouterArena full (8.400 consultas) | 81,40 % | 0,617 USD (llamadas al router incluidas) | 77,80 | 79,29 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un generador sino un enrutador.

## Requisitos de hardware

- El adaptador LoRA y las ridges ocupan aproximadamente 0,1 GB, por lo que el almacenamiento no es un problema.
- La inferencia requiere cargar el modelo base vllm-sr/d3-mini más el adaptador; la VRAM depende del tamaño de d3-mini, que no se especifica en la información disponible.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090) ni sobre si cabe en GPU de consumo; no disponible.
- Despliegue: el código de referencia (github.com/Prakani/prakani-router) usa la clase ArmScorer con la ruta al modelo base y al directorio del router; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El coste reportado (0,617 USD por 1.000 consultas, router incluido) incluye las llamadas al propio router, pero no se desglosa la latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Prakani Router 1.2 | Enrutador LoRA + ridge | no disponible | no disponible | 81,40 % (RouterArena full) | Apache 2.0 | Hugging Face |
| Prakani Router 1.0 | Enrutador LoRA + ridge | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Routers propietarios de pasarelas (p. ej. OpenRouter) | Enrutamiento gestionado | no disponible | no disponible | no disponible | Propietaria | API comercial |

No se dispone de datos de otros enrutadores abiertos comparables en la información proporcionada; la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El pool está fijo a cuatro modelos concretos; si cambian los modelos o sus precios, es necesario reajustar las ridges de coste (la versión 1.2 las reajustó a precios de 2026-12-08).
- El peso del coste (50,1) es un hiperparámetro fijado; no se documenta su sensibilidad ni curvas de compromiso precisión-coste.
- El entrenamiento usó 5.587 ítems, un volumen modesto; el rendimiento puede degradarse en dominios alejados de los benchmarks empleados.
- La regla de step 1 depende de la OpenRouter Decisions API y de dos modelos externos (typesafe/jev-1.14 y liquid/d1.3-ultra), lo que introduce dependencia de terceros y de sus precios.
- Riesgo de alucinación: no aplica directamente al no generar texto, pero una predicción de acierto errónea puede enviar consultas a un modelo inadecuado.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; no disponible.
- Licencia Apache 2.0 permite uso comercial, pero las llamadas a los modelos del pool y a la API externa tienen sus propias condiciones y costes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria independiente.
- No se han publicado resultados de benchmarks fuera de RouterArena, y el autor declara haber excluido datos de RouterArena del entrenamiento; conviene verificar la reproducibilidad de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Prakani-Harness/prakani-router-1.2
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Modelo de embeddings: https://huggingface.co/google/embeddinggemma-2
- Versión anterior: https://huggingface.co/Prakani-Harness/prakani-router-1.0
- Repositorio de código: https://github.com/Prakani/prakani-router
- Benchmark RouterArena: https://github.com/RouteWorks/RouterArena
