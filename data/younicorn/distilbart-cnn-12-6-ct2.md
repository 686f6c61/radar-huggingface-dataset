# Younicorn/distilbart-cnn-12-6-CT2

## Resumen

`distilbart-cnn-12-6-CT2` es una conversión a CTranslate2 del modelo de resumen `sshleifer/distilbart-cnn-12-6`, publicada por el usuario Younicorn. El modelo original es un DistilBART (variante destilada de BART, arquitectura encoder-decoder transformer) de 12 capas en el encoder y 6 en el decoder, afinado para resumen abstractivo de noticias en inglés sobre el corpus CNN/DailyMail. La conversión a CTranslate2 no altera los pesos semánticos: reproduce la misma tarea de summarization con un runtime optimizado para inferencia en CPU y GPU.

El interés práctico de esta ficha es que el repositorio incluye dos carpetas de precisión (`float16/` e `int8_float16/`) con métricas medidas por el autor en una RTX 4070 Ti: 33,54 y 32,72 de ROUGE-L respectivamente sobre CNN/DailyMail, con 3,2 y 2,5 artículos por segundo en GPU y un consumo de memoria de 921 MB y 697 MB. Es un modelo pequeño (613 MB en float16) pensado para resumen de documentos cortos en producción con baja latencia, no para razonamiento general ni generación libre.

La relevancia actual es limitada pero concreta: para pipelines de resumen en inglés donde no se quiere depender de un LLM grande, un DistilBART en CTranslate2 ofrece un coste de inferencia muy bajo con calidad razonable. La información disponible del repositorio es escasa (27 descargas, 1 like, sin model card detallada más allá de la tabla de precisiones), por lo que varios campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (DistilBART, destilación de BART) |
| Parametros totales | no disponible (el modelo base DistilBART-CNN-12-6 ronda los ~306M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BART admite hasta 1024 tokens de entrada; no confirmado en la información proporcionada) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | no disponibles (el modelo base está entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión a CTranslate2 de `sshleifer/distilbart-cnn-12-6`, que a su vez es una destilación de BART (encoder-decoder transformer con atención completa) realizada por el autor sshleifer. La nomenclatura 12-6 indica 12 capas en el encoder y 6 en el decoder. El modelo base fue afinado para resumen abstractivo sobre el dataset CNN/DailyMail, que contiene pares artículo-noticia y resumen de referencia.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset de destilación, ni si hubo etapas de RLHF o DPO (en un modelo de resumen supervisado como este, lo habitual es fine-tuning supervisado, pero no se confirma en la model card). La innovación técnica de esta publicación concreta es la conversión a CTranslate2 con dos carpetas de precisión y selección de compute type en tiempo de carga: `float16/` puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16; `int8_float16/` ocupa la mitad del espacio y carga como tipos int8.

## Capacidades

- Generación de resumen abstractivo de texto en inglés (tarea principal para la que fue afinado).
- Generación de texto condicionada a una entrada (encoder-decoder), no generación libre de larga duración.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base está orientado a inglés.
- No se documenta modo de razonamiento (thinking mode), visión ni audio.
- Ejecución optimizada mediante CTranslate2 en CPU y GPU con distintas precisiones.

## Casos de uso

- Resumen automático de noticias en inglés: el modelo está afinado específicamente sobre CNN/DailyMail, por lo que es adecuado para generar resúmenes de artículos periodísticos de forma directa, con un throughput de 2,5 a 3,2 artículos por segundo en una RTX 4070 Ti.
- Resumen de documentación técnica interna en inglés: para condensar informes o páginas largas en un párrafo, el modelo ofrece una alternativa de bajo coste frente a LLMs generativos, con 921 MB de memoria en float16.
- Preprocesado en pipelines de búsqueda o indexación: generar resúmenes cortos de documentos antes de indexarlos o mostrarlos en resultados de búsqueda, aprovechando la baja latencia del runtime CTranslate2.
- Procesamiento por lotes en CPU: la carpeta `int8_float16/` (311 MB) permite ejecutar resúmenes en servidores sin GPU, útil para tareas offline de resumen masivo de corpus en inglés.
- Integración en servicios de noticias o newsletters: generar automáticamente sumarios de artículos para boletines, con la ventaja de que el modelo es pequeño y desplegable en contenedores ligeros.
- Prototipado y evaluación de pipelines de summarization: al ser una conversión con métricas publicadas (ROUGE-L de 33,54 en float16 y 32,72 en int8_float16), sirve como baseline reproducible para comparar con otros enfoques de resumen.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, a carga ligera:

| Precision | Tamano | Calidad (ROUGE-L, CNN/DailyMail, %) | Velocidad | Memoria |
|---|---|---|---|---|
| float16 | 613 MB | 33,54 | 3,2 artículos/s (GPU) | 921 MB |
| int8_float16 | 311 MB | 32,72 | 2,5 artículos/s (GPU) | 697 MB |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 921 MB en float16 e 697 MB en int8_float16 (medido por el autor en RTX 4070 Ti a carga ligera; lotes mayores incrementan el consumo).
- GPU recomendadas: cualquier GPU NVIDIA con al menos ~1 GB de VRAM libre; el autor midió en RTX 4070 Ti. No se especifican requisitos para A100 o H100, aunque el modelo cabe holgadamente en cualquiera de ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con ~1 GB de VRAM disponible (por ejemplo, GTX 1650, RTX 3060, RTX 4070 Ti).
- Opciones de despliegue: CTranslate2 (runtime nativo del formato), con soporte de CUDA y CPU; la carpeta `int8_float16/` puede ejecutarse en CPU con tipos int8. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: 3,2 artículos/s en GPU con float16 y 2,5 artículos/s con int8_float16 (medidos por el autor). No se proporcionan datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ROUGE-L CNN/DailyMail) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbart-cnn-12-6-CT2 (float16) | no disponible | no disponible | 33,54 | Apache 2.0 | Hugging Face, formato CTranslate2 |
| sshleifer/distilbart-cnn-12-6 (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face, formato PyTorch/Transformers |
| Otros modelos de resumen (p. ej. BART-large-CNN, Pegasus) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks de los modelos alternativos, por lo que la comparativa cuantitativa queda limitada a la conversión frente a su propio modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al estar entrenado sobre CNN/DailyMail, hereda los sesgos del corpus periodístico en inglés.
- Riesgo de alucinación: como todo modelo de resumen abstractivo, puede generar contenido no presente en el texto original; no se han publicado evaluaciones de fidelidad en la información disponible.
- Limitaciones de contexto o idioma: el modelo base está orientado a inglés y a documentos de longitud moderada (BART admite hasta 1024 tokens de entrada, dato no confirmado en la información proporcionada); no se garantiza buen rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base.
- Caveats para producción: la model card no detalla el proceso de conversión ni los parámetros exactos de cuantización; las métricas de calidad y velocidad proceden de una única GPU (RTX 4070 Ti) y de una carga ligera, por lo que pueden variar en otros entornos. El repositorio tiene muy poca tracción (27 descargas, 1 like), lo que reduce la validación comunitaria.
- No se documenta compatibilidad con frameworks de despliegue habituales distintos de CTranslate2, lo que puede limitar la integración en stacks basados en Transformers, vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distilbart-cnn-12-6-CT2
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
