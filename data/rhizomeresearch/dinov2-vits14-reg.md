# RhizomeResearch/dinov2-vits14-reg

## Resumen

`RhizomeResearch/dinov2-vits14-reg` es una conversion a JAX/Equinox de los pesos de `facebook/dinov2-with-registers-small`, el Vision Transformer pequeno de DINOv2 con tokens de registro. DINOv2 es un modelo auto-supervisado desarrollado por Meta AI que aprende representaciones visuales genericas sin etiquetas, entrenado sobre 142 millones de imagenes curadas. El modelo no genera texto ni imagenes: produce embeddings de imagen de proposito general que funcionan congelados para clasificacion, recuperacion, segmentacion y estimacion de profundidad.

La relevancia de esta ficha concreta es de infraestructura, no de rendimiento: el autor (RhizomeResearch) publica los pesos originales en el formato de su libreria Meristax, basada en JAX y Equinox, para que puedan cargarse directamente en ese ecosistema sin pasar por PyTorch. La variante `_reg` incorpora los tokens de registro descritos en *Vision Transformers Need Registers*, que eliminan los artefactos de alta norma en los mapas de caracteristicas.

Arquitectura ViT-S/14 (patch de 14 px), 22.058.112 parametros, licencia Apache 2.0 heredada del modelo original. Es un checkpoint derivado, no una release oficial de Meta, y no incluye cabezas de tarea: solo el tronco de extraccion de caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14) con tokens de registro, auto-supervisado (DINOv2) |
| Parametros totales | 22.058.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de una imagen de 3 x 518 x 518) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada de DINOv2) |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox) |
| Tamano del checkpoint | 88,3 MB |
| Libreria | meristax (JAX + Equinox) |
| Modelo base | facebook/dinov2-with-registers-small |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer pequeno con patch de 14 px (ViT-S/14). DINOv2 se entrena con auto-destilacion auto-supervisada (combinacion de perdidas DINO e iBOT, junto con regularizacion KoLeo y un procedimiento de aumento de resolucion), sin usar etiquetas, sobre un dataset curado de 142 millones de imagenes. El resultado es un extractor de caracteristicas que generaliza bien en regimen congelado, es decir, sin fine-tuning.

La variante con registros anade varios tokens de registro aprendidos que se concatenan a la secuencia de parches. Estos tokens absorben la informacion global que de otro modo se acumula en un pequeno numero de parches y produce artefactos de alta norma en los mapas de atencion, lo que mejora la calidad de las caracteristicas densas para tareas como segmentacion y depth estimation. Esta publicacion concreta no reentrena nada: convierte los pesos de `facebookresearch/dinov2` (via un archivo Equimo 0.2.3 de `poiretclement/equimo`) al layout de parametros de Meristax y los almacena en safetensors, verificando cada fichero descargado contra su digest SHA-256.

## Capacidades

- Extraccion de caracteristicas de imagen de proposito general (embeddings por imagen y por parche).
- Clasificacion con cabezal lineal sobre caracteristicas congeladas.
- Recuperacion de imagenes (image retrieval) por similitud de embeddings.
- Segmentacion densa y estimacion de profundidad a partir de los mapas de parches, con menos artefactos gracias a los tokens de registro.
- Funciona como backbone congelado para tareas downstream sin reentrenamiento.
- Entrada de una sola imagen sin batch; el batching se hace con `jax.vmap`.
- Normalizacion de entrada gestionada por el llamador (no incluida en el checkpoint).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Busqueda visual y recuperacion de imagenes: indexar un catalogo calculando embeddings con el modelo congelado y recuperar por similitud coseno; el tamano de 22 M de parametros permite indexar millones de imagenes con coste bajo.
- Clasificacion de imagenes con pocas etiquetas: entrenar una regresion logistica sobre las caracteristicas extraidas en lugar de fine-tunear un modelo grande, util cuando hay pocos datos anotados.
- Segmentacion semantica y estimacion de profundidad: usar los mapas de caracteristicas por parche como entrada a cabezales ligeros; los tokens de registro reducen los artefactos de alta norma que degradan estas tareas.
- Control de calidad industrial o agricola: deteccion de defectos o estados fenologicos mediante similitud con prototipos, aprovechando que el modelo no requiere entrenamiento especifico.
- Preprocesado en pipelines multimodales: generar embeddings visuales que alimenten un modelo de lenguaje o un sistema de recomendacion, ejecutandose en JAX junto al resto del pipeline.
- Investigacion en representaciones auto-supervisadas: punto de partida reproducible en JAX/Equinox para experimentos de probing o comparativas con la version PyTorch.
- Deduplicacion de datasets de imagenes: calcular embeddings y agrupar imagenes casi identicas antes del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de ImageNet, segmentacion ni retrieval para este checkpoint; los resultados de referencia de DINOv2 ViT-S/14 con registros deben consultarse en el paper original (arXiv:2304.07193 y arXiv:2309.16588).

## Requisitos de hardware

- VRAM estimada: muy baja; el checkpoint ocupa 88,3 MB en float32 y el modelo completo ronda los 88 MB de pesos, por lo que la inferencia cabe en cualquier GPU consumer con varios GB libres (por ejemplo, GTX 1650, RTX 3060 o superiores).
- GPU recomendadas: cualquier GPU con soporte JAX/CUDA; para throughput alto, A100 o H100 con batching via `jax.vmap`. Tambien puede ejecutarse en CPU para volumenes pequenos.
- Cabe en GPU consumer: si, con margen amplio; el cuello de botella es la resolucion de entrada (518 x 518) y el tamano de batch, no los pesos.
- Opciones de despliegue: la libreria Meristax (`meristax.from_pretrained` o el constructor `dinov2_vits14_reg(pretrained=True)`); al ser pesos JAX/Equinox, no se cargan directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje. Para usar los pesos en PyTorch habria que recurrir al modelo original de Meta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Framework | Licencia | Notas |
|---|---|---|---|---|---|
| RhizomeResearch/dinov2-vits14-reg | 22,1 M | 3 x 518 x 518 | JAX/Equinox (Meristax) | Apache 2.0 | Conversion del modelo de Meta con registros |
| facebook/dinov2-with-registers-small | 22,1 M | 3 x 518 x 518 | PyTorch | Apache 2.0 | Modelo upstream oficial |
| facebook/dinov2-small (sin registros) | 22,1 M | 3 x 518 x 518 | PyTorch | Apache 2.0 | Variante previa sin tokens de registro, con artefactos de alta norma |
| CLIP ViT-B/32 | ~88 M | 224 x 224 | PyTorch | MIT (segun release) | Multimodal imagen-texto; embeddings alineados con lenguaje |

La comparacion directa mas util es contra el modelo upstream: mismos pesos y misma licencia, con la diferencia de framework (JAX frente a PyTorch) y de layout de parametros. Frente a CLIP, DINOv2 no ofrece alineamiento texto-imagen, pero suele rendir mejor en tareas puramente visuales con caracteristicas congeladas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni imagenes; solo embeddings.
- No incluye cabezas de tarea; para clasificacion o segmentacion hay que anadir cabezales propios.
- La normalizacion de entrada no esta incluida en el checkpoint y es responsabilidad del llamador; usar la normalizacion incorrecta degrada las caracteristicas.
- Es una conversion independiente, no una release oficial de Meta; no hay endorsement implicito de los autores originales.
- Los sesgos del dataset de entrenamiento (142 M de imagenes curadas) se heredan sin cambios; no se documentan analisis de sesgo especificos en esta ficha.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones downstream dependen de la calidad del cabezal y de los datos de calibracion.
- Licencia Apache 2.0 permite uso comercial, pero los terminos pueden cambiar upstream; conviene verificar la version vigente en el repositorio de DINOv2 antes de desplegar.
- Ecosistema limitado: al estar en JAX/Equinox, no es compatible con las herramientas habituales de inferencia en PyTorch sin conversion.
- Sin datos publicados de benchmarks ni de latencia para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vits14-reg
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-small
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversion): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia upstream: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
