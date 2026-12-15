# Younicorn/opus-mt_tiny_eng-fra-CT2

## Resumen

`opus-mt_tiny_eng-fra-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt_tiny_eng-fra`, publicado por el usuario Younicorn. Se trata de un modelo encoder-decoder de la familia OPUS-MT (arquitectura Marian, tipo transformer) especializado en traducción inglés-francés, pensado para inferencia rápida y ligera en entornos de producción con CTranslate2.

El repositorio distribuye dos carpetas de precisión (`float16/` de 38 MB e `int8_float16/` de 21 MB) con el mismo modelo almacenado, permitiendo elegir el tipo de cómputo en tiempo de carga sin reentrenar ni reconvertir. La relevancia de esta conversión radica en que reduce el peso del modelo a decenas de megabytes y ofrece velocidades de más de 175 frases por segundo en una GPU de consumo (RTX 4070 Ti), lo que lo hace adecuado para servicios de traducción de bajo coste y baja latencia.

El modelo hereda la licencia Apache 2.0 del modelo base y está orientado exclusivamente a la dirección inglés-francés. No se dispone de información sobre parámetros totales, longitud de contexto ni idiomas adicionales en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT / Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 para CPU Intel) |
| Idiomas soportados | inglés y francés (dirección eng-fra) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión a CTranslate2 del checkpoint `Helsinki-NLP/opus-mt_tiny_eng-fra`, un modelo de traducción neuronal de la familia OPUS-MT basada en la arquitectura Marian (transformer encoder-decoder). La conversión no implica reentrenamiento: el autor empaqueta el modelo en dos carpetas con distinta precisión de almacenamiento, y el tipo de cómputo concreto se selecciona al cargar el modelo en tiempo de inferencia, lo que permite elegir entre precisión y tamaño de descarga sin duplicar artefactos.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá del proceso de conversión a CTranslate2 y la gestión de precisiones en tiempo de carga.

## Capacidades

- Traducción automática inglés-francés en dirección eng-fra.
- Inferencia optimizada mediante CTranslate2, con soporte para múltiples tipos de cómputo (float16, bfloat16, int8 y combinaciones) seleccionables al cargar.
- Ejecución tanto en GPU CUDA como en CPU.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües adicionales, visión, audio ni modos especiales como thinking.

## Casos de uso

- Traducción de contenido web a escala: el modelo puede procesar lotes de frases en inglés y generar su equivalente en francés a velocidades superiores a 175 frases por segundo en GPU, lo que permite traducir grandes volúmenes de texto con un coste de cómputo reducido.
- Servicio de traducción en tiempo real en aplicaciones de mensajería: con un peso de 21-38 MB y una latencia baja, el modelo puede integrarse en un microservicio que traduzca mensajes de usuario inglés-francés en conversaciones activas.
- Localización de documentación técnica: al ser un modelo ligero con licencia Apache 2.0, puede desplegarse en pipelines de CI/CD para traducir documentación en inglés a francés de forma automática antes de publicarla.
- Traducción de titulares y metadatos en agregadores de noticias: el modelo puede procesar campos cortos (títulos, descripciones) en lotes grandes con un consumo de memoria inferior a 350 MB, adecuado para entornos con recursos limitados.
- Preprocesado multilingüe en pipelines de NLP: puede usarse como paso previo para normalizar textos en inglés hacia francés antes de alimentar otros modelos o sistemas de búsqueda.
- Despliegue en dispositivos con GPU de consumo: con 281-345 MB de memoria en carga ligera en una RTX 4070 Ti, el modelo cabe en tarjetas de gama media y puede ejecutarse junto a otros servicios en la misma máquina.
- Traducción en entornos sin GPU: la carpeta `float16/` y la `int8_float16/` pueden cargarse en CPU (incluido int16 en CPU Intel), lo que permite usar el modelo en servidores sin acelerador gráfico.

## Benchmarks y rendimiento

| Metrica | float16/ | int8_float16/ |
|---|---|---|
| Tamano | 38 MB | 21 MB |
| Calidad (WMT en-fr, chrF) | 61.09 | 61.02 |
| Velocidad (GPU, RTX 4070 Ti) | 183.4 frases/s | 177.4 frases/s |
| Memoria en carga ligera | 281 MB | 345 MB |

Los datos proceden de la model card del autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA. La memoria indicada corresponde a una carga ligera; lotes mayores incrementan el consumo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 281 MB para `float16/` y 345 MB para `int8_float16/` en carga ligera (lotes mayores requieren más memoria).
- GPU recomendadas: cualquier GPU CUDA con al menos 1 GB de VRAM; el autor midió en una NVIDIA RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y media con soporte CUDA.
- Opciones de despliegue: CTranslate2 con CUDA o CPU; el modelo también puede cargarse en CPU, incluido int16 en CPU Intel.
- Latencia y throughput estimados: 183.4 frases/s (`float16/`) y 177.4 frases/s (`int8_float16/`) en GPU RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| opus-mt_tiny_eng-fra-CT2 | no disponible | no disponible | Apache 2.0 | Hugging Face (CTranslate2) | Conversión cuantizada, 21-38 MB |
| Helsinki-NLP/opus-mt_tiny_eng-fra | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base original, sin conversión CTranslate2 |
| Otros modelos OPUS-MT eng-fra | no disponible | no disponible | Apache 2.0 | Hugging Face | Familia OPUS-MT; no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre la dirección inglés-francés; no se ha documentado soporte para otros pares de idiomas.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni evaluación cualitativa de errores de traducción.
- No se dispone de información sobre la longitud máxima de contexto soportada, lo que limita la planificación de entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Helsinki-NLP y se recomienda revisar las condiciones del modelo original.
- Los datos de rendimiento y memoria proceden de una única medición en una RTX 4070 Ti; el comportamiento en otras GPUs o en CPU no está documentado.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_eng-fra-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_eng-fra
