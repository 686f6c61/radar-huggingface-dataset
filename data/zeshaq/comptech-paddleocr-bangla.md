# zeshaq/comptech-paddleocr-bangla

## Resumen

comptech-paddleocr-bangla 1.0 es un modelo de reconocimiento optico de caracteres (OCR) especializado en escritura manuscrita en bengali de Bangladesh, incluyendo ligaduras (juktakkhor). Lo desarrolla Zahid Eshaque (Comptech Network Systems) como un ajuste fino del modelo `hasanmdsadadul/PaddleOCR-VL-1.6-Bangla`, que a su vez deriva de `PaddlePaddle/PaddleOCR-VL-1.6`. Resuelve un problema concreto: la transcripcion de lineas de texto manuscritas en bengali, un idioma con escasa cobertura en modelos OCR generalistas.

El modelo se distribuye unicamente como pesos (version 1.0), sin el pipeline de segmentacion de documentos ni el procesamiento de tablas que el autor usa en produccion. Su uso previsto es recibir un recorte de una linea de texto y el prompt `OCR:`, devolviendo la transcripcion. No esta disenado para paginas completas sin segmentar.

Con 958,6 millones de parametros, formato safetensors y licencia CC BY-SA 4.0, es relevante para proyectos de digitalizacion de documentos en bengali donde la precision sobre escritura manual es critica: reduce el error de caracteres del 27,61 % al 5,07 % en el conjunto de test publico BN-HTRd respecto a su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaddleOCR-VL (image-text-to-text, vision-language) |
| Parametros totales | 958.588.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | bengali (bn) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint `hasanmdsadadul/PaddleOCR-VL-1.6-Bangla`, entrenado con la receta oficial ERNIEKit para PaddleOCR-VL. La arquitectura subyacente es un modelo vision-language del tipo image-text-to-text (pipeline `image-text-to-text`), con codigo personalizado (`trust_remote_code=True`) para el procesador y el modelo. No se especifica en la informacion disponible el numero de capas, dimensiones ocultas ni mecanismos de atencion concretos.

El entrenamiento utilizo exclusivamente imagenes de lineas del conjunto de entrenamiento de BN-HTRd: 12.008 lineas de entrenamiento y 608 de validacion, tomadas de paginas que no pertenecen al split de test. Se empleo el prompt estandar `OCR:`. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion principal es el ajuste especifico sobre escritura manuscrita bengali con ligaduras, manteniendo el formato de prompt del modelo base.

## Capacidades

- Reconocimiento de texto manuscrito en bengali a nivel de linea, incluyendo ligaduras (juktakkhor).
- Transcripcion de recortes de palabras aisladas, aunque con rendimiento inferior al de lineas (el modelo se entreno solo con lineas).
- Procesamiento de imagenes de documentos escaneados reales, tanto manuscritos como mecanografiados.
- Generacion de texto condicionada a imagen mediante el prompt `OCR:`.
- Soporte de inferencia via Transformers (`AutoModelForImageTextToText`, `AutoProcessor`) y via vLLM con API compatible con OpenAI.
- Capacidad conversacional limitada al patron de prompt del modelo base; no se documentan modos de razonamiento, tool calling ni agentes multi-paso.
- No se documentan capacidades de vision general, audio ni thinking mode.

## Casos de uso

- Digitalizacion de archivos manuscritos bengalies: se recortan lineas de documentos historicos o administrativos y se transcriben con el prompt `OCR:`, aprovechando la reduccion de CER al 5,07 % en BN-HTRd.
- Procesamiento por lotes de formularios rellenados a mano: el modelo transcribe lineas manuscritas de campos de formulario tras un paso de segmentacion, con una tasa de alucinacion del 2,94 % en documentos escaneados reales.
- Extraccion de texto en pipelines de document AI: integrado via vLLM con la API compatible con OpenAI, permite servir el modelo y encadenar la transcripcion con etapas posteriores de extraccion de entidades o indexacion.
- Preservacion de patrimonio cultural: transcripcion de manuscritos bengalies con ligaduras complejas, donde la recuperacion de juktakkhor alcanza el 89,24 % en BN-HTRd.
- Investigacion en OCR multilingue: punto de partida para estudiar el rendimiento de modelos vision-language en escrituras de baja resources, con conjuntos de evaluacion publicos (BN-HTRd, BanglaWriting).
- Automatizacion de la revision de documentos escaneados en entornos con mezcla de texto impreso y manuscrito: util para separar lineas manuscritas y derivarlas a este modelo, manteniendo el modelo base para las impresas (mejor GER en impresos: 0,68 % frente a 2,03 %).
- Evaluacion comparativa de ajustes finos: referencia reproducible para medir el impacto de un fine-tune sobre un modelo OCR base en un idioma especifico.

## Benchmarks y rendimiento

Resultados del checkpoint 1.0 segun la model card. Metricas: GER (grapheme-cluster error rate), CER (character error rate), WER (word error rate); menor es mejor. Conjunct recall: mayor es mejor. "Alucinacion" = salida que comparte menos del 30 % de caracteres con la referencia.

BN-HTRd test (page hold-out, 75 paginas, 2.372 imagenes):

| Split | n | CER % | GER % | WER % | Conjunct recall % |
|---|---:|---:|---:|---:|---:|
| Todas las imagenes (modelo base) | 2.372 | 27,61 | 29,93 | 46,88 | 54,77 |
| Todas las imagenes (este modelo) | 2.372 | 5,07 | 5,94 | 12,94 | 89,24 |
| Lineas (este modelo) | 955 | 4,67 | 5,35 | 11,78 | 90,23 |
| Palabras aisladas (este modelo) | 1.417 | 6,72 | 9,11 | 18,14 | 87,45 |

BanglaWriting, escritores no vistos (1.032 lineas, 260 escritores no vistos en entrenamiento):

| Modelo | n | CER % | GER % | WER % | Conjunct recall % |
|---|---:|---:|---:|---:|---:|
| Base PaddleOCR-VL-1.6-Bangla | 1.032 | 32,88 | 35,52 | 58,58 | 40,11 |
| Este modelo | 1.032 | 11,05 | 12,59 | 26,76 | 77,20 |

Documentos escaneados reales (170 lineas, mezcla de manuscrito e impreso):

| Modelo | n | CER % | GER % | WER % | Conjunct recall % | Alucinacion % |
|---|---:|---:|---:|---:|---:|---:|
| Base PaddleOCR-VL-1.6-Bangla | 170 | 31,98 | 34,20 | 49,26 | 56,42 | 5,88 |
| Este modelo | 170 | 11,82 | 12,61 | 24,53 | 81,60 | 2,94 (5/170) |

Texto impreso (regresion, 1.344 lineas de juktakkhor impreso): este modelo obtiene GER 2,03 % y conjunct recall 96,20 %, frente a GER 0,68 % y 98,17 % del modelo base. Para documentos puramente impresos, el modelo base es mejor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 958,6 millones de parametros en bfloat16, los pesos ocupan aproximadamente 1,9 GB, por lo que la VRAM total depende del procesador de vision y del contexto.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabe en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 o superiores); no se confirma compatibilidad con GPUs de gama baja.
- Cabe en consumer GPU: probable por el tamano de pesos, aunque no se documenta oficialmente.
- Opciones de despliegue: Transformers (con `trust_remote_code=True` y `dtype=torch.bfloat16`) y vLLM (`vllm serve` con `--trust-remote-code`, `--max-num-batched-tokens 16384`, `--no-enable-prefix-caching`, `--mm-processor-cache-gb 0`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (BanglaWriting) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| comptech-paddleocr-bangla 1.0 | 958,6 M | no disponible | 11,05 % | CC BY-SA 4.0 | Hugging Face |
| PaddleOCR-VL-1.6-Bangla (base) | no disponible | no disponible | 32,88 % | no disponible | Hugging Face |
| PaddleOCR-VL-1.6 | no disponible | no disponible | no evaluado en la ficha | no disponible | Hugging Face |

La comparativa se limita a los modelos documentados en la informacion proporcionada. No se dispone de datos de otros modelos OCR bengalies comparables.

## Limitaciones y advertencias

- El modelo esta disenado para recortes de linea, no para paginas completas sin segmentar; requiere un paso previo de segmentacion.
- El rendimiento en escritores no vistos es inferior al de BN-HTRd: en BanglaWriting (todos los escritores no vistos) el CER sube al 11,05 % frente al 5,07 % de BN-HTRd, donde 65 escritores aparecen en entrenamiento y test.
- Peor rendimiento en texto impreso que el modelo base (GER 2,03 % frente a 0,68 %); para documentos puramente impresos conviene usar el modelo base.
- Riesgo de alucinacion: 2,94 % (5 de 170) en documentos escaneados reales, definido como salida con menos del 30 % de caracteres coincidentes con la referencia.
- Solo soporta bengali (bn); no se documentan otros idiomas.
- La licencia CC BY-SA 4.0 exige atribucion y compartir igual; revisar implicaciones para uso comercial y obras derivadas.
- La version 1.0 solo incluye pesos; no se distribuye el pipeline de segmentacion de documentos ni de tablas usado en produccion.
- La configuracion de generacion del checkpoint establece `use_cache=False`; es necesario pasar `use_cache=True` en `generate`.
- Se requiere una version reciente de `transformers` y `trust_remote_code=True`.
- No se documentan sesgos especificos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeshaq/comptech-paddleocr-bangla
- Modelo base: https://huggingface.co/hasanmdsadadul/PaddleOCR-VL-1.6-Bangla
- Modelo original PaddleOCR-VL-1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Dataset BN-HTRd: https://doi.org/10.17632/743k6dm543.4
- Dataset BanglaWriting: https://doi.org/10.17632/r43wkvdk4w.1
