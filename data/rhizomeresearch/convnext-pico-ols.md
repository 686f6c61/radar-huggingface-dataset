# RhizomeResearch/convnext-pico-ols

## Resumen

convnext-pico-ols es una conversión a JAX/Equinox de los pesos ConvNeXt publicados originalmente en timm como `convnext_pico_ols.d1_in1k`. Lo distribuye RhizomeResearch dentro de Meristax, una biblioteca de modelos multimodales escrita en JAX con Equinox. No se trata de un modelo nuevo ni de un entrenamiento propio: es un checkpoint de clasificación de imágenes de ImageNet-1k adaptado al layout de parámetros de Meristax y almacenado en safetensors.

ConvNeXt es una red puramente convolucional que moderniza la CNN clásica incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bottlenecks invertidos, LayerNorm y activación GELU. La variante pico-ols es la más pequeña de la familia, con aproximadamente 9,06 millones de parámetros, pensada para experimentación rápida y despliegues con recursos muy limitados.

La relevancia de esta ficha es acotada: el modelo no compite en la frontera de capacidades, sino que sirve como pieza de infraestructura para quien trabaje con el stack JAX/Equinox de Meristax y necesite un clasificador de imágenes ligero con pesos verificados criptográficamente. La conversión declara un error máximo absoluto de 1,67e-05 frente a la implementación upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño tipo ViT: depthwise 7x7, bottlenecks invertidos, LayerNorm, GELU) |
| Parametros totales | 9.061.928 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (clasificación de imágenes ImageNet-1k, sin etiquetas de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt en su variante pico, tal como la define el paper "A ConvNet for the 2020s" (Liu et al., CVPR 2022). Se organiza en cuatro etapas con bloques residuales que aplican convolución depthwise de 7x7, proyección puntual, LayerNorm y MLP con ratio de expansión invertido. El modelo base `timm/convnext_pico_ols.d1_in1k` fue entrenado por el equipo de timm sobre ImageNet-1k con la receta "d1", que incluye aumentación de datos y optimizador específicos de timm.

RhizomeResearch no ha entrenado el modelo: ha convertido los pesos desde un archivo Equimo 2.1.0 de `poiretclement/equimo` (revisión `8add307d...`) al layout de parámetros de Meristax, fijando el upstream en la revisión `b357b3c99ef130b8f7c6a8bbf55634c760cd3528`. La validación compara las salidas con la implementación original y reporta un error máximo absoluto de 1,67e-05 y un error medio absoluto de 3,82e-06. No se documentan fases de RLHF, DPO ni ajuste adicional; el checkpoint es un clasificador supervisado puro.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales intermedias (el backbone ConvNeXt es reutilizable para tareas downstream).
- Inferencia en JAX con compilación JIT y vectorización mediante `jax.vmap` (el modelo procesa un ejemplo no batcheado por llamada).
- Carga de pesos con verificación de digest SHA-256 de cada archivo descargado.
- Selección de precisión y dispositivo en la carga mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni diálogo. Es exclusivamente un clasificador de imágenes.

## Casos de uso

- Prototipado rápido de pipelines de visión en JAX: sirve como primer clasificador para validar un flujo de datos y preprocesado antes de escalar a modelos mayores, gracias a sus 9 millones de parámetros y su carga ligera.
- Clasificación en dispositivos con recursos muy limitados: el checkpoint ocupa 36,3 MB, por lo que cabe en memoria de GPUs de gama baja, TPUs pequeñas o incluso CPU para inferencia por lotes pequeños.
- Extracción de embeddings visuales para búsqueda por similitud: las activaciones del backbone pueden alimentar índices vectoriales en aplicaciones de recuperación de imágenes.
- Etiquetado automático de datasets: clasificación previa de imágenes en las clases de ImageNet para filtrar, organizar o enriquecer corpus de entrenamiento de otros modelos.
- Baseline en investigación comparativa: referencia convolucional moderna frente a ViT del mismo orden de tamaño para estudios de sesgo inductivo en JAX.
- Componente en un stack Meristax multimodal: al compartir librería con otros modelos de la familia, se integra como torre visual en experimentos que combinen visión y otras modalidades dentro del mismo framework.
- Verificación de integridad en producción: el chequeo SHA-256 en la carga permite desplegar el modelo en entornos con requisitos de cadena de suministro estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de la conversión (error máximo absoluto 1,67e-05, error medio absoluto 3,82e-06) frente a la implementación upstream, no métricas de precisión sobre ImageNet ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,06 M de parámetros, unos 36 MB de pesos más activaciones de una imagen); en fp16 o bf16 se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona en RTX 3050, RTX 4060, T4, A100, H100 y TPUs. Para este tamaño, la GPU no es un cuello de botella.
- Cabe holgadamente en GPU de consumo: sí, en cualquier modelo con 4 GB o más, e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: la vía documentada es Meristax sobre JAX/Equinox (`convnext_pico_ols(pretrained=True)` o `meristax.from_pretrained`). No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un clasificador de este tipo.
- Latencia y throughput: no disponibles. Al ser un modelo de 9 M de parámetros, se espera latencia de milisegundos por imagen en GPU moderna tras la compilación JIT, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-pico-ols (este) | 9,06 M | imagen 224x224 (estándar ImageNet) | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face, librería Meristax |
| timm/convnext_pico_ols.d1_in1k | 9,06 M | imagen 224x224 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face, PyTorch/timm |
| ConvNeXt atto (timm) | ~3,7 M | imagen 224x224 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face, PyTorch/timm |
| ConvNeXt femto (timm) | ~5,2 M | imagen 224x224 | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face, PyTorch/timm |

La comparación relevante es con el propio upstream en PyTorch: mismos pesos y misma licencia, con la diferencia de framework (JAX/Equinox frente a PyTorch) y de formato (safetensors con layout Meristax frente al checkpoint timm). No se dispone de datos de precisión comparada en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k; no genera texto, no responde preguntas y no admite instrucciones.
- Hereda los sesgos del dataset ImageNet-1k y de la receta de entrenamiento de timm, incluidos desequilibrios de clase y sesgos demográficos y culturales en las etiquetas.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- No hay información sobre idiomas ni sobre robustez ante dominios distintos de ImageNet (imágenes médicas, satelitales, industriales).
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los términos pueden cambiar upstream y recomienda consultar la versión vigente; el repositorio incluye LICENSE y NOTICE con la atribución requerida.
- Es una conversión independiente, no una release oficial de los autores de ConvNeXt ni de timm; no implica endorsement.
- La librería Meristax es poco común y el modelo tiene 0 descargas y 0 likes en el momento de la ficha; la madurez del ecosistema y el soporte a largo plazo no están garantizados.
- El modelo procesa un ejemplo no batcheado por llamada; el batching exige `jax.vmap` explícito, lo que añade complejidad frente a frameworks con batching automático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-pico-ols
- Modelo upstream en timm: https://huggingface.co/timm/convnext_pico_ols.d1_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
