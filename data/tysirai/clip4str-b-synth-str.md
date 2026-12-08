# tysirai/CLIP4STR-B-Synth-STR

## Resumen

CLIP4STR-B-Synth-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Se trata de una implementacion basada en CLIP4STR, la arquitectura presentada en el paper arXiv:2305.14014, que combina un codificador visual derivado de CLIP con un decodificador de texto para transcribir palabras presentes en imagenes naturales. El sufijo "B" indica que emplea la variante base del backbone visual, y "Synth" que el entrenamiento se ha realizado exclusivamente con datos sinteticos (MJSynth y SynthText).

El modelo resuelve la tarea de image-to-text aplicada a la lectura automatica de rotulos, senalizacion, matricula, carteles y cualquier texto incrustado en fotografias. Con 158.256.318 parametros y un peso de repositorio de 0,6 GB en formato safetensors, es un modelo compacto pensado para despliegue en produccion con requisitos de hardware moderados. Su relevancia actual radica en que ofrece una linea base solida entrenada solo con datos sinteticos, lo que evita dependencias de datasets reales anotados y facilita la reproducibilidad.

La licencia Apache-2.0 tanto para codigo como para pesos lo hace apto para uso comercial sin restricciones adicionales, si bien la procedencia de los datos de entrenamiento figura como desconocida en la model card. El modelo se distribuye a traves de la libreria propietaria `tysirai` y esta integrado en el leaderboard STR del propio autor (version 2026.3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP4STR (codificador visual tipo CLIP + decodificador de texto) |
| Parametros totales | 158.256.318 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CLIP4STR es una arquitectura de reconocimiento de texto en escena que aprovecha un codificador visual preentrenado con objetivos tipo CLIP para extraer representaciones robustas de la imagen de entrada, sobre las que opera un decodificador autorregresivo que genera la secuencia de caracteres. La variante "B" corresponde al tamano base del backbone, lo que explica el recuento de 158 millones de parametros. El modelo esta especializado en la tarea `str/recognition` y produce salida image-to-text.

El entrenamiento se ha realizado unicamente con datos sinteticos: MJSynth y SynthText, segun los tags y la model card. No se documenta en la informacion disponible el numero exacto de tokens o imagenes utilizadas, la composicion detallada del dataset, ni si se aplicaron fases de ajuste fino supervisado, RLHF o DPO (estas ultimas no aplican a un modelo de reconocimiento). Tampoco se detalla si se empleo decodificacion especulativa u otras optimizaciones de inferencia. La ausencia de datos reales en el entrenamiento es una decision de diseno relevante: permite entrenar sin depender de anotaciones manuales costosas, a costa de un rendimiento inferior en dominios alejados de la distribucion sintetica.

## Capacidades

- Reconocimiento de texto en escena (STR): transcribe palabras contenidas en imagenes naturales, incluyendo rotulos, carteles y senalizacion.
- Salida image-to-text: recibe una imagen y devuelve la cadena de texto reconocida.
- Evaluacion en benchmarks estandar de STR: IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L (curve, multi-oriented, artistic).
- No se documenta soporte de tool calling ni function calling (no aplica a un modelo de vision especializado).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el entrenamiento con MJSynth y SynthText sugiere un sesgo hacia texto en caracteres latinos, pero no se confirma.
- No se documentan modos especiales como thinking mode, vision general o audio; la unica modalidad de salida es texto transcrito.

## Casos de uso

- Digitalizacion de documentos y facturas escaneadas: el modelo puede extraer palabras de recortes de imagen con texto impreso, integrándose en pipelines de OCR para digitalizar archivos fisicos con una precision declarada del 96,83 % en IIIT5K.
- Lectura de matricula y senalizacion en imagenes de trafico: adecuado para sistemas de reconocimiento de placas o carteles viales, aunque con cautela por el bajo rendimiento en dominios alejados del sintetico (26,0 % en multi-oriented de Union14M-L).
- Indexacion de contenido visual en plataformas multimedia: permite generar metadatos textuales a partir de texto presente en miniaturas, capturas y fotos, facilitando la busqueda semantica sobre imagenes.
- Automatizacion de la entrada de datos en formularios: a partir de fotografias de campos rellenados o etiquetas, el modelo transcribe el texto para rellenar bases de datos sin intervencion manual.
- Preprocesamiento para sistemas RAG multimodales: la transcripcion de texto en imagenes complementa la extraccion de informacion de documentos escaneados antes de alimentar un indice vectorial.
- Control de calidad en lineas de produccion: lectura de codigos, numeros de lote o etiquetas en fotografias industriales, con despliegue ligero gracias a sus 158 millones de parametros y 0,6 GB de pesos.
- Moderacion de contenido y deteccion de texto ofensivo en imagenes: la transcripcion previa permite aplicar filtros de texto sobre el contenido visual de forma automatizada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index). El campo `verified` es `false` en todas las metricas, por lo que deben tratarse como datos no verificados de forma independiente.

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 96,83 | 99,01 |
| SVT | 94,44 | 97,48 |
| IC03 | 95,32 | 96,92 |
| IC13 | 95,16 | 97,15 |
| IC15 | 83,53 | 92,11 |
| SVTP | 90,39 | 95,11 |
| CUTE80 | 94,44 | 97,48 |
| SVHN | 68,74 | 70,05 |
| COCO-Text-V2 (valid) | 68,93 | 80,75 |
| TextZoom | 92,11 | 95,91 |
| Union14M-L curve | 70,65 | 87,16 |
| Union14M-L multi-oriented | 26,00 | 39,80 |
| Union14M-L artistic | 62,78 | 86,64 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 158 millones de parametros en fp32, los pesos ocupan aproximadamente 0,6 GB; en fp16 o bf16 se reduce a unos 0,3 GB, y en int8 a unos 0,16 GB. La VRAM total depende del tamano de lote y de la resolucion de imagen de entrada, pero en cualquier caso es inferior a 2 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU moderna es suficiente. Una RTX 4090, RTX 3090 o incluso una RTX 3060 pueden ejecutar el modelo con holgura. Para despliegues en servidor, A100 o H100 no son necesarias pero funcionarian sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al usar una libreria propietaria (`tysirai`), no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI. El despliegue requerira el runtime especifico del autor o una integracion manual a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de reconocimiento de texto en escena (como PARSeq, ABINet o TRBA) en los mismos benchmarks, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuacion se indican las dimensiones que si pueden compararse estructuralmente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CLIP4STR-B-Synth-STR | 158.256.318 | no aplica (vision) | Apache-2.0 | Hugging Face (libreria tysirai) |
| Alternativas STR (PARSeq, ABINet, TRBA) | no disponible | no aplica | no disponible | no disponible |

No disponible para una comparativa de rendimiento, contexto y licencia con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento exclusivo con datos sinteticos (MJSynth y SynthText) puede introducir un sesgo hacia tipografias y condiciones de iluminacion propias de esas fuentes, con degradacion en texto real de dominios no representados.
- Riesgo de alucinacion: como todo modelo generativo de transcripcion, puede producir caracteres o palabras plausibles que no aparecen en la imagen, especialmente en recortes de baja calidad o con texto parcialmente ocluido.
- Limitaciones de contexto o idioma: no se documentan los idiomas soportados; el uso de MJSynth y SynthText sugiere un enfoque en caracteres latinos, pero no se confirma. El rendimiento en texto multi-orientado es muy bajo (26,0 % de word accuracy en Union14M-L multi-oriented), lo que limita su uso en escenas no frontales.
- Restricciones de licencia para uso comercial: la licencia Apache-2.0 permite uso comercial de codigo y pesos, pero la procedencia de los datos de entrenamiento figura como desconocida, lo que puede plantear riesgos legales en despliegues comerciales que requieran trazabilidad del dataset.
- Caveats para produccion: las metricas de benchmark estan marcadas como no verificadas (`verified: false`), por lo que conviene validar el modelo con datos propios antes de desplegarlo. Ademas, la dependencia de una libreria propietaria (`tysirai`) puede limitar la portabilidad y la integracion con herramientas estandar del ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CLIP4STR-B-Synth-STR
- Paper CLIP4STR: https://arxiv.org/abs/2305.14014
- Leaderboard de resultados STR del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset MJSynth: no disponible como enlace directo en la informacion proporcionada
- Dataset SynthText: no disponible como enlace directo en la informacion proporcionada
