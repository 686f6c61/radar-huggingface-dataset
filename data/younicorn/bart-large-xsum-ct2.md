# Younicorn/bart-large-xsum-CT2

## Resumen

bart-large-xsum-CT2 es una conversión a CTranslate2 del modelo facebook/bart-large-xsum, un modelo de resumen abstractivo basado en la arquitectura BART-large de Meta AI. Lo publica el usuario Younicorn en Hugging Face como un paquete listo para inferencia optimizada con CTranslate2, la librería de inferencia de código abierto desarrollada por OpenNMT. El modelo base está especializado en resumen de un solo documento orientado a titulares breves (single-sentence summaries), entrenado sobre el dataset XSum.

La relevancia de esta conversión radica en que CTranslate2 ofrece una alternativa de despliegue más ligera y rápida que los frameworks de inferencia estándar de PyTorch/Transformers, con soporte para cuantización int8 y ejecución en GPU y CPU. El repositorio incluye dos carpetas de precisión (`float16/` e `int8_float16/`) con tamaños de 816 MB y 414 MB respectivamente, lo que permite elegir el equilibrio entre calidad, velocidad y memoria según el entorno de despliegue.

El modelo está orientado a tareas de generación de resúmenes en inglés, con licencia MIT heredada del modelo base. Su tamaño (aproximadamente 400 millones de parámetros en BART-large) y su formato CTranslate2 lo hacen adecuado para entornos de producción donde se prioriza el throughput y la eficiencia de memoria sobre la flexibilidad de un framework completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, seq2seq) |
| Parametros totales | no disponible (BART-large tiene aproximadamente 406M en el modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (BART-large base: 1024 tokens) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | no disponibles (el modelo base está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (dos carpetas: float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo base facebook/bart-large-xsum es un transformer encoder-decoder de tipo BART con aproximadamente 406 millones de parámetros, preentrenado con un objetivo de denoising (corrupción y reconstrucción de texto) y posteriormente afinado sobre el dataset XSum para resumen abstractivo de un solo documento. XSum contiene artículos de la BBC con resúmenes de una sola frase, lo que orienta al modelo hacia resúmenes muy concisos y centrados en el titular.

La conversión a CTranslate2 no modifica los pesos del modelo original, sino que los transforma a un formato optimizado para inferencia. El repositorio almacena dos variantes: `float16/` (816 MB) y `int8_float16/` (414 MB). La carpeta `float16/` puede cargarse con múltiples tipos de cómputo (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 para CPUs Intel), mientras que `int8_float16/` se carga con los tipos int8. No se dispone de información sobre datos de entrenamiento adicionales, RLHF ni innovaciones técnicas específicas de la conversión.

## Capacidades

- Generación de resúmenes abstractivos de un solo documento en inglés, orientados a titulares breves.
- Generación de texto condicionada a una entrada (seq2seq), con decodificación autoregresiva.
- Inferencia optimizada mediante CTranslate2 con soporte para GPU (CUDA) y CPU.
- Selección de precisión en tiempo de carga entre múltiples tipos de cómputo (float16, bfloat16, int8, float32, int16).
- Ejecución con cuantización int8 para reducir el uso de memoria y el tamaño de descarga.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Resumen automático de noticias: el modelo está afinado sobre XSum (artículos de la BBC) y genera resúmenes de una frase, adecuado para titulares o sumarios breves en agregadores de noticias.
- Generación de titulares para medios digitales: dado un artículo, el modelo produce una frase concisa que puede usarse como titular o entradilla, aprovechando su especialización en resúmenes de una sola oración.
- Procesamiento por lotes de documentos en servidores con CPU: la variante `int8_float16/` (414 MB) y el soporte de CTranslate2 para CPU permiten desplegar resumen masivo sin GPU, con menor huella de memoria.
- Despliegue en GPU de gama media: la variante `float16/` (816 MB) cabe en GPUs consumer como la RTX 4070 Ti (12 GB) con un uso de memoria de proceso de aproximadamente 1.177 MB en carga ligera, según la model card.
- Integración en pipelines de resumen de informes o actas: el modelo puede resumir documentos largos en una frase, útil para generar sumarios rápidos en sistemas de gestión documental.
- Prototipado de aplicaciones de NLP con CTranslate2: sirve como ejemplo de conversión de un modelo seq2seq a CTranslate2 para equipos que quieran evaluar el rendimiento de esta librería frente a Transformers.
- Servicio de resumen con requisitos de throughput: según la model card, la variante `float16/` procesa 4,2 artículos por segundo en GPU y la `int8_float16/` 3,2 artículos por segundo, lo que permite dimensionar servicios de resumen en tiempo casi real.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad y rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (ROUGE-L, CNN-DailyMail, %) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| float16/ | 816 MB | 23,10 | 4,2 articulos/s | 1.177 MB |
| int8_float16/ | 414 MB | 23,70 | 3,2 articulos/s | 825 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las métricas anteriores corresponden a ROUGE-L sobre CNN-DailyMail según la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.177 MB de memoria de proceso en carga ligera para `float16/` y 825 MB para `int8_float16/`, según mediciones del autor en una RTX 4070 Ti (12 GB). Un batch mayor incrementa el consumo.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); por el tamaño del modelo, cabe en GPUs consumer de gama media y alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: sí, con ambas variantes; la `int8_float16/` (414 MB) es especialmente ligera.
- Opciones de despliegue: CTranslate2 con backend CUDA o CPU; la carpeta `float16/` admite float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (Intel CPUs); la carpeta `int8_float16/` admite los tipos int8.
- Latencia y throughput estimados: 4,2 artículos/s en GPU para `float16/` y 3,2 artículos/s para `int8_float16/`, medidos en RTX 4070 Ti con carga ligera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ROUGE-L) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bart-large-xsum-CT2 (este) | ~406M (base BART-large) | no disponible (base: 1024) | 23,10-23,70 (CNN-DailyMail, segun autor) | MIT | Hugging Face, formato CTranslate2 |
| facebook/bart-large-xsum | ~406M | 1024 | no disponible en la informacion | MIT | Hugging Face, formato PyTorch/Transformers |
| facebook/bart-large-cnn | ~406M | 1024 | no disponible en la informacion | MIT | Hugging Face, formato PyTorch/Transformers |

No se dispone de datos comparativos de benchmarks entre estas variantes en la información proporcionada. La diferencia principal de bart-large-xsum-CT2 frente al modelo base es el formato de despliegue (CTranslate2 frente a Transformers) y la disponibilidad de cuantización int8 con métricas de memoria y velocidad publicadas por el autor.

## Limitaciones y advertencias

- El modelo está orientado a resumen en inglés; no se documentan idiomas soportados y el modelo base está entrenado principalmente en inglés, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinación inherente a los modelos de resumen abstractivo: puede generar contenido no presente en el texto fuente.
- La especialización en XSum (resúmenes de una sola frase) puede producir resúmenes demasiado breves o con sesgo hacia titulares en documentos que requieran resúmenes más extensos.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base facebook/bart-large-xsum.
- El repositorio tiene 26 descargas y 0 likes, con creación y actualización en diciembre de 2026; se trata de una conversión reciente con poca validación comunitaria.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos de la BBC (XSum) puede heredar sesgos de esa fuente.
- El formato CTranslate2 requiere usar la librería CTranslate2 para la inferencia; no es directamente cargable con Transformers sin conversión.
- No se dispone de información sobre el pipeline declarado ni sobre el tokenizador incluido en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bart-large-xsum-CT2
- Modelo base: https://huggingface.co/facebook/bart-large-xsum
- CTranslate2 (librería de inferencia): https://github.com/OpenNMT/CTranslate2
