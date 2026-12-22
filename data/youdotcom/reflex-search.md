# youdotcom/reflex-search

## Resumen

Reflex Search 1.0.0 es un modelo de seleccion de evidencia web para agentes, desarrollado por You.com (youdotcom) y publicado en Hugging Face como `youdotcom/reflex-search`. Se construye sobre el encoder `google/embeddinggemma-2` (aproximadamente 271 millones de parametros) y su funcion es puntuar fragmentos extraidos de paginas web frente a la evidencia que un agente ha solicitado, decidiendo que pasajes completos merecen conservarse. El modelo no es un chat ni un indice de busqueda: la inferencia es local en CPU, mientras que la recuperacion de paginas se delega a la API de You.com.

Su relevancia actual radica en que separa la seleccion de evidencia de la generacion del LLM, con un unico encoder y lectores distintos segun el modelo llamador. Incluye correcciones de extraccion especificas por modelo llamador (diez identificadores como `glm-5.4`, `kimi-k3.1-pro` o `deepseek-v4.1-flash`) generadas mediante weight-space programming (WSP), lo que permite ajustar los juicios de evidencia sin cargar otro encoder ni invocar otra llamada a un LLM. Se distribuye con SDK en Rust y un servidor MCP de referencia, bajo licencia Apache-2.0 para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder derivado de `google/embeddinggemma-2` (transformer), con cabezas adicionales y adaptadores LoRA |
| Parametros totales | 271.002.648 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el SDK verifica diez archivos antes de cargar) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos y adaptadores); SDK y servidor de referencia: MIT |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`, `cons_heads.safetensors`, `lora2.safetensors`) |

## Arquitectura y entrenamiento

Reflex Search parte del encoder `google/embeddinggemma-2` y le anade cabezas de puntuacion (`heads.safetensors`), un conjunto consolidado de cabezas y adaptador (`cons_heads.safetensors`, `lora2.safetensors`) y un catalogo de calibracion (`calibration.json`) con diez correcciones especificas por modelo llamador que comparten cinco conjuntos de parametros. Las correcciones se construyen con weight-space programming (WSP), contrastando pasajes utiles infravalorados por el scorer frente a distractores sobrevalorados; nueve de las diez incluyen ademas una correccion lineal ajustada a las preferencias del llamador, mientras que `minimax-m3` usa la edicion WSP y escalado de temperatura sin ese termino adicional.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset. La model card indica atribucion de datos de entrenamiento para las cabezas compartidas y menciona que se incluyo material publico de question answering como BoolQ, Natural Questions y TyDi QA. No se reporta uso de RLHF ni DPO. La innovacion tecnica destacable es la personalizacion por modelo llamador: el host identifica el LLM que usa las herramientas y Reflex ajusta sus juicios de evidencia sin cargar otro encoder ni realizar otra llamada a un LLM; la personalizacion es por modelo llamador, no por usuario ni por historial de navegacion.

## Capacidades

- Puntuacion de fragmentos web extraidos frente a la evidencia solicitada por el agente (`meets_intent` estima relevancia, no correccion factual ni completitud).
- Seleccion de pasajes completos preservando el orden web original mediante el SDK en Rust.
- Integracion con agentes a traves de un servidor MCP de referencia con las herramientas `you-search` (una consulta y la evidencia necesaria) y `you-extract` (de una a seis URL con una pregunta concreta por cada una).
- Personalizacion por modelo llamador mediante `ExecuteContext.caller_model` en Rust o metadatos `_meta["you/adapter"]` en el servidor MCP; se puede desactivar seleccionando `identity`.
- Inferencia local en CPU sin GPU ni servicio de inferencia separado.
- No es un modelo de chat, ni un indice de busqueda, ni un pipeline de Transformers autonomo.

## Casos de uso

- Verificacion de documentacion tecnica en agentes: el agente llama a `you-search` con una consulta como `site:postgresql.org port default restart` y un `intent` explicito; Reflex selecciona los pasajes que responden a esa intencion antes de que el LLM redacte la respuesta, reduciendo el contexto irrelevante.
- Extraccion dirigida de paginas concretas: con `you-extract` se envian de una a seis URL con una pregunta especifica por documento (`document_intent`), y el modelo conserva solo los pasajes relevantes para esa pregunta, lo que es util en pipelines de investigacion documental.
- Agentes de soporte y consulta con citas: al preservar el orden web y seleccionar pasajes completos, el agente puede citar fragmentos verificables; el modelo ayuda a filtrar antes de citar, aunque la model card advierte de comprobar el texto seleccionado.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con pesos safetensors verificados por el SDK, encaja en servidores de agentes o portatiles donde no hay acelerador disponible.
- Ajuste por modelo llamador en arquitecturas multiagente: si el host usa varios LLM (por ejemplo `glm-5.4` y `kimi-k3.1-pro`), puede pasar el identificador del llamador para aplicar la correccion de extraccion correspondiente sin cargar otro encoder.
- Servidor MCP para asistentes de codigo o IDE: el servidor `reflex-mcp-stdio` se configura con `YDC_API_KEY` y expone busqueda y extraccion como herramientas MCP a clientes compatibles.
- Evaluacion de relevancia en pipelines de RAG web: el scorer puede usarse para puntuar ventanas de documento extraidas frente a la evidencia solicitada antes de alimentar al generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo esta disenado para inferencia en CPU y la model card indica que no requiere GPU ni servicio de inferencia separado.
- GPU recomendadas: no disponibles; el caso de uso declarado es CPU.
- Cabe en GPU de consumo: no se documenta; el diseno apunta a ejecucion en CPU.
- Opciones de despliegue: SDK en Rust (`reflex-search`, version 1.0.0) y servidor MCP de referencia `reflex-mcp-stdio`, compilado con `cargo build --release --locked -p reflex-mcp-stdio`; los pesos se pueden preinstalar configurando `S1_ARTIFACT_DIR` con el directorio que contiene los diez archivos.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 1.0 GB.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Reflex Search ni de una comparativa publicada en la informacion proporcionada. Como referencia estructural, el modelo se basa en `google/embeddinggemma-2` (encoder de aproximadamente 271 millones de parametros), pero no se han facilitado cifras comparativas de parametros, contexto, rendimiento o licencia de alternativas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| youdotcom/reflex-search | 271.002.648 | No disponible | Apache-2.0 (pesos), MIT (SDK) | Scorer de seleccion de evidencia web para agentes, inferencia en CPU |
| google/embeddinggemma-2 | No disponible en la informacion | No disponible | No disponible en la informacion | Modelo base sobre el que se construye Reflex Search |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No se han facilitado datos comparativos |

## Limitaciones y advertencias

- No es un modelo de chat, ni un indice de busqueda, ni un pipeline de Transformers autonomo; requiere el SDK o el servidor MCP de referencia.
- La inferencia es local, pero la recuperacion no: las consultas y peticiones de paginas van a You.com y pueden generar cargos.
- `meets_intent` estima relevancia, no correccion factual ni completitud; la seleccion puede omitir un encabezado de tabla, una excepcion o una version alternativa de un dato.
- La model card recomienda comprobar el texto seleccionado antes de citarlo.
- La personalizacion es por modelo llamador, no por usuario ni por historial de navegacion; los adaptadores firmados explicitos conservan sus propios parametros.
- El archivo `calibration.json` no incluye clave de firma.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- Restricciones de licencia: pesos y adaptadores bajo Apache-2.0; SDK y servidor de referencia bajo MIT; el uso de la API de recuperacion de You.com queda sujeto a sus terminos y costes.

## Enlaces

- Hugging Face: https://huggingface.co/youdotcom/reflex-search
- SDK en Rust: https://github.com/youdotcom-oss/reflex-search
- Checkout del SDK v1.0.0: https://github.com/youdotcom-oss/reflex-search/tree/release/v1.0.0
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Atribucion de datos de entrenamiento de las cabezas compartidas: https://huggingface.co/youdotcom/reflex-search/blob/2ef7ba54e798781772537c886786d1b2a411fbcf/README.md
