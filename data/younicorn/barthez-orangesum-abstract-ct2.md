# Younicorn/barthez-orangesum-abstract-CT2

## Resumen

barthez-orangesum-abstract-CT2 es una conversión a CTranslate2 del modelo moussaKam/barthez-orangesum-abstract, un modelo BART especializado en resumen abstractivo de textos en francés entrenado sobre el corpus OrangeSum. Lo publica el usuario Younicorn con el objetivo de ofrecer una versión lista para inferencia de alto rendimiento mediante CTranslate2, con dos precisiones almacenadas (float16 e int8_float16) y selección de tipo de cómputo en tiempo de carga.

El modelo resuelve la tarea de generación de resúmenes abstractivos en francés, reduciendo artículos a resúmenes concisos. Su relevancia práctica radica en que CTranslate2 permite desplegar el modelo en GPU y CPU con un consumo de memoria muy reducido (entre 441 y 601 MB en carga ligera) y velocidades de 3,6 a 4,8 artículos por segundo en una RTX 4070 Ti, lo que lo hace adecuado para pipelines de procesamiento de texto a escala.

El repositorio ocupa 0,4 GB y contiene dos carpetas de pesos convertidos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (seq2seq transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | no disponible (modelo base orientado a francés) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo base moussaKam/barthez-orangesum-abstract es un BART (transformer encoder-decoder) adaptado al francés y ajustado para resumen abstractivo sobre el corpus OrangeSum. La conversión a CTranslate2 mantiene la arquitectura del modelo original y almacena dos variantes de precisión: float16 (283 MB) y int8_float16 (146 MB). La carpeta float16 puede cargarse en cualquiera de los tipos float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16, mientras que int8_float16 carga en los tipos int8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal de esta publicación es la conversión a CTranslate2, que reduce el tamaño y permite elegir el tipo de cómputo en el momento de la carga.

## Capacidades

- Generación de resúmenes abstractivos en francés.
- Inferencia en GPU (CUDA) y CPU.
- Selección dinámica del tipo de cómputo al cargar el modelo.
- Dos precisiones almacenadas para equilibrar calidad y tamaño.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Resumen automático de noticias en francés: el modelo puede procesar artículos y generar resúmenes concisos, con un rendimiento de 3,6 a 4,8 artículos por segundo en GPU.
- Procesamiento por lotes de documentos: gracias a CTranslate2 y al bajo consumo de memoria (441-601 MB), se pueden procesar grandes volúmenes de texto en servidores con recursos limitados.
- Despliegue en CPU: la carpeta float16 admite el tipo int16 para CPU Intel, lo que permite ejecutar el modelo sin GPU.
- Integración en pipelines de agregación de contenido: útil para generar sumarios de boletines, informes o artículos antes de su publicación.
- Reducción de texto para indexación o búsqueda: los resúmenes generados pueden alimentar sistemas de recuperación de información.
- Prototipado rápido de aplicaciones NLP en francés: el tamaño reducido del repositorio (0,4 GB) facilita la experimentación local.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (ROUGE-L, %) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| float16 | 283 MB | 22,16 | 4,8 artículos/s | 601 MB |
| int8_float16 | 146 MB | 21,08 | 3,6 artículos/s | 441 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, en carga ligera. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 441 MB (int8_float16) a 601 MB (float16) en carga ligera; lotes mayores incrementan el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medición de referencia); cualquier GPU con CUDA compatible.
- Cabe en GPU de consumo: sí, con menos de 1 GB de memoria en carga ligera.
- Opciones de despliegue: CTranslate2 con CUDA o CPU.
- Latencia y throughput: 4,8 artículos/s (float16) y 3,6 artículos/s (int8_float16) en RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-L (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barthez-orangesum-abstract-CT2 (float16) | no disponible | no disponible | 22,16 | apache-2.0 | Hugging Face |
| barthez-orangesum-abstract-CT2 (int8_float16) | no disponible | no disponible | 21,08 | apache-2.0 | Hugging Face |
| moussaKam/barthez-orangesum-abstract | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; el modelo base es de resumen abstractivo, por lo que puede generar contenido no presente en el texto original.
- Limitaciones de contexto o idioma: no se especifican; el modelo base está orientado al francés.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución.
- Caveats para producción: las mediciones de calidad y velocidad se realizaron en una única GPU y en carga ligera; el rendimiento puede variar según el hardware y el tamaño del lote.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-CT2
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
