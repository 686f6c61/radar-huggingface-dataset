# timm/qwen3_vit_416m_merge.qwen4_35b_a3b

## Resumen

`timm/qwen3_vit_416m_merge.qwen4_35b_a3b` es un codificador de características de imagen (image encoder) extraído del modelo multimodal Qwen4-35B-A3B y portado al formato de la librería timm por Ross Wightman. No es un modelo generativo: se trata únicamente del componente de visión, con sus pesos convertidos a timm sin entrenamiento adicional y sin cabeza de clasificación entrenada, pensado para extracción de características y para servir de backbone en tareas de visión por computador.

El checkpoint conserva el merger espacial nativo 2×2 y la proyección al ancho del modelo de lenguaje (2048), de modo que las características de salida son compatibles con el espacio de embeddings del LLM original. Con 445,7 millones de parámetros, un backbone de ancho 1152 y una entrada nativa de 768×768, el modelo ocupa 1,8 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

Su relevancia práctica radica en que permite reutilizar el encoder visual de un modelo frontera multimodal dentro del ecosistema timm, con API estándar (`forward_features`, `forward_intermediates`, fine-tuning de cabeza lineal) y sin necesidad de cargar el modelo de lenguaje asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con merger espacial 2×2, MLP GELU-tanh, posiciones absolutas interpoladas y RoPE axial 2D |
| Parametros totales | 445,7 M (445.686.512 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el contexto espacial es de 576 tokens proyectados para 768×768) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato timm / transformers) |

Datos adicionales de la model card: GMACs 1297,8; activaciones 2997,4 M; tamaño de imagen 768×768; ancho del backbone 1152; ancho de proyección 2048; revisión de origen `c93e56b88723044caa5fb44d752795e41f7a0cc8`.

## Arquitectura y entrenamiento

El modelo es un ViT puro procedente de Qwen4-35B-A3B. El backbone emplea MLP con activación GELU-tanh, codificación posicional absoluta interpolada y RoPE axial 2D, una combinación habitual en los vision encoders de modelos multimodales recientes para soportar resoluciones variables. Tras el backbone se aplica el merger espacial 2×2 nativo, que reduce la rejilla de parches y proyecta al ancho del LLM (2048). Para obtener un embedding global de imagen, el modelo promedia los tokens proyectados y aplica un LayerNorm sin parámetros afines (affine-free).

No hubo entrenamiento adicional durante la conversión: los pesos se trasladaron desde Qwen4-35B-A3B a formato timm tal cual. La model card indica que, para imágenes estáticas, sumar el kernel temporal Conv3d en un Conv2d reproduce la operación original sobre dos fotogramas idénticos, lo que sugiere que el encoder original procesaba vídeo o secuencias temporales. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO en la información disponible.

## Capacidades

- Extracción de características de imagen: `forward()` devuelve un embedding global de 2048 dimensiones; `forward_features()` devuelve tokens espaciales proyectados en formato NLC (576 tokens para 768×768).
- Mapas de características intermedios: `forward_intermediates()` permite recuperar mapas NCHW del backbone (por ejemplo, 1152×48×48 en el índice 3).
- Características de parche sin proyectar mediante `model.encoder.forward_features(x)` en formato NHWC.
- Entrada de imágenes rectangulares siempre que ambas dimensiones sean múltiplos de 32.
- Normalización RGB con media y desviación típica de 0,5 por canal, gestionada por la transformación de timm.
- Fine-tuning de clasificación: se puede instanciar con `num_classes` y entrenar una cabeza lineal nueva sobre el dataset objetivo.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un encoder visual.

## Casos de uso

- Búsqueda y recuperación de imágenes: usar el embedding global de 2048 dimensiones de `forward()` como vector para indexación y búsqueda por similitud en bases de imágenes, aprovechando que el espacio está alineado con el del LLM de Qwen4.
- Clasificación de imágenes con fine-tuning: cargar el modelo con `num_classes=N` y entrenar solo la cabeza lineal sobre un dataset propio, reduciendo coste frente a entrenar un ViT desde cero.
- Segmentación y detección como backbone: los mapas intermedios NCHW (1152×48×48) sirven de entrada a cabezas tipo FPN o decodificadores de segmentación.
- Sistemas multimodales propios: reutilizar el encoder como torre visual de un pipeline VLM casero, ya que conserva la proyección al ancho 2048 del LLM original.
- Extracción de características para clustering y análisis de datos visuales: generar embeddings de un corpus de imágenes y agruparlos para exploración, deduplicación o curación de datasets.
- Preprocesado para modelos de difusión o generación condicionada: emplear los tokens espaciales proyectados como condición visual en arquitecturas que esperen representaciones compatibles con Qwen.
- Procesamiento de vídeo estático por fotograma: gracias a la equivalencia Conv3d→Conv2d documentada, se puede aplicar el encoder a fotogramas individuales de un vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,8 GB solo de pesos, más activaciones (2997,4 M de activaciones según la model card), lo que sitúa el pico típico en varios GB adicionales según el tamaño de lote.
- En fp16/bf16 los pesos bajan a aproximadamente 0,9 GB, con picos de activaciones proporcionalmente menores.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) o incluso tarjetas de 8-12 GB pueden ejecutar inferencia con lotes pequeños; para entrenamiento de cabeza lineal se recomienda al menos 16 GB.
- GPU de centro de datos recomendadas para entrenamiento o lotes grandes: A100, H100 o L40S.
- Opciones de despliegue: timm (vía `timm.create_model('hf-hub:...')`), PyTorch/transformers; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El coste computacional de referencia es de 1297,8 GMACs por imagen de 768×768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| timm/qwen3_vit_416m_merge.qwen4_35b_a3b | 445,7 M | 768×768 (576 tokens) | Apache 2.0 | Hugging Face (timm) |
| Vision encoder de Qwen4-35B-A3B (original) | Incluido en el modelo completo | no disponible | Apache 2.0 | Hugging Face |
| Encoders RADIO v3/v4 de NVIDIA (timm) | no disponible | variable (NaFlexViT) | no disponible | Hugging Face (timm) |
| Otros ViT de timm (p. ej. familia ViT/EVA) | 86 M - 1 B aprox. | 224-518 px típicos | mixta | Hugging Face / GitHub |

La comparación cuantitativa de rendimiento con alternativas no está disponible, ya que no se han publicado benchmarks para este checkpoint. Frente a los ViT genéricos de timm, la diferencia principal es que este modelo conserva la proyección al espacio de embeddings de Qwen4 (ancho 2048), lo que lo hace directamente intercambiable con el encoder original en pipelines multimodales.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo características visuales.
- No incluye cabeza de clasificación entrenada; cualquier tarea supervisada requiere fine-tuning.
- No se documentan sesgos del encoder; al provenir de un modelo multimodal entrenado con datos web, es razonable esperar sesgos heredados, pero no hay evidencia publicada en la información disponible.
- Riesgo de alucinación no aplica directamente, pero los embeddings pueden reflejar correlaciones espurias del dataset original de Qwen4.
- Restricción de entrada: las dimensiones rectangulares deben ser múltiplos de 32; otras resoluciones requieren redimensionado.
- El modelo descarta el componente de lenguaje: no ofrece capacidades multilingües ni de razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B en su revisión concreta.
- Al ser una conversión sin entrenamiento adicional, el comportamiento numérico puede diferir ligeramente del encoder original en casos límite (por ejemplo, procesamiento temporal de vídeo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timm/qwen3_vit_416m_merge.qwen4_35b_a3b
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Documentación de timm: https://timm.fast.ai/
- Organización timm en Hugging Face: https://huggingface.co/timm
- Paquete timm en PyPI: https://pypi.org/project/timm/
