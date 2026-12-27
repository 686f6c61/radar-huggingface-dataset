# Younicorn/opus-mt-en-es-CT2

## Resumen
opus-mt-en-es-CT2 es una conversión a CTranslate2 del modelo de traducción automática neuronal Helsinki-NLP/opus-mt-en-es, publicada por el usuario Younicorn. Está pensado para inferencia de traducción inglés-castellano con cuantización int8 y soporte de ejecución en CUDA y CPU, reduciendo el tamaño del repositorio a 0,2 GB frente al modelo original de OPUS-MT.

El repositorio incluye dos variantes con precisión almacenada distinta: float16 (160 MB) e int8_float16 (83 MB), pudiendo cargarse con varios tipos de cómputo seleccionables en el momento de la carga. La calidad medida con chrF en fleurs-en-es es de 55,20 y 55,69 respectivamente, con velocidades de 232,1 y 173,6 frases por segundo en una NVIDIA RTX 4070 Ti (12 GB).

Es relevante para despliegues ligeros de traducción donde priman el tamaño reducido, la latencia baja y la ejecución sin necesidad de GPU de gran capacidad, manteniendo una licencia permisiva Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (seq2seq de traducción, basada en Helsinki-NLP/opus-mt-en-es); detalles concretos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 e int8_float16 almacenados; carga seleccionable entre float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPUs Intel) |
| Idiomas soportados | inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento
El modelo es una conversión del modelo base Helsinki-NLP/opus-mt-en-es, el cual pertenece a la familia OPUS-MT de Helsinki-NLP (traducción neuronal basada en distintos corpus paralelos de OPUS). No se detalla en la información disponible la arquitectura exacta, el número de parámetros, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO.

La innovación relevante de esta publicación es la conversión a formato CTranslate2 con cuantización int8, que reduce el tamaño de almacenamiento de 160 MB (float16) a 83 MB (int8_float16) y permite seleccionar el tipo de cómputo en tiempo de carga. Según el autor, la calidad en fleurs-en-es (chrF) es de 55,20 para float16 y 55,69 para int8_float16.

## Capacidades
- Traducción automática inglés a español.
- Inferencia optimizada mediante CTranslate2 con soporte de CUDA y CPU.
- Selección flexible del tipo de cómputo en la carga (float16, bfloat16, int8, float32, int16 para Intel).
- Ejecución en memoria reducida (409 MB según el autor en carga ligera).
- Soporte de procesamiento por lotes (el consumo de memoria aumenta con el tamaño del lote).
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso
- Traducción masiva de documentación técnica: el modelo puede procesar grandes volúmenes de texto inglés-castellano en lotes con rendimiento de hasta 232,1 frases/s en GPU, adecuado para pipelines offline de localización.
- Servicio de traducción en tiempo real de baja latencia: con un peso de 83 MB en int8 y 173,6 frases/s, puede desplegarse como microservicio de traducción en entornos con recursos limitados.
- Integración en aplicaciones móviles o de escritorio con CPU: la variante int8 y el soporte de CPU permiten ejecutar traducción local sin GPU.
- Preprocesado de datasets para entrenamiento: traducción automática de corpus en inglés a español para construir conjuntos de datos paralelos.
- Traducción de mensajes en plataformas de atención al cliente: al ser un modelo seq2seq especializado, puede integrarse en sistemas de respuesta multilingüe para pares en-es.
- Evaluación de conversiones CTranslate2: sirve como referencia para comparar calidad (chrF 55,20/55,69) y velocidad entre precisiones en flujos de despliegue.

## Benchmarks y rendimiento
Datos facilitados por el autor (evaluación en fleurs-en-es, métrica chrF, y velocidad en NVIDIA RTX 4070 Ti 12 GB):

| Variante | Tamaño | Calidad (chrF fleurs-en-es) | Velocidad | Memoria (carga ligera) |
|---|---|---|---|---|
| `float16/` | 160 MB | 55,20 | 232,1 frases/s (GPU) | 409 MB |
| `int8_float16/` | 83 MB | 55,69 | 173,6 frases/s (GPU) | 409 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 409 MB en carga ligera según el autor (el consumo aumenta con el tamaño del lote); no disponible una estimación por lote concreto.
- GPU recomendadas: el autor ha medido en NVIDIA RTX 4070 Ti (12 GB); no se indican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, con un uso de memoria de 409 MB en carga ligera, compatible con cualquier GPU consumer con al menos ~0,5 GB de VRAM libre (RTX 4070 Ti verificada por el autor).
- Opciones de despliegue: CTranslate2 (CUDA y CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 232,1 frases/s (float16) y 173,6 frases/s (int8_float16) en GPU; no se indica latencia ni throughput en CPU.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-en-es-CT2 | no disponible | no disponible | chrF 55,20 (float16) / 55,69 (int8_float16) | Apache 2.0 | Hugging Face (CTranslate2) |
| Helsinki-NLP/opus-mt-en-es (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo cubre la dirección inglés a español; no se indica soporte inverso ni otros pares.
- La información disponible no detalla sesgos conocidos ni riesgos de alucinación específicos del modelo base.
- No se especifica la longitud máxima de secuencia soportada, lo que limita la traducción de documentos muy largos sin segmentación previa.
- El modelo está orientado exclusivamente a traducción; no soporta tool calling, razonamiento, visión ni otras capacidades generativas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Helsinki-NLP/opus-mt-en-es.
- El repositorio no tiene descargas ni likes registrados y fue creado recientemente; la validación en producción es limitada.
- El consumo de memoria crece con el tamaño del lote; debe dimensionarse en despliegues de alto rendimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-es-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
