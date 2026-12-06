# stevenb1/nvidia-nemotron-3.5-super-vl-120b-a12b-mlx

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B es un modelo multimodal de tipo image-text-to-text desarrollado por NVIDIA, distribuido originalmente en BF16 y aquí publicado en formato MLX con cuantización de 5 bits por el usuario stevenb1. Con 121.511.070.726 parámetros totales y una arquitectura MoE (120B totales, 12B activos según el sufijo A12B), está diseñado para tareas que combinan comprensión de imágenes y texto con generación conversacional. El repositorio ocupa 84,5 GB y utiliza la librería MLX, lo que lo orienta a inferencia en hardware Apple Silicon.

La relevancia de esta ficha radica en que se trata de una conversión comunitaria a MLX de un modelo propietario de gran tamano, lo que permite ejecutar un modelo multimodal de 120B parámetros en equipos con memoria unificada de Apple. La licencia es OpenMDW-1.1, una licencia abierta con condiciones específicas que conviene revisar antes de un uso comercial.

La información disponible es limitada: la model card del repositorio MLX es mínima y no incluye detalles sobre arquitectura interna, datos de entrenamiento, benchmarks ni límites de contexto. Los datos técnicos que se presentan a continuación proceden de los metadatos de Hugging Face y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (nemotron_h_omni), transformer multimodal image-text-to-text |
| Parametros totales | 121.511.070.726 |
| Parametros activos | 12B (según sufijo A12B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (MLX) |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (other) |
| Formato de pesos | safetensors (MLX, 5-bit) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, un transformer multimodal de tipo mixture-of-experts con 120B parámetros totales y 12B activos por token. El tag `nemotron_h_omni` sugiere una variante de la familia Nemotron orientada a modalidades combinadas (texto e imagen). El pipeline declarado es image-text-to-text, lo que confirma la capacidad de procesar entradas de imagen y texto y generar texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Los datasets referenciados en los metadatos son `nvidia/nemotron-post-training-v3` y `nvidia/nemotron-pre-training-datasets`, que indican las fuentes de preentrenamiento y postentrenamiento de NVIDIA, pero sin detalles cuantitativos. Esta publicación concreta es una cuantización a 5 bits en formato MLX realizada por un tercero (stevenb1), no el modelo original de NVIDIA.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto combinados (image-text-to-text).
- Soporte multilingüe declarado para inglés, español, francés, alemán, italiano y japonés.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo puede recibir una imagen y generar descripciones o responder preguntas sobre ella, ejecutándose en Apple Silicon gracias a la cuantización MLX de 5 bits.
- Asistentes conversacionales multimodales: integración en aplicaciones de chat que combinan capturas de pantalla, fotos o diagramas con preguntas en lenguaje natural, aprovechando los seis idiomas soportados.
- Procesamiento de documentos con imágenes: extracción de información de capturas, gráficos o figuras en flujos de trabajo locales, sin depender de APIs en la nube.
- Prototipado e investigación en hardware de consumo: evaluación de un modelo de 120B parámetros en equipos con memoria unificada de Apple, útil para experimentación académica.
- Traducción y generación multilingüe: cobertura de inglés, español, francés, alemán, italiano y japonés en tareas de texto e imagen-texto.
- Evaluación comparativa de cuantizaciones: el repositorio sirve para medir la pérdida de calidad de una cuantización 5-bit MLX frente al BF16 original en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 84,5 GB en cuantización de 5 bits; se necesita al menos esa cantidad de memoria unificada más overhead para el contexto y los buffers de inferencia.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (por ejemplo, configuraciones de 96 GB o 128 GB o superiores). No es compatible con CUDA de forma nativa en este formato MLX.
- GPU de consumo: no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB, etc.) en este formato; requeriría hardware Apple de gama alta.
- Opciones de despliegue: MLX (librería declarada). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas para este repositorio concreto.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B (este, MLX 5-bit) | 121,5B totales / 12B activos | no disponible | OpenMDW-1.1 | safetensors MLX |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120B totales / 12B activos | no disponible | OpenMDW-1.1 | safetensors BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- La model card del repositorio es mínima; no hay información sobre sesgos, alucinación ni evaluación de calidad.
- Al ser una cuantización comunitaria a 5 bits, puede presentar degradación de calidad respecto al modelo BF16 original, especialmente en tareas multimodales sensibles.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA.
- La licencia OpenMDW-1.1 impone condiciones específicas; es necesario revisar sus términos antes de un uso comercial.
- No se dispone de datos sobre longitud de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere poca validación por parte de la comunidad.
- No se confirman capacidades de tool calling, agentes o modo thinking; no deben asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stevenb1/nvidia-nemotron-3.5-super-vl-120b-a12b-mlx
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
