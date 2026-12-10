# RhizomeResearch/convnext-femto

## Resumen

convnext-femto es una conversión de los pesos de ConvNeXt en su variante más pequeña (femto) al ecosistema Meristax, una biblioteca de modelos multimodales escrita en JAX y Equinox desarrollada por RhizomeResearch. El modelo original procede de timm (PyTorch Image Models), en concreto de `timm/convnext_femto.d1_in1k`, entrenado sobre ImageNet-1k. Se trata, por tanto, de un clasificador de imágenes puro, no de un modelo generativo ni multimodal, pese a que la biblioteca que lo aloja se describa como multimodal.

ConvNeXt es una red neuronal puramente convolucional que moderniza la arquitectura ConvNet incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, normalización LayerNorm y activación GELU. Con 5.217.784 parámetros, la variante femto es la más ligera de la familia y está pensada para tareas de clasificación de imágenes con requisitos de cómputo muy bajos.

La relevancia de esta ficha es acotada: se trata de una conversión independiente de pesos, con licencia Apache 2.0 heredada del modelo original, orientada a quienes trabajan con JAX/Equinox y quieren reutilizar un clasificador ConvNeXt sin salir de ese stack. No incluye cabecera generativa, no soporta tool calling ni agentes, y su validación se limita a comprobar la equivalencia numérica con la implementación de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño modernizado) |
| Parámetros totales | 5.217.784 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (layout de parámetros JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt en su variante femto, tal como se define en el paper "A ConvNet for the 2020s" (Liu et al., CVPR 2022). Se trata de una red convolucional que adopta el diseño de un Transformer: parches de entrada mediante convolución con stride, bloques con convolución depthwise de 7x7, cuello de botella invertido (expansión 4x), LayerNorm en lugar de BatchNorm y GELU en lugar de ReLU. La variante femto es la de menor profundidad y anchura de la familia.

Los pesos provienen del checkpoint `timm/convnext_femto.d1_in1k`, entrenado sobre ImageNet-1k (1000 clases). No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1k, ni sobre si se aplicaron técnicas de ajuste fino adicionales como RLHF o DPO (no aplicables a un clasificador de imágenes). La conversión a Meristax se realizó desde un archivo de Equimo 2.1.0 y se validó comparando las salidas con la implementación upstream: el error absoluto máximo fue de 1.38e-05 y el error absoluto medio de 3.17e-06, lo que indica una equivalencia numérica muy alta.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales (el backbone ConvNeXt puede reutilizarse para tareas downstream, aunque el repo solo documenta la cabecera de clasificación).
- Ejecución en JAX/Equinox mediante la librería Meristax, con soporte para `jax.vmap` para procesar lotes.
- Carga de pesos con verificación de integridad SHA-256 de cada archivo descargado.
- Conversión de precisión y dispositivo en la carga mediante los argumentos `dtype=` y `device=`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión generativa, audio ni modo thinking.
- Sin capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en producción con recursos mínimos: con 5,2 M de parámetros, el modelo puede desplegarse en dispositivos de borde o CPU para etiquetar imágenes en 1000 categorías de ImageNet, por ejemplo en pipelines de catalogación automática.
- Preprocesamiento en pipelines de visión mayores: usar el backbone como extractor de características congelado para alimentar un clasificador lineal o una cabeza específica de dominio, aprovechando la equivalencia numérica validada con timm.
- Prototipado en JAX: sirve como modelo de referencia para validar implementaciones de ConvNeXt en JAX/Equinox, ya que el autor documenta el error máximo frente a la implementación original (1.38e-05).
- Filtrado rápido de imágenes en sistemas de moderación o curación de datasets: al ser un clasificador ligero, puede descartar o etiquetar imágenes antes de pasarlas a modelos más costosos.
- Docencia e investigación en visión por computador: la variante femto permite reproducir experimentos de ConvNeXt con un coste computacional muy bajo y en un stack JAX.
- Integración en aplicaciones móviles o embebidas con JAX: el tamaño reducido (20,9 MB de pesos) y la posibilidad de cargar en otra precisión con `dtype=` facilitan el despliegue en entornos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de validación de la conversión (error absoluto máximo 1.38e-05 y error absoluto medio 3.17e-06 frente a la implementación upstream), no métricas de precisión sobre ImageNet ni sobre otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,2 M de parámetros, los pesos ocupan aproximadamente 20,9 MB en el checkpoint, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo sin problemas.
- Cabe en GPU consumer: sí, en todas las gamas, dado el reducido tamaño.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes de este tipo. El modelo upstream `timm/convnext_femto.d1_in1k` puede usarse con PyTorch/timm.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-femto (este) | 5.217.784 | no aplica | Clasificación de imágenes (ImageNet-1k) | Apache 2.0 | Hugging Face (RhizomeResearch) |
| timm/convnext_femto.d1_in1k | no disponible en la información | no aplica | Clasificación de imágenes (ImageNet-1k) | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt atto (timm) | no disponible en la información | no aplica | Clasificación de imágenes | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt nano (timm) | no disponible en la información | no aplica | Clasificación de imágenes | Apache 2.0 | Hugging Face (timm) |

La comparación más directa es con el propio checkpoint upstream de timm, del que este repositorio es una conversión. Las variantes atto y nano de ConvNeXt se mencionan en la model card como parte de la familia disponible en timm, pero no se aportan sus recuentos de parámetros ni métricas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni multimodal: no genera texto, no responde a instrucciones y no soporta tool calling ni agentes. Cualquier uso en esos escenarios es inadecuado.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre ImageNet-1k, hereda los sesgos de ese dataset (posibles desequilibrios de clase y representación).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de la distribución de ImageNet-1k.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 heredada del upstream, no la licencia propia de Meristax (MIT y Apache-2.0). El autor advierte de que los términos pueden cambiar upstream y recomienda consultar la versión vigente antes de su uso. Es una conversión independiente, no una release oficial de los autores originales.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería Meristax es poco común; conviene validar el comportamiento en el dominio objetivo antes de desplegarlo. La model card indica que los modelos Meristax toman un ejemplo no batcheado y requieren `jax.vmap` para lotes, lo que afecta al diseño del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-femto
- Modelo upstream en timm: https://huggingface.co/timm/convnext_femto.d1_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia upstream de referencia: https://huggingface.co/timm/convnext_atto.d2_in1k
