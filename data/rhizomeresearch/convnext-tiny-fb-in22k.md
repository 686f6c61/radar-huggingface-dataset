# RhizomeResearch/convnext-tiny-fb-in22k

## Resumen

ConvNeXt-tiny fb_in22k es un clasificador de imágenes puramente convolucional, originalmente desarrollado por Meta AI Research (Liu et al., 2022) y publicado en CVPR bajo el título "A ConvNet for the 2020s". Este repositorio concreto es una conversión independiente realizada por RhizomeResearch para Meristax, una librería de modelos multimodales escrita en JAX/Equinox. El modelo parte de los pesos de `timm/convnext_tiny.fb_in22k`, es decir, la variante "tiny" preentrenada en ImageNet-22k, y se distribuye en formato safetensors con el layout de parámetros de Equinox.

La relevancia de este artefacto no está en la arquitectura en sí (ConvNeXt es bien conocida desde 2022), sino en que permite ejecutar un backbone convolucional moderno dentro del ecosistema JAX sin pasar por PyTorch. Para equipos que ya trabajan con JAX, Equinox o Flax, esto elimina la fricción de mantener dos stacks de deep learning y facilita el despliegue de clasificadores de imagen en aceleradores TPU o GPU con `jax.jit` y `jax.vmap`.

El modelo tiene 44.615.857 parámetros (unos 44,6 M), un checkpoint de 178,5 MB y una licencia Apache 2.0 heredada del modelo original. La conversión ha sido validada numéricamente contra la implementación upstream con un error absoluto máximo de 4,35e-06, lo que indica una fidelidad prácticamente exacta respecto a los pesos de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño modernizado tipo ViT) |
| Parametros totales | 44.615.857 (44,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (safetensors en precisión nativa; admite `dtype=` al cargar) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional que adopta decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bottlenecks invertidos, normalización LayerNorm en lugar de BatchNorm, activación GELU y una proporción de canales por stage de 3:1:9:27. La variante "tiny" tiene cuatro stages con anchuras 96, 192, 384 y 768, y un total de 44,6 M de parámetros. La resolución de entrenamiento típica es 224x224.

Los pesos de este repositorio provienen del preentrenamiento en ImageNet-22k (aproximadamente 14,2 M de imágenes y 21.841 clases) seguido de un ajuste fino en ImageNet-1k (1.000 clases), según la convención de nomenclatura de timm `fb_in22k`. No se dispone en la información proporcionada de detalles sobre el número exacto de épocas, composición del dataset más allá de ImageNet, ni sobre el uso de técnicas de aumento de datos específicas. La conversión a JAX/Equinox se realizó desde un archivo Equimo 2.1.0 y se validó comparando las salidas con la implementación upstream (error absoluto máximo 4,35e-06, error medio 7,67e-07).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (cabeza ajustada).
- Extracción de características visuales: el backbone puede usarse como encoder para tareas downstream (detección, segmentación, recuperación).
- Inferencia en JAX con `jax.jit` y batching mediante `jax.vmap` (el modelo acepta un ejemplo no batcheado por llamada).
- Carga directa en otra precisión o dispositivo mediante los argumentos `dtype=` y `device=` de la API de Meristax.
- Verificación de integridad SHA-256 de cada archivo descargado durante la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de texto, audio o vídeo.

## Casos de uso

- Clasificación de imágenes en producción con JAX: el modelo puede integrarse en pipelines existentes de JAX/Equinox para etiquetar imágenes en 1.000 categorías, aprovechando `jax.jit` para reducir la latencia de inferencia en GPU o TPU.
- Extracción de embeddings visuales para búsqueda por similitud: usando la penúltima capa como feature extractor, se pueden generar vectores de 768 dimensiones para construir índices vectoriales de recuperación de imágenes.
- Preentrenamiento de tareas downstream: el backbone ConvNeXt-tiny sirve como inicialización para fine-tuning en dominios específicos (medicina, satélite, industria) cuando se dispone de datasets pequeños y se quiere partir de pesos ImageNet-22k.
- Clasificación en dispositivos con recursos limitados: con 44,6 M de parámetros y 178,5 MB en safetensors, cabe en GPUs de consumo y en entornos edge con JAX, lo que permite desplegar clasificadores en hardware modesto.
- Investigación en visión con JAX: sirve como baseline reproducible para comparar arquitecturas convolucionales frente a transformers dentro del ecosistema JAX, sin necesidad de recurrir a PyTorch.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías genéricas como paso previo a filtros más específicos, aprovechando la baja latencia de un modelo tiny.
- Etiquetado automático de datasets: generación de etiquetas ImageNet-1k para grandes volúmenes de imágenes no etiquetadas, como fase de preprocesamiento antes de un etiquetado humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la conversión (error absoluto máximo 4,35e-06 y error medio 7,67e-07 frente a la implementación upstream), no métricas de precisión en ImageNet ni en otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (44,6 M de parámetros ≈ 178 MB de pesos más activaciones); en fp16/bf16 se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU moderna sirve; para throughput alto, A100, H100 o L4; para desarrollo, RTX 4090, RTX 3090 o RTX 4060 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: la API nativa de Meristax sobre JAX/Equinox; también es posible exportar los pesos a otros formatos, aunque no se documenta en la información disponible. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-tiny fb_in22k (este) | 44,6 M | imagen 224x224 | ImageNet-22k + 1k | Apache 2.0 | Hugging Face (Meristax) |
| ConvNeXt-tiny fb_in1k | 44,6 M | imagen 224x224 | ImageNet-1k | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt-atto | ~3,7 M | imagen 224x224 | ImageNet-1k/12k | Apache 2.0 | Hugging Face (timm) |
| ResNet-50 | 25,6 M | imagen 224x224 | ImageNet-1k | BSD-3 | Amplia |

La comparación con ResNet-50 es la más habitual en la literatura: ConvNeXt-tiny supera a ResNet-50 en precisión top-1 según el paper original, a costa de más parámetros. Frente a ConvNeXt-tiny fb_in1k, la variante fb_in22k suele ofrecer mejor precisión gracias al preentrenamiento en un dataset mayor. No se dispone de datos de benchmarks en la información proporcionada para cuantificar estas diferencias.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado en ImageNet, hereda los sesgos de ese dataset (representación desigual de clases, sesgos geográficos y culturales). No se documentan análisis específicos de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene ventana de contexto. Las etiquetas de idioma no aplican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte de que los términos pueden cambiar upstream y que es una conversión independiente sin aval de los autores originales. Se debe conservar el archivo NOTICE con la atribución.
- Caveats para producción: el modelo acepta un ejemplo no batcheado por llamada (requiere `jax.vmap` para lotes); la librería Meristax no es tan madura como timm o torchvision; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción; la fecha de creación (2026-12-10) es futura respecto a la redacción habitual, lo que conviene verificar.
- No se documentan limitaciones específicas de resolución de entrada ni de dominio (imágenes médicas, satelitales, etc.).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-tiny-fb-in22k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_tiny.fb_in22k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio oficial de ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo
