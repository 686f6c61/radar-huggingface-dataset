# Younicorn/opus-mt-tc-big-en-fr-CT2

## Resumen

`Younicorn/opus-mt-tc-big-en-fr-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-fr`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki. Se trata de un modelo Marian (transformer encoder-decoder) especializado en traducción de inglés a francés, empaquetado en dos carpetas con precisiones distintas (`float16` e `int8_float16`) para su despliegue eficiente en CPU y GPU mediante la librería CTranslate2.

El modelo resuelve la traducción automática neuronal en un único par de idiomas (en-fr) con un enfoque de rendimiento: la conversión a CTranslate2 permite ejecutar el modelo con cuantización de 8 bits, reduciendo el tamaño del repositorio a 0,7 GB y manteniendo una calidad de traducción muy cercana a la versión en punto flotante (63,66 frente a 63,91 chrF en el conjunto de evaluación wmt-en-fr). Es relevante para desarrolladores que necesitan un motor de traducción ligero, de baja latencia y desplegable en hardware modesto, con licencia permisiva CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (solo CPU Intel) |
| Idiomas soportados | inglés (en) y francés (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-tc-big-en-fr` pertenece a la familia OPUS-MT, basada en la arquitectura Marian: un transformer encoder-decoder entrenado para traducción automática neuronal. La variante "tc-big" corresponde a un modelo de mayor capacidad dentro de la serie OPUS-MT. No se dispone en la información proporcionada del número de parámetros, el volumen de tokens de entrenamiento ni la composición exacta del dataset.

La conversión a CTranslate2 almacena dos modelos con precisiones distintas: `float16/` (467 MB) y `int8_float16/` (238 MB). La carpeta `float16/` puede cargarse con cualquiera de los tipos de cómputo soportados (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 para CPU Intel), mientras que `int8_float16/` ocupa la mitad del espacio y se carga con los tipos int8. El tipo de cómputo se elige en el momento de la carga, lo que permite ajustar precisión y rendimiento sin cambiar de artefacto.

## Capacidades

- Traducción automática de inglés a francés (pipeline `translation`).
- Generación de texto secuencial (text2text-generation) en el par en-fr.
- Ejecución en CPU y GPU mediante CTranslate2 con distintos tipos de cómputo.
- Cuantización int8 para reducir huella de memoria y tamaño de descarga.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al par inglés-francés.

## Casos de uso

- Traducción de documentación técnica en inglés a francés dentro de pipelines de CI/CD: el modelo puede integrarse como paso de traducción automática en la generación de sitios o manuales, aprovechando su bajo consumo de memoria (1.113 MB en int8_float16) y su velocidad de más de 100 frases por segundo en GPU.
- Atención al cliente multilingüe: traducción en tiempo real de mensajes en inglés a francés en sistemas de chat, con latencia baja gracias a la ejecución optimizada de CTranslate2.
- Localización de catálogos de producto: procesamiento por lotes de descripciones en inglés hacia francés con un modelo ligero desplegable en servidores sin GPU dedicada.
- Traducción de contenido web y blogs: integración en un servicio HTTP que traduzca artículos completos, usando la carpeta `float16/` para priorizar calidad (63,91 chrF) o `int8_float16/` para priorizar rendimiento.
- Subtitulado y transcripción traducida: traducción de transcripciones en inglés a francés en flujos de postproducción, donde el throughput de 106-117 frases por segundo permite procesar material extenso rápidamente.
- Investigación en traducción automática: uso como línea base reproducible con licencia CC-BY-4.0 para comparar técnicas de cuantización o estrategias de decodificación sobre el par en-fr.
- Despliegue en dispositivos con recursos limitados: la versión int8 (238 MB) permite ejecutar traducción en entornos con poca memoria o en CPU, al soportar tipos int8 y int16.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, evaluando calidad con chrF en el conjunto wmt-en-fr:

| Carpeta | Tamaño | Calidad (chrF, wmt-en-fr) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| `float16/` | 467 MB | 63,91 | 117,5 frases/s | 1.145 MB |
| `int8_float16/` | 238 MB | 63,66 | 106,7 frases/s | 1.113 MB |

La memoria indicada corresponde a una carga ligera del proceso; lotes mayores consumen más memoria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.113-1.145 MB en carga ligera según la precisión, medido en una RTX 4070 Ti (12 GB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor midió en una RTX 4070 Ti. No se especifican requisitos mínimos, pero el consumo de memoria es bajo.
- Cabe en GPU de consumo: sí, con amplio margen, dado el consumo de alrededor de 1,1 GB.
- Opciones de despliegue: CTranslate2 (librería nativa del modelo), con soporte de ejecución en CPU y GPU; también puede ejecutarse en CPU con tipos int8 e int16.
- Latencia y throughput: 117,5 frases/s (float16) y 106,7 frases/s (int8_float16) en GPU; no se proporcionan cifras de CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-en-fr-CT2 | Marian (transformer) | en-fr | no disponible | CC-BY-4.0 | CTranslate2 |
| Helsinki-NLP/opus-mt-tc-big-en-fr | Marian (transformer) | en-fr | no disponible | CC-BY-4.0 | no disponible en la información |
| Otros modelos OPUS-MT en-fr | Marian (transformer) | en-fr | no disponible | CC-BY-4.0 | no disponible |

La comparativa se limita al modelo base del que deriva y a la familia OPUS-MT; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado únicamente en el par inglés-francés; no cubre otros idiomas.
- Riesgo de alucinación y errores de traducción inherente a los modelos neuronales de traducción, especialmente en dominios muy técnicos o texto ambiguo.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos OPUS puede reflejar sesgos presentes en corpus web y paralelos.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir con los términos de atribución.
- La longitud de contexto no está documentada; conviene validar el comportamiento con entradas largas antes de usarlo en producción.
- El rendimiento medido corresponde a una configuración concreta (RTX 4070 Ti, CTranslate2, CUDA); en otro hardware o con lotes mayores las cifras pueden variar.
- El modelo es una conversión de terceros (`Younicorn`) del modelo original de Helsinki-NLP; la calidad depende de la fidelidad de la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-fr-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
