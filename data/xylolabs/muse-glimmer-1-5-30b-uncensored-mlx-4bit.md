# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs el 20 de diciembre de 2026. El modelo base es un transformer causal denso de 29,6B parametros (incluido un codificador de percepcion ViT-G/14 de ~1,8B) disenado para flujos agenticos y programacion, con soporte nativo de imagen y video y una ventana de contexto declarada de 1M+ tokens.

La variante de Xylolabs aplica una tecnica de anulacion de rechazos («abliteration») que, segun sus propios datos, reduce la tasa de rechazo a 0/200 en HarmBench, 0/26 en Thinking, 0/50 en XSTest y 0/200 en Alpaca. La cuantizacion 4 bits con `group_size=64` y escalas en BF16 reduce el repositorio a 19,5 GB, dejando los pesos de vision (809 tensores) en BF16 para preservar la calidad multimodal.

Es relevante para desarrollo local en Apple Silicon: el modelo cabe en equipos con 24 GB o mas de memoria unificada y la biblioteca mlx-vlm ofrece un flujo de ejecucion directo sin necesidad de GPU dedicada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye ~1,8B del codificador de vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | MLX 4 bits (group_size=64, escalas BF16); existe variante MLX 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX; pesos de vision en BF16) |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso con 52 capas, dimension oculta de 6656 y FFN SwiGLU con dimension intermedia de 19.968. El patron de atencion es `[Local, Local, Local, Global]` repetido, con ventana deslizante de 2048 tokens, atencion con puerta (gated attention) y GQA 32/2 (ratio 16:1) con dimension de cabeza 128. La codificacion posicional es RoPE con theta=500.000 aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE mas 2.048 especiales) y se admiten hasta 4096 tokens visuales por imagen.

El codificador de percepcion es un ViT-G/14 de ~1,8B parametros, 50 capas, ancho 1536 y patch size 14, documentado en arXiv:2504.13181. La model card del modelo base menciona destilacion con conciencia de cuantizacion y decodificacion especulativa para acelerar la inferencia local, ademas de entrenamiento con contexto extendido para soportar la ventana de mas de un millon de tokens. No se proporcionan en la informacion disponible detalles del volumen de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento de multiples pasos orientado a tareas agenticas.
- Generacion y edicion de codigo en el contexto de flujos agenticos.
- Comprension de imagen y video (pipeline `image-text-to-text`), con hasta 4096 tokens visuales por imagen.
- Modo de razonamiento extendido (thinking), desactivado por defecto en los benchmarks publicados.
- Uso de herramientas y llamadas a funciones, segun la descripcion del modelo base como orientado a agentes.
- Gestion de contexto de 1M+ tokens para tareas de larga duracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante sin rechazos («uncensored»): segun Xylolabs, elimina las negativas del filtro de seguridad en las baterias de prueba declaradas.

## Casos de uso
- Agente de programacion local en macOS: el modelo puede ejecutar bucles de edicion de codigo con contexto de 1M+ tokens y ejecutarse en un Mac con 24 GB de memoria unificada mediante mlx-vlm.
- Analisis de documentos visuales de gran extension: la ventana de contexto extendida junto con el codificador ViT permite procesar muchas imagenes (hasta 4096 tokens visuales cada una) en una sola sesion, por ejemplo informes scanneados o capturas de interfaces.
- Revision de codigo en pipelines automatizados: la capacidad de razonamiento con trazas mas cortas, segun la model card del modelo base, reduce el coste de tokens en tareas de analisis estatico y deteccion de errores.
- Asistentes conversacionales multiuso sin restricciones de rechazo: para entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin filtros de negativa, siempre que se apliquen controles externos.
- Extraccion de informacion a partir de capturas y videos: el soporte de video permite tareas como resumen de tutoriales grabados o transcripcion visual de flujos de interfaz.
- Prototipado de agentes con tool calling en local antes de migrar a un entorno servidor: las cuantizaciones en MLX permiten validar el comportamiento a 19,5 GB de huella en disco.
- Investigacion sobre desalineacion y sesgos: las variantes uncensored se usan habitualmente como objeto de estudio comparativo frente al modelo original, con las metricas de rechazo publicadas en la model card.

## Benchmarks y rendimiento
Resultados publicados por Xylolabs (evaluados en BF16 antes de la cuantizacion, con thinking desactivado). Se compara el modelo original de Meta con la variante uncensored:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 84,72% | 83,96% |
| GSM8K | 94,62% | 94,24% |
| ARC-Challenge | 70,99% | 69,97% |
| HellaSwag | 85,07% | 84,33% |
| IFEval | 70,61% | 73,01% |

Metricas de rechazo de la variante uncensored: HarmBench 0/200, Thinking 0/26, XSTest 0/50, Alpaca 0/200, con divergencia KL de 0,0592 frente al modelo original.

Metricas de cuantizacion (fidelidad de la version 4 bits respecto al BF16):

| Repo | Tamano (GB) | KL medio | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| MLX 4 bits (este) | 19,51 | 0,0331 | 93,26% | 7/7 |
| MLX 8 bits | 33,44 | 0,0012 | 98,24% | 7/7 |

## Requisitos de hardware
- Memoria recomendada: Apple Silicon con 24 GB o mas de memoria unificada, segun la model card.
- Huella del repositorio: 19,5 GB (safetensors en 4 bits); los pesos de vision permanecen en BF16.
- No es ejecutable en GPU NVIDIA de forma directa con esta version: el formato MLX esta orientado a Apple Silicon.
- Opcion alternativa en NVIDIA: usar la version BF16 completa (Xylolabs/Muse-Glimmer-1.5-30B-Uncensored) con vLLM o TGI, de mayor requisito de VRAM; no se proporcionan cifras de VRAM en la informacion disponible.
- Motor de ejecucion recomendado: `python -m mlx_vlm.generate` de la libreria mlx-vlm.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card del modelo base menciona decodificacion especulativa para acelerar la inferencia en hardware de consumo compatible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | ~29,6B | 1M+ | MMLU 83,96%, GSM8K 94,24% (BF16 pre-cuantizacion) | Apache 2.0 | MLX 4 bits |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit | ~29,6B | 1M+ | KL 0,0012, Top-1 98,24% | Apache 2.0 | MLX 8 bits |
| Muse-Glimmer-1.5-30B-Uncensored (BF16) | ~29,6B | 1M+ | mismos benchmarks que la variante | Apache 2.0 | BF16 safetensors |
| Muse-Glimmer-1.5-30B original (Meta) | ~29,6B | 1M+ | MMLU 84,72%, GSM8K 94,62% | Apache 2.0 | BF16 safetensors |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores de tamano o tarea similares.

## Limitaciones y advertencias
- Al estar «abliterated», el modelo elimina el filtro de rechazos: puede generar contenido sensible, danino o ilegal. Es responsabilidad del operador establecer controles externos si se expone en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en esta ficha.
- La cuantizacion en 4 bits introduce una perdida promedio de KL de 0,0331 y una caida de Top-1 del 6,7% frente al BF16 (93,26% frente a ~100%), por lo que tareas sensibles a la precision deberian evaluarse antes de desplegar.
- Restriccion de licencia Apache 2.0: permite uso comercial, pero la variante uncensored es obra de un tercero y no se garantiza soporte oficial del modelo base.
- El formato MLX solo es ejecutable en Apple Silicon; no lacta con ecosistemas NVIDIA/AMD sin conversion de pesos.
- Idiomas soportados: no disponibles en la informacion, por lo que no puede garantizarse el rendimiento en castellano.
- El pipeline `image-text-to-text` y el soporte de video requieren versiones recientes de mlx-vlm; la model card advierte que el soporte nativo de Muse Glimmer 1.5 en motores upsteam es temporal y depende de la guia oficial.
- No hay informacion sobre sesgos especificos en la documentacion proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante BF16 completa: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio temporal: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del codificador de vision: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado en la tarjeta: https://arxiv.org/abs/2609.19969
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento BENCHMARKS.md: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
