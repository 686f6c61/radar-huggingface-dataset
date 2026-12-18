# Younicorn/barthez-orangesum-abstract-CT2

## Resumen

barthez-orangesum-abstract-CT2 es una conversion a CTranslate2 del modelo moussaKam/barthez-orangesum-abstract, un modelo de resumen abstractivo en frances basado en la arquitectura BARThez (derivada de BART) y entrenado sobre el corpus OrangeSum. El autor de la conversion es Younicorn, que publica dos carpetas de pesos con distintas precisiones para su uso en inferencia con CTranslate2.

El modelo resuelve la tarea de generacion de resumenes en frances a partir de articulos de noticias, tomando como entrada un texto y devolviendo un resumen condensado. Su relevancia practica reside en que ofrece una version cuantizada y optimizada para despliegue en produccion con CTranslate2, con pesos de 146 MB en int8_float16 y 283 MB en float16, lo que permite ejecutarlo en GPU de consumo y en CPU con un consumo de memoria de entre 441 MB y 601 MB.

Al tratarse de una conversion cuantizada de un modelo base ya existente, no introduce cambios arquitectonicos respecto al original: mantiene la arquitectura BART/mBART de base y el entrenamiento sobre datos en frances, ofreciendo unicamente ventajas de eficiencia en inferencia y tamano de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (BARThez, derivada de mBART/BART) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo base es moussaKam/barthez-orangesum-abstract, un modelo de tipo encoder-decoder basado en la arquitectura BART adaptada al frances (BARThez) y afinado para la tarea de resumen abstractivo sobre el corpus OrangeSum. La conversion publicada por Younicorn no modifica la arquitectura ni el entrenamiento: se limita a convertir los pesos originales al formato de CTranslate2 y a generar dos variantes de precision (float16 e int8_float16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica de esta publicacion es exclusivamente de despliegue: permitir seleccionar el tipo de computo en el momento de la carga del modelo (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16) a partir de las dos carpetas almacenadas, reduciendo el tamano de descarga y el consumo de memoria.

## Capacidades

- Generacion de resumenes abstractivos en frances a partir de articulos de noticias.
- Generacion de texto texto-a-texto (pipeline text2text-generation).
- Ejecucion en GPU con CUDA y en CPU mediante CTranslate2.
- Seleccion de precision en tiempo de carga entre multiples tipos de computo (float16, bfloat16, int8, int8_float16, int8_bfloat16, int8_float32, float32, int16).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al frances segun la model card.

## Casos de uso

- Resumen automatico de noticias en frances: el modelo recibe un articulo y devuelve un resumen abstractivo, adecuado para medios digitales que necesitan condensar piezas informativas con un modelo ligero de 146-283 MB.
- Agregadores de contenido en frances: integracion en pipelines que procesan feeds de noticias y generan sumarios breves para listados o boletines, aprovechando el bajo consumo de memoria (441-601 MB).
- Preprocesado para busqueda y recuperacion: generacion de resumenes indexables de documentos franceses antes de almacenarlos en un indice de busqueda, reduciendo el tamano de los textos almacenados.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPU de consumo con int8_float16 (146 MB), es apto para servicios en contenedores pequenos o dispositivos edge que procesan texto en frances.
- Procesamiento por lotes de corpus franceses: con un rendimiento medido de 4.8 articulos/s en GPU (float16) y 3.6 articulos/s (int8_float16) sobre una RTX 4070 Ti, permite resumir volumenes moderados de articulos en tareas offline.
- Servicio de resumen como microservicio: al usar CTranslate2, puede exponerse como API interna de bajo coste para resumir documentos en frances dentro de una organizacion, seleccionando la precision segun la latencia y memoria disponibles.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son los medidos por el autor de la conversion sobre una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Ejecuta en | Calidad (ROUGE-L, resumen orangesum, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| float16/ | 283 MB | CUDA, CPU | 22.16 | 4.8 articulos/s (GPU) | 601 MB |
| int8_float16/ | 146 MB | CUDA, CPU | 21.08 | 3.6 articulos/s (GPU) | 441 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 601 MB en float16 y 441 MB en int8_float16, segun las mediciones del autor en carga ligera; lotes mayores incrementan el consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor midio sobre una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, con margen amplio, dado que el consumo medido es inferior a 1 GB.
- Tambien ejecuta en CPU (soporte CTranslate2), incluyendo instrucciones int16 en CPU Intel.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 4.8 articulos/s en GPU con float16 y 3.6 articulos/s en GPU con int8_float16, medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/barthez-orangesum-abstract-CT2 | no disponible | no disponible | ROUGE-L 22.16 (float16), 21.08 (int8_float16) en orangesum | Apache 2.0 | Hugging Face, formato CTranslate2 |
| moussaKam/barthez-orangesum-abstract | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, pesos originales |
| Otros modelos de resumen en frances | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con el modelo base moussaKam/barthez-orangesum-abstract, del que esta publicacion es una conversion cuantizada. No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion disponible; al entrenarse sobre el corpus OrangeSum, podria heredar los sesgos de dicho corpus.
- Riesgo de alucinacion: inherente a los modelos de resumen abstractivo; no se han publicado evaluaciones especificas de fidelidad en la informacion disponible.
- Limitacion de idioma: el modelo esta orientado exclusivamente al frances (fr); no se garantiza su uso en otros idiomas.
- Limitacion de contexto: la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de atribucion y aviso de licencia correspondientes.
- Caveat de produccion: es una conversion cuantizada; la variante int8_float16 reduce la calidad medida de ROUGE-L 22.16 a 21.08 y la velocidad de 4.8 a 3.6 articulos/s respecto a float16, por lo que conviene evaluar el compromiso calidad/eficiencia antes de desplegar.
- El modelo no documenta soporte de tool calling, agentes ni capacidades multimodales, por lo que no es adecuado para esos escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-CT2
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
