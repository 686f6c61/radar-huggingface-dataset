# Younicorn/opus-mt-en-vi-CT2

## Resumen

`opus-mt-en-vi-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt-en-vi`, publicada por el usuario Younicorn el 26 de diciembre de 2026. Se trata de un modelo especializado en traducción inglés-vietnamita (y solo en esa dirección), empaquetado en dos carpetas con pesos en `float16` e `int8_float16` para su uso directo con la librería CTranslate2.

El modelo hereda la arquitectura transformer encoder-decoder de OPUS-MT, orientada a traducción neuronal de secuencia a secuencia y entrenada originalmente por el grupo de Lenguajes de la Universidad de Helsinki sobre datos paralelos de OPUS. Al estar cuantizado a 8 bits, reduce el tamaño del repositorio a 0,2 GB y permite inferencia en GPU de consumo con un consumo de memoria de proceso inferior a 450 MB.

Su relevancia práctica es acotada pero clara: ofrece una alternativa ligera y de licencia Apache 2.0 para pipelines de traducción en producción o en entornos con recursos limitados, con velocidades superiores a 160 frases por segundo en una RTX 4070 Ti y una calidad declarada de 52,94-52,98 chrF en el conjunto FLORES inglés-vietnamita. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no hay información sobre su tokenizador, la longitud de contexto original ni el proceso de conversión empleado, más allá de los datos de precisión y rendimiento medidos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de `Helsinki-NLP/opus-mt-en-vi`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (CPU Intel); variantes `float16` y `int8_float16` en carpetas separadas |
| Idiomas soportados | ingles (en), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`float16/` e `int8_float16/`) |
| Tarea | Traduccion automatica (pipeline: translation) |
| Tamano del repositorio | 0,2 GB |
| Libreria | ctranslate2 |
| Modelo base | Helsinki-NLP/opus-mt-en-vi |

## Arquitectura y entrenamiento

El modelo es una conversión de `Helsinki-NLP/opus-mt-en-vi` a CTranslate2, no un entrenamiento desde cero. La arquitectura subyacente es la de OPUS-MT: un transformer encoder-decoder con atención multi-cabeza estándar, orientado a traducción inglés↔vietnamita. La información disponible no detalla el número de capas, cabezas ni dimensiones ocultas del modelo original, por lo que estos datos figuran como no disponibles.

El entrenamiento original de la familia OPUS-MT se realizó sobre corpus paralelos del proyecto OPUS, pero la model card no descrive los datos concretos de este checkpoint ni si se aplicaron técnicas de RLHF o DPO. La conversión a CTranslate2 sí está documentada: se generaron dos carpetas (`float16/` e `int8_float16/`), y en tiempo de carga se pueden seleccionar los tipos de cómputo indicados en la tabla de precisiones. La precisión `float16/` admite carga como `float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` e `int16` (este último para CPUs Intel); `int8_float16/` solo admite los tipos int8.

## Capacidades

- Traducción automática inglés→vietnamita (dirección única según la denominación del modelo).
- Inferencia acelerada en GPU NVIDIA con CUDA mediante CTranslate2.
- Ejecución en CPU como alternativa cuando no hay GPU disponible.
- Empaquetado cuantizado a 8 bits que reduce el tamaño de descarga a 77 MB en la carpeta `int8_float16/`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte multilingüe más allá de inglés y vietnamita.

## Casos de uso

- Traducción de documentación técnica inglés-vietnamita en pipelines de CI/CD: el modelo puede integrarse como servicio de traducción por API o como librería local para convertir README, comentarios y guías en lotes, aprovechando su velocidad superior a 160 frases por segundo.
- Localización de contenido web en tiempo real: al ocupar menos de 450 MB en proceso con cuantización y admitir CPU, es viable desplegarlo junto a un servidor HTTP para traducir artículos o fichas de producto del inglés al vietnamita.
- Preprocesado de datasets para entrenamiento: puede usarse como paso intermedio para generar traducciones automáticas de corpus inglés y luego filtrarlas, dado su bajo consumo de VRAM en placas de consumo como la RTX 4070 Ti.
- Atención al cliente en vietnamita: como extractor de traducciones de consultas o respuestas breves, el modelo puede alimentar un pipeline de soporte multi-parte donde la traducción sea una etapa intermedia, aunque su contexto limitado (no documentado) desaconseja conversaciones largas.
- Traducción de subtítulos o transcripciones: la velocidad medida en GPU (220,5 frases por segundo en `float16/`) permite procesar subtítulos completos en segundos en una 12 GB.
- Evaluación comparativa de cuantizaciones: para investigadores que quieran medir la diferencia entre `float16` e `int8_float16` en chrF (52,94 frente a 52,98) y en velocidad (220,5 frente a 163,8 frases/s) en un caso real de en-vi.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Ejecutable en | Calidad (fleurs-en-vi, chrF) | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| `float16/` | 148 MB | CUDA, CPU | 52,94 | 220,5 frases/s (GPU) | 441 MB |
| `int8_float16/` | 77 MB | CUDA, CPU | 52,98 | 163,8 frases/s (GPU) | 377 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de traducción. La memoria indicada corresponde a carga ligera; lotes mayores consumen más memoria según el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la memoria de proceso medida es de 441 MB (`float16/`) y 377 MB (`int8_float16/`), por lo que en la práctica el uso cabría en cualquier GPU con al menos 1 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la única empleada en las mediciones del autor. No hay mediciones con A100, H100 ni RTX 4090, aunque el tamaño del modelo permite ejecutarlo en GPUs de consumo más modestas al no documentarse requisitos mayores.
- Cabe en GPU de consumo: sí, según las cifras de memoria comunicadas, sería compatible con GPU de 4 GB o incluso menos, si bien no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: CTranslate2 con backend CUDA o CPU. La carpeta `float16/` admite carga en `float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` e `int16` (este último para CPUs Intel); la carpeta `int8_float16/` solo admite tipos int8. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 220,5 frases/s en GPU con `float16/` y 163,8 frases/s en GPU con `int8_float16/`. No se ha publicado rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Formato |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-vi-CT2` | no disponible | no disponible | 52,98 chrF (en-vi, fleurs) en `int8_float16` | Apache 2.0 | CTranslate2 |
| `Helsinki-NLP/opus-mt-en-vi` | no disponible en la informacion | no disponible | no disponible | Apache 2.0 (según el modelo original) | Transformers (pesos estándar) |
| Otros modelos en-vi (por ejemplo, M2M-100, NLLB) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con alternativas como NLLB-200 o M2M-100 no puede establecerse con los datos disponibles; solo se conoce el modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- El modelo solo cubre la dirección inglés→vietnamita según su nombre (`en-vi`); no se documenta traducción inversa.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación más allá de FLORES en-vi (chrF 52,94-52,98).
- Riesgo de alucinación y errores en frases largas: al no documentarse la longitud máxima de contexto, no se puede garantizar precisión con entradas extensas.
- El autor no ha publicado detalles sobre el procedimiento de conversión a CTranslate2, ni sobre el tokenizador requerido; el uso en producción exige verificar compatibilidad con el tokenizador sentencepiece de OPUS-MT.
- Las cifras de calidad y velocidad provienen de una única medición en una RTX 4070 Ti y con carga ligera; el rendimiento con lotes mayores o en CPU no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Helsinki-NLP/opus-mt-en-vi` también debe cumplir sus propias condiciones de uso que el autor no detalla aquí.
- El repositorio cuenta con cero descargas y cero likes en el momento de la consulta; no hay evidencia externa de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-vi-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-vi
- Librería CTranslate2: https://github.com/OpenNMT/CTranslate2
- Proyecto OPUS-MT (referencia general): https://github.com/Helsinki-NLP/OPUS-MT-train
