# zenvex-hf/tome-siglip2-base-patch16-224

## Resumen

ToMe-SigLIP2 es un envoltorio experimental del modelo vision-language SigLIP2 de Google, desarrollado por el usuario zenvex-hf, que incorpora Token Merging (ToMe) sobre el codificador visual. La idea central consiste en fusionar dinámicamente parches visuales similares durante la inferencia mediante emparejamiento soft bipartito, reduciendo el número de tokens que procesan las capas del encoder y, con ello, el coste computacional. El modelo mantiene la cabeza de clasificación zero-shot y la extracción de embeddings imagen-texto del SigLIP2 original, por lo que puede usarse tanto para clasificación zero-shot como para búsqueda visual.

La arquitectura subyacente es un transformer vision-language de tipo dual encoder con 375 millones de parámetros, construido sobre google/siglip2-base-patch16-224 (parches de 16x16 píxeles sobre imágenes de 224x224). La innovación aportada por este repositorio no está en los pesos preentrenados, sino en el mecanismo de fusión de tokens configurable mediante el parámetro `r` (tokens a fusionar por capa), que permite ajustar el equilibrio entre latencia y precisión en tiempo de ejecución.

Es relevante ahora porque demuestra una vía práctica de aceleración de modelos de visión sin reentrenamiento, útil en pipelines de baja latencia o despliegues en el borde. No obstante, se trata de un modelo de nicho con 92 descargas, sin benchmarks publicados y con código personalizado que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language dual encoder (SigLIP2) con Token Merging bipartito soft sobre el encoder visual |
| Parametros totales | 375.187.970 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; ventana de texto no especificada) |
| Tipos de cuantizacion | No disponible (pesos safetensors sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | Inglés para los prompts de texto (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado `auto_map`) |

## Arquitectura y entrenamiento

El modelo envuelve el backbone SigLIP2 (`Siglip2Model`) en una clase `PreTrainedModel` personalizada (`TomeSiglip2Model`) registrada mediante `auto_map`, junto con su configuración `TomeSiglip2Config`. Sobre las embeddings visuales se instala un forward pre-hook que gestiona la patchificación de tensores 4D y la construcción de la forma espacial; sobre cada capa del encoder visual se aplican forward hooks que fusionan tokens de parche mediante `bipartite_soft_matching_merge`, con el número de tokens a fusionar por capa controlado por el parámetro `r` (`tokens_to_prune_per_layer`).

No hay información sobre un proceso de entrenamiento adicional: el repositorio es un finetune/envoltorio del modelo base google/siglip2-base-patch16-224, cuyos pesos originales provienen del preentrenamiento de Google (pares imagen-texto a gran escala, detalles no incluidos en la información disponible). No se documenta RLHF, DPO ni composición del dataset. La innovación técnica destacable es exclusivamente la fusión de tokens en inferencia, que reduce el cómputo sin modificar los pesos del backbone.

## Capacidades

- Clasificación de imágenes zero-shot mediante prompts de texto y función sigmoide sobre `logits_per_image`.
- Extracción de embeddings imagen-texto para búsqueda visual, filtrado y similitud semántica.
- Fusión configurable de tokens visuales en tiempo de ejecución mediante el atributo `r` (por ejemplo 0, 4, 6 u 8), que reduce latencia a costa de detalle espacial.
- Integración con `transformers` mediante `AutoModel` y `AutoProcessor` con `trust_remote_code=True`.
- Soporte de prompts de texto en inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni generación de texto libre.

## Casos de uso

- Clasificación zero-shot en producción: etiquetar imágenes con categorías definidas por texto sin reentrenar, ajustando `r` para equilibrar precisión y latencia según el catálogo de clases.
- Búsqueda visual y filtrado semántico: generar embeddings de imagen y texto para recuperar imágenes similares en un motor de búsqueda interno, aprovechando la reducción de tokens para indexar grandes volúmenes.
- Pipelines de baja latencia en el borde: desplegar el modelo en dispositivos con recursos limitados donde la fusión de tokens reduce el coste del encoder visual, aceptando una ligera pérdida de detalle.
- Moderación de contenido asistida: clasificar imágenes en categorías predefinidas con umbrales calibrados sobre las probabilidades sigmoides, revisando previamente la calibración en imágenes reales.
- Demos interactivas en Gradio Spaces: prototipar interfaces de clasificación o búsqueda visual con el parámetro `r` ajustable en vivo para mostrar el compromiso velocidad-precisión.
- Preprocesado en sistemas de visión a mayor escala: usar los embeddings como entrada de un clasificador posterior o de un sistema de recuperación, reduciendo el coste del encoder en la fase de extracción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 375 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,5 GB, y en fp16 alrededor de 0,75 GB, a lo que se suma memoria para activaciones y batch.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabe en GPUs de consumo como RTX 3060/4060/4090 y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en fp16, aunque no hay cifras oficiales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es de generación de texto).
- Latencia y throughput estimados: no disponibles; la reducción de tokens con `r` mayor debería disminuir el coste del encoder, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Token merging | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToMe-SigLIP2 (este) | 375 M | Imágenes 224x224, parches 16x16 | Sí, configurable (`r`) | Apache 2.0 | Hugging Face, código personalizado |
| google/siglip2-base-patch16-224 | ~375 M | Imágenes 224x224, parches 16x16 | No | Apache 2.0 | Hugging Face, transformers estándar |
| SigLIP original (base-patch16-224) | ~203 M | Imágenes 224x224 | No | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La fusión de tokens con `r` alto puede mezclar detalles finos u objetos pequeños, degradando la clasificación en escenas complejas.
- Requiere verificar las formas de `vision_model.embeddings.patch_embedding.weight` y calibrar los umbrales de probabilidad sobre imágenes reales antes de confiar en las puntuaciones sigmoides.
- Necesita `trust_remote_code=True` para cargarse, lo que implica ejecutar código del repositorio; solo debe hacerse desde fuentes de confianza.
- No está pensado para uso clínico, médico ni para decisiones autónomas de alto riesgo sin validación y calibración específicas.
- Los prompts de texto están documentados solo en inglés; el comportamiento multilingüe no está verificado.
- Sin benchmarks publicados ni métricas de latencia oficiales; el rendimiento real debe medirse en el caso de uso concreto.
- Repositorio de nicho (92 descargas, 0 likes) sin mantenimiento documentado; la licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y validación recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenvex-hf/tome-siglip2-base-patch16-224
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
