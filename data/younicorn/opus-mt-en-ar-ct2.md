# Younicorn/opus-mt-en-ar-CT2

## Resumen

`Younicorn/opus-mt-en-ar-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-ar`, orientado a la traduccion de ingles a arabe. El modelo original pertenece a la familia OPUS-MT desarrollada por el grupo Language Technology de la Universidad de Helsinki, basada en la arquitectura MarianNMT (transformer encoder-decoder) y entrenada sobre corpus paralelos de OPUS.

La contribucion de esta ficha no es un nuevo entrenamiento, sino un empaquetado optimizado para inferencia: dos carpetas (`float16/` e `int8_float16/`) con pesos cuantizados en formato CTranslate2, pensadas para ejecutarse en CPU y GPU con bajo consumo de memoria (473 MB y 377 MB respectivamente en carga ligera segun el autor). El repositorio ocupa 0,2 GB.

Es relevante para desarrolladores que necesiten un traductor en-ar ligero, desplegable en entornos con recursos limitados y con soporte nativo de CTranslate2, que permite elegir el tipo de computo en tiempo de carga (`float16`, `bfloat16`, `int8_float16`, `int8`, `float32`, etc.). El modelo se publico el 26 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianNMT, modelo base Helsinki-NLP/opus-mt-en-ar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (159 MB), int8_float16 (83 MB); carga configurable en float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | ingles (en) y arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo subyacente, `Helsinki-NLP/opus-mt-en-ar`, es un transformer encoder-decoder de la familia OPUS-MT (MarianNMT), entrenado por el grupo de Language Technology de la Universidad de Helsinki sobre datos paralelos agregados del proyecto OPUS. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; tampoco indica el numero de parametros del modelo base.

La innovacion de esta publicacion es puramente de despliegue: se han generado dos artefactos CTranslate2 a partir del modelo base. La carpeta `float16/` (159 MB) admite carga en tipos float16, bfloat16, los distintos modos int8 y float32, asi como int16 para CPUs Intel. La carpeta `int8_float16/` (83 MB, aproximadamente la mitad de descarga) se carga en los tipos int8. El autor indica que el tipo de computo se elige en el momento de la carga, lo que permite ajustar precision y velocidad sin cambiar de carpeta en el caso de `float16/`.

## Capacidades

- Traduccion automatica de texto de ingles a arabe (pipeline `translation`).
- Inferencia optimizada con CTranslate2 en CPU y GPU (CUDA).
- Seleccion del tipo de computo en tiempo de carga para equilibrar calidad y rendimiento.
- Cuantizacion int8 con perdida minima de calidad segun los datos del autor (chrf 52,65 frente a 52,93 en float16 sobre FLEURS en-ar).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentacion tecnica en ingles a arabe: el modelo puede procesar lotes de frases o parrafos mediante CTranslate2 con un consumo de memoria inferior a 500 MB, adecuado para servicios de traduccion por lotes en servidores modestos.
- Localizacion de interfaces y contenidos web: integrado en un pipeline de preprocesado que segmenta el texto y lo traduce frase a frase, aprovechando el rendimiento de hasta 246,8 frases por segundo en GPU medido por el autor.
- Traduccion en tiempo real de mensajes de atencion al cliente: con 377 MB de memoria en int8_float16, puede desplegarse junto a otros servicios en una sola GPU consumer o incluso en CPU.
- Procesamiento de noticias y contenidos editoriales en ingles para publicacion en arabe: util para medios que necesitan traduccion masiva con control de costes, dado el reducido tamano de los pesos.
- Enriquecimiento de datasets multilingues: traduccion automatica de corpus en ingles a arabe para generar datos de entrenamiento o evaluacion en tareas posteriores.
- Despliegue en entornos con GPU limitada (por ejemplo, una RTX 4070 Ti de 12 GB compartida entre varios modelos): el modelo ocupa una fraccion minima de la VRAM, como demuestran las mediciones del autor.
- Traduccion offline en dispositivos con CPU Intel: la posibilidad de cargar en int16 o int8 permite ejecutar el modelo sin GPU en equipos de escritorio.

## Benchmarks y rendimiento

El autor publica mediciones propias sobre FLEURS en-ar (metrica chrf) y velocidad en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (chrf, FLEURS en-ar) | Velocidad (GPU) | Memoria en carga ligera |
|---|---|---|---|---|
| `float16/` | 159 MB | 52,93 | 246,8 frases/s | 473 MB |
| `int8_float16/` | 83 MB | 52,65 | 190,5 frases/s | 377 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU) en la informacion disponible. La memoria indicada corresponde a carga ligera; lotes mayores incrementan el consumo.

## Requisitos de hardware

- VRAM estimada: 473 MB en carga ligera para `float16/` y 377 MB para `int8_float16/` (mediciones del autor en RTX 4070 Ti); con lotes grandes el consumo aumenta.
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB de VRAM libre; el autor valida en NVIDIA RTX 4070 Ti (12 GB). Tambien funciona en CPU.
- Cabe en cualquier GPU consumer actual (GTX 1060 en adelante, RTX 20/30/40, etc.) y en CPUs con soporte para int8/int16 (incluidas Intel con int16).
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo, con backend CUDA y CPU); no se documentan conversiones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: 246,8 frases/s (float16) y 190,5 frases/s (int8_float16) en GPU RTX 4070 Ti; no se proporcionan datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Calidad (chrf FLEURS en-ar) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-ar-CT2 | no disponible | no disponible | en, ar | 52,93 (float16) / 52,65 (int8) | Apache 2.0 | Hugging Face, formato CTranslate2 |
| Helsinki-NLP/opus-mt-en-ar | no disponible | no disponible | en, ar | no disponible en la informacion | Apache 2.0 | Hugging Face, formato original (transformers) |
| Otros modelos de traduccion en-ar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta conversion; no se dispone de datos de alternativas como NLLB, M2M-100 o modelos comerciales en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce de ingles a arabe; no soporta la direccion inversa ni otros pares de idiomas.
- No se documenta la longitud maxima de contexto; los modelos OPUS-MT suelen estar limitados a frases o parrafos cortos, por lo que textos largos deben segmentarse.
- Riesgo de alucinacion y errores en nombres propios, terminologia especializada y dominios tecnicos, comun en modelos de traduccion de este tamano.
- Posibles sesgos derivados de los corpus paralelos de OPUS, que no se detallan en la model card.
- La calidad se ha medido unicamente con chrf sobre FLEURS en-ar; no hay evaluaciones con BLEU, COMET ni en otros dominios.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio no tiene descargas ni likes, y la validacion es limitada a las mediciones del propio autor en una unica GPU.
- No hay soporte documentado para fine-tuning directo sobre los pesos CTranslate2; para reentrenar habria que partir del modelo base en formato transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-ar-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ar
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Proyecto OPUS-MT (Universidad de Helsinki): https://github.com/Helsinki-NLP/OPUS-MT-train
