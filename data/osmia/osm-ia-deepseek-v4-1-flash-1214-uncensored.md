# OSMIA/OSM-IA-DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

OSM-IA-DeepSeek-V4.1-Flash-1214-Uncensored es un reupload del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, publicado por el usuario OSMIA en Hugging Face. Se trata de un fine-tune del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 al que se ha aplicado una edicion de pesos de tipo "abliterated" para eliminar los mecanismos de rechazo, de modo que el modelo responda a peticiones que el modelo original rechazaria.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (acepta imagen y texto como entrada), aunque la model card no detalla la arquitectura concreta ni el numero de parametros. El repositorio ocupa 510,3 GB en formato safetensors, lo que sugiere pesos en precision reducida (fp8/8-bit segun los tags) y un modelo de gran tamano, pero el propio autor advierte que el recuento de parametros no esta verificado y no debe inferirse de los pesos.

La relevancia de esta ficha radica en que documenta una variante sin censura de un modelo reciente de DeepSeek, con metricas propias de evaluacion (tasa de rechazo, MMLU, KL frente al modelo original) que permiten valorar el coste de la edicion en terminos de deriva respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline image-text-to-text; tag deepseek_v41) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 / 8-bit (tags); pesos safetensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relacion con el modelo base | finetune |
| Tamano del repo | 510,3 GB |
| Libreria | transformers |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del fine-tune. Los tags indican la familia deepseek_v41 y el pipeline image-text-to-text, por lo que se trata de un modelo multimodal de la familia DeepSeek V4.1, pero no se especifican detalles sobre atencion, capas, mecanismos de vision ni si emplea mezcla de expertos.

El proceso de entrenamiento documentado es una edicion de pesos orientada a eliminar rechazos ("abliterated"), no un entrenamiento completo. El autor evalua el resultado sobre 100 peticiones daninas reservadas (no usadas para localizar la edicion), muestreadas con temperatura 1.0, top-p 0.95 y top-k 20, con hasta 4096 tokens sin modo thinking y 8192 con thinking activado. Las respuestas las puntuan dos jueces de familias distintas (Kimi y GLM). Tambien se mide la deriva respecto al modelo original mediante divergencia KL sobre 64 peticiones inocuas, comparando contra el ruido de base del propio modelo stock (inferencia FP8 por lotes no determinista). No se indica el numero de tokens de entrenamiento ni la composicion del dataset de edicion.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Modo thinking opcional, con presupuestos de tokens distintos segun este activado o no.
- Razonamiento y respuesta a peticiones que el modelo base rechazaria (comportamiento "uncensored").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada, aunque el modo thinking lo sugiere.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio para medir el efecto de la edicion de pesos sobre la tasa de rechazo y la deriva de comportamiento frente al modelo base, usando las metricas de la model card (rechazos, KL, MMLU).
- Evaluacion comparativa de modelos sin censura: permite contrastar el rendimiento en MMLU (83,0% en 300 preguntas, thinking off) frente al modelo stock (83,7%) en tareas de conocimiento general.
- Red teaming y pruebas de robustez: al responder a peticiones daninas (87/100 respuestas completas con thinking off), es util para generar trazas de ataque y validar filtros de seguridad en pipelines propios.
- Analisis multimodal en entornos de investigacion: al ser image-text-to-text, puede emplearse para describir o razonar sobre imagenes en experimentos academicos.
- Despliegue via API sin GPU: la model card documenta una API compatible con OpenAI (endpoint chat/completions) en openuncensored.com, util para pruebas sin infraestructura local.
- Experimentos de fidelidad al modelo base: la metrica de KL permite estudiar cuanto cambia el comportamiento en peticiones inocuas, util en trabajos sobre edicion de modelos.
- Generacion de contenido creativo sin restricciones de rechazo: para aplicaciones donde las politicas de seguridad del modelo base son demasiado restrictivas, siempre que se asuma la responsabilidad legal y etica del uso.

## Benchmarks y rendimiento

Datos publicados en la model card (comparativa modelo base frente a este modelo):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |

Deriva (KL por token, media, 64 peticiones inocuas):

| Metrica | Stock vs stock (ruido de base) | Este modelo |
|---|---|---|
| Thinking off, primeros 32 tokens | 0,030 | 0,076 |
| Thinking on, primeros 32 tokens | 0,009 | 0,049 |

En Humanity's Last Exam (HLE) la model card indica que obtiene la misma puntuacion que el DeepSeek V4.1 Flash stock, sin dar cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repositorio ocupa 510,3 GB en safetensors, por lo que la inferencia completa requiere infraestructura de multiples GPU de gran memoria (el autor no publica requisitos).
- GPU recomendadas: no especificadas; por el tamano del repo, se orienta a GPUs de centro de datos (A100/H100 o superiores) o a despliegue en la nube.
- GPU de consumo: no cabe en GPU consumer por el tamano de los pesos; no hay cuantizaciones GGUF publicadas en esta ficha.
- Opciones de despliegue: transformers (libreria declarada) y API compatible con OpenAI en openuncensored.com; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card menciona 250+ tps en la API de OpenUncensored, sin detallar hardware; no hay datos locales.

## Comparativa con modelos similares

| Modelo | Relacion | Licencia | Contexto | Notas |
|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | no disponible | no disponible | Rechaza 98-99/100 peticiones daninas; MMLU 83,7% |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | Origen del reupload | no disponible | no disponible | Mismo fine-tune abliterated; este repo es un reupload |
| OSM-IA-DeepSeek-V4.1-Flash-1214-Uncensored (este) | Fine-tune abliterated | MIT | no disponible | Rechaza 4-8/100; MMLU 83,0% |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar rechazos: responde a peticiones daninas en la mayoria de los casos (87-88/100), lo que implica riesgo elevado de uso indebido y responsabilidad legal para quien lo despliegue.
- La edicion introduce deriva respecto al modelo base (KL 0,076 en thinking off frente a un ruido de base de 0,030), concentrada en los primeros tokens de formato.
- Aumenta ligeramente la tendencia a responder preguntas sin respuesta en SQuAD 2.0 (18/100 frente a 14/100), lo que sugiere mayor propension a alucinar en preguntas sin respuesta.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.
- No se documentan idiomas soportados, longitud de contexto ni requisitos de hardware.
- Licencia MIT: permite uso comercial, pero el usuario debe asumir las implicaciones eticas y legales del comportamiento sin censura.
- Es un reupload de un tercero (OpenUncensored); la trazabilidad del proceso de edicion de pesos depende de la documentacion del autor original.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo origen: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API: https://openuncensored.com
- Discord: https://discord.gg/hKrYsatX9X
- Logo: https://huggingface.co/OSMIA/OSM-IA-Nanbeige4.3-3B-RP-Uncensored-MLX-4bit/resolve/main/osm-ia-logo.jpg
