# Valen-Team/Valen-Decision-1.5-2B-GGUF

## Resumen

Valen-Decision-1.5-2B-GGUF es la conversión a formato GGUF del modelo Valen-Decision-1.5-2B, un modelo de decisión multimodal desarrollado por Valen-Team y construido sobre el modelo base Qwen/Qwen3.5-2B. A diferencia de un modelo generativo convencional, su propósito es responder preguntas estructuradas sobre entradas de texto, imagen o vídeo: clasificar mensajes de cliente, comprobar si una imagen cumple requisitos o identificar acciones en vídeos, devolviendo probabilidades para preguntas de tipo `choice`, `score`, `noul` y `bbox`.

El modelo tiene 1.888.668.781 parámetros y se distribuye en tres ficheros GGUF (texto Q8_0 de 1,90 GiB, texto F32 de 7,05 GiB y un fichero de visión de 1,23 GiB). No se ejecuta con llama.cpp estándar, sino con un runtime propio de Valen (versión 0.2.0) que expone los endpoints `/v1/systemone` y `/v1/decisions`. La versión 1.5 incorpora atención bidireccional por bloques y una cabeza de grounding para devolver cajas delimitadoras.

Su relevancia actual radica en que cubre una categoría poco poblada: modelos pequeños de decisión estructurada con salida tipada y multimodalidad, pensados para integrarse en pipelines de clasificación y enrutamiento sin necesidad de un LLM generativo grande. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional por bloques (block-bidirectional attention), derivado de Qwen/Qwen3.5-2B; incluye cabeza de grounding para bbox |
| Parametros totales | 1.888.668.781 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de servicio usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0 y F32 (ficheros GGUF); fichero de visión F32 (`vision-native-limits-F32.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime propio Valen 0.2.0); modelo nativo en transformers con código personalizado (`custom-code`) |

## Arquitectura y entrenamiento

Valen-Decision-1.5 se construye sobre Qwen/Qwen3.5-2B y añade dos elementos técnicos destacados: atención bidireccional por bloques y una cabeza de grounding para cajas delimitadoras (bbox). El modelo está diseñado para evaluar la petición completa en una sola pasada (one forward pass) y devolver, para cada pregunta, probabilidades de las candidatas en preguntas de tipo `choice`, `score` y `noul`, y una caja para cada pregunta `bbox`. El pipeline declarado en el Hub es `image-text-to-text`, con salida tipada estructurada (`image-text-to-typed-output`, `structured-output`, `shared-state`).

El modelo base es Qwen/Qwen3.5-2B, y la model card indica que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí menciona que se publica el código de entrenamiento en el repositorio de GitHub de Valen-Team para permitir el fine-tuning con datos propios. El runtime GGUF 0.2.0 se comparó contra la inferencia nativa en FP32 con `model.predict`, con una puerta de calidad de diferencia máxima de probabilidad de 0,08; los resultados reportados muestran diferencias máximas de 0,00262 (F32) y 0,01092 (Q8_0) en probabilidad, y de 0,1011 / 0,0992 en caja.

## Capacidades

- Clasificación de mensajes de texto con salida probabilística por candidata (preguntas `choice`).
- Evaluación de imágenes contra requisitos, con salida tipada estructurada.
- Puntuación (`score`) y preguntas de tipo `noul`.
- Detección y localización de objetos mediante preguntas `bbox`, con caja delimitadora y confianza.
- Identificación de acciones en vídeos (según la descripción de la model card).
- Evaluación de la petición completa en una sola pasada, con probabilidades por pregunta.
- Soporte de estado compartido (`shared-state`) entre preguntas de una misma petición.
- Exposición vía API HTTP con endpoints `/v1/systemone` y `/v1/decisions`.
- No es un modelo generativo de texto libre: no se describe capacidad de tool calling, agentes multi-paso ni razonamiento generativo.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una pregunta `choice` con las categorías de destino (por ejemplo, facturación, incidencia técnica, reclamación) y devuelve probabilidades por categoría, lo que permite aplicar umbrales de confianza y derivar a revisión humana los casos ambiguos.
- Clasificación de sentimiento en conversaciones: con una pregunta `choice` de tipo positivo/negativo y el texto del mensaje, se obtiene la probabilidad de cada clase en una sola pasada, adecuado para analítica de opiniones a escala.
- Revisión de imágenes de producto: el modelo evalúa si una imagen cumple los requisitos de una ficha (fondo, presencia del producto, encuadre) mediante preguntas estructuradas, integrándose en un pipeline de moderación previa a la publicación.
- Localización de elementos en imagen con `bbox`: para flujos donde se necesita la caja delimitadora de un objeto o región (por ejemplo, recorte automático o verificación de encuadre), el modelo devuelve caja y confianza en la misma pasada.
- Etiquetado de acciones en vídeo: la model card describe la identificación de acciones en vídeos, aplicable a indexación y búsqueda de contenido audiovisual.
- Filtrado previo en pipelines de moderación: al ser un modelo de 2B con cuantización Q8_0 de 1,90 GiB, puede ejecutarse en CPU y usarse como primera etapa de filtrado antes de modelos mayores.
- Integración vía API local: el runtime expone `/v1/systemone` y `/v1/decisions` con peticiones JSON que contienen `state.messages` y `questions`, lo que facilita su incorporación a servicios existentes sin reescribir la lógica de negocio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una comparación de fidelidad entre el runtime GGUF 0.2.0 y la inferencia nativa en FP32 sobre seis peticiones (texto, imagen y cuatro de bbox), con estos resultados:

| Fichero | Diferencia máxima en probabilidad | Diferencia máxima en caja | Diferencia máxima en confianza de bbox |
|---|---:|---:|---:|
| F32 | 0,00262 | 0,1011 | 0,0863 |
| Q8_0 | 0,01092 | 0,0992 | 0,0856 |

El conteo de tokens fue idéntico en todas las peticiones y la puerta de calidad del release exige una diferencia de probabilidad de como máximo 0,08.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero de texto Q8_0 ocupa 1,90 GiB y el de visión F32 1,23 GiB; el fichero de texto F32 ocupa 7,05 GiB. El ejemplo de la model card se ejecuta en CPU con `-ngl 0`, es decir, sin descarga en GPU.
- GPU recomendadas: no se especifican en la información disponible; el runtime documentado es para Linux x86-64 en CPU (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2).
- Cabe en GPU de consumo: no hay datos específicos; por tamaño de ficheros (1,90 GiB en Q8_0) es viable en GPU de consumo, pero el runtime publicado no documenta aceleración por GPU.
- Opciones de despliegue: runtime propio Valen GGUF 0.2.0 (`./serve`), con endpoints `/v1/systemone` y `/v1/decisions`; el modelo nativo se usa con `transformers` y código personalizado (`custom-code`). No se indica compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de servicio usa `-c 4096 -b 4096 -ub 4096 -t 4 --parallel 1`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-2B como base y comparte familia con las variantes Valen-Decision-1.5 de 0.8B, 4B y 9B del mismo autor:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Valen-Decision-1.5-2B-GGUF | 1.888.668.781 | No disponible | Apache 2.0 | GGUF (runtime Valen) |
| Valen-Decision-1.5-0.8B | No disponible | No disponible | No disponible | No disponible |
| Valen-Decision-1.5-4B | No disponible | No disponible | No disponible | No disponible |
| Valen-Decision-1.5-9B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo de texto libre: está diseñado para responder preguntas estructuradas (`choice`, `score`, `noul`, `bbox`) y devolver probabilidades o cajas, no texto conversacional.
- Los datos de entrenamiento no son públicos, por lo que no se pueden auditar sesgos de composición del dataset ni la cobertura idiomática.
- Los idiomas soportados no están declarados en la información disponible.
- El runtime GGUF es propio de Valen (versión 0.2.0) y no es compatible con llama.cpp estándar ni con servidores genéricos; el despliegue exige descargar el binario específico para Linux x86-64.
- La comparación frente al modelo nativo muestra diferencias en caja de hasta 0,1011 (F32) y 0,0992 (Q8_0), y en confianza de bbox de hasta 0,0863 (F32) y 0,0856 (Q8_0); conviene tenerlo en cuenta si se usan cajas en producción.
- El modelo requiere código personalizado (`custom-code`) en `transformers`, lo que puede complicar la integración con herramientas estándar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El tamaño del repositorio es de 15,4 GB, muy superior a los ficheros GGUF individuales, por lo que conviene descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-GGUF
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Artículo arXiv: https://arxiv.org/abs/2612.19976
- Hugging Face Daily Paper: https://huggingface.co/papers/2612.19976
- Demo web y API gratuita: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Repositorio de entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guía GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- Cookbook: API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook: inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook: enrutamiento de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook: cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Cookbook: etiquetado de vídeo: https://valen-team.github.io/cookbook/video-tagging/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
