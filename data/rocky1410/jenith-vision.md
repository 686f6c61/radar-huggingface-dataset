# rocky1410/jenith-vision

## Resumen

Jenith Vision es una familia de modelos de visión por computador para clasificación de imágenes, publicada por Md Rakibul Islam Rocky (usuario `rocky1410` en Hugging Face) como parte del trabajo "Jenith: Seeing Without Paying Attention". El modelo resuelve clasificación de imágenes sobre ImageNet-1K (1.000 clases) y se distribuye como backbone de visión preentrenado en formato safetensors. Su propuesta técnica central es una arquitectura sin atención, sin convoluciones espaciales densas y sin capas SSM/RNN: la mezcla espacial se construye únicamente con stencils aprendidos por canal de 9 taps (equivalentes computacionales a convoluciones depthwise 3×3) y una cascada de stencils dilatados en dos niveles dentro de un bloque SwiGLU.

El checkpoint principal, `jenith_tiny`, tiene 28,47 millones de parámetros y 3,37 GMACs a 224×224, y alcanza un 80,20 % de top-1 en validación de ImageNet-1K con 50 épocas de entrenamiento. Se publican además variantes de ablación (control con AdamW, entrenamiento a resolución fija, régimen de bajo dato al 10 %) y un modelo más pequeño de 3 etapas con patch de tamaño 8 (`jenith_v33`, 19,41 millones de parámetros, 78,00 % top-1). Es relevante ahora porque ofrece una alternativa de bajo coste computacional a los backbones basados en atención y a ConvNeXt, con kernels fusionados en Triton, CUDA y CUTLASS, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision backbone sin atención ni convoluciones densas; stencils aprendidos por canal de 9 taps (depthwise 3×3) y cascada de stencils dilatados en dos niveles dentro de SwiGLU |
| Parametros totales | 28,47 M (`jenith_tiny`); 19,41 M (`jenith_v33`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imágenes; entrada 224×224 píxeles) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (modelo de visión; etiquetas de clase en inglés de ImageNet-1K) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (verificados con `max_abs_diff = 0.0`, `strict=True` frente a `jenith_vision`) |

Checkpoints publicados:

| Fichero | Preset | Parametros | GMACs @ 224 | Entrenamiento | Val Top-1 |
|---|---|---:|---:|---|---:|
| `jenith_tiny_in1k_ema.safetensors` | `jenith_tiny` | 28,47 M | 3,37 | 50 ep ImageNet-1K, `JenithOpt` (EMA) | 80,20 % |
| `jenith_tiny_in1k_raw.safetensors` | `jenith_tiny` | 28,47 M | 3,37 | 50 ep ImageNet-1K, `JenithOpt` (raw) | 80,16 % |
| `jenith_tiny_in1k_adamw_ema.safetensors` | `jenith_tiny` | 28,47 M | 3,37 | 50 ep ImageNet-1K, `AdamW` control (EMA) | 79,16 % |
| `jenith_tiny_in1k_adamw_raw.safetensors` | `jenith_tiny` | 28,47 M | 3,37 | 50 ep ImageNet-1K, `AdamW` control (raw) | 79,24 % |
| `jenith_tiny_in1k_fixed224_ema.safetensors` | `jenith_tiny` | 28,47 M | 3,37 | 50 ep a 224 px fijo, Mixup hasta el final (EMA) | 79,88 % |
| `jenith_tiny_in1k_10pct_ema.safetensors` | `jenith_tiny` | 28,47 M | 3,37 | 50 ep con 10 % de ImageNet-1K, regularización de bajo dato (EMA) | 59,66 % |
| `jenith_v33_in1k_ema.safetensors` | `jenith_v33` | 19,41 M | 2,11 | 50 ep ImageNet-1K, 3 etapas con patch-8 (EMA) | 78,00 % |

## Arquitectura y entrenamiento

Jenith Vision elimina tres mecanismos habituales en backbones de visión: no usa convoluciones espaciales densas (cross-channel), no usa capas de atención y no usa capas de espacio de estados ni RNN. La mezcla espacial se realiza exclusivamente mediante stencils aprendidos por canal de 9 taps, computacionalmente equivalentes a convoluciones depthwise 3×3, combinados con una cascada de stencils dilatados en dos niveles dentro de un bloque SwiGLU. El preset `jenith_tiny` procesa entradas de 224×224 con un coste de 3,37 GMACs; el preset `jenith_v33` emplea una arquitectura de 3 etapas con patch de tamaño 8 y reduce el coste a 2,11 GMACs con 19,41 millones de parámetros.

Todos los checkpoints se entrenaron bajo un protocolo controlado de 50 épocas sobre ImageNet-1K, con una semilla por ejecución y validación con center-crop de 224×224 sobre las 50.000 imágenes de validación. El autor compara `JenithOpt` (su optimizador propuesto) frente a un control con AdamW: bajo el mismo entrenamiento AdamW de 50 épocas, `jenith_tiny` obtiene 79,24 % de top-1 raw frente a 79,38 % de ConvNeXt-T, usando un 24 % menos de MACs; `JenithOpt` añade +0,92 puntos en raw y +1,04 en EMA hasta 80,16 % y 80,20 %. Se incluye además una variante entrenada con solo el 10 % de ImageNet-1K para evaluar el comportamiento en régimen de bajo dato (59,66 % top-1 EMA). El repositorio de código incluye kernels fusionados en Triton, CUDA y CUTLASS para GPUs NVIDIA.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K (salida de logits de dimensión 1.000).
- Backbone de visión preentrenado reutilizable para extracción de características y fine-tuning en tareas downstream.
- Inferencia sin mecanismos de atención, lo que simplifica el grafo computacional y el despliegue.
- Aceleración opcional con kernels fusionados Triton/CUDA/CUTLASS en GPUs NVIDIA mediante `kernels.optimize(model.cuda())`.
- Carga determinista de pesos con `safetensors` y verificación estricta (`strict=True`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión y clasificación.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción: el modelo devuelve logits sobre 1.000 clases de ImageNet-1K con 3,37 GMACs por imagen a 224×224, adecuado para servicios de etiquetado automático con requisitos de latencia y coste moderados.
- Extracción de características para fine-tuning: al ser un backbone preentrenado con licencia Apache 2.0, se puede adaptar la cabeza de clasificación a dominios específicos (por ejemplo, defectos industriales o especies animales) partiendo de los pesos `jenith_tiny_in1k_ema`.
- Despliegue en entornos con GPUs de gama media: el bajo coste computacional (3,37 GMACs y 28,47 M de parámetros) permite inferencia en GPUs consumer y en dispositivos con presupuesto energético limitado.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en pipelines de subida para detectar categorías sensibles antes de un análisis más costoso.
- Evaluación comparativa de arquitecturas sin atención: el checkpoint sirve como referencia reproducible (50 épocas, una semilla, validación center-crop 224) para investigaciones sobre alternativas a atención y convoluciones densas.
- Escenarios de bajo dato: la variante entrenada con el 10 % de ImageNet-1K (59,66 % top-1 EMA) permite estudiar el rendimiento del backbone cuando no se dispone de un dataset completo etiquetado.
- Búsqueda visual y organización de catálogos: uso de las características del backbone para agrupar o recuperar imágenes por similitud dentro de un catálogo de producto.

## Benchmarks y rendimiento

Resultados publicados en la model card (validación ImageNet-1K, center-crop 224×224, 50.000 imágenes):

| Modelo / checkpoint | Parametros | GMACs @ 224 | Val Top-1 |
|---|---:|---:|---:|
| `jenith_tiny` + `JenithOpt` (EMA) | 28,47 M | 3,37 | 80,20 % |
| `jenith_tiny` + `JenithOpt` (raw) | 28,47 M | 3,37 | 80,16 % |
| `jenith_tiny` + AdamW (EMA) | 28,47 M | 3,37 | 79,16 % |
| `jenith_tiny` + AdamW (raw) | 28,47 M | 3,37 | 79,24 % |
| `jenith_tiny` a 224 px fijo, Mixup (EMA) | 28,47 M | 3,37 | 79,88 % |
| `jenith_tiny` con 10 % de datos (EMA) | 28,47 M | 3,37 | 59,66 % |
| `jenith_v33` (3 etapas, patch-8, EMA) | 19,41 M | 2,11 | 78,00 % |
| ConvNeXt-T (control AdamW, referencia del autor) | No disponible | No disponible | 79,38 % (raw) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, transferencia a otras tareas o datasets) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28,47 M de parámetros en precisión de entrenamiento (aproximadamente 114 MB de pesos) la huella es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para aprovechar los kernels fusionados Triton/CUDA/CUTLASS; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo (28,47 M de parámetros) y el coste de 3,37 GMACs por imagen.
- Opciones de despliegue: PyTorch con `jenith_vision` (instalación vía `pip install git+https://github.com/rakibulrocky14/jenith-vision.git`), carga con `safetensors` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jenith Vision `jenith_tiny` | 28,47 M | 224×224, 3,37 GMACs | 80,20 % top-1 ImageNet-1K (EMA) | Apache 2.0 | Hugging Face (`rocky1410/jenith-vision`) |
| Jenith Vision `jenith_v33` | 19,41 M | 224×224, 2,11 GMACs | 78,00 % top-1 ImageNet-1K (EMA) | Apache 2.0 | Hugging Face (`rocky1410/jenith-vision`) |
| ConvNeXt-T | No disponible | No disponible | 79,38 % top-1 ImageNet-1K (raw, control AdamW del autor) | No disponible en la información | No disponible en la información |
| Otros backbones de visión comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantitativa publicada por el autor es frente a ConvNeXt-T bajo el mismo protocolo de 50 épocas con AdamW: 79,24 % frente a 79,38 % raw, con un 24 % menos de MACs para Jenith. No se dispone de comparativas con ViT, ResNet u otros backbones en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al estar entrenado solo con ImageNet-1K, hereda los sesgos de etiquetado y distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases poco representadas o en imágenes fuera de la distribución de ImageNet-1K.
- Limitaciones de contexto o idioma: modelo exclusivamente de visión, con salida de 1.000 clases de ImageNet-1K; no procesa texto ni otros idiomas. No se documenta soporte para resoluciones distintas de 224×224 más allá de la variante de entrenamiento a 224 px fijo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats para producción: el modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida; los resultados de 80,20 % top-1 provienen de una única semilla por ejecución y de un protocolo de 50 épocas, por lo que la variabilidad entre semillas no está cuantificada. El repositorio ocupa 0,8 GB, lo que sugiere que incluye varios checkpoints además de los pesos individuales.
- Dependencia de código externo: la carga requiere instalar el paquete `jenith_vision` desde GitHub, no incluido en el repositorio de Hugging Face; los kernels fusionados solo están disponibles en GPUs NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rocky1410/jenith-vision
- Paper (Zenodo DOI): https://doi.org/10.5281/zenodo.25307065
- DOI conceptual (siempre última versión): https://doi.org/10.5281/zenodo.25307064
- Código y kernels Triton/CUDA/CUTLASS: https://github.com/rakibulrocky14/jenith-vision
- ORCID del autor: https://orcid.org/0009-0006-7050-9808
- Dataset de entrenamiento: https://huggingface.co/datasets/ILSVRC/imagenet-1k
