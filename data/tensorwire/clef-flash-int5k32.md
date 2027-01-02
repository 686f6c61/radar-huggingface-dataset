# tensorwire/Clef-Flash-int5k32

## Resumen

Clef-Flash-int5k32 es una cuantización a 5 bits del modelo Cloudflare/clef-flash, realizada por Tensorwire y publicada en Hugging Face. El modelo original es un decisor de clasificación de texto que recibe un estado y preguntas tipadas, y devuelve una probabilidad para cada opción permitida; no es un modelo conversacional. Esta versión sustituye los pesos BF16/FP16 de las capas lineales y la cabeza de salida del modelo de lenguaje por el formato propietario int5k32, un esquema de bloques de 32 pesos con escala y mínimo de 6 bits, más dos factores FP16 por grupo de 256.

La relevancia de esta ficha radica en que el formato int5k32 reduce el tamaño de los pesos a 5,5 bits por parámetro, pero exige el motor Tensorwire: no se puede cargar con transformers ni vLLM, y no es un GGUF para llama.cpp. El repositorio ocupa 9,44 GB e incluye 32 archivos de capa, el esqueleto de embeddings y head, la torre de visión en FP16 y la cabeza conjunta en FP16 y FP32. La precisión medida en el conjunto typed-decisions es del 70,95 %, frente al 71,0 % del original.

El modelo base es de tipo small y está etiquetado como text-classification, con licencia Apache-2.0. La versión cuantizada mantiene la misma licencia y conserva los archivos del maker sin cambios, pero las puntuaciones de benchmark publicadas en la tarjeta original corresponden a los pesos originales, no a esta forma.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal y torre de visión (según referencias a "linear attention layers" y "picture tower" en la model card) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens por petición en el motor Tensorwire |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso en capas lineales y cabeza de salida), FP16 para embeddings, torre de visión y normas, FP32 para algunos tensores pequeños de atención lineal |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con diseño de un archivo por capa (L00000 a L00031), skeleton.safetensors, vision.safetensors, head-f16/, head-f32/, chain-freeze.json, model.safetensors.index.json, MANIFEST.md5 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash emplea una arquitectura transformer con capas de atención lineal y una torre de visión, según se deduce de la descripción de los tensores incluidos. La cuantización int5k32 divide cada fila de una matriz de pesos en grupos de 256 pesos y estos en 8 bloques de 32; cada peso se almacena como entero de 5 bits, cada bloque tiene una escala y un mínimo de 6 bits, y cada grupo tiene dos factores FP16. El resultado es 5,5 bits por peso. La estructura de bloques es la de Q5_K de llama.cpp, pero el orden de bytes es propio de Tensorwire.

Los pesos de las capas lineales y la cabeza de salida del modelo de lenguaje están en int5k32; los embeddings, la torre de visión y la mayoría de las normas están en FP16; algunos tensores pequeños de las capas de atención lineal están en FP32. La cabeza conjunta (joint schema head) se incluye en FP16 para ejecución en GPU y en FP32 para verificación en el arranque. En la conversión de BF16 a FP16 se perdieron bits en valores muy pequeños, y en la cabeza FP16 cambiaron 38.602 de 121.762.820 valores (0,03 %) en menos de 0,00000003 cada uno. No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO en el modelo original.

## Capacidades

- Clasificación de texto con preguntas tipadas: recibe un estado y una serie de preguntas con opciones permitidas y devuelve una probabilidad por opción.
- Decisión estructurada: según la model card, "el modelo decide, no es un modelo de chat".
- Entrada de texto y JSON en el motor Tensorwire.
- Torre de visión presente en los archivos (vision.safetensors), aunque el motor Tensorwire rechaza peticiones con imágenes o vídeo.
- Atención lineal en determinadas capas, según la descripción de los tensores FP32.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modo thinking.

## Casos de uso

- Clasificación documental estructurada: el modelo recibe un estado textual y preguntas tipadas con opciones, y devuelve probabilidades por opción, lo que permite integrarlo en pipelines de extracción y clasificación.
- Moderación y enrutado de contenido: ante un texto de entrada, formular preguntas tipadas (categoría, riesgo, idioma) y usar las probabilidades para decidir la acción.
- Triage de tickets y solicitudes: clasificar cada solicitud en categorías predefinidas con umbrales de probabilidad configurables, usando la ventana de 16.384 tokens para incluir contexto extenso.
- Evaluación de formularios y encuestas: mapear respuestas abiertas a opciones cerradas mediante preguntas tipadas, con la ventaja de que el modelo devuelve distribuciones de probabilidad.
- Extracción de campos con opciones cerradas: formular preguntas del tipo "¿qué opción describe este campo?" sobre un estado JSON y usar la opción de mayor probabilidad.
- Verificación de calidad en anotación: comparar la decisión del modelo con la etiqueta humana y usar el desacuerdo como señal para revisión, con un 96,8 % de coincidencia de opción con el modelo original.
- Prototipado de pipelines de decisión en local: al ocupar 9,44 GB en disco y requerir el motor Tensorwire, es viable en estaciones de trabajo para pruebas de concepto sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

| Prueba | Clef-Flash-int5k32 | Cloudflare/clef-flash (original) |
|---|---|---|
| typed-decisions (2.000 decisiones) | 70,95 % | 71,0 % |
| Coincidencia de opción con el original | 96,8 % | — |

Las cifras se midieron con caché KV de 8 bits y con caché KV FP16 completa, con el mismo resultado en ambos casos. En 35 de las 2.000 decisiones la respuesta del conjunto de prueba es un empate y cada opción empatada cuenta como correcta. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para esta versión; las puntuaciones de la tarjeta original corresponden a los pesos originales en el software del maker.

## Requisitos de hardware

- Tamaño en disco: 9,44 GB en total (5,46 GB en int5k32, 3,19 GB en FP16, 0,49 GB en FP32).
- No se dispone de cifras de VRAM estimada en la información proporcionada; el recuento de parámetros no está verificado y no se debe inferir a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del motor Tensorwire, no de un runtime estándar.
- Despliegue: exclusivamente mediante el motor Tensorwire. No es compatible con transformers, vLLM ni llama.cpp (no es un archivo GGUF). Los archivos .safetensors se abren con cualquier lector de safetensors, pero no se cargan como modelo en transformers ni vLLM.
- Latencia y throughput: no disponibles.
- Límite operativo: una petición admite como máximo 16.384 tokens en el motor Tensorwire.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Clef-Flash-int5k32 | No disponible (recuento sin verificar) | 16.384 tokens en Tensorwire | 70,95 % en typed-decisions | Apache-2.0 | Hugging Face, requiere motor Tensorwire |
| Cloudflare/clef-flash | No disponible | No disponible | 71,0 % en typed-decisions | Apache-2.0 | Hugging Face, software del maker |
| Otros modelos de clasificación comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base Cloudflare/clef-flash: misma licencia, misma tarea y precisión prácticamente idéntica (70,95 % frente a 71,0 %), con la diferencia de que esta versión reduce el espacio en disco mediante int5k32 a cambio de exigir un motor propietario. No se identifican en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan a los originales pero no son iguales; las respuestas pueden diferir de las del modelo original.
- El formato requiere el motor Tensorwire: transformers y vLLM no pueden cargar este layout como modelo, y no es un GGUF para llama.cpp.
- El motor Tensorwire rechaza peticiones con imágenes o vídeo, aunque la torre de visión esté incluida en los archivos.
- Límite de 16.384 tokens por petición en el motor Tensorwire.
- El modelo decide, no conversa: la interfaz espera un estado y preguntas tipadas, y devuelve probabilidades por opción permitida.
- No se incluyen processor_config.json ni joint_schema_model.py del maker, porque el motor Tensorwire no los lee.
- La conversión de BF16 a FP16 pierde bits en valores muy pequeños de los tensores FP16.
- Las puntuaciones de benchmark de la tarjeta original pertenecen a los pesos originales con el software del maker, no a esta forma cuantizada.
- Las limitaciones, riesgos y recomendaciones de uso de la tarjeta original siguen aplicando.
- La licencia es Apache-2.0, igual que la original; Tensorwire realizó los cambios descritos y Cloudflare no ha revisado esta versión.
- La información no detalla sesgos conocidos ni riesgos de alucinación específicos de esta versión; dichos riesgos se remiten a la tarjeta original.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/tensorwire/Clef-Flash-int5k32
- Modelo base en Hugging Face: https://huggingface.co/Cloudflare/clef-flash
- Repositorio Tensorwire: no disponible
- Artículos, papers o demos adicionales: no disponibles en la información proporcionada
