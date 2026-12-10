# RhizomeResearch/convnext-large

## Resumen

ConvNeXt-large es una red neuronal convolucional pura para clasificación de imágenes, publicada originalmente por Meta AI en el paper "A ConvNet for the 2020s" (CVPR 2022). El repositorio `RhizomeResearch/convnext-large` no es la publicación oficial de Meta, sino una conversión independiente de los pesos de `timm/convnext_large.fb_in1k` al formato JAX/Equinox que utiliza Meristax, una librería de modelos multimodales desarrollada por RhizomeResearch.

El modelo resuelve el problema de clasificación de imágenes en ImageNet-1k con una arquitectura que moderniza la CNN clásica incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bottlenecks invertidos, LayerNorm en lugar de BatchNorm y activación GELU. Con 197,7 millones de parámetros, ConvNeXt-large compite con ViT-Large en precisión manteniendo la eficiencia de inferencia característica de las redes convolucionales.

La relevancia de esta ficha concreta reside en su formato: pesos safetensors con layout de parámetros JAX/Equinox, verificados por SHA-256 y con una tolerancia numérica documentada frente a la implementación upstream (error absoluto máximo de 2,88e-06). Es útil para quienes trabajan con el ecosistema JAX y necesitan un backbone convolucional de referencia sin pasar por PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño inspirado en ViT) |
| Parametros totales | 197.767.336 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (heredada del upstream ConvNeXt) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-large es una red convolucional pura organizada en cuatro etapas con ratios de reducción 1:4:8:16:32 y un stem de parcheo 4x4. Cada bloque aplica una convolución depthwise de 7x7 seguida de una proyección pointwise, con un bottleneck invertido de ratio 4, LayerNorm y GELU. La normalización se realiza con LayerNorm en lugar de BatchNorm, y el downsampling entre etapas usa convoluciones 2x2 con stride 2 seguidas de LayerNorm. El modelo incorpora capas de estocasticidad de profundidad durante el entrenamiento y un clasificador final con dropout.

Los pesos provienen de `timm/convnext_large.fb_in1k`, es decir, el modelo preentrenado por Meta en ImageNet-1k (1000 clases) y portado a PyTorch Image Models por Ross Wightman. No se dispone de información sobre el número exacto de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO (no aplica en un modelo de visión). La conversión a Meristax se realizó desde un archivo Equimo 2.1.0 y los resultados se validaron contra la implementación upstream con un error absoluto máximo de 2,88e-06 y error absoluto medio de 4,82e-07, lo que indica una fidelidad numérica alta.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (modelo `fb_in1k`).
- Extracción de características visuales: las activaciones intermedias de las cuatro etapas pueden usarse como backbone para tareas downstream (detección, segmentación, retrieval).
- Inferencia en JAX/Equinox con soporte para `jax.vmap` para procesar lotes de imágenes.
- Carga de pesos con verificación de integridad SHA-256 y posibilidad de cargar directamente en otra precisión o dispositivo mediante `dtype=` y `device=`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un clasificador de imágenes, no un modelo generativo.
- No tiene capacidades multilingües ni de texto.
- No dispone de modo thinking, visión (más allá de la clasificación), audio ni otras modalidades.

## Casos de uso

- Clasificación automática de imágenes en pipelines de catalogación: el modelo asigna una de las 1000 clases de ImageNet a cada imagen, adecuado para etiquetado rápido de grandes volúmenes donde no se requiere una taxonomía personalizada.
- Backbone para transfer learning en JAX: las características de las etapas intermedias sirven para entrenar cabezas específicas (detección de objetos, segmentación semántica) sobre un stack JAX/Equinox sin depender de PyTorch.
- Filtrado y moderación de contenido visual: clasificación de imágenes en categorías genéricas para descartar contenido no deseado en flujos de subida de usuarios.
- Extracción de embeddings visuales para búsqueda por similitud: las representaciones del penúltimo bloque pueden indexarse en un motor vectorial para recuperación de imágenes.
- Validación de pipelines de conversión de modelos: al incluir tolerancias numéricas documentadas frente a la implementación upstream, sirve como referencia para verificar conversiones PyTorch a JAX en entornos de investigación.
- Prototipado en investigación con JAX: al ser un modelo pequeño en disco (0,8 GB) y con una API de carga sencilla, es útil para experimentos de visión en entornos JAX sin gestionar dependencias de PyTorch.
- Benchmark de infraestructura: la inferencia de un ConvNeXt-large es representativa de cargas convolucionales y puede usarse para medir throughput en aceleradores con JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad de la conversión (error absoluto máximo 2,88e-06, medio 4,82e-07) frente a la implementación upstream, no métricas de precisión en ImageNet ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB para los pesos en fp32; con activaciones y lotes pequeños, el consumo típico se sitúa en torno a 1,5-3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 y superiores.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: al estar en JAX/Equinox, el despliegue se realiza mediante la propia librería Meristax; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-large (este repo) | 197,7 M | Imagen 224x224 (típico) | Apache 2.0 | safetensors JAX | Hugging Face, 0 descargas |
| ConvNeXt-large (timm/convnext_large.fb_in1k) | 197,7 M | Imagen 224x224 | Apache 2.0 | PyTorch (safetensors/bin) | Hugging Face, ecosistema timm |
| ViT-Large/16 (google/vit-large-patch16-224) | 307 M | Imagen 224x224 | Apache 2.0 | PyTorch | Hugging Face |
| EfficientNet-B7 (timm) | 66 M | Imagen 600x600 | Apache 2.0 | PyTorch | Hugging Face, ecosistema timm |

La comparación con ViT-Large y EfficientNet-B7 es orientativa por categoría (clasificación de imágenes de gran tamaño); no se dispone de métricas de precisión en esta ficha para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse en ImageNet-1k, el modelo hereda los sesgos de esa taxonomía y de las imágenes de entrenamiento; puede tener un rendimiento desigual en clases subrepresentadas o en dominios visuales alejados de ImageNet.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; solo acepta imágenes. La entrada estándar es 224x224, aunque ConvNeXt admite resoluciones variables.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte de que los términos upstream pueden cambiar y que esta es una conversión independiente, no una release oficial de Meta ni de timm.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado. La librería Meristax es un proyecto de investigación de RhizomeResearch, no un framework ampliamente adoptado.
- La API de Meristax procesa un ejemplo no batcheado; para lotes es necesario usar `jax.vmap`, lo que añade complejidad frente a frameworks con batching nativo.
- No se documentan cuantizaciones (int8, fp16, GGUF) ni soporte para aceleradores distintos de los que JAX soporte en el momento de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-large
- Modelo upstream en timm: https://huggingface.co/timm/convnext_large.fb_in1k
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio oficial ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo
