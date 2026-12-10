# RhizomeResearch/convnext-nano-r384-in12k-ft-in1k

## Resumen

`convnext-nano-r384-in12k-ft-in1k` es una conversión a JAX/Equinox de los pesos ConvNeXt-Nano publicados originalmente por timm (`timm/convnext_nano.r384_in12k_ft_in1k`). Lo publica RhizomeResearch dentro del ecosistema Meristax, una librería de modelos multimodales escrita en JAX con Equinox. No se trata de un modelo nuevo: es una reempaquetado de pesos ya entrenados, orientado a que la comunidad JAX pueda usar arquitecturas de visión consolidadas sin depender de PyTorch.

ConvNeXt es una red puramente convolucional modernizada con decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU). El modelo nano es la variante más pequeña de la familia y aquí se ofrece con resolución de entrada de 384 píxeles, preentrenado en ImageNet-12k y afinado en ImageNet-1k.

El interés práctico es doble: por un lado, ofrece un clasificador de imágenes ligero (15,6 millones de parámetros, 62,4 MB de pesos) con licencia Apache 2.0; por otro, valida el pipeline de conversión de Meristax, con una discrepancia máxima frente a la implementación original de 3,48e-05 en error absoluto máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura modernizada, variante nano) |
| Parametros totales | 15.593.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt es una red convolucional que adopta el "macro diseño" de los Transformers: parches de entrada tipo stem con convolución no solapada de 4x4, cuatro etapas con proporciones 3:3:9:3 de bloques, y bloques con convolución depthwise de 7x7, expansión invertida (ratio 4), LayerNorm y GELU. La variante nano tiene anchos de canal 80/160/320/640 y resolución de entrenamiento de 384x384 píxeles.

Los pesos originales provienen de timm: preentrenamiento en ImageNet-12k (aproximadamente 12.000 clases) y posterior fine-tuning en ImageNet-1k (1.000 clases). No se documentan en esta ficha detalles sobre número exacto de tokens/imágenes, composición del dataset ni uso de RLHF (no aplica a clasificación). La innovación relevante aquí no está en el modelo sino en la conversión: los pesos se migraron al layout de parámetros de JAX/Equinox y se validaron contra la implementación upstream, con un error absoluto máximo de 3,48e-05 y error absoluto medio de 7,49e-06.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (backbone convolucional reutilizable para tareas downstream).
- Inferencia en JAX puro, compatible con `jax.vmap` para procesar lotes.
- Carga de pesos con verificación de integridad mediante SHA-256.
- Soporte de `dtype=` y `device=` para cargar en otra precisión o en acelerador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de visión-lenguaje: es un clasificador puro.

## Casos de uso

- Clasificación de imágenes en producción con stack JAX: el modelo se carga con `meristax.from_pretrained` y se aplica sobre lotes con `jax.vmap`, integrándose en pipelines ya escritos en JAX sin introducir una dependencia de PyTorch.
- Etiquetado automático de datasets de imágenes: con 1.000 clases de ImageNet, sirve para preetiquetar grandes volúmenes y reducir la anotación manual en tareas de visión general.
- Extracción de embeddings visuales: el backbone ConvNeXt-Nano puede usarse como extractor de características para búsqueda por similitud o clustering de imágenes.
- Prototipado rápido en investigación: su tamaño reducido (62,4 MB) permite iterar en local y validar hipótesis antes de escalar a modelos mayores.
- Filtrado de contenido en aplicaciones web: clasificación ligera de imágenes subidas por usuarios para detección de categorías no permitidas (con las limitaciones de las clases de ImageNet).
- Baseline en benchmarks de visión: referencia reproducible para comparar nuevos modelos o técnicas de aumento de datos dentro del ecosistema JAX.
- Despliegue en entornos con JAX/XLA ya configurados (TPU, GPU): aprovecha la compilación de XLA para inferencia por lotes con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de la conversión: error absoluto máximo de 3,48e-05 y error absoluto medio de 7,49e-06 frente a la implementación upstream.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los pesos (62,4 MB) más activaciones; holgado en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con soporte JAX/XLA (A100, H100, RTX 4090, RTX 3090, T4). También viable en CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Meristax (JAX/Equinox), JAX con XLA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Preentrenamiento | Licencia | Framework |
|---|---|---|---|---|---|
| convnext-nano-r384-in12k-ft-in1k (este) | 15,6 M | 384 | IN-12k + FT IN-1k | Apache 2.0 | JAX/Equinox |
| timm/convnext_nano.r384_in12k_ft_in1k | 15,6 M | 384 | IN-12k + FT IN-1k | Apache 2.0 | PyTorch |
| ConvNeXt-atto (timm) | ~3,7 M | 224 | IN-1k | Apache 2.0 | PyTorch |
| ConvNeXt-femto (timm) | ~5,2 M | 224 | IN-1k | Apache 2.0 | PyTorch |

La comparativa directa más relevante es con el modelo upstream de timm: son los mismos pesos, solo cambia el framework y el layout de parámetros. Frente a las variantes atto y femto, este modelo es más grande y opera a mayor resolución, lo que suele traducirse en mejor precisión a costa de más cómputo, aunque no se dispone de cifras de accuracy en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet; no genera texto ni responde preguntas.
- No se documentan sesgos específicos, pero hereda los del dataset ImageNet-12k/1k (desequilibrios de clase, sesgos culturales y geográficos en las imágenes).
- Riesgo de error en clases fuera de la distribución de ImageNet; no es un detector de objetos ni un modelo de segmentación.
- Licencia Apache 2.0, pero la model card advierte de que los términos pueden cambiar upstream y recomienda consultar la versión vigente antes de uso comercial.
- Es una conversión independiente, no una release oficial de los autores originales; no implica endorsement.
- No se ofrecen variantes cuantizadas ni formatos GGUF/ONNX en esta release.
- La librería Meristax procesa ejemplos no batcheados por defecto; hay que usar `jax.vmap` explícitamente para lotes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-nano-r384-in12k-ft-in1k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_nano.r384_in12k_ft_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt (A ConvNet for the 2020s): https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo
