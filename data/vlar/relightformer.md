# vLAR/RelightFormer

## Resumen

RelightFormer es un transformer generativo de tipo feed-forward desarrollado por el grupo vLAR para el relighting de objetos en una o varias vistas. Sustituye los pipelines tradicionales de renderizado inverso, que requieren una optimizacion iterativa mal condicionada, por una unica pasada de inferencia que inyecta la iluminacion objetivo directamente en las caracteristicas espaciales. El modelo se presenta en SIGGRAPH Asia 2026 y se distribuye con pesos en formato safetensors.

La arquitectura deriva de Wan 2.1, un modelo fundacional de video, y se adapta al dominio del relighting mediante un modulo de iluminacion latente que introduce mapas de entorno objetivo a traves de atencion cruzada. El entrenamiento se realiza en dos etapas sobre el conjunto Laval-Objaverse Dataset (LOD), compuesto por 90.545 activos 3D y 39.008 condiciones de iluminacion, lo que permite generalizar a escenas y materiales diversos.

Su relevancia actual reside en que elimina la necesidad de estimar propiedades intrinsecas (albedo, rugosidad, normales) y mantiene consistencia fisica entre multiples vistas, un requisito critico para captura de objetos, sintesis de datos y produccion de contenido 3D. El repositorio ocupa 11,8 GB e incluye dos revisiones de pesos: `main` (RelightFormer) y `post` (RelightFormer-Post, con fine-tuning adicional para mejorar el fotorrealismo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo feed-forward derivado de Wan 2.1, con modulo de iluminacion latente y atencion cruzada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RelightFormer parte del modelo fundacional de video Wan 2.1 y lo adapta al problema del relighting. La innovacion principal es un modulo de iluminacion latente que inyecta mapas de entorno objetivo en las caracteristicas espaciales mediante atencion cruzada, de modo que el modelo procesa simetricamente varias vistas y produce resultados coherentes entre puntos de camara. Al ser feed-forward, evita la optimizacion iterativa del renderizado inverso clasico y no estima explicitamente propiedades intrinsecas como albedo o rugosidad.

El entrenamiento consta de dos etapas. La primera, o entrenamiento principal, se ejecuta sobre el conjunto completo Laval-Objaverse Dataset (LOD), con 90.545 activos 3D y 39.008 condiciones de iluminacion, para aprender priors de relighting multivista. La segunda, o post-entrenamiento, es un fine-tuning adicional que da lugar a la revision `post` (RelightFormer-Post), orientada a mejorar el fotorrealismo y la consistencia. El pipeline se ejecuto con 4 GPU H200. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Relighting de imagenes de objetos en una sola vista y en multiples vistas.
- Inyeccion de iluminacion objetivo mediante mapas de entorno, sin estimacion explicita de propiedades intrinsecas.
- Consistencia multivista: resultados coherentes y fisicamente plausibles entre distintos puntos de camara.
- Generacion feed-forward en una pasada, sin optimizacion iterativa por escena.
- Dos variantes de pesos: `main` (calidad base) y `post` (fotorrealismo mejorado).
- Integracion con la libreria `diffsynth` mediante `RelightFormerPipeline`.
- Soporte de evaluacion multi-GPU y scripts de entrenamiento en el repositorio oficial.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Captura de objetos para comercio electronico: a partir de fotografias de un producto se generan variantes con iluminacion de estudio, exterior o escaparate, manteniendo coherencia entre vistas para catalogos y fichas de producto.
- Sintesis de datos para entrenamiento de modelos de vision: se producen pares imagen-iluminacion diversos sobre activos 3D del dataset LOD, utiles para aumentar la variabilidad de datasets de deteccion o segmentacion.
- Postproduccion en cine y animacion: se reiluminan renders de objetos o props para integrarlos en secuencias con iluminacion de escena distinta, reduciendo el coste de re-renderizado en motor fisico.
- Previsualizacion de iluminacion en diseno industrial: se evaluan rapidamente distintas condiciones de luz sobre un modelo de producto antes de comprometer el render final de alta calidad.
- Realidad aumentada y virtual: se adapta la iluminacion de objetos virtuales a la del entorno capturado, con consistencia entre vistas para experiencias inmersivas.
- Investigacion en vision 3D: se emplea como baseline feed-forward para comparar frente a metodos de renderizado inverso y modelos generativos de una sola imagen, usando los scripts de evaluacion multi-GPU del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 11,8 GB, lo que sugiere un consumo en GPU de al menos ese orden en precision de almacenamiento, sin confirmacion oficial.
- GPU recomendadas: el entrenamiento se ejecuto con 4 GPU H200; para inferencia no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: libreria `diffsynth` mediante `RelightFormerPipeline.from_pretrained`; el repositorio oficial incluye scripts de inferencia y evaluacion multi-GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RelightFormer | no disponible | no disponible | Transformer generativo feed-forward multivista derivado de Wan 2.1 | CC BY-NC-SA 4.0 | Pesos en Hugging Face y codigo en GitHub |
| Metodos de renderizado inverso clasicos | no aplica | no aplica | Optimizacion iterativa por escena | variable | Implementaciones de investigacion |
| Modelos generativos de relighting de una sola imagen | no disponible | no disponible | Generacion por imagen, sin cues multivista | variable | variable |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con alternativas concretas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligacion de compartir derivados bajo la misma licencia.
- No se documentan sesgos especificos, pero al entrenarse sobre LOD (activos derivados de Objaverse) puede heredar sesgos de composicion y materiales de ese corpus.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede producir reflejos, sombras o materiales fisicamente implausibles en escenas fuera de distribucion.
- Idiomas: los metadatos solo declaran ingles; la interfaz textual y la documentacion estan en ese idioma.
- Longitud de contexto y limites de resolucion no especificados; conviene validar el comportamiento en imagenes de alta resolucion y en escenas con muchos objetos.
- Requiere la libreria `diffsynth` y seguir la API del repositorio oficial; no se documenta soporte para vLLM, llama.cpp ni Ollama, al no ser un modelo de texto.
- El uso en produccion exige revisar la clausula no comercial de la licencia y validar la consistencia fisica de los resultados en el dominio concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vLAR/RelightFormer
- Repositorio GitHub: https://github.com/vLAR-group/RelightFormer
- Paper en ACM Digital Library: https://dl.acm.org/doi/10.1145/3829340.3842292
- Dataset Laval-Objaverse: https://huggingface.co/datasets/vLAR/LavalObjaverseDataset
- Instrucciones de renderizado del dataset: https://github.com/vLAR-group/RelightFormer/blob/main/laval-objaverse-dataset/RENDERING_INSTRUCTION.md
- Imagen teaser: https://raw.githubusercontent.com/vLAR-group/RelightFormer/main/demo/teaser.jpg
