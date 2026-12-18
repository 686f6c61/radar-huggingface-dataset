# Younicorn/mT5_multilingual_XLSum-CT2

## Resumen

mT5_multilingual_XLSum-CT2 es una conversión a CTranslate2 del modelo csebuetnlp/mT5_multilingual_XLSum, un modelo de resumen automático multilingüe basado en la arquitectura mT5 (transformer encoder-decoder de Google). Lo publica el usuario Younicorn y su propósito es ofrecer una versión optimizada para inferencia con CTranslate2, con pesos cuantizados en int8 y float16, reduciendo el tamaño y los requisitos de memoria respecto al modelo original.

El modelo resuelve la tarea de generación de resúmenes abstractivos en 42 idiomas, cubriendo desde inglés y español hasta amárico, yoruba o galés. Su relevancia radica en que permite desplegar un modelo de summarization multilingüe en GPUs de consumo (probado en una RTX 4070 Ti de 12 GB) con un consumo de memoria de 857 MB en la variante int8_float16 y un throughput de 0,86 artículos por segundo.

El repositorio contiene dos carpetas de pesos —float16 (1.174 MB) e int8_float16 (595 MB)— que pueden cargarse con distintos tipos de cómputo en tiempo de carga, lo que facilita adaptar el despliegue según las restricciones de hardware disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | 42 idiomas: am, ar, az, bn, my, zh, en, fr, gu, ha, hi, ig, id, ja, rn, ko, ky, mr, ne, om, ps, fa, pcm, pt, pa, ru, gd, sr, si, so, es, sw, ta, te, th, ti, tr, uk, ur, uz, vi, cy, yo |
| Licencia | other (base-model-licence, heredada de csebuetnlp/mT5_multilingual_XLSum) |
| Formato de pesos | CTranslate2 (dos carpetas: float16 e int8_float16) |

## Arquitectura y entrenamiento

El modelo base, csebuetnlp/mT5_multilingual_XLSum, es un mT5 (Multilingual T5) afinado para la tarea de resumen multilingüe sobre el corpus XLSum. mT5 es una arquitectura transformer encoder-decoder entrenada sobre datos multilingües masivos; el afinado específico para summarization se realizó sobre el dataset XLSum, que contiene artículos y resúmenes de la BBC en 42 idiomas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta conversión concreta es el uso de CTranslate2 para optimizar la inferencia: el repositorio almacena dos conjuntos de pesos (float16 e int8_float16) y permite seleccionar el tipo de cómputo en tiempo de carga entre ocho opciones (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16). La cuantización int8 reduce el tamaño de descarga a la mitad (595 MB frente a 1.174 MB) con una pérdida mínima de calidad: rougeL de 20,54 % frente a 20,71 % en CNN/DailyMail y 17,23 % frente a 17,24 % en OrangeSum.

## Capacidades

- Generación de resúmenes abstractivos multilingües en 42 idiomas.
- Procesamiento de texto en idiomas de bajos recursos (amárico, yoruba, galés, kirguís, etc.) además de los principales (inglés, español, francés, chino, árabe, hindi).
- Generación texto-a-texto (text2text-generation), lo que permite otras tareas secuenciales además del resumen.
- Inferencia optimizada con CTranslate2 en GPU (CUDA) y CPU.
- Selección de precisión en tiempo de carga entre float16, bfloat16, int8 y combinaciones mixtas.
- No se dispone de información sobre tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- Resumen de noticias multilingües: el modelo puede generar resúmenes de artículos periodísticos en cualquiera de los 42 idiomas soportados, con calidad verificada en CNN/DailyMail (rougeL 20,71 %) y OrangeSum (rougeL 17,24 %), lo que lo hace adecuado para agregadores de noticias que necesitan condensar contenido en múltiples idiomas.
- Resumen de documentación técnica en español: al soportar español dentro de los 42 idiomas, puede resumir informes, actas o documentación interna en castellano, integrándose en pipelines de procesamiento de documentos.
- Procesamiento por lotes en GPU de consumo: con 857 MB de memoria en int8_float16 y 0,86 artículos por segundo en una RTX 4070 Ti, es viable ejecutar resúmenes masivos en hardware asequible sin necesidad de GPUs de datacenter.
- Despliegue en CPU para entornos sin GPU: la carpeta float16 puede cargarse con tipos int8 o int16 (este último para CPUs Intel), permitiendo resúmenes en servidores sin acelerador gráfico.
- Resumen de contenido generado por usuarios en plataformas multilingües: foros, redes sociales o comentarios en varios idiomas pueden condensarse con un único modelo en lugar de mantener un modelo por idioma.
- Integración en pipelines de extracción de información: al ser un modelo text2text, puede encadenarse con etapas posteriores de clasificación o indexación para reducir la longitud de los textos antes de procesarlos.
- Resumen de artículos científicos o informes largos en inglés y otros idiomas europeos: útil para herramientas de revisión de literatura que necesitan condensar abstracts y secciones.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card son los siguientes, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Variante | Tamano | RougeL CNN/DailyMail | RougeL OrangeSum | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| float16 | 1.174 MB | 20,71 % | 17,24 % | 1,1 artículos/s | 1.369 MB |
| int8_float16 | 595 MB | 20,54 % | 17,23 % | 0,86 artículos/s | 857 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo está especializado en summarization y no en tareas de razonamiento general.

## Requisitos de hardware

- VRAM estimada: 1.369 MB para la variante float16 y 857 MB para int8_float16 en carga ligera (un lote mayor incrementa el consumo).
- GPU recomendada: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU CUDA con al menos 2 GB de VRAM libre puede ejecutar la variante int8_float16.
- Cabe en GPUs de consumo: sí, en cualquier GPU NVIDIA con CUDA y al menos 1,5 GB de VRAM libre (RTX 3060, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: CTranslate2 (librería nativa del repositorio) con soporte CUDA y CPU; la carpeta float16 admite tipos float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (Intel CPUs); la carpeta int8_float16 admite los tipos int8.
- Latencia y throughput: 1,1 artículos/s en float16 y 0,86 artículos/s en int8_float16 sobre RTX 4070 Ti con CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/mT5_multilingual_XLSum-CT2 | no disponible | no disponible | RougeL 20,71 % (CNN/DailyMail, float16) | other (base-model-licence) | Hugging Face, CTranslate2 |
| csebuetnlp/mT5_multilingual_XLSum | no disponible | no disponible | no disponible en la información | other (base-model-licence) | Hugging Face, transformers |
| mT5 base (google/mt5-base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos de summarization multilingüe) no está disponible en la información proporcionada más allá del modelo base del que deriva esta conversión. El modelo base csebuetnlp/mT5_multilingual_XLSum es la referencia directa, y esta versión CTranslate2 ofrece la misma calidad con menor huella de memoria y soporte de cuantización int8.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos específicos del modelo; al derivar de mT5 entrenado con datos web multilingües, es probable que herede sesgos de género, culturales y geográficos presentes en el corpus de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo de resumen abstractivo, puede introducir información no presente en el texto original; no se han publicado evaluaciones de fidelidad (faithfulness) en la información disponible.
- Limitaciones de contexto: la longitud máxima de contexto no está especificada en la información proporcionada; los artículos muy largos pueden requerir truncamiento o segmentación.
- Restricciones de licencia: la licencia es "other" con nombre "base-model-licence", heredada de csebuetnlp/mT5_multilingual_XLSum; es necesario consultar los términos exactos en el enlace de la licencia del modelo base antes de usar comercialmente.
- Caveat para producción: el modelo está optimizado para CTranslate2, no para transformers; los usuarios que necesiten el pipeline estándar de Hugging Face deben usar el modelo base csebuetnlp/mT5_multilingual_XLSum.
- La cuantización int8 reduce ligeramente la calidad (rougeL 20,54 % frente a 20,71 %) y la velocidad (0,86 frente a 1,1 artículos/s), por lo que en entornos con VRAM suficiente puede preferirse float16.
- No se dispone de información sobre el rendimiento en idiomas de bajos recursos más allá de la lista de idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/mT5_multilingual_XLSum-CT2
- Modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
- Licencia del modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
