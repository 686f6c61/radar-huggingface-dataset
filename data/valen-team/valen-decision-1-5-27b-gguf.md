# Valen-Team/Valen-Decision-1.5-27B-GGUF

## Resumen

Valen-Decision-1.5-27B-GGUF es la version cuantizada en formato GGUF del modelo Valen-Decision-1.5-27B, desarrollado por Valen-Team sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo generativo al uso: es un modelo de decision especializado en tareas de clasificacion y grounding multimodal (texto e imagen), que en una sola pasada devuelve probabilidades para preguntas de tipo `choice`, `score`, `noul` y `bbox`, en lugar de generar texto libre. Con 25.638.540.077 parametros y un repositorio de 81,4 GB, esta pensado para sustituir pipelines de clasificacion con LLM generativo por inferencia estructurada y mas determinista.

El modelo anade dos innovaciones tecnicas destacables sobre la base: atencion bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding de bounding boxes, lo que permite resolver preguntas de localizacion visual junto a las de clasificacion en un unico forward pass. La version GGUF se distribuye con dos ficheros: el de texto en Q8_0 (25,43 GiB) y el de vision en F32 (1,72 GiB), y requiere el runtime propio de Valen para llama.cpp en su version 0.2.0, que expone los endpoints `/v1/systemone` y `/v1/decisions`.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: la toma de decisiones estructurada y auditable sobre mensajes de cliente, imagenes de producto y videos, con salidas numericas comparables entre versiones. La licencia Apache 2.0 y la disponibilidad de codigo de entrenamiento facilitan su adopcion comercial y su ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.8-27B con atencion bidireccional por bloques y cabeza de grounding bbox |
| Parametros totales | 25.638.540.077 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan `-c 4096` |
| Tipos de cuantizacion | Q8_0 (fichero de texto) y F32 (fichero de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto Q8_0 y vision F32); el modelo nativo se distribuye en otro repositorio |

## Arquitectura y entrenamiento

Valen-Decision-1.5-27B parte de Qwen/Qwen3.8-27B y lo adapta a una tarea de decision estructurada en lugar de generacion de texto. La model card indica que incorpora atencion bidireccional por bloques y una cabeza de grounding de bounding boxes: un unico forward pass devuelve probabilidades para preguntas de predicado, eleccion (`choice`) y puntuacion (`score`), ademas de una caja para cada pregunta de tipo `bbox`. El modelo evalua la peticion completa en una sola pasada, lo que lo aleja del esquema autoregresivo habitual.

Los datos de entrenamiento de Valen-Decision-1.5 no son publicos, segun la propia model card. No se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se publica el codigo de entrenamiento en el repositorio de GitHub de Valen-Team, lo que permite ajustar el modelo con datos propios. La version GGUF se genera con un runtime propio de llama.cpp (version 0.2.0) que sirve peticiones de texto e imagen mediante los endpoints `/v1/systemone` y `/v1/decisions`.

## Capacidades

- Clasificacion de mensajes de texto mediante preguntas de tipo `choice` y `score`, con devolucion de probabilidades por candidato.
- Verificacion de imagenes contra requisitos (p. ej. cribado de imagenes de producto) mediante preguntas de tipo `noul` y `choice`.
- Localizacion visual con bounding boxes (`bbox`) gracias a la cabeza de grounding.
- Identificacion de acciones en videos, segun la descripcion del autor.
- Salida estructurada y tipada (`image-text-to-typed-output`, `structured-output`) en lugar de texto generativo.
- Evaluacion de la peticion completa en un solo forward pass (`shared-state`), con probabilidades comparables entre preguntas.
- Soporte multimodal texto-imagen a traves del fichero de vision separado.
- No se documentan capacidades de generacion de texto libre, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una pregunta `choice` con las categorias de destino, y devuelve la probabilidad de cada una en una sola pasada. Es adecuado porque elimina la variabilidad de la generacion libre y permite fijar umbrales de confianza para escalar a un humano.
- Cribado de imagenes de producto: con el fichero de vision y preguntas `noul` o `choice`, se comprueba si una foto cumple requisitos (fondo, presencia del producto, calidad) antes de publicarla en catalogo.
- Localizacion de elementos en imagen: las preguntas `bbox` devuelven coordenadas de caja, utiles para recortes automaticos, moderacion visual o anotacion asistida.
- Etiquetado de acciones en video: el modelo identifica acciones relevantes en fotogramas o clips, segun el tutorial de video tagging del Cookbook oficial.
- Analisis de sentimiento y scoring de resenas: preguntas `score` devuelven una puntuacion probabilistica, aprovechable en paneles de voz del cliente con series comparables entre versiones del modelo.
- Moderacion de contenido en produccion: al devolver probabilidades por candidato, se pueden aplicar politicas de incertidumbre (rechazo o revision humana) sin depender de heuristicas sobre texto generado.
- Clasificacion por lotes en CPU: el runtime GGUF esta disponible para Linux x86-64 en CPU, lo que permite desplegar el modelo en servidores sin GPU para volumenes moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "Decision Index" como metrica propia en la que los tamanos mayores obtienen mejores puntuaciones, pero no incluye cifras en el extracto proporcionado.

Si se documenta una comparacion de fidelidad entre el runtime GGUF 0.2.0 (`llama-server`) y el modelo nativo en FP32 con `model.predict`, sobre seis peticiones (texto, imagen y cuatro de bbox) en CPU Linux x86-64, con recuentos de tokens identicos:

| Fichero | Diferencia maxima de probabilidad | Diferencia maxima de caja | Diferencia maxima de confianza bbox |
|---|---:|---:|---:|
| Q8_0 | 0,00252 | 0,0553 | 0,0113 |

El umbral de aceptacion de la release es una diferencia de probabilidad de como maximo 0,08.

## Requisitos de hardware

- VRAM estimada: el fichero de texto Q8_0 ocupa 25,43 GiB y el de vision F32 1,72 GiB; en GPU se necesita aproximadamente esa suma mas el espacio de trabajo del contexto (los ejemplos usan 4096 tokens).
- GPU recomendadas: no se especifican en la model card; por tamano, encajan A100 40/80 GB, H100 y configuraciones multi-GPU. En consumer, solo GPUs con 32 GB o mas (p. ej. RTX 5090) podrian alojar el Q8_0 completo.
- Cabe en consumer GPU: no en GPUs de 24 GB o menos con Q8_0; no se ofrecen cuantizaciones menores en este repositorio.
- Opciones de despliegue: runtime propio de Valen para llama.cpp 0.2.0 (`serve`), disponible para Linux x86-64 CPU (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2). No se indica compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan `-t 4 --parallel 1` en CPU, sin cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3.8-27B, del que hereda arquitectura y tamano, pero la model card no ofrece una comparativa cuantitativa frente a el ni frente a otros modelos de decision.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-27B-GGUF | 25.638.540.077 | no disponible | Apache 2.0 | GGUF (Q8_0 + vision F32) | Modelo de decision multimodal con grounding bbox |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Modelo base declarado |
| Valen-Decision-1.5-0.8B / 2B / 4B / 9B | no disponible | no disponible | Apache 2.0 | no disponible | Variantes mas pequenas de la misma familia |

## Limitaciones y advertencias

- Los datos de entrenamiento no son publicos, lo que impide auditar la composicion del dataset y los posibles sesgos heredados.
- No se documentan los idiomas soportados; no hay garantia de rendimiento fuera del ingles en los ejemplos de la model card.
- La longitud de contexto no esta especificada; los ejemplos usan 4096 tokens y la model card sugiere ampliar `-c`, `-b` y `-ub` conjuntamente para peticiones mayores.
- El modelo devuelve probabilidades, no texto: no sirve para generacion libre ni para tareas conversacionales abiertas.
- Requiere el runtime propietario de Valen para llama.cpp 0.2.0; no se indica compatibilidad con el llama.cpp estandar, vLLM u Ollama, lo que limita la portabilidad.
- La cuantizacion Q8_0 introduce diferencias frente al modelo nativo (hasta 0,0553 en coordenadas de caja), relevantes si se usan bboxes con precision estricta.
- El fichero de vision es obligatorio para peticiones de imagen y bbox; el despliegue solo texto necesita unicamente el fichero de texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las notas de licencia del Cookbook y del modelo base Qwen antes de produccion.
- El repositorio ocupa 81,4 GB, muy por encima de los ficheros individuales, por lo que la descarga completa no es necesaria si solo se usan los GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-GGUF
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2612.19976
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Codigo de entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guia GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- Variantes: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B, https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B, https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B, https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
