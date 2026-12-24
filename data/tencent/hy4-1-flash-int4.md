# tencent/Hy4.1-flash-INT4

## Resumen

Hy4.1-flash-INT4 es la version cuantizada a 4 bits del modelo multimodal Hy4.1 flash de Tencent, un Mixture-of-Experts (MoE) disenado para cargas de trabajo de texto e imagen con una ventana de contexto de hasta 1M de tokens (1.048.576). El modelo original declara 220.000 millones de parametros totales (155,5B del backbone, 63,5B de parametros Engram, 0,43B del codificador visual y 0,85B del drafter DFly2.1) y solo 12B activos por token (11,3B de texto + 0,43B de vision), lo que busca reducir el coste de inferencia en contextos muy largos.

La version INT4 que aqui se documenta emplea cuantizacion de 4 bits compatible con `compressed-tensors` y presenta un repositorio de 215,4 GB en el Hub, con 91.736.046.125 parametros registrados en los metadatos del Hub. El pipeline declarado es `image-text-to-text` y la libreria es `transformers`. Se publica bajo la licencia propietaria `tencent-hy-license`.

Su relevancia ahora radica en la combinacion de contexto de 1M, arquitectura hibrida de atencion (sparse + sliding-window), enrutamiento LatentMoE y decodificacion especulativa integrada mediante el drafter DFly2.1, orientada explicitamente a tareas de trabajo de conocimiento, desarrollo frontend y uso de ordenador (computer use).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con atencion hibrida (sparse + sliding-window) y MLA |
| Parametros totales | 155,5B (excluyendo Engram, ViT y DFly2.1); 220B declarados en total incluyendo Engram (63,5B), ViT (0,43B) y DFly2.1 (0,85B) |
| Parametros activos | 12B por token (11,3B texto + 0,43B vision) |
| Longitud de contexto | 1M (1.048.576 tokens) |
| Tipos de cuantizacion | INT4 (compatible con `compressed-tensors`) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" propietaria) |
| Formato de pesos | safetensors |

Detalles adicionales del backbone:

| Parametro | Valor |
|---|---|
| Capas del backbone | 42 (1 capa densa + 41 capas MoE) |
| Hidden size | 3.072 |
| Vocabulario | 120.832 |
| Conexiones residuales | iHC (identity Hyper-Connections) con 4 streams |
| Patron de atencion | 2 x Sparse -> 10 x (3 x SWA -> Sparse) |
| Cabezas de atencion | 32 (sparse) / 64 (SWA) |
| MLA q_lora_rank | 1.024 |
| MLA kv_lora_rank | 512 |
| Dimension cabeza QK | 192 + 64 |
| Dimension cabeza V | 256 |
| RoPE base | 10.000.000 (sparse) / 10.000 (SWA) |
| Ventana SWA | 512 tokens causales (511 previos + actual) |
| Seleccion de contexto sparse | hasta 2.048 tokens mediante seleccion a nivel de grupo |
| Expertos enrutados por capa | 512 |
| Expertos compartidos por capa | 1 |
| Expertos activados por token | 16 |
| Dimension latente MoE | 1.536 |
| Tamano intermedio de experto | 1.536 |
| Tamano intermedio FFN densa | 13.824 |
| Ordenes N-gram (Engram) | bigramas y trigramas |
| Capas con Engram | 1, 11, 21, 31 (indices desde 0) |
| Cabezas hash por orden | 8 |
| Vocabulario hash por cabeza | 10,3M |
| Dimension de embedding por orden | 768 (8 cabezas x 96) |
| Tabla de embeddings N-gram | 63,4B parametros |
| Capas del codificador visual | 27 |
| Hidden size del ViT | 1.152 |
| Tamano intermedio del ViT | 4.304 |
| Cabezas de atencion del ViT | 16 |
| Patch de vision | 16 x 16 |
| Base del codificador visual | SigLIP2-So400m-Patch16-Res512 adaptado |
| Posicion de vision | 128 x 128 |
| Fusion de caracteristicas visuales | 2 x 2 |
| Drafter | DFly2.1, 5 capas, 0,85B parametros |

## Arquitectura y entrenamiento

Hy4.1 flash es un transformer MoE con backbone de 42 capas (1 densa y 41 MoE) y 3.072 de dimension oculta. La atencion es hibrida: se intercalan capas de atencion sparse (IndexPool, con seleccion de hasta 2.048 tokens por grupo) y capas de sliding-window attention con ventana causal de 512 tokens, en proporcion 1:3, y ambas usan Multi-head Latent Attention (MLA) con MRoPE intercalado para posiciones multimodales. Respecto a Hy4, el modelo introduce tres cambios principales: atencion hibrida, LatentMoE (los expertos enrutados operan en un espacio latente de 1.536 dimensiones; cada token activa 16 de 512 expertos enrutados mas 1 compartido) y N-gram embedding (Engram), que anade representaciones aprendidas de bigramas y trigramas recuperadas mediante busquedas hash multi-cabeza en las capas 1, 11, 21 y 31.

La parte multimodal combina un codificador visual de 27 capas adaptado de SigLIP2-So400m-Patch16-Res512, conectado al backbone via un proyector MLP, con fusion 2x2 de caracteristicas visuales. El modelo incluye ademas un drafter de 5 capas y 0,85B parametros (DFly2.1) que reutiliza la cache KV y los indices sparse del modelo objetivo para decodificacion especulativa de contexto largo a coste constante.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Tampoco se detalla el proceso de cuantizacion INT4 aplicado en esta variante mas alla de la compatibilidad con `compressed-tensors`.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta texto e imagen de forma nativa y produce texto.
- Ventana de contexto de hasta 1M tokens, con atencion sparse y SWA para gestionar costes en contextos largos.
- Desarrollo frontend: la model card destaca mejoras especificas en esta area respecto a Hy4.
- Computer use: la model card incluye una seccion dedicada a uso de ordenador, aunque no se detallan las interfaces concretas.
- Trabajo de conocimiento cotidiano ("everyday knowledge work") como area de mejora declarada.
- Decodificacion especulativa integrada mediante DFly2.1 (0,85B parametros, 5 capas) con reutilizacion de cache KV e indices sparse.
- Soporte de API compatible con OpenAI segun la documentacion de la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: mencionado indirectamente (evaluacion en "code & agent validation"), sin detalle de APIs.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking, audio u otras modalidades adicionales: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo acepta texto e imagen con contexto de 1M tokens, lo que permite procesar informes, libros tecnicos o expedientes completos con figuras y tablas en una sola pasada sin fragmentar.
- Desarrollo frontend asistido: la model card declara mejoras especificas en desarrollo frontend; puede usarse para generar y revisar interfaz a partir de descripciones y capturas de pantalla, aprovechando la entrada multimodal.
- Automatizacion de computer use: tareas que combinan capturas de pantalla y descripcion textual pueden ejecutarse mediante el pipeline `image-text-to-text`, con el drafter DFly2.1 reduciendo la latencia en contextos largos.
- Extraccion estructurada de informacion de imagenes: clasificacion y transcripcion de formularios, facturas o capturas hacia JSON o texto estructurado, filtrando el resultado con reglas programaticas.
- Despliegue mediante API compatible con OpenAI: la model card documenta un quickstart con API compatible, por lo que encaja como backend en aplicaciones que ya consumen ese formato.
- Razonamiento y generacion de codigo en contextos grandes: la evaluacion interna de "code & agent validation" en bits-per-byte (BPB) indica que el modelo se ha validado en estas tareas, aunque no se publiquen resultados numericos.
- Despliegue en servidores con vLLM o SGLang: la model card documenta frameworks concretos de inferencia, lo que facilita la integracion en pipelines de produccion existentes.

## Benchmarks y rendimiento

La model card incluye una grafica de bits-per-byte (BPB) sobre una validacion interna de codigo y agentes, con la indicacion de que menor es mejor y un eje de parametros activos. Los valores numericos no estan disponibles en la informacion proporcionada.

| Benchmark | Resultado |
|---|---|
| BPB en validacion interna de codigo y agentes | solo grafica, valores no disponibles |
| MMLU / HumanEval / GSM8K u otros publicos | no disponible |

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 215,4 GB y el modelo declara 155,5B parametros de backbone mas 63,5B de Engram; con cuantizacion INT4 los pesos requieren aproximadamente decenas de GB, pero no se proporciona una cifra oficial.
- GPUs recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPUs de consumo: no disponible.
- Opciones de despliegue: vLLM y SGLang estan documentados en la model card; tambien se mencionan Transformers (quickstart) y una API compatible con OpenAI. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFly2.1 se describe como de coste bajo y constante para contexto largo, pero sin cifras.

## Comparativa con modelos similares

Solo se dispone de comparacion interna con el modelo Hy4 anterior, segun los cambios declarados en la model card. No hay datos numericos de modelos alternativos de otros proveedores en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-INT4 (este) | 155,5B backbone + 63,5B Engram + 0,43B ViT + 0,85B DFly2.1 declarados; 220B totales anunciados | 1M | tencent-hy-license | Hugging Face, ModelScope, AtomGit |
| Hy4 (version anterior) | no disponible | no disponible | no disponible | no disponible en esta informacion |
| Hy4.1-flash (precision original) | mismos parametros declarados que la version INT4 | 1M | tencent-hy-license | Hugging Face (`tencent/Hy4.1-flash` segun enlace de la model card), ModelScope, AtomGit |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible |

Cambios declarados frente a Hy4: atencion hibrida (sparse + SWA), LatentMoE y N-gram embedding (Engram).

## Limitaciones y advertencias

- La licencia es propietaria (`tencent-hy-license`), no se trata de una licencia open source de uso libre; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- Los idiomas soportados no estan declarados en la informacion disponible; no hay garantia de calidad fuera del chino e ingles, que son los idiomas de la documentacion.
- No se han publicado resultados numericos de benchmarks; la valoracion de calidad se apoya solo en la grafica de BPB en validacion interna de codigo y agentes.
- El modelo tiene 220B parametros totales anunciados (155,5B de backbone y 63,5B solo en la tabla Engram), lo que implica un repositorio de 215,4 GB y requisitos de memoria altos aun en INT4.
- No se detalla el proceso de cuantizacion INT4 ni la perdida de calidad asociada; las variantes cuantizadas pueden degradar tareas de razonamiento sensibles a la precision.
- El modelo es multimodal: puede parafrasear o transcribir contenido sensible de imagenes, con riesgos de privacidad si se procesan documentos reales.
- Riesgo de alucinacion en contextos de 1M tokens: la atencion sparse selecciona un subconjunto de hasta 2.048 tokens por grupo, lo que puede omitir informacion relevante en documentos muy largos.
- La model card menciona una API compatible con OpenAI, pero no especifica detalles de seguridad, filtros ni politicas de contenido.
- No hay informacion sobre sesgos demograficos o culturales.
- El numero de descargas (2) y likes (0) en Hugging Face es muy bajo en el momento de la consulta; la version se ha publicado hace dos dias (creada el 22 de diciembre de 2026), por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Modelo en version original: https://huggingface.co/tencent/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash-INT4/blob/main/LICENSE
- Resultados de busqueda web: solo se han encontrado paginas generales de Tencent (tencent.com, en.wikipedia.org/wiki/Tencent, fr.wikipedia.org/wiki/Tencent, tencentcloud.com, tencent.com/products/tencent-games), sin relacion tecnica con el modelo.
- Papers, blogs y demos especificos del modelo: no disponible.
