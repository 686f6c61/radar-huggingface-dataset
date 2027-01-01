# Younicorn/distilbart-xsum-12-6-CT2

## Resumen

Distilbart-xsum-12-6-CT2 es una conversión a CTranslate2 del modelo de resumen extractivo/abstractivo en inglés sshleifer/distilbart-xsum-12-6, publicada por el usuario Younicorn. El modelo original es una destilación de BART (12 capas en el encoder y 6 en el decoder) ajustada para la tarea de resumen de noticias sobre el conjunto de datos XSum. La conversión añade dos carpetas con precisión reducida (float16 e int8_float16) que permiten comprimir el espacio en disco y la memoria de inferencia a cambio de una ligera pérdida de calidad.

El repositorio se publica bajo licencia Apache 2.0 y el modelo base pertenece a la familia de destilaciones de BART de Hugging Face. Es relevante para desarrolladores que necesiten ejecutar resúmenes en producción con una huella de memoria pequeña (menos de 1 GB en float16 y menos de 700 MB en int8_float16), tanto en GPU CUDA como en CPU, usando el runtime CTranslate2 en lugar de PyTorch. La model card incluye métricas comparativas dentro del propio repositorio, lo que permite evaluar rápidamente el compromiso entre velocidad, memoria y RougeL.

La información disponible no especifica el tamaño exacto de parámetros del modelo base ni los idiomas más allá del inglés; ambos datos se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART destilado (encoder de 12 capas, decoder de 6 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (solo CPUs Intel) |
| Idiomas soportados | English (según la model card: "en") |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo base sshleifer/distilbart-xsum-12-6 es una destilación de BART publicada por Hugging Face como parte de la familia DistilBART. La destilación reduce el encoder original de 12 capas y el decoder a 6 capas, lo que da el sufijo 12-6 del nombre. El modelo se ha ajustado para resumen abstractivo sobre XSum, un dataset de noticias de la BBC de una sola frase por resumen. La tarea declarada en el pipeline es summarization.

La conversión a CTranslate2 no requiere reentrenamiento: transforma los pesos originales para ser ejecutados en el runtime de CTranslate2 con distintos tipos de cómputo cargables en tiempo de carga. El autor almacena dos carpetas: float16/ (613 MB en disco) e int8_float16/ (311 MB), cada una con su propio conjunto de tipos de carga compatibles. La model card menciona que el modelo se evaluó sobre resumen CNN/DailyMail con RougeL, aunque el ajuste original procede de XSum. No se indica si la conversión añadió técnicas como decodificación especulativa o atención lineal; no disponible.

## Capacidades

- Generación de resúmenes abstractivos de noticias y texto corto, en inglés.
- Resumen de artículos tipo CNN/DailyMail y XSum, con calidad medida en RougeL.
- Ejecución en CTranslate2 con selección de tipo de cómputo en tiempo de carga (float16, int8, etc.).
- Inferencia tanto en GPU CUDA como en CPU (incluye tipos int16 específicos para CPUs Intel).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no disponible.
- No se ha documentado soporte multilingüe más allá del inglés.
- No se ha documentado un modo de "pensamiento" (thinking) ni capacidades de visión o audio.

## Casos de uso

- Resumen automático de noticias en un portal inglés: el modelo condensa artículos en una o pocas frases con el patrón XSum/CNN-DailyMail, y su tamaño reducido permite desplegarlo en servidores modestos o en un contenedor con menos de 1 GB de RAM/VRAM.
- Resumen de hilos de correo o tickets en inglés: al ser un modelo encoder-decoder adecuado para textos cortos, se puede integrar en una API de soporte para generar un resumen de una frase por ticket y almacenarlo como texto indexable.
- Generación de "lead" para boletines: dada la orientación a XSum (una frase por noticia), es adecuado para producir titulares o frases de entrada a partir de párrafos de cuerpo.
- Preprocesado de datasets para entrenamiento: en un pipeline de curación de datos en inglés, el modelo puede reducir documentos a resúmenes antes de almacenarlos en un índice o alimentar otro componente.
- Traducción previa o posterior a resumen: combinado con un traductor intermedio, el modelo puede resumir documentos en inglés antes o después de una conversión, ya que solo trabaja con texto en inglés.
- Benchmarking y comparación de cuantizaciones: el repositorio incluye métricas de RougeL y velocidad por carpeta (float16 e int8_float16), por lo que sirve para evaluar el compromiso calidad/latencia en una infraestructura concreta.
- Ejecución en entornos sin GPU: la versión int8_float16/ (311 MB) y los tipos int16 para CPUs Intel permiten correr el modelo en servidores sin GPU para resúmenes por lotes.

## Benchmarks y rendimiento

Datos publicados en la model card del autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, bajo carga ligera:

| Carpeta | Tamano | RougeL (CNN/DailyMail, %) | Velocidad (GPU) | Memoria (proceso) |
|---|---|---|---|---|
| float16/ | 613 MB | 23,32 | 6,8 articulos/s | 921 MB |
| int8_float16/ | 311 MB | 21,98 | 5,6 articulos/s | 697 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 921 MB de proceso en float16/ y 697 MB en int8_float16/ con carga ligera; cargas por lotes mayores incrementan la memoria.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) según la propia model card; en general, cualquier GPU NVIDIA compatible con CUDA y al menos 1 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en GPU consumer con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); también en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa), con soporte para cargar float16/, int8_float16/ y los tipos de cómputo indicados. No se documenta soporte de vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: 6,8 artículos/s en float16/ y 5,6 artículos/s en int8_float16/ sobre RTX 4070 Ti; latencia por artículo no disponible.
- CPU: los tipos int16 están orientados a CPUs Intel; el resto de tipos de cuantización pueden cargarse en CPU según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resumen (RougeL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbart-xsum-12-6-CT2 (int8_float16) | no disponible | no disponible | 21,98 | Apache 2.0 | Hugging Face |
| sshleifer/distilbart-xsum-12-6 (base) | no disponible | no disponible | no disponible en la info proporcionada | Apache 2.0 | Hugging Face |
| BART-base (bart-large no incluido en la info) | no disponible | no disponible | no disponible | MIT (BART original) | Hugging Face |

La información disponible solo cubre el modelo base inmediato; no se dispone de datos de comparación con otros sistemas de resumen (por ejemplo, Pegasus o T5) en esta ficha. La comparativa con la versión original no se puede cuantificar porque la model card no publica su RougeL.

## Limitaciones y advertencias

- El modelo solo está documentado para inglés; no se ha verificado su comportamiento en castellano ni en otros idiomas.
- La evaluación se realiza sobre XSum y CNN/DailyMail; puede degradarse en dominios distintos (técnico, legal, conversacional).
- La cuantización int8_float16 reduce la RougeL de 23,32 a 21,98 (una pérdida de ~1,34 puntos) y la velocidad de 6,8 a 5,6 artículos/s; hay que sopesar calidad frente a memoria.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas fuera de resumen.
- Riesgo de alucinación inherente a modelos encoder-decoder de resumen: puede introducir hechos no presentes en el texto fuente.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; lack de restricciones adicionales documentadas, pero conviene verificar los términos del modelo base sshleifer/distilbart-xsum-12-6 antes de producción.
- No se dispone de información sobre sesgos demográficos ni de evaluación de sesgos del modelo base en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distilbart-xsum-12-6-CT2
- Modelo base: https://huggingface.co/sshleifer/distilbart-xsum-12-6
