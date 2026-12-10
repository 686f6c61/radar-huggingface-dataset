# RhizomeResearch/convnext-small-in12k-ft-in1k-384

## Resumen

`convnext-small-in12k-ft-in1k-384` es una conversión a JAX/Equinox, publicada por RhizomeResearch, de los pesos ConvNeXt-Small de timm preentrenados en ImageNet-12k y afinados en ImageNet-1k a resolución 384x384. No es un modelo de lenguaje: es un clasificador de imágenes puro y duro, pensado para integrarse en el ecosistema Meristax, una librería de modelos multimodales escrita en JAX con Equinox. El modelo original lo desarrolló Meta AI (Liu et al., 2022) y la versión de referencia la mantiene Ross Wightman en `timm/convnext_small.in12k_ft_in1k_384`.

ConvNeXt moderniza la red convolucional clásica incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm en lugar de BatchNorm y activación GELU. El resultado es una CNN competitiva con ViT en clasificación de imágenes sin necesidad de mecanismos de atención. Esta variante "small" tiene 50,2 millones de parámetros, opera a 384x384 píxeles y clasifica en las 1000 clases de ImageNet-1k.

La relevancia de esta ficha no está en el modelo en sí (que es un estándar de la visión por computador desde 2022), sino en el formato: pesos convertidos a safetensors con layout de parámetros de Equinox, verificados criptográficamente y comparados numéricamente contra la implementación original con un error absoluto máximo de 5,84e-06. Es material útil para quien quiera ejecutar ConvNeXt en JAX sin pasar por PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN con diseño modernizado tipo ViT) |
| Parametros totales | 50.223.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 384x384 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin etiquetas de texto) |
| Licencia | Apache 2.0 (heredada de ConvNeXt/timm) |
| Formato de pesos | safetensors (layout JAX/Equinox); tamaño del checkpoint 200,9 MB |

## Arquitectura y entrenamiento

ConvNeXt-Small es una red convolucional pura organizada en cuatro etapas con proporciones de canales 96/192/384/768 y profundidades 3/3/27/3. Cada bloque sigue el patrón de un transformer: convolución depthwise 7x7, LayerNorm, proyección lineal de expansión (factor 4), GELU y proyección de vuelta, con conexión residual. La etapa inicial usa un parcheo tipo "stem" con convolución 4x4 y stride 4. No hay atención en ninguna capa; toda la mezcla espacial es convolucional.

El entrenamiento original de Meta (paper "A ConvNet for the 2020s", CVPR 2022) usó ImageNet-22k como preentrenamiento y luego afinó en ImageNet-1k. Esta variante concreta de timm se preentrenó en ImageNet-12k (un subconjunto de 12k clases de ImageNet-22k) y se afinó en ImageNet-1k a 384x384 con recorte central. No se detalla en la información disponible el número exacto de tokens, composición del dataset ni si hubo RLHF/DPO (no aplica en clasificación). La conversión a Meristax preserva los pesos y verifica la equivalencia numérica contra la implementación de referencia de timm.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales (el backbone ConvNeXt es reutilizable como encoder en tareas downstream).
- Entrada de una sola imagen sin batch; el batching se hace con `jax.vmap` según la model card.
- Compatible con `dtype=` y `device=` para cargar los pesos en otra precisión o en acelerador.
- Verificación de integridad SHA-256 de cada archivo descargado al cargar.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni audio.
- Capacidades multilingües: no aplica.
- No tiene modo "thinking" ni etiquetas think (es un clasificador, no un modelo generativo).

## Casos de uso

- Moderación de contenido visual: clasificar imágenes subidas por usuarios en categorías ImageNet para filtrar contenido no deseado antes de revisión humana, aprovechando la resolución 384x384 que captura más detalle que variantes a 224.
- Etiquetado automático de fotos en un gestor de activos digitales: usar las 1000 clases como taxonomía base para preetiquetar bibliotecas de imágenes y acelerar el trabajo de curaduría.
- Preprocesamiento en pipelines de visión: emplear el backbone ConvNeXt-Small como extractor de features congelado para alimentar clasificadores lineales o detectores en tareas específicas de dominio.
- Control de calidad industrial: clasificar imágenes de producto en líneas de fabricación para detectar categorías erróneas o piezas fuera de especificación, con inferencia en JAX sobre aceleradores.
- Investigación en JAX: servir como baseline reproducible de ConvNeXt en Equinox para comparar contra ViT o híbridos sin salir del ecosistema JAX.
- Filtrado previo en datasets de entrenamiento: clasificar grandes volúmenes de imágenes para equilibrar clases o eliminar ruido antes de entrenar otros modelos.
- Demo educativa de conversión de pesos: ejemplo práctico de cómo portar un modelo de timm a JAX/Equinox con verificación numérica estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la comparación numérica de la conversión: error absoluto máximo de 5,84e-06 y error absoluto medio de 1,26e-06 frente a la implementación upstream. No se incluyen métricas de precisión (top-1, top-5) en ImageNet ni latencias.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 200,9 MB en safetensors; en fp32 ocupa unos 201 MB de pesos, más activaciones. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte JAX/CUDA (RTX 3060 en adelante, A100, H100). Para una sola imagen la diferencia entre gamas es pequeña; el cuello de botella es el tamaño de la imagen (384x384).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM (RTX 3050, 4060, etc.).
- Opciones de despliegue: JAX con Equinox a través de la librería Meristax; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| convnext-small-in12k-ft-in1k-384 (esta ficha) | 50,2 M | 384x384 | Apache 2.0 | JAX/Equinox (Meristax) |
| timm/convnext_small.in12k_ft_in1k_384 | 50,2 M | 384x384 | Apache 2.0 | PyTorch (timm) |
| timm/convnext_small.in12k_ft_in1k | 50,2 M | 224x224 | Apache 2.0 | PyTorch (timm) |
| timm/convnext_tiny.in12k_ft_in1k_384 | 28,6 M | 384x384 | Apache 2.0 | PyTorch (timm) |

La comparación con modelos de lenguaje no aplica. Frente a las alternativas de visión, la diferencia clave es el runtime: esta versión es la única en JAX/Equinox; las demás son PyTorch. En precisión y parámetros es idéntica a la versión de timm de la que deriva.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases de ImageNet-1k; no genera texto ni responde preguntas.
- Puede heredar sesgos del dataset ImageNet-1k (representación desigual de clases, etiquetas ruidosas).
- Riesgo de clasificación errónea fuera de distribución: imágenes de dominios muy distintos a ImageNet (médicas, satelitales, industriales) pueden dar predicciones poco fiables.
- No hay información sobre rendimiento en idiomas o culturas específicas porque no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte que los términos pueden cambiar upstream y que esta es una conversión independiente, no una release oficial de Meta ni de timm.
- El formato JAX/Equinox limita la portabilidad: no se puede cargar directamente en PyTorch, ONNX ni TensorFlow sin conversión adicional.
- Solo acepta una imagen sin batch; requiere `jax.vmap` para lotes, lo que añade complejidad frente a un `model(batch)` convencional.
- No hay variantes cuantizadas publicadas (GGUF, int8, etc.), así que el despliegue en CPU o edge requiere cuantización manual.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-small-in12k-ft-in1k-384
- Modelo upstream en timm: https://huggingface.co/timm/convnext_small.in12k_ft_in1k_384
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
