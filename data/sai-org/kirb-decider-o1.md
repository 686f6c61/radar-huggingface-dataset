# sai-org/Kirb-Decider-o1

## Resumen

Kirb Decider O1 es un modelo de decisión tipada (typed decision model) no autorregresivo desarrollado por SAI (Kabilan M) y publicado bajo licencia Apache 2.0. No es un modelo generativo: su función es puntuar opciones candidatas para preguntas de tipo `choice` (elección entre opciones), `noul` (sí/no) y `score` (nivel ordenado), devolviendo probabilidades calibradas en un único forward pass. Se construye sobre el encoder `jhu-clsp/mmBERT-base` con una cabeza de decisión añadida.

El modelo resuelve un problema concreto: proporcionar una capa rápida y calibrada de juicio para sistemas de agentes, enrutamiento, moderación y automatización con conciencia de confianza. En lugar de generar texto y parsearlo, evalúa directamente las opciones mediante marcadores `[MASK]` insertados por opción en la secuencia de entrada, lo que reduce latencia y facilita la integración como componente de guarda.

Su relevancia radica en la comparación pareada publicada contra THX-01 sobre el benchmark `LocalLLaMA/typed-decisions` (`all/test`, 2.000 preguntas): 0,6160 frente a 0,3710 (ratio 1,66×), con mejor calibración (ECE 0,0755 frente a 0,2092). Es importante señalar que se trata de una reproducción local pareada (`official_protocol=false`), no de una puntuación oficial de leaderboard.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (no autorregresivo) con cabeza de decisión tipada |
| Parámetros totales | 321.908.995 (~307M encoder + ~15M cabeza de decisión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), config del encoder, tokenizer y `decider_config.json` |

## Arquitectura y entrenamiento

El modelo emplea un encoder `jhu-clsp/mmBERT-base` (MIT) como base, sobre el que se añade una cabeza de decisión de aproximadamente 15M de parámetros. La inferencia es no autorregresiva: se construye una secuencia con marcadores `[MASK]` por cada opción candidata, se ejecuta un único forward pass y se aplica softmax con temperatura calibrada para obtener la probabilidad de cada opción. El checkpoint incluye un `decider_config.json` con las temperaturas de calibración.

El entrenamiento se realizó sobre objetivos tipados corregidos (la versión `ckpt/v1`), tras invalidarse un primer `ckpt/v0` por un bug de mapeo de claves en los targets que los volvía uniformes. La calibración se ajustó por NLL sobre un hold-out reproducido del 20% del conjunto de entrenamiento. La estructura de código y evaluación se adaptó con atribución de la implementación de referencia de THX-01 (Apache 2.0, doofz/THX-01). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Puntuación de opciones para preguntas de tipo `choice`: devuelve una probabilidad por cada opción nombrada.
- Preguntas de tipo `noul` (sí/no): devuelve P(falso) y P(verdadero) sobre un enunciado o instrucción.
- Preguntas de tipo `score`: devuelve una probabilidad por cada nivel ordenado.
- Probabilidades calibradas (temperaturas ajustadas por NLL), aptas para umbrales de confianza.
- Decisión en un único forward pass, sin generación autorregresiva.
- No soporta tool calling, planificación, generación de código ni conversación: no es un LLM generativo.

## Casos de uso

- Enrutamiento de decisiones en agentes: dado un estado y un conjunto de acciones candidatas, el modelo puntúa cada una y el sistema selecciona la de mayor probabilidad; su naturaleza no autorregresiva lo hace adecuado para bucles de decisión de baja latencia.
- Gating de seguridad y riesgo: evalúa si una acción propuesta cumple criterios de seguridad mediante preguntas `noul`, permitiendo bloquear acciones antes de ejecutarlas.
- Automatización con conciencia de confianza: cuando la probabilidad devuelta cae por debajo de un umbral, el sistema deriva a confirmación humana; la calibración (ECE 0,0755) hace fiable este umbral.
- Moderación de contenido: clasificación de contenido frente a criterios tipados, con probabilidad por criterio en lugar de una etiqueta única.
- Selección entre respuestas o rutas candidatas: puntuación comparativa de alternativas generadas por otro modelo, como capa de juicio dentro de un pipeline mayor.
- Investigación sobre modelos de decisión calibrados: la publicación incluye protocolo de evaluación pareada reproducible y scripts de entrenamiento/evaluación, útil para replicar y extender el trabajo.

## Benchmarks y rendimiento

Resultados sobre `LocalLLaMA/typed-decisions`, config `all`, split `test` (400 filas / 2.000 preguntas), reproducción pareada local (`official_protocol=false`):

| Grupo | n | Kirb Decider O1 | THX-01 | Δ | Ratio |
|---|---:|---:|---:|---:|---:|
| choice | 600 | 0,5367 | 0,3350 | +0,2017 | 1,60× |
| noul | 600 | 0,7567 | 0,4667 | +0,2900 | 1,62× |
| score | 800 | 0,5700 | 0,3262 | +0,2438 | 1,75× |
| ALL | 2000 | 0,6160 | 0,3710 | +0,2450 | 1,66× |

Calidad de calibración (ALL):

| Métrica | Kirb Decider O1 | THX-01 | Mejor |
|---|---:|---:|---|
| hard NLL | 0,9802 | 1,3664 | menor |
| soft NLL | 1,2270 | 1,3880 | menor |
| Brier | 0,5259 | 0,7506 | menor |
| ECE | 0,0755 | 0,2092 | menor |
| confianza media | 0,6915 | 0,5778 | — |

No se han publicado resultados en otros suites (tickets de soporte, números/extractos/citas, suite multilingüe de 39 tareas) ni comparaciones con modelos generativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~322M parámetros en fp32, aproximadamente 1,3 GB de pesos; en fp16, unos 0,65 GB; en int8, unos 0,33 GB. El tamaño del repo (1,3 GB) es coherente con pesos en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; una RTX 3060 o superior es suficiente. Para lotes grandes, A100 o H100 aportan mayor throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (librería indicada en la model card); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser no autorregresivo, un único forward pass por consulta, lo que estructuralmente reduce la latencia frente a modelos generativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kirb Decider O1 | ~322M | no disponible | Apache 2.0 | Pesos abiertos en HF | 0,6160 en typed-decisions all/test |
| THX-01 | no disponible | no disponible | Apache 2.0 (referencia) | Pesos abiertos (doofz/THX-01) | 0,3710 en la misma evaluación pareada |
| TypeSafe Jev | no disponible | no disponible | Cerrada / solo API | API | Sin comparación pareada publicada por SAI |

## Limitaciones y advertencias

- No es un LLM generativo: no conversa, no planifica, no escribe código ni llama herramientas por sí mismo.
- La precisión global del 61,6% implica errores frecuentes; debe usarse como capa de guarda, nunca como autoridad autónoma. Las acciones irreversibles requieren reglas duras y confirmación humana.
- El benchmark se limita a `LocalLLaMA/typed-decisions` `all/test`; no hay evidencia publicada sobre otros conjuntos ni sobre la suite multilingüe de THX-01.
- La comparación es una reproducción pareada local (`official_protocol=false`), no una puntuación oficial de leaderboard.
- No se publica comparación pareada contra TypeSafe Jev (modelo cerrado, solo API).
- Idiomas soportados no declarados; el comportamiento multilingüe es desconocido.
- Sesgos conocidos: no documentados en la información disponible; al derivar de mmBERT-base, podría heredar sesgos del corpus del encoder.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de decisiones incorrectas con alta confianza si la entrada se sale de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial; debe conservarse el archivo `NOTICE` y la atribución a `jhu-clsp/mmBERT-base` (MIT) y a la implementación de referencia de THX-01.
- Historial de transparencia: `ckpt/v0` fue retirado por un bug de mapeo de targets; solo los resultados de `ckpt/v1` son válidos.

## Enlaces

- Hugging Face: https://huggingface.co/sai-org/Kirb-Decider-o1
- Modelo base del encoder: https://huggingface.co/jhu-clsp/mmBERT-base
- Implementación de referencia THX-01: https://huggingface.co/doofz/THX-01
- Benchmark: `LocalLLaMA/typed-decisions` (referenciado en la model card; no se proporciona URL directa)
- Contacto del autor: sai.org.india@gmail.com
