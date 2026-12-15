# Younicorn/distilbart-xsum-12-6-CT2

## Resumen

`Younicorn/distilbart-xsum-12-6-CT2` es una conversión a CTranslate2 del modelo de resumen abstractivo `sshleifer/distilbart-xsum-12-6`, una variante destilada de BART (12 capas en el encoder, 6 en el decoder) entrenada originalmente por el equipo de Hugging Face sobre el corpus XSum. El autor, Younicorn, publica dos carpetas de pesos preconvertidos que cubren distintos tipos de cómputo y permiten cargar el modelo en GPU o CPU con CTranslate2 sin necesidad de convertir manualmente los pesos de safetensors.

El modelo resuelve la tarea de generación de resúmenes cortos y abstractivos de artículos periodísticos (estilo XSum), con un sesgo hacia resúmenes de una sola frase. La relevancia de esta conversión es práctica: CTranslate2 ofrece inferencia más rápida y con menor huella de memoria que un despliegue estándar de Transformers, y el autor documenta métricas medidas en una RTX 4070 Ti (12 GB) tanto de calidad (ROUGE-L sobre CNN/DailyMail) como de velocidad y consumo de memoria.

El repositorio ocupa 0,9 GB, incluye las carpetas `float16/` (613 MB) e `int8_float16/` (311 MB), y se distribuye bajo licencia Apache 2.0. No se proporcionan datos sobre idiomas soportados ni sobre el pipeline declarado en la ficha de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART destilado, DistilBART 12-6) |
| Parámetros totales | no disponible (variante destilada 12 capas encoder / 6 capas decoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base es `sshleifer/distilbart-xsum-12-6`, una destilación de BART con 12 capas en el encoder y 6 en el decoder, afinada para el dataset XSum (resumen de noticias en una sola frase). La conversión a CTranslate2 no altera la arquitectura: solo transforma los pesos a un formato optimizado para inferencia en CPU y GPU, con dos carpetas que almacenan el modelo en float16 y en int8_float16 respectivamente.

La model card indica que cada carpeta puede cargarse con varios tipos de cómputo en tiempo de carga: `float16/` admite `float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` e `int16` (este último para CPUs Intel); `int8_float16/` admite los tipos int8. No se documentan en la información disponible detalles sobre el dataset de destilación, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de resúmenes abstractivos de artículos periodísticos, orientados a resúmenes cortos de una frase (estilo XSum).
- Resumen condicionado a un texto de entrada; no es un modelo generativo abierto para diálogo ni para instrucciones generales.
- Inferencia optimizada mediante CTranslate2 en CPU y GPU, con selección de tipo de cómputo en la carga.
- Soporte de cuantización int8 para reducir el tamaño del modelo a la mitad (311 MB frente a 613 MB) a costa de una caída de calidad documentada.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Resumen automático de noticias en un pipeline de agregación: el modelo está afinado sobre XSum, por lo que genera titulares o frases-resumen de una sola oración a partir del cuerpo de la noticia, adecuado para portadas y boletines.
- Generación de sumarios para boletines internos: se puede procesar un lote de artículos con la carpeta `float16/` a 6,8 artículos/s en GPU para producir resúmenes breves de cada documento.
- Preprocesado de corpus para búsqueda y recuperación: usar los resúmenes generados como campos indexables en un motor de búsqueda documental, reduciendo la longitud del texto indexado.
- Despliegue en CPU sin GPU: la carpeta `int8_float16/` (311 MB) permite ejecutar el modelo en servidores sin acelerador, con 697 MB de memoria de proceso en carga ligera según la model card.
- Servicio de resumen en un microservicio con CTranslate2: integrar el modelo en un endpoint HTTP que reciba texto y devuelva un resumen de una frase, aprovechando la carga de tipos int8 o float16 según el hardware disponible.
- Prototipado de resumen en un entorno de bajo consumo: la carpeta `float16/` con 921 MB de memoria de proceso permite ejecutar el modelo en una RTX 4070 Ti (12 GB) junto con otros servicios en la misma GPU.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir en un mismo hardware la diferencia de calidad entre float16 (ROUGE-L 23,32) e int8_float16 (ROUGE-L 21,98) sobre CNN/DailyMail.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera:

| Carpeta | Tamaño | Calidad (ROUGE-L, CNN/DailyMail, %) | Velocidad | Memoria de proceso |
|---|---|---|---|---|
| `float16/` | 613 MB | 23,32 | 6,8 artículos/s (GPU) | 921 MB |
| `int8_float16/` | 311 MB | 21,98 | 5,6 artículos/s (GPU) | 697 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 921 MB de memoria de proceso para `float16/` y 697 MB para `int8_float16/` en carga ligera, según la model card; un batch mayor incrementa el consumo.
- GPU recomendadas: el autor documenta pruebas en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con 921 MB de proceso en carga ligera cabe en cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo también corre en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa del repositorio), con soporte de CUDA y CPU; los tipos int16 están pensados para CPUs Intel.
- Latencia y throughput estimados: 6,8 artículos/s en GPU con `float16/` y 5,6 artículos/s con `int8_float16/`, medidos en RTX 4070 Ti con carga ligera.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad documentada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/distilbart-xsum-12-6-CT2` | no disponible (DistilBART 12-6) | no disponible | ROUGE-L 23,32 (float16) / 21,98 (int8_float16) en CNN/DailyMail | Apache 2.0 | Hugging Face, formato CTranslate2 |
| `sshleifer/distilbart-xsum-12-6` (modelo base) | no disponible (DistilBART 12-6) | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, formato Transformers |
| Otras variantes DistilBART (p. ej. `distilbart-cnn-12-6`) | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- El modelo está afinado sobre XSum, un corpus de noticias en inglés; no se documentan idiomas soportados, por lo que su uso en castellano no está garantizado.
- Sesgo hacia resúmenes de una sola frase: puede no ser adecuado para tareas que requieran resúmenes largos o estructurados.
- Riesgo de alucinación inherente a los modelos abstractivos de resumen: pueden introducir información no presente en el texto fuente.
- La cuantización int8 reduce la calidad (ROUGE-L 21,98 frente a 23,32 en float16) y la velocidad (5,6 frente a 6,8 artículos/s) según las mediciones del autor; conviene validar en el caso de uso concreto.
- No se documentan sesgos específicos, límites de contexto ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio tiene 23 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- No se declara pipeline en la ficha de Hugging Face, lo que puede complicar la integración automática con herramientas que dependen de ese campo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/distilbart-xsum-12-6-CT2
- Modelo base: https://huggingface.co/sshleifer/distilbart-xsum-12-6
