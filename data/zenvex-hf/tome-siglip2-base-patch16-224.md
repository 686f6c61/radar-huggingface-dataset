# zenvex-hf/tome-siglip2-base-patch16-224

## Resumen

ToMe-SigLIP2 es un envoltorio experimental del modelo vision-lenguaje SigLIP2 de Google, desarrollado por el usuario zenvex-hf, que incorpora Token Merging (ToMe) sobre el codificador visual. La idea central es reducir el numero de tokens de parche durante la inferencia mediante emparejamiento suave bipartito, lo que disminuye el coste computacional del codificador de vision a cambio de una perdida controlable de detalle espacial. El modelo base es google/siglip2-base-patch16-224, un transformer vision-lenguaje de tipo dual-encoder con patch size 16 y resolucion de entrada de 224x224.

El modelo se publica como un `PreTrainedModel` personalizado de transformers con soporte `auto_map`, lo que permite cargarlo mediante `AutoModel.from_pretrained` con `trust_remote_code=True`. Su pipeline declarado es zero-shot-image-classification, y su uso principal es la extraccion de embeddings imagen-texto y la clasificacion zero-shot con latencia reducida. Cuenta con 375.187.970 parametros totales y un repositorio de 4,5 GB en safetensors.

Es relevante para desarrolladores que necesitan desplegar clasificacion visual zero-shot en entornos con restricciones de latencia o computo, ya que el parametro `r` (tokens fusionados por capa) permite ajustar en tiempo de ejecucion el equilibrio entre velocidad y precision sin reentrenar. La licencia Apache 2.0 facilita su adopcion comercial, aunque la dependencia de codigo remoto y la falta de benchmarks publicados exigen validacion propia antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje dual-encoder (SigLIP2) con Token Merging bipartito sobre el codificador visual |
| Parametros totales | 375.187.970 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; sin contexto textual de largo alcance) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles para los prompts de texto (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/siglip2-base-patch16-224 |
| Resolucion de entrada | 224x224, patch size 16 |
| Pipeline | zero-shot-image-classification |
| Parametro de fusion | `r` (tokens_to_prune_per_layer), ajustable en runtime (p. ej. 0, 4, 6, 8) |
| Requiere codigo remoto | Si (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo envuelve el backbone Siglip2Model de Google dentro de una clase `TomeSiglip2Model` con configuracion propia (`TomeSiglip2Config`). Sobre las embeddings de vision se instala un forward pre-hook que gestiona la conversion de tensores de imagen 4D en parches y la construccion de la forma espacial. Sobre cada capa del codificador visual se instalan forward hooks que aplican `bipartite_soft_matching_merge`, fusionando tokens de parche similares de forma dinamica segun el parametro `r`. Este parametro controla cuantos tokens se eliminan por capa y puede modificarse en tiempo de ejecucion sin recargar el modelo.

No se documentan en la informacion disponible los detalles del entrenamiento original de SigLIP2 (numero de tokens, composicion del dataset, etapas de RLHF/DPO), que corresponden al modelo base de Google. Tampoco se indica que el autor haya realizado fine-tuning adicional: la model card lo describe como un envoltorio (wrapper) sobre el modelo base, por lo que los pesos del codificador y del codificador de texto se heredan de google/siglip2-base-patch16-224. La innovacion tecnica aportada es exclusivamente la integracion de Token Merging en el grafo de transformers con soporte de carga via `auto_map`.

## Capacidades

- Clasificacion de imagenes zero-shot: compara embeddings de imagen y de texto para asignar probabilidades a etiquetas arbitrarias en lenguaje natural.
- Extraccion de embeddings imagen-texto: genera representaciones vectoriales de imagenes y de prompts para busqueda visual, filtrado y recuperacion.
- Control de eficiencia en inferencia: el parametro `r` permite reducir el numero de tokens visuales por capa y ajustar latencia frente a precision.
- Integracion con ecosistema transformers: carga mediante `AutoModel` y `AutoProcessor` con `trust_remote_code=True`.
- Uso en pipelines de vision de baja latencia: adecuado para demos interactivas (Gradio Spaces) y entornos con computo limitado.
- Soporte de prompts de texto en ingles para las etiquetas de clasificacion.
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo thinking.

## Casos de uso

- Clasificacion zero-shot de imagenes en produccion: se define un conjunto de etiquetas en texto y el modelo asigna probabilidades mediante sigmoide sobre `logits_per_image`; util para catalogar imagenes sin entrenar un clasificador especifico.
- Busqueda visual y recuperacion semantica: se extraen embeddings de imagen y de texto y se indexan para busqueda por similitud, aprovechando que `r` puede subirse para acelerar la indexacion masiva.
- Moderacion y filtrado de contenido visual: se clasifican imagenes subidas por usuarios frente a categorias definidas, con umbrales calibrados sobre datos reales; la fusion de tokens reduce coste en flujos de alto volumen.
- Demos interactivas en Gradio Spaces: la carga con `AutoModel` y el ajuste de `r` en runtime permiten ofrecer una demo con latencia baja en hardware modesto.
- Pipelines de vision en el borde o de baja latencia: en entornos donde el detalle espacial fino no es critico, valores de `r` entre 4 y 8 reducen el computo del codificador visual.
- Preetiquetado de datasets de imagenes: se generan etiquetas preliminares zero-shot para revision humana, acelerando la anotacion en proyectos de vision.
- Experimentacion en investigacion sobre eficiencia: sirve como banco de pruebas para medir el impacto de Token Merging en la calidad de embeddings de un modelo SigLIP2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, latencia ni throughput para distintos valores de `r`, y recomienda explicitamente probar varios valores (0, 4, 6, 8) sobre datos representativos para calibrar el equilibrio entre velocidad y precision.

## Requisitos de hardware

- VRAM estimada para inferencia: con 375 millones de parametros en precision FP32, los pesos ocupan aproximadamente 1,5 GB; en FP16/BF16, unos 0,75 GB; a ello se suma la memoria de activaciones, que depende del tamano de lote y de la resolucion de imagen.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM libre para inferencia en precision reducida; una RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes, y el modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se use precision FP16/BF16 y lotes moderados.
- Opciones de despliegue: transformers con `trust_remote_code=True`; al ser un modelo de vision sin generacion autoregresiva, no aplican vLLM, llama.cpp, Ollama ni TGI de forma estandar. Se puede servir con FastAPI o TorchServe envolviendo el modelo, o integrar en Gradio Spaces.
- Latencia y throughput estimados: no disponibles; dependen del valor de `r`, del hardware y del tamano de lote. A mayor `r`, menor coste computacional del codificador visual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToMe-SigLIP2 (este modelo) | 375 M | imagen 224x224, patch 16 | Zero-shot image classification con fusion de tokens | Apache 2.0 | Hugging Face (zenvex-hf) |
| google/siglip2-base-patch16-224 | ~375 M (modelo base) | imagen 224x224, patch 16 | Zero-shot image classification sin fusion de tokens | Apache 2.0 | Hugging Face (google) |
| CLIP ViT-B/16 (OpenAI) | ~150 M (vision) | imagen 224x224, patch 16 | Zero-shot image classification | MIT (pesos) | Hugging Face (openai) |

La comparativa se limita al modelo base y a CLIP por ser las alternativas mas directas en la categoria de clasificacion zero-shot con encoder visual de patch 16. No se dispone de datos de rendimiento comparado para este modelo concreto, por lo que la eleccion entre ToMe-SigLIP2 y su base depende de la tolerancia a la perdida de detalle espacial a cambio de menor latencia.

## Limitaciones y advertencias

- Compromiso de fusion de tokens: valores altos de `r` reducen tokens visuales y coste, pero pueden fusionar detalles finos u objetos pequenos, degradando la precision en tareas que requieren resolucion espacial alta.
- Carga de pesos y patch embedding: la model card advierte de verificar las formas de `vision_model.embeddings.patch_embedding.weight` y de calibrar los umbrales de probabilidad sobre imagenes reales antes de confiar en las puntuaciones sigmoideas en bruto.
- Codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; solo debe cargarse desde repositorios de confianza.
- Idiomas: los prompts de texto estan pensados para ingles; el rendimiento en otros idiomas no esta documentado.
- Uso fuera de alcance: no destinado a decisiones clinicas, medicas o autonomas de alto riesgo sin validacion y calibracion especificas de la tarea.
- Ausencia de benchmarks: no hay metricas publicadas de precision ni latencia, por lo que la validacion sobre datos propios es imprescindible antes de produccion.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar del modelo base de Google conviene revisar las condiciones del modelo original.
- Sin soporte de generacion de texto ni de agentes: es un modelo de embeddings y clasificacion, no un modelo conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenvex-hf/tome-siglip2-base-patch16-224
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Repositorio del autor (referenciado en la model card): https://huggingface.co/zenvex-hf/tome-siglip2-base-patch16-224
