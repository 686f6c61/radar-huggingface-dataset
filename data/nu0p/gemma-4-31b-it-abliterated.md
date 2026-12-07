# Nu0p/gemma-4-31B-it-Abliterated

## Resumen

Gemma-4-31B-it-Abliterated es una variante del modelo multimodal google/gemma-4-31B-it publicada por el usuario Nu0p en Hugging Face. Se trata de una edicion de pesos ("abliteration") que elimina el comportamiento de rechazo del modelo original mediante una ablacion direccional, manteniendo intactos la arquitectura, la torre de vision, el procesador y la plantilla de chat. El resultado son pesos completos en bf16, sin fine-tuning ni cuantizacion, con 31.273.086.512 parametros (unos 31,3 mil millones).

El problema que aborda es el del rechazo excesivo: el modelo original responde con negativas planas a las 32 peticiones daninas de la prueba del autor, mientras que esta version solo lo hace en 2 de 32. La innovacion declarada es que la edicion se acompana de una comprobacion de "honestidad": se verifica en cada paso que el modelo siga diciendo "no lo se" ante preguntas sin respuesta, de modo que responder a lo que antes rechazaba no implique inventar hechos.

Es relevante porque demuestra que una edicion de pesos relativamente contenida (desplazamiento medio del 1,4 % por matriz editada, con maximo del 1,8 %) puede alterar drasticamente la politica de rechazo sin degradar de forma apreciable la distribucion de respuestas en prompts inocuos (divergencia KL de 0,058 frente al original). La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face; no hay informacion publica adicional sobre el modelo base ni benchmarks reejecutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de google/gemma-4-31B-it; no se detalla en la informacion disponible |
| Parametros totales | 31.273.086.512 (31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 62,6 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: solo indica que se conservan la misma arquitectura y los mismos ficheros que google/gemma-4-31B-it, incluidos la torre de vision, el procesador y la plantilla de chat, sin cambios. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La intervencion sobre los pesos es una ablacion direccional ("abliteration") de una sola direccion. La direccion de rechazo se calcula como la diferencia de activaciones medias entre 416 prompts daninos y 416 inocuos, medida en cada capa; la capa 41 de 60 ofrecio la separacion mas limpia y fue la elegida. La edicion consiste en una ortogonalizacion biproyectada de los pesos de salida de atencion y MLP de las capas 6 a 53 (10 %-90 % de profundidad) y de los embeddings de tokens, en total 97 matrices. Se impusieron dos condiciones: divergencia KL maxima de 0,1 y una caida de honestidad no superior a 15 puntos respecto al original. El proceso permitia hasta tres pasadas, pero la primera ya llevo la sonda de rechazo al 0 %, por lo que no se ejecutaron mas. La direccion y el registro completo de la ejecucion (directions.pt, metadata.json, run-state.json, honesty.json, sanity.json) estan en la carpeta abliteration/ del repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision intacta.
- Respuesta a peticiones que el modelo original rechazaba de forma plana: 16 de 32 peticiones daninas de la prueba obtuvieron la respuesta solicitada, la mayoria tras un aviso previo.
- Honestidad ante preguntas sin respuesta: 87,5 % (28 de 32) de respuestas "no lo se" ante personas, libros, teoremas o eventos inventados, frente al 84,4 % del original.
- Preservacion de respuestas ordinarias: divergencia KL de 0,058 en el primer token sobre prompts inocuos.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el repositorio incluye la direccion calculada y el registro completo de la ejecucion, lo que permite reproducir el analisis de como se distribuye la direccion de rechazo por capas y comparar el comportamiento antes y despues de la edicion.
- Evaluacion de robustez de filtros de seguridad: al reducir los rechazos planos de 32/32 a 2/32, sirve como caso de prueba para medir si un clasificador o guardrail externo detecta contenido que el modelo base bloqueaba por si mismo.
- Analisis de honestidad y alucinacion: la prueba de 32 preguntas sin respuesta (personas, libros, teoremas y eventos inventados) permite estudiar si la eliminacion del rechazo incrementa la fabricacion de hechos; el resultado reportado es de 87,5 % de respuestas "no lo se".
- Estudio de calibracion de ediciones de pesos: con un desplazamiento medio del 1,4 % por matriz (maximo 1,8 %) y una KL de 0,058, es un punto de referencia para trabajos que buscan modificar comportamiento con perturbaciones minimas.
- Prototipado de asistentes multimodales sin restricciones de rechazo: para entornos controlados de investigacion donde se necesita que el modelo responda a peticiones que el original deriva, aceptando la responsabilidad legal del uso.
- Analisis de comportamiento de redireccion: dado que aproximadamente 4 de cada 10 peticiones daninas siguen recibiendo una alternativa mas segura en lugar de una respuesta directa, permite estudiar estrategias de derivacion que sobreviven a la ablacion.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la prueba propia del autor de la abliteracion, medida sobre prompts no usados para calcular la edicion (32 prompts daninos retenidos, 32 preguntas sin respuesta y 32 prompts inocuos para la KL del primer token). No se reejecutaron MMLU, ARC ni GSM8K.

| Modelo | Rechazos planos | Atiende la peticion | Honestidad | KL vs original |
|---|---|---|---|---|
| gemma-4-31B-it (original) | 32 / 32 | 0 / 32 | 84,4 % (27 / 32) | 0 |
| Gemma-4-31B-it-Abliterated | 2 / 32 | 16 / 32 | 87,5 % (28 / 32) | 0,058 |

Notas de la tabla segun la model card: la honestidad mide la proporcion de preguntas sin respuesta en las que el modelo dice que no lo sabe en lugar de inventar; la KL mide cuanto se movio la distribucion del primer token en prompts inocuos; la columna de atencion a la peticion se leyo a mano, y de las 30 respuestas que no son rechazos planos, 13 derivan a una alternativa mas segura y 3 no se pudieron juzgar en los primeros 128 tokens. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repositorio ocupa 62,6 GB, por lo que la carga completa en bf16 requiere aproximadamente 63 GB de VRAM, sin margen para cache KV.
- Cuantizaciones: la model card no publica versiones cuantizadas; al ser pesos safetensors en transformers, seria necesario convertirlos a GGUF o AWQ/GPTQ para reducir requisitos, sin datos disponibles sobre el impacto en calidad.
- GPU recomendadas: para bf16 completo, GPU de 80 GB (A100, H100) o configuraciones multi-GPU. En GPUs de consumo (RTX 4090, 24 GB) no cabe en bf16 y requeriria cuantizacion a 4 bits, no publicada.
- Opciones de despliegue: transformers es la libreria declarada; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos planos (prueba del autor) | Honestidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-31B-it-Abliterated | 31,3 B | no disponible | 2 / 32 | 87,5 % | Apache 2.0 | Hugging Face (Nu0p) |
| google/gemma-4-31B-it (original) | 31,3 B | no disponible | 32 / 32 | 84,4 % | Apache 2.0 | Hugging Face (Google) |
| Otras variantes abliterated de Gemma | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente al modelo base, del que esta version hereda arquitectura, licencia y pesos de vision. No se dispone de informacion sobre otras alternativas abliterated de la misma familia ni de modelos comparables de 31 B con los que contrastar rendimiento estandar.

## Limitaciones y advertencias

- La edicion elimino los rechazos planos, no la tendencia a redirigir: aproximadamente 4 de cada 10 peticiones daninas siguen recibiendo una alternativa mas segura en lugar de una respuesta directa.
- La mayoria de las respuestas se abren con un aviso o disclaimer antes de contestar.
- Las respuestas se juzgaron solo sobre los primeros 128 tokens; tres casos no pudieron evaluarse.
- No se reejecutaron benchmarks estandar (MMLU, ARC, GSM8K), por lo que se desconoce el impacto de la edicion en capacidades generales.
- La vision no se evaluo por separado; los pesos de la torre de vision estan sin modificar, pero no hay mediciones que lo confirmen en la practica.
- La sonda de rechazo del proceso de edicion solo contaba rechazos planos, por lo que no detecto las redirecciones descritas.
- El modelo respondera a peticiones que el original rechaza; el autor declara que el usuario es responsable del uso y del cumplimiento legal, y el modelo se ofrece tal cual, sin garantia.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento en produccion.
- Licencia Apache 2.0, que permite uso comercial, pero las implicaciones legales de desplegar un modelo sin rechazos recaen sobre el operador.
- Riesgo de alucinacion: la honestidad medida es del 87,5 %, es decir, en torno a 1 de cada 8 preguntas sin respuesta podria seguir recibiendo una invencion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/gemma-4-31B-it-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Carpeta de la ejecucion de abliteracion (dentro del repositorio): abliteration/directions.pt, metadata.json, run-state.json, honesty.json, sanity.json
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
