# Younicorn/opus-mt-nl-en-CT2

## Resumen

`Younicorn/opus-mt-nl-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica neuronal `Helsinki-NLP/opus-mt-nl-en`, que traduce de neerlandes (nl) a ingles (en). Publicado el 26 de diciembre de 2026 por el usuario Younicorn, el repositorio empaqueta dos variantes de pesos ya convertidos (`float16/` e `int8_float16/`) para su uso directo con CTranslate2 y CUDA o CPU.

El valor diferencial no esta en el modelo de traduccion en si, sino en el formato de despliegue: los pesos vienen cuantizados en int8 y float16, lo que reduce el tamano de descarga a 84-162 MB y la memoria en ejecucion a unos 409-473 MB, con una perdida minima de calidad (chrf de 57,85 frente a 57,99 en el original float16, medido sobre fleurs nl-en).

Se trata, por tanto, de un recurso orientado a inferencia en produccion o en entornos con recursos limitados, no de un modelo nuevo entrenado desde cero: hereda la arquitectura y el conocimiento de Helsinki-NLP y solo cambia el formato y la precision de los pesos. Es relevante para quien necesite un traductor nl->en ligero, rapido (hasta 247 frases/s en GPU) y desplegable con CTranslate2 sin pasar por la conversion manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de Helsinki-NLP/opus-mt-nl-en; no se detalla en la informacion disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (este ultimo para CPU Intel); dos carpetas: `float16/` e `int8_float16/` |
| Idiomas soportados | Neerlandes (nl) como origen, ingles (en) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelo convertido, libreria `ctranslate2`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-nl-en`, un modelo de traduccion de la familia OPUS-MT de Helsinki-NLP, basado en la arquitectura transformer encoder-decoder estandar para traduccion neuronal. La informacion proporcionada no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el volumen o composicion exacta de los datos de entrenamiento.

Lo aportado por este repositorio es la conversion a CTranslate2: dos carpetas de pesos (`float16/`, 162 MB, e `int8_float16/`, 84 MB) y la posibilidad de elegir el tipo de computo en el momento de la carga. La carpeta `float16/` admite carga en float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (Intel); la carpeta `int8_float16/` admite los tipos int8. No se indica que haya habido reentrenamiento, fine-tuning adicional ni RLHF: es una conversion de formato y cuantizacion del modelo base.

## Capacidades

- Traduccion automatica de texto de neerlandes a ingles (pipeline `translation`).
- Inferencia en GPU (CUDA) y en CPU mediante CTranslate2.
- Seleccion de precision en tiempo de carga: hasta ocho tipos de computo distintos con la carpeta float16.
- Reduccion de memoria y de tamano de descarga con la variante int8_float16 (84 MB, 409 MB en ejecucion).
- Traduccion por lotes con alto rendimiento (hasta 247,1 frases/s en GPU RTX 4070 Ti, 12 GB).
- No se documentan capacidad de generacion libre, razonamiento, codigo, tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de contenido web o documentacion neerlandesa en pipelines de ingesta: el modelo procesa frases con alto throughput (190-247 frases/s en GPU) y una huella de memoria inferior a 500 MB, adecuado para traducir grandes volumenes en servidores modestos.
- Servicio de traduccion en produccion con CTranslate2 y CUDA: la carpeta int8_float16 ocupa 84 MB en disco y 409 MB en memoria, lo que permite desplegar varias instancias o compartir GPU con otros servicios.
- Inferencia en CPU con cuantizacion int16 (CPU Intel) o int8: la naturaleza ligera del modelo permite servir traducciones en maquinas sin GPU.
- Preprocesado multilingue para modelos posteriores: traducir texto neerlandes a ingles antes de enviarlo a pipelines de analisis o clasificacion entrenados en ingles.
- Traduccion en tiempo real de mensajes o tickets en sistemas de atencion al cliente neerlandeses hacia ingles para agentes o equipos internos.
- Evaluacion y punto de partida para quien necesite un traductor nl->en ya convertido a CTranslate2 sin realizar la conversion manual.

## Benchmarks y rendimiento

Datos medidos por el autor nVidia RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (fleurs nl-en, chrf) | Velocidad | Memoria en ejecucion |
|---|---|---|---|---|
| `float16/` | 162 MB | 57,99 | 247,1 frases/s (GPU) | 473 MB |
| `int8_float16/` | 84 MB | 57,85 | 190,0 frases/s (GPU) | 409 MB |

La memoria indicada corresponde a carga ligera; lotes mayores incrementan el consumo. No hay otros benchmarks publicados en la informacion disponible (MMLU, HumanEval, GSM8K, etc. no aplican a un modelo de traduccion y no se reportan).

## Requisitos de hardware

- VRAM/memoria estimada en inferencia: 473 MB en ejecucion con `float16/` y 409 MB con `int8_float16/` (carga ligera; lotes mayores consumen mas).
- GPU recomendada para las cifras reportadas: NVIDIA RTX 4070 Ti (12 GB). No hay datos para A100, H100 u otras GPU en la informacion disponible.
- Cabe con holgura en cualquier GPU de consumo moderna: el uso en memoria esta alrededor de medio gigabyte, muy por debajo de los 8-12 GB tipicos de tarjetas de gama media.
- Despliegue: CTranslate2 (libreria nativa `ctranslate2`) con backend CUDA o CPU. No se documentan soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: 247,1 frases/s (float16) y 190,0 frases/s (int8_float16) en GPU RTX 4070 Ti. No se reportan datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-nl-en-CT2` | No disponible | No disponible | chrf 57,99 / 57,85 (fleurs nl-en) | Apache 2.0 | CTranslate2 (float16, int8) |
| `Helsinki-NLP/opus-mt-nl-en` (modelo base) | No disponible | No disponible | No reportada en la informacion disponible | No disponible | No disponible |

No se dispone de datos sobre otros modelos comparables (Marian MT alternativos, NLLB, etc.) en la informacion proporcionada. La unica comparacion directa posible es con el modelo base, del que este repositorio es una conversion cuantizada; la calidad reportada (chrf 57,99 en float16, 57,85 en int8_float16) permite al usuario elegir el equilibrio entre velocidad, memoria y fidelidad.

## Limitaciones y advertencias

- Direccion unica: solo traduce de nl a en; no soporta traduccion en sentido inverso.
- Modelo pequeno de dominio general: puede degradar la calidad en textos tecnicos, jerga especializada o dominios muy concretos, y presentar sesgos entrenamiento del corpus OPUS (no se detalla su composicion).
- Riesgo de alucinacion y errores de traduccion: como cualquier modelo neuronal de traduccion, puede omitir contenido, inventar detalles o perder matices, especialmente en frases largas o ambiguas.
- No se dispone de informacion sobre longitud maxima de secuencia; frases o documentos largos pueden requerir segmentacion previa.
- Los datos de rendimiento corresponden a una unica GPU (RTX 4070 Ti) y a una carga ligera; el throughput real dependera del hardware y del tamano de lote.
- El repositorio tiene 0 descargas y fue creado recientemente (26 de diciembre de 2026); no hay evidencia publica de validacion por terceros.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar la licencia del modelo base y los terminos de los datos OPUS empleados originalmente.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-nl-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-nl-en
- CTranslate2 (libreria de inferencia): https://github.com/OpenNMT/CTranslate2
