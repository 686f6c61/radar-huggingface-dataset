# RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF

## Resumen

SoL-Refiner LTX-2.3 es un modelo de refinamiento de vídeo (video-to-video) desarrollado por NVIDIA a partir de Lightricks LTX-2.3. Su función no es generar vídeo desde cero, sino refinar o mejorar vídeo existente en un solo paso de inferencia, aprovechando la arquitectura de transformador audio-vídeo de LTX-2.3. La versión aquí descrita es una cuantización comunitaria en formato GGUF publicada por RhoCassiopeiae, que no procede de NVIDIA ni de Lightricks.

El modelo original cuenta con aproximadamente 13.850 millones de parámetros según los pesos en safetensors del checkpoint base, y se distribuye bajo la licencia comunitaria LTX-2. Esta ficha cubre específicamente la variante GGUF, que ofrece cuantizaciones Q4_K, Q6_K y Q8_0 tanto en versión completa (audio y vídeo) como en versión solo vídeo, en la que se eliminan los tensores de audio para reducir tamaño y requisitos de memoria.

La relevancia actual de esta publicación radica en que permite ejecutar un modelo de refinamiento de vídeo de casi 14.000 millones de parámetros en hardware más modesto gracias a la cuantización, y en que la variante solo vídeo reduce el peso del fichero a 8,46 GB en Q4_K, un tamaño manejable en GPUs de consumo. Es una modificación comunitaria, no oficial, por lo que su fidelidad numérica respecto al checkpoint original depende de la implementación de inferencia empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador audio-vídeo (derivado de Lightricks LTX-2.3); variante solo vídeo sin tensores de audio |
| Parametros totales | 13.850.422.513 (checkpoint base en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (versiones completa y solo vídeo) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (license_name: ltx-2-community-license-agreement); pueden aplicar adicionalmente los Gemma Terms of Use si el checkpoint incluye pesos de Gemma 3 |
| Formato de pesos | GGUF (repo de 117,3 GB con múltiples variantes) |

## Arquitectura y entrenamiento

El modelo base es un transformador de difusión para audio y vídeo derivado de Lightricks LTX-2.3, sobre el que NVIDIA construye SoL-Refiner en su variante One-Step, que realiza el refinamiento en un único paso de inferencia en lugar de un proceso iterativo largo. La cuantización comunitaria conserva la arquitectura del transformador original, incluyendo los componentes de audio en la versión completa, y elimina los tensores específicos de audio y las atenciones cruzadas audio-vídeo no utilizadas en la versión solo vídeo.

No se dispone de información sobre el número de tokens o fotogramas de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no detalla el proceso de entrenamiento del modelo original. La innovación destacable es el refinamiento en un solo paso, que reduce la latencia frente a pipelines de difusión multi-paso, y la existencia de una variante podada en audio que disminuye el tamaño del fichero de 12,4 GB a 8,46 GB en Q4_K sin pérdida de cuantización adicional según el autor.

## Capacidades

- Refinamiento de vídeo (video-to-video) en un solo paso de inferencia.
- Procesamiento de vídeo con arquitectura de transformador derivada de LTX-2.3.
- Variante completa con soporte de audio y vídeo; variante solo vídeo sin generación ni procesamiento de audio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni tool calling, ya que no es un modelo de lenguaje.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplicables ni documentadas.
- No se documentan modos especiales como thinking mode, visión o audio más allá del pipeline de vídeo.

## Casos de uso

- Restauración y mejora de vídeo existente: el modelo recibe un vídeo de entrada y devuelve una versión refinada en un solo paso, adecuado para pipelines donde la latencia importa y no se puede ejecutar difusión multi-paso.
- Postproducción y masterización: integrado en aplicaciones de codificación y análisis de calidad como Chromastering, permite refinar vídeo junto a códecs avanzados y evaluación perceptual de calidad.
- Preprocesado para pipelines de compresión: refinar el vídeo antes de la codificación puede mejorar la calidad percibida a bitrates bajos, aprovechando la variante solo vídeo en Q4_K (8,46 GB) para entornos con VRAM limitada.
- Mejora de material de archivo: aplicar el refinamiento a grabaciones antiguas o de baja calidad para reducir artefactos, usando la versión completa si se necesita conservar la pista de audio.
- Prototipado en GPUs de consumo: la cuantización Q4_K solo vídeo permite experimentar con refinamiento de vídeo en estaciones de trabajo con GPUs consumer, sin necesidad de clústeres.
- Investigación en métodos one-step: servir como referencia cuantizada para estudiar el comportamiento de refinadores de un solo paso frente a alternativas multi-paso en términos de calidad y coste computacional.
- Integración en herramientas de análisis de calidad: combinado con métricas perceptuales, el modelo puede formar parte de flujos de evaluación y mejora iterativa de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante solo vídeo Q4_K pesa 8,46 GB en disco, por lo que se estima un consumo de pesos en VRAM del mismo orden más overhead de activaciones y del motor de inferencia; la variante completa Q8_0 alcanza 21,6 GB.
- GPU recomendadas: para la variante solo vídeo Q4_K, GPUs con 12-16 GB de VRAM (RTX 4070 Ti Super, RTX 4080, RTX 4090); para la variante completa Q8_0, GPUs de 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, especialmente la variante solo vídeo en Q4_K y Q6_K (8,46 GB y 11,5 GB respectivamente).
- Opciones de despliegue: motores de inferencia compatibles con GGUF y con el conjunto reducido de tensores de la variante solo vídeo; la model card menciona el motor Antares dentro de Chromastering. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles; el refinamiento en un solo paso reduce la latencia frente a pipelines multi-paso, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoL-Refiner LTX-2.3 GGUF (esta ficha) | 13.850 M (base) | no disponible | GGUF Q4_K/Q6_K/Q8_0 | LTX-2 Community License | Hugging Face, cuantización comunitaria |
| Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step | 13.850 M | no disponible | safetensors | LTX-2 Community License | Hugging Face, oficial de NVIDIA |
| Lightricks LTX-2.3 | no disponible | no disponible | no disponible | LTX-2 Community License | Hugging Face, oficial de Lightricks |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una modificación comunitaria, no una publicación oficial de NVIDIA ni de Lightricks; la fidelidad numérica respecto al checkpoint original depende de la implementación de inferencia.
- La cuantización puede alterar la precisión numérica y la calidad de salida; Q4_K introduce más pérdida que Q8_0.
- Las variantes solo vídeo requieren un motor de inferencia capaz de cargar el conjunto reducido de tensores y no pueden usarse para generación de audio.
- El repositorio no incluye la implementación privada de cuantización ni su flujo de trabajo, lo que dificulta reproducir el proceso.
- La licencia LTX-2 Community License Agreement impone restricciones de uso y redistribución; si el checkpoint incluye pesos de Gemma 3, se aplican además los Gemma Terms of Use y la Gemma Prohibited Use Policy.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas, al no ser un modelo de lenguaje.
- El tamaño del repo (117,3 GB) implica un coste de almacenamiento considerable si se descargan todas las variantes.
- No se publican benchmarks ni métricas de calidad objetivas para las versiones cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF
- Modelo base oficial: https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto NVIDIA SoL-Refiner: https://nvlabs.github.io/Sana/Sol-Refiner/
- Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicación Chromastering: https://www.chromastering.app
