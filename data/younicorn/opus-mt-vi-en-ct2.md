# Younicorn/opus-mt-vi-en-CT2

## Resumen

`opus-mt-vi-en-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt-vi-en`, publicada por el usuario Younicorn. Su propósito es ofrecer el mismo traductor vietnamita-inglés en un formato optimizado para inferencia de alto rendimiento (CTranslate2), con pesos cuantizados a 8 bits y carpetas separadas según la precisión de almacenamiento.

El repositorio incluye dos variantes: `float16/` (148 MB) y `int8_float16/` (77 MB), cada una con tipos de cómputo seleccionables en tiempo de carga. Según la model card, el proceso completo consume entre 377 MB y 441 MB de memoria en una RTX 4070 Ti, con velocidades de 172,2 a 231,9 frases por segundo en GPU.

Es relevante para desarrolladores que necesiten desplegar traducción vietnamita-inglés en entornos con recursos limitados (GPU de consumo o CPU) y que requieran baja latencia mediante el runtime CTranslate2, sin sacrificar calidad apreciable: la puntuación chrF en FLEURS-vi-en es 53,87 en `float16` y 53,72 en `int8_float16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (modelo base Helsinki-NLP/opus-mt-vi-en, no se detalla en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs); carpeta `int8_float16/` carga en tipos int8 |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` y `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión a CTranslate2 del checkpoint `Helsinki-NLP/opus-mt-vi-en`, un traductor neuronal de la familia OPUS-MT basado en la arquitectura transformer encoder-decoder estándar de traducción automática. La model card no describe detalles del entrenamiento original (número de tokens, composición del corpus, técnicas de ajuste como RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta publicación es la conversión y cuantización a CTranslate2: se almacenan dos carpetas (`float16/` e `int8_float16/`) que permiten elegir el tipo de cómputo en el momento de la carga, optimizando el equilibrio entre tamaño en disco, memoria y velocidad en GPU o CPU.

## Capacidades

- Traducción automática de vietnamita a inglés (dirección vi-en).
- Inferencia acelerada mediante CTranslate2 con soporte para CUDA y CPU.
- Selección flexible de precisión de cómputo al cargar el modelo (float16, bfloat16, int8, int16, float32, etc.).
- Ejecución en GPU de consumo y en CPU con requisitos de memoria reducidos (377-441 MB en carga ligera).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales o guías de vietnamita a inglés en lotes grandes gracias a su throughput de más de 170 frases por segundo en GPU.
- Localización de contenido web: integrado en un pipeline de preprocesado de textos, permite traducir reseñas, comentarios o artículos de vietnamita a inglés antes de su análisis.
- Procesamiento de atención al cliente: traducción en tiempo real de mensajes entrantes en vietnamita para equipos de soporte que operan en inglés, con baja latencia al ejecutarse en GPU de consumo.
- Análisis de datos multilingües: normalización de corpus vietnamitas a inglés para alimentar modelos de clasificación o búsqueda semántica.
- Traducción embebida en aplicaciones de escritorio o servidores sin GPU: la carpeta `int8_float16/` (77 MB) y el soporte de CPU permiten desplegar el traductor en entornos con recursos limitados.
- Generación de subtítulos o transcripciones: traducción por frases de contenido hablado transcrito en vietnamita, aprovechando el rendimiento en modo batch.
- Evaluación comparativa de precisión: los dos formatos permiten medir el impacto de la cuantización int8 frente a float16 en la calidad de traducción (chrF 53,72 frente a 53,87).

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB con CTranslate2 y CUDA, carga ligera):

| Carpeta | Tamano | Calidad (FLEURS-vi-en, chrF) | Velocidad | Memoria |
|---|---|---|---|---|
| `float16/` | 148 MB | 53,87 | 231,9 frases/s (GPU) | 441 MB |
| `int8_float16/` | 77 MB | 53,72 | 172,2 frases/s (GPU) | 377 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 441 MB de proceso para `float16/` y 377 MB para `int8_float16/` en carga ligera (un batch mayor incrementa el consumo).
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor midió en una NVIDIA RTX 4070 Ti (12 GB). No se especifican requisitos mínimos para otras GPU.
- Cabe en GPU de consumo: sí, con un consumo de memoria inferior a 0,5 GB en carga ligera.
- Opciones de despliegue: CTranslate2 (CUDA y CPU), con selección de tipo de cómputo en la carga; la carpeta `int8_float16/` carga en tipos int8 y `float16/` en float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este último para CPU Intel).
- Latencia y throughput: 231,9 frases/s en `float16/` y 172,2 frases/s en `int8_float16/` en GPU (RTX 4070 Ti). No se informan cifras de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-vi-en-CT2` | no disponible | no disponible | chrF 53,87 (FLEURS-vi-en, float16) | Apache 2.0 | CTranslate2 |
| `Helsinki-NLP/opus-mt-vi-en` (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Transformers (safetensors/pytorch) |
| Otros modelos vi-en de la familia OPUS-MT | no disponible | no disponible | no disponible | Apache 2.0 (segun el modelo) | Transformers |

El único comparable directo documentado es el modelo base del que deriva; no hay datos adicionales de parámetros, contexto ni calidad para otros modelos traductores vi-en en la información disponible.

## Limitaciones y advertencias

- Solo traduce en dirección vietnamita a inglés; no se documenta la dirección inversa.
- Solo soporta los idiomas vietnamita e inglés; no hay capacidades multilingües adicionales.
- No se documentan sesgos específicos, pero al tratarse de un modelo de traducción automática entrenado con corpus OPUS puede heredar sesgos y errores del corpus original.
- Riesgo de alucinación o traducción incorrecta en frases ambiguas, nombres propios o dominios especializados no representados en el entrenamiento; no se proporcionan métricas fuera de FLEURS.
- No se dispone de información sobre la longitud de contexto máxima soportada.
- El repositorio no tiene descargas ni likes y fue creado el 26 de diciembre de 2026; no hay evidencia de uso en producción ni validación externa.
- La cuantización int8 reduce ligeramente la calidad (chrF 53,72 frente a 53,87) y la velocidad en GPU (172,2 frente a 231,9 frases/s), aunque reduce el tamaño y la memoria a la mitad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Helsinki-NLP/opus-mt-vi-en.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-vi-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-vi-en
