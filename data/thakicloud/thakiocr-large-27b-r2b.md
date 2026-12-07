# ThakiCloud/ThakiOCR-Large-27B-R2B

## Resumen

ThakiOCR-Large-27B-R2B es un adaptador LoRA de rango 32 desarrollado por ThakiCloud sobre el modelo multimodal Qwen/Qwen3.6-27B. Su unica funcion es transcribir una imagen recortada de una unica palabra en coreano a texto, tarea conocida como word-crop OCR. El adaptador reduce la tasa de error por caracter (CER) del 18,04 % del modelo base al 6,01 % sobre un conjunto de desarrollo interno fijo de 2.400 recortes de palabra.

El modelo se publica como research preview, no como producto. La model card es explicita: solo se evaluo la lectura de recortes de una sola palabra; no se probaron OCR de pagina completa, lectura de lineas o parrafos, ni analisis de layout y orden de lectura. Tampoco se midio la generalizacion a fuentes tipograficas nuevas, escritores no vistos, tipos de documento distintos o condiciones de captura diferentes, ya que el conjunto de desarrollo procede de las mismas fuentes que los datos de entrenamiento.

La relevancia de esta publicacion es metodologica: documenta con intervalos de confianza bootstrap pareados la ganancia de una estrategia de muestreo de caracteres dificiles frente a un adaptador anterior con muestreo uniforme (R2-A), y reconoce que esa mejora adicional es estadisticamente fragil. Se distribuye con licencia Apache 2.0 y pesos en formato PEFT sobre safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre transformer multimodal Qwen3.6-27B; 496 modulos LoRA, ninguno en la torre de vision |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.6-27B tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo documenta bf16) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | Qwen/Qwen3.6-27B, revision 6a9e13bd6fc8f0983b9b99948120bc37f49c13e9 |
| Pipeline | image-text-to-text |
| Libreria | peft (transformers >= 5.0, peft >= 0.21) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-27B, un modelo multimodal de tipo image-text-to-text. La intervencion consiste en un LoRA de rango 32 que modifica 496 modulos del modelo base, excluyendo explicitamente la torre de vision: el adaptador ajusta la parte linguistica que genera la transcripcion, no el codificador visual. El entrenamiento se realizo sobre recortes de palabra en coreano procedentes de tres conjuntos de datos, con controles de fuga entre entrenamiento y desarrollo basados en hash de fichero, hash de pixeles decodificados y hash de imagen origen, y con eliminacion de imagenes de entrenamiento casi duplicadas respecto a candidatos de desarrollo (dHash <= 4 y pHash <= 8).

La innovacion tecnica documentada es la estrategia de muestreo de caracteres dificiles, que sustituye el muestreo uniforme del adaptador R2-A. Segun los diagnosticos de la model card, la ganancia adicional de R2-B sobre R2-A proviene sobre todo de digitos y caracteres latinos y de caracteres vistos entre 5 y 49 veces en entrenamiento; no aparece en caracteres vistos 4 veces o menos. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Transcripcion de una unica palabra coreana a partir de una imagen recortada, con salida de solo texto.
- Manejo de distintas fuentes de imagen dentro del conjunto evaluado: escritura manual (fuentes 91 y 605), texto impreso (fuente 105) y texto de escena (scene text).
- Reduccion de inserciones de caracteres respecto al modelo base: la tasa de insercion del 18,6 % en escritura manual de la fuente 91 desaparece tras el ajuste.
- Operacion en modo no thinking: el protocolo exige `enable_thinking=False` en la plantilla de chat.
- No soporta, segun la documentacion disponible, OCR de pagina completa, lectura de lineas o parrafos, analisis de layout ni orden de lectura.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del coreano para esta tarea.

## Casos de uso

- Digitalizacion de formularios manuscritos coreanos campo a campo: el modelo transcribe cada recorte de palabra de forma aislada, lo que encaja con pipelines que ya segmentan el documento en celdas antes de invocar al OCR.
- Lectura de numeros de serie, referencias o codigos alfanumericos en etiquetas: la ganancia del adaptador se concentra en digitos y caracteres latinos, lo que lo hace util para este tipo de campos.
- Procesamiento de texto de escena en coreano: con un CER del 6,57 % en la fuente de scene text, sirve para extraer palabras sueltas de carteles o rotulos ya recortados.
- Enriquecimiento de archivos historicos con escritura manual: sobre la fuente 91 el CER baja del 37,77 % al 12,27 %, util para indexacion asistida con revision humana posterior.
- Anotacion semiautomatica de corpus OCR: el modelo puede preetiquetar recortes de palabra y un revisor humano corregir los errores, dado el 85,2 % de exact-match a nivel de palabra completa.
- Evaluacion comparativa de adaptadores OCR: sirve como referencia reproducible para medir el efecto del muestreo de caracteres dificiles frente a muestreo uniforme en tareas de reconocimiento de caracteres.
- Extraccion de campos en facturas o tickets coreanos ya segmentados: cada palabra o token se procesa por separado con el prompt fijo documentado.

## Benchmarks y rendimiento

CER por recorte de palabra sobre el conjunto de desarrollo fijo de 2.400 recortes (600 por fuente), tras normalizacion Unicode NFC y eliminacion de espacios. Menor es mejor.

| Modelo | Global (2.400) | Manuscrito 91 | Manuscrito 605 | Impreso 91 | Scene text 105 |
|---|---|---|---|---|---|
| Qwen3.6-27B (base, mismo prompt) | 18,04 % | 37,77 % | 23,76 % | 6,54 % | 10,38 % |
| R2-A (muestreo uniforme, referencia) | 6,42 % | 12,19 % | 6,31 % | 2,23 % | 6,71 % |
| R2-B (esta publicacion) | 6,01 % | 12,27 % | 5,53 % | 1,61 % | 6,57 % |

Tasa de coincidencia exacta (palabra completa correcta), todas las fuentes: base 72,7 %, R2-A 84,0 %, R2-B 85,2 %.

Diferencias pareadas con intervalo de confianza del 95 % (bootstrap pareado estratificado sobre los 2.400 identificadores, 2.000 remuestreos, preregistrado):

| Comparacion | Diferencia (pp) | IC 95 % |
|---|---|---|
| R2-B vs base, todas las fuentes | -12,03 | [-14,88, -9,73] |
| R2-B vs R2-A, todas las fuentes | -0,41 | [-0,82, -0,03] |
| R2-B vs R2-A, manuscrito 91 | +0,08 | [-0,89, +0,92] (cluster por escritor) |

La ganancia de R2-B sobre R2-A es fragil: el limite superior del IC queda cerca de cero y alcanza 0,0 en un analisis de sensibilidad que elimina 274 candidatos casi duplicados. En la fuente 91 de escritura manual, R2-B no supera a R2-A.

## Requisitos de hardware

- VRAM estimada: unos 53 GB de memoria GPU en bf16 con batch 1, segun medicion interna del autor.
- GPU recomendadas: NVIDIA B200 para la latencia medida; por memoria, se requiere una GPU con al menos 53 GB, como A100 80 GB, H100 80 GB o B200.
- No cabe en GPU de consumo convencionales de 24 GB (RTX 4090) en bf16 sin cuantizacion, y la model card no documenta variantes cuantizadas.
- Opciones de despliegue: transformers >= 5.0 con PEFT >= 0.21 y el script `inference_example.py` incluido; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: mediana de aproximadamente 0,46 s por recorte en una NVIDIA B200, batch 1, medicion interna no orientada a serving.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER global (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiOCR-Large-27B-R2B | LoRA r32 sobre 27B | No disponible | 6,01 % | Apache 2.0 | Hugging Face (research preview) |
| ThakiOCR-Large-27B-R2-A | LoRA sobre 27B | No disponible | 6,42 % | No disponible | Referencia interna citada en la model card |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | 18,04 % | No disponible | Hugging Face |

El autor declara explicitamente que no realizo una comparacion head-to-head con modelos OCR especializados bajo un protocolo comun, por lo que no se dispone de datos comparativos frente a alternativas especializadas.

## Limitaciones y advertencias

- Solo procesa recortes de una unica palabra; no se evaluo OCR de pagina completa, lineas, parrafos, layout ni orden de lectura.
- Generalizacion no probada a fuentes tipograficas nuevas, escritores no vistos, tipos de documento nuevos o condiciones de captura distintas.
- El conjunto de desarrollo procede de las mismas fuentes que el entrenamiento (splits de validacion oficiales), por lo que no es un test independiente.
- La mejora de R2-B sobre R2-A es estadisticamente fragil: el limite superior del IC alcanza cero en el analisis de sensibilidad y no hay mejora en la fuente 91 de escritura manual.
- No hay evidencia de mejora sobre caracteres vistos 4 veces o menos en entrenamiento.
- El protocolo de inferencia esta fijado: prompt coreano literal, `enable_thinking=False`, decodificacion greedy con `do_sample=False`, `max_new_tokens=64`, limites de pixeles 64x64 a 1024x1024 y bf16. Otros ajustes no fueron evaluados.
- El modelo base activa muestreo por defecto en `generation_config.json`; es obligatorio pasar `do_sample=False` de forma explicita.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni restricciones adicionales de licencia comercial mas alla de Apache 2.0.
- El adaptador debe cargarse con la revision exacta del modelo base fijada por el autor para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiOCR-Large-27B-R2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Model card en coreano: https://huggingface.co/ThakiCloud/ThakiOCR-Large-27B-R2B/blob/main/MODEL_CARD.ko.md
- Script de inferencia: https://huggingface.co/ThakiCloud/ThakiOCR-Large-27B-R2B/blob/main/inference_example.py
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
