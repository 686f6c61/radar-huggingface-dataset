# RhizomeResearch/siglip2-vitb32-256

## Resumen

`siglip2-vitb32-256` es una conversión independiente de los pesos del codificador de imagen SigLIP 2 de Google, publicada por RhizomeResearch para su biblioteca Meristax, un framework de modelos multimodales escrito en JAX y Equinox. No es un modelo nuevo: reproduce el checkpoint `google/siglip2-base-patch32-256` en el layout de parámetros de Meristax y lo distribuye en formato safetensors, de modo que pueda cargarse directamente en entornos JAX sin pasar por PyTorch.

SigLIP 2 es la evolución del preentrenamiento imagen-texto con pérdida sigmoide de SigLIP, al que añade preentrenamiento basado en captioning, autodestilación y predicción enmascarada. El resultado son codificadores con mejor comprensión semántica, localización y características densas, además de soporte multilingüe. Este repositorio contiene únicamente el codificador visual de la variante base, con parches de 32x32 y resolución de 256x256 píxeles.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión con 0 descargas y 0 likes en el momento de la consulta, útil para quien ya trabaje con Meristax o quiera los pesos de SigLIP 2 en JAX, pero no un modelo con benchmarks propios ni un release oficial de Google. La licencia Apache 2.0 se hereda del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer), codificador de imagen SigLIP 2 |
| Parametros totales | 87.465.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 256x256 con parches 32x32) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el codificador de imagen no procesa texto; el modelo SigLIP 2 completo es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de tipo ViT-Base con tamaño de parche 32 y resolución de entrada 256x256, correspondiente al codificador de imagen de SigLIP 2. El modelo upstream fue entrenado por Google con la receta de SigLIP 2: pérdida sigmoide para el emparejamiento imagen-texto, complementada con objetivos de captioning, autodestilación y predicción enmascarada, que mejoran las representaciones densas y la localización frente a SigLIP original. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

Esta publicación concreta no entrena nada: convierte los pesos originales al layout de parámetros de Meristax (JAX/Equinox) y los almacena como safetensors. La conversión parte de un archivo Equimo 0.2.3 del repositorio `poiretclement/equimo`, con SHA-256 `d883032e448e0238ab5b0cf3feb327a15c497ba1dc1d967c1570b80cde525bf2`. La carga en Meristax verifica cada archivo descargado contra su digest SHA-256 y construye el modelo sin asignar primero pesos aleatorios.

## Capacidades

- Extracción de características de imagen (image feature extraction), que es el pipeline declarado del repositorio.
- Codificación de imágenes de 256x256 píxeles en representaciones vectoriales de dimensión fija, aptas para búsqueda, recuperación y clasificación.
- Características densas y localización mejoradas respecto a SigLIP 1, según las mejoras descritas en el paper de SigLIP 2.
- Alineación imagen-texto heredada del preentrenamiento upstream, útil para tareas de zero-shot si se empareja con un codificador de texto compatible.
- No incluye el codificador de texto: este repositorio es solo la torre visual.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo generativo de texto.
- No procesa audio ni vídeo de forma nativa.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: el codificador genera embeddings de 256x256 que se indexan en un motor vectorial para búsqueda por similitud; es el uso natural del pipeline `image-feature-extraction`.
- Clasificación de imágenes zero-shot: combinando los embeddings visuales con embeddings de texto de un codificador compatible de SigLIP 2 se pueden etiquetar imágenes sin entrenamiento específico.
- Filtrado y moderación de contenido visual: extracción de características para detectar duplicados, near-duplicates o contenido similar en grandes volúmenes de imágenes.
- Preprocesamiento para pipelines multimodales en JAX: al estar en layout Equinox, se integra sin fricción en stacks de entrenamiento o inferencia escritos en JAX, por ejemplo para congelar el encoder y entrenar una cabeza de clasificación.
- Segmentación y tareas densas: las características densas mejoradas de SigLIP 2 permiten usarlo como backbone en modelos de segmentación o detección que necesiten mapas de características espaciales.
- Prototipado de investigación en visión: al ser un ViT-Base de 87,5 M de parámetros, cabe en GPUs de consumo y permite iterar rápido en experimentos de representación visual.
- Recuperación multimodal en catálogos de producto: indexar imágenes de inventario y recuperar visualmente similares para recomendación o deduplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas propias de esta conversión; los resultados de SigLIP 2 corresponden al paper upstream y no se reproducen aquí para no atribuir cifras a un artefacto de conversión.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 350 MB para los pesos (tamaño del checkpoint según la model card), más activaciones; en la práctica, menos de 1 GB para lotes pequeños.
- En bf16/fp16 los pesos ocupan unos 175 MB, lo que reduce aún más el requisito.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) para lotes grandes.
- También es viable en CPU para inferencia de baja frecuencia, dado el reducido tamaño.
- Despliegue: la vía documentada es la biblioteca Meristax (`meristax.from_pretrained` o el constructor `siglip2_vitb32_256`), con soporte de `dtype=` y `device=` para cargar directamente en otra precisión o en acelerador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / parche | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitb32-256 | 87,5 M | 256 / 32 | safetensors (JAX/Equinox) | Apache 2.0 | Hugging Face, 0 descargas |
| google/siglip2-base-patch32-256 (upstream) | mismo checkpoint | 256 / 32 | safetensors (PyTorch) | Apache 2.0 | Hugging Face, oficial |
| SigLIP 2 base patch16-256 | no disponible en la informacion | 256 / 16 | safetensors | Apache 2.0 | Hugging Face, oficial |
| SigLIP 1 base patch32-256 | no disponible en la informacion | 256 / 32 | safetensors | Apache 2.0 | Hugging Face |

La comparación relevante es contra el modelo upstream: los pesos son los mismos, y la diferencia está en el layout (JAX/Equinox frente a PyTorch) y en la verificación SHA-256 de la carga. Para usuarios de PyTorch no aporta ventaja; para usuarios de JAX evita la conversión manual.

## Limitaciones y advertencias

- Es un artefacto de conversión no oficial: los autores de SigLIP 2 no lo han publicado ni respaldado.
- Solo contiene la torre de imagen; no hay codificador de texto en este repositorio, por lo que no puede usarse por sí solo para tareas imagen-texto completas.
- No es un modelo generativo: no produce texto, código ni respuestas; no admite tool calling ni razonamiento multi-paso.
- La licencia Apache 2.0 se hereda del upstream y puede cambiar; la model card advierte de comprobar la versión vigente antes de su uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni validación independiente de la conversión más allá del chequeo de digest.
- La model card no documenta sesgos, tasas de alucinación ni evaluación de robustez; como codificador visual, los sesgos provienen del dataset de preentrenamiento de SigLIP 2, no caracterizado aquí.
- La fecha de creación indicada (2026-12-10) es futura respecto a la información habitual de estos repositorios; conviene verificar la integridad y procedencia antes de confiar en el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitb32-256
- Modelo upstream: https://huggingface.co/google/siglip2-base-patch32-256
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
- Código de big_vision (Google Research): https://github.com/google-research/big_vision
- Biblioteca Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo de origen de la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia Apache 2.0 referenciada en la model card: https://huggingface.co/google/siglip2-base-patch16-256
