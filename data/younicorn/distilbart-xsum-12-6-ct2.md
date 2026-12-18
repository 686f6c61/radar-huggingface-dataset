# Younicorn/distilbart-xsum-12-6-CT2

## Resumen

`Younicorn/distilbart-xsum-12-6-CT2` es una conversión a CTranslate2 del modelo de resumen extractivo/abstractivo `sshleifer/distilbart-xsum-12-6`, una destilación de BART entrenada para la tarea XSum (resúmenes de una sola frase de artículos de la BBC). El autor, Younicorn, publica dos carpetas de pesos cuantizados (`float16/` e `int8_float16/`) pensadas para inferencia rápida en CPU y GPU mediante el runtime de CTranslate2, con tipos de cómputo seleccionables en tiempo de carga.

El modelo resuelve el problema de generar resúmenes cortos y concisos en inglés a partir de documentos largos, con una huella de memoria muy reducida (entre 697 MB y 921 MB en carga ligera según la precisión). Es relevante porque permite desplegar un summarizer de calidad razonable en hardware modesto, incluidas GPU de consumo como la RTX 4070 Ti o servidores sin GPU, con velocidades de 5,6 a 6,8 artículos por segundo.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; muchos detalles técnicos del modelo base (número exacto de parámetros, composición del dataset, etc.) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, destilado: DistilBART 12-6) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión a CTranslate2 de `sshleifer/distilbart-xsum-12-6`, un DistilBART con configuración 12-6 (12 capas en el encoder y 6 en el decoder, según la nomenclatura del modelo base). La arquitectura subyacente es un transformer encoder-decoder de tipo BART, especializado en generación texto-a-texto para resumen. El modelo original fue destilado y ajustado en el corpus XSum, orientado a resúmenes de una sola frase de noticias de la BBC.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable de esta publicación es la conversión a CTranslate2 con dos carpetas de precisión: `float16/` (613 MB) que puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este último para CPU Intel), e `int8_float16/` (311 MB) que se carga como tipos int8. Esto permite elegir el tipo de cómputo en el momento de la carga sin descargar pesos distintos.

## Capacidades

- Generación de resúmenes en inglés (pipeline `summarization`), orientada a resúmenes concisos de una o pocas frases.
- Generación texto-a-texto genérica (tag `text2text-generation`), aunque el modelo está ajustado específicamente para resumen.
- Inferencia en CPU y GPU mediante CTranslate2 con CUDA.
- Selección de precisión en tiempo de carga entre float16, bfloat16 e int8 (y variantes int8_float16, int8_bfloat16, int8_float32).
- Soporte para CPU Intel mediante el tipo int16.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Resumen automático de noticias: el modelo está ajustado en XSum y genera resúmenes de una frase de artículos periodísticos en inglés, adecuado para titulares o sumarios en agregadores de contenido.
- Procesamiento por lotes de documentos en servidores sin GPU: con la carpeta `int8_float16/` (311 MB) y CTranslate2 en CPU, se pueden resumir grandes volúmenes de textos con una huella de memoria inferior a 700 MB.
- Generación de resúmenes en tiempo real en GPU de consumo: en una RTX 4070 Ti (12 GB) el modelo procesa entre 5,6 y 6,8 artículos por segundo, lo que permite integrarlo en pipelines de ingesta de noticias con latencia baja.
- Preprocesamiento para sistemas de recuperación de información: resumir documentos largos antes de indexarlos o pasarlos a un modelo de mayor tamaño reduce el consumo de contexto y acelera la búsqueda.
- Resumen de correos o informes internos en inglés: el modelo puede condensar hilos de correo o reportes en una frase clave para paneles de triaje.
- Integración en microservicios con CTranslate2: al ser un runtime optimizado y ligero, encaja en contenedores con recursos limitados para tareas de resumen bajo demanda.
- Experimentación académica con modelos destilados: útil como línea base rápida para comparar técnicas de destilación o cuantización en tareas de resumen.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB con CTranslate2 y CUDA, con carga ligera) son los siguientes:

| Carpeta | Tamano | Calidad (ROUGE-L, CNN/DailyMail, %) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| `float16/` | 613 MB | 23,32 | 6,8 articulos/s | 921 MB |
| `int8_float16/` | 311 MB | 21,98 | 5,6 articulos/s | 697 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 921 MB en carga ligera con `float16/`; 697 MB con `int8_float16/` (medido en una RTX 4070 Ti; lotes mayores incrementan el consumo).
- GPU recomendadas: cualquier GPU con CUDA y al menos 1 GB de VRAM libre; el autor midió en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con CUDA (por ejemplo, RTX 3060, RTX 4060, RTX 4070 Ti) y también en CPU.
- Opciones de despliegue: CTranslate2 (runtime nativo del modelo), con soporte CUDA y CPU; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 6,8 artículos/s en GPU con `float16/` y 5,6 artículos/s con `int8_float16/`; no se proporcionan datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ROUGE-L CNN/DailyMail) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/distilbart-xsum-12-6-CT2` (float16) | no disponible | no disponible | 23,32 % | Apache 2.0 | Hugging Face (CTranslate2) |
| `Younicorn/distilbart-xsum-12-6-CT2` (int8_float16) | no disponible | no disponible | 21,98 % | Apache 2.0 | Hugging Face (CTranslate2) |
| `sshleifer/distilbart-xsum-12-6` (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (PyTorch) |

No se dispone de datos de otros modelos comparables (por ejemplo, BART-large-CNN o Pegasus-XSum) en la información proporcionada, por lo que la comparativa se limita al modelo base y sus dos variantes cuantizadas.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta soporte multilingüe.
- Está ajustado en XSum, por lo que los resúmenes tienden a ser de una sola frase y pueden no ser adecuados para tareas que requieran resúmenes extensos o detallados.
- Riesgo de alucinación inherente a los modelos generativos de resumen: puede introducir información no presente en el texto fuente.
- La cuantización int8 reduce la calidad (ROUGE-L baja de 23,32 a 21,98), por lo que en aplicaciones sensibles a la fidelidad conviene usar `float16/`.
- No se documentan sesgos específicos, pero al entrenarse en noticias de la BBC puede heredar sesgos del corpus.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución correspondiente.
- No se proporcionan datos sobre la longitud máxima de contexto ni sobre el comportamiento con documentos muy largos.
- El modelo está publicado en formato CTranslate2, lo que limita su uso directo con frameworks como PyTorch o Transformers sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distilbart-xsum-12-6-CT2
- Modelo base: https://huggingface.co/sshleifer/distilbart-xsum-12-6
