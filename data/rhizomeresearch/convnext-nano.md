# RhizomeResearch/convnext-nano

## Resumen

ConvNeXt-nano es un clasificador de imágenes puramente convolucional, publicado en Hugging Face por RhizomeResearch como una conversión de los pesos originales de ConvNeXt al ecosistema JAX/Equinox a través de la librería Meristax. El modelo subyacente es `timm/convnext_nano.d1h_in1k`, un ConvNeXt de escala "nano" preentrenado en ImageNet-1k y distribuido originalmente por Ross Wightman dentro de PyTorch Image Models. ConvNeXt, presentado por Meta AI en el paper "A ConvNet for the 2020s" (CVPR 2022), moderniza la arquitectura ResNet incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm y activación GELU.

Este repositorio concreto no contiene un modelo nuevo ni un fine-tuning: es una conversión de formato de pesos PyTorch a safetensors con layout de parámetros JAX/Equinox, pensada para que los usuarios de Meristax puedan cargar el clasificador sin depender de PyTorch. Con 15,59 millones de parámetros y un checkpoint de 62,4 MB, es un modelo compacto orientado a clasificación de imágenes en entornos con recursos limitados, donde un transformer de visión resultaría sobredimensionado.

Su relevancia es acotada y práctica: ofrece una ruta de despliegue en JAX para un backbone ConvNeXt estándar, con validación numérica frente a la implementación upstream (error absoluto máximo de 1,97e-05). No es un modelo generativo ni multimodal en el sentido de los LLM, sino un extractor de características y clasificador de 1000 clases de ImageNet.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, estilo "ConvNet for the 2020s") |
| Parametros totales | 15.593.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-nano es una CNN jerárquica de cuatro etapas con ratios de reducción 1:4:8:16 respecto a la resolución de entrada, siguiendo el esquema de ResNet pero sustituyendo los bloques residuales clásicos por bloques tipo transformer: convolución depthwise 7x7, proyección lineal invertida (expansión 4x), GELU y LayerNorm en lugar de BatchNorm. La escala "nano" reduce los canales por etapa respecto a las variantes tiny/small/base, lo que explica sus 15,6 M de parámetros y su bajo coste computacional.

El entrenamiento original corresponde a Meta AI y a timm: preentrenamiento en ImageNet-1k (1000 clases) con el recipe de ConvNeXt (AdamW, mixup/cutmix, RandAugment, label smoothing, EMA). Esta conversión concreta no reentrena ni ajusta los pesos: solo transforma el checkpoint de PyTorch a parámetros JAX/Equinox y lo valida contra la implementación de referencia, con un error absoluto máximo de 1,97e-05 y medio de 4,92e-06. El modelo base declarado es `timm/convnext_nano.d1h_in1k`, revisión `fe9cba6df2f17352639e23ca89e1aa6b37f51462`.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (pipeline `image-classification`).
- Extracción de características visuales jerárquicas para tareas downstream (detección, segmentación, retrieval) mediante el backbone convolucional.
- Inferencia en JAX/Equinox con compilación JIT; admite `vmap` para procesar lotes.
- Carga de pesos con verificación de digest SHA-256 de cada fichero descargado.
- Selección de precisión y dispositivo en carga mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente discriminativo de visión.

## Casos de uso

- Clasificación de imágenes en producción sobre JAX: el modelo puede servir como endpoint de clasificación top-5 para 1000 categorías de ImageNet con un checkpoint de 62,4 MB, adecuado para entornos donde no se quiere arrastrar una dependencia de PyTorch.
- Preprocesado en pipelines de datos: usar el backbone como extractor de embeddings para filtrar, deduplicar o etiquetar grandes volúmenes de imágenes antes de entrenar otros modelos, aprovechando el bajo coste de una CNN nano.
- Destilación y teacher-student: por su tamaño reducido y su fidelidad numérica al modelo original, sirve como alumno en experimentos de destilación o como baseline rápido en investigación de visión con JAX.
- Prototipado en TPU: al estar implementado en Equinox, se puede compilar con `jax.jit` y desplegar en aceleradores TPU o GPU sin cambios de código, útil para experimentos académicos.
- Fine-tuning ligero downstream: inicializar un clasificador de dominio específico (por ejemplo, defectos industriales o especies animales) partiendo de los pesos preentrenados, con un coste de ajuste bajo gracias a los 15,6 M de parámetros.
- Evaluación comparativa de frameworks: validar que una implementación JAX reproduce los resultados de PyTorch en tareas de visión, usando este checkpoint como referencia con error conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la validación numérica de la conversión: error absoluto máximo de 1,97e-05 y error absoluto medio de 4,92e-06 frente a la implementación upstream. No se aportan cifras de accuracy top-1/top-5 en ImageNet para esta conversión concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (15,6 M de parámetros, ~62 MB de pesos); en fp16/bf16, aproximadamente 31 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU moderna; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y TPU v4/v5.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Meristax (JAX/Equinox) como vía nativa; al ser pesos convertidos desde timm, también se puede usar el checkpoint original `timm/convnext_nano.d1h_in1k` con PyTorch, ONNX Runtime o TensorRT si se exporta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/convnext-nano (esta ficha) | 15,6 M | Imagen 224x224 (ImageNet-1k) | Apache 2.0 | Hugging Face, JAX/Equinox |
| timm/convnext_nano.d1h_in1k | 15,6 M | Imagen 224x224 (ImageNet-1k) | Apache 2.0 | Hugging Face, PyTorch |
| timm/convnext_atto.d2_in1k | ~3,7 M | Imagen 224x224 (ImageNet-1k) | Apache 2.0 | Hugging Face, PyTorch |
| timm/convnext_tiny.in12k_ft_in1k | ~28 M | Imagen 224x224 (ImageNet-12k → 1k) | Apache 2.0 | Hugging Face, PyTorch |

La comparativa directa más relevante es con el checkpoint upstream de timm, del que este repositorio es una conversión de formato: misma arquitectura, mismos parámetros y misma licencia, con la diferencia del runtime (JAX frente a PyTorch). Las variantes atto y tiny permiten escalar en tamaño según el presupuesto computacional.

## Limitaciones y advertencias

- Es un clasificador de 1000 clases de ImageNet; no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Las etiquetas de salida están en inglés y limitadas al vocabulario de ImageNet-1k; el rendimiento en dominios fuera de distribución (imágenes médicas, satelitales, industriales) puede degradarse sin fine-tuning.
- Riesgo de sesgo heredado del dataset ImageNet: desequilibrios de representación por clase, cultura y geografía.
- No se documentan métricas de calibración ni de robustez (corrupción, adversariales) para esta conversión.
- La licencia Apache 2.0 se hereda del upstream y puede cambiar; conviene revisar la versión vigente antes de uso comercial. El repositorio incluye LICENSE y NOTICE con la atribución requerida.
- Es una conversión independiente, no un release oficial de Meta AI ni de timm; no implica endorsement de los autores originales.
- El modelo se publicó con fecha futura (2026-12-10) y cero descargas, por lo que no hay evidencia de uso en producción ni reportes de la comunidad.
- La librería Meristax es específica del autor; la integración con otros frameworks requiere exportar los pesos de vuelta a PyTorch/ONNX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-nano
- Modelo upstream en timm: https://huggingface.co/timm/convnext_nano.d1h_in1k
- Paper de ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio oficial de ConvNeXt (Meta AI): https://github.com/facebookresearch/ConvNeXt
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo
