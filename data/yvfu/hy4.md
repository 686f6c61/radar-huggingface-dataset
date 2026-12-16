# yvfu/Hy4

## Resumen

Hy4 es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el Tencent Hy Team, disenado para comprender texto e imagenes. Su backbone linguistico cuenta con 770.000 millones de parametros totales, de los cuales se activan 49.000 millones por token (mas 1.230 millones provenientes del codificador visual), y ofrece una longitud de contexto de hasta 1.048.576 tokens. La arquitectura combina atencion dispersa Gated DeepSeek Sparse Attention con IndexCache, conexiones residuales iHC y un ViT de 40 capas para resoluciones dinamicas.

El modelo incorpora un drafter DFly2 de 5 capas y 3.300 millones de parametros para decodificacion especulativa de bajo coste, reutilizando la cache KV y los indices dispersos del modelo principal. Su licencia es la Tencent Hy License (no estandar), y los pesos se distribuyen en formato safetensors bajo la libreria transformers. Es relevante ahora porque representa la apuesta de Tencent por modelos MoE de escala frontera con multimodalidad nativa y contexto de un millon de tokens, compitiendo directamente con propuestas como DeepSeek-V4 en tareas de conocimiento, codigo y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion Gated DeepSeek Sparse Attention (Gated DSA) + IndexCache, MLA e iHC |
| Parametros totales | 770B (backbone linguistico, excluyendo ViT, adaptador y DFly2); 774.434.002.142 segun metadatos del Hub |
| Parametros activos | 49B texto + 1,23B vision por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF disponible (repositorio AngelSlim/Hy4-GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (license: other) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El backbone linguistico tiene 78 capas: una capa densa inicial con FFN de tamano intermedio 18.432 y 77 capas MoE. Cada capa MoE contiene 256 expertos enrutados y 1 experto compartido, con tamano intermedio de 2.048 por experto; cada token activa los 8 mejores expertos enrutados mas el compartido. El tamano oculto es de 6.144 y el vocabulario de 120.832 tokens. La atencion emplea Multi-head Latent Attention (MLA) con 64 cabezas, q_lora_rank de 2.048 y kv_lora_rank de 512, junto con un indexador de 32 cabezas y dimension 128 que selecciona los 2.048 tokens mas relevantes por contexto. Las conexiones residuales usan iHC (identity Hyper-Connections) con 4 flujos residuales.

El codificador visual es un ViT de 40 capas, tamano oculto 1.536, intermedio 6.144, 16 cabezas de atencion, parches de 16x16 y embedding posicional de 128x128, con fusion de caracteristicas visuales 2x2 mediante un adaptador que convierte imagenes y fotogramas de video en tokens visuales. El drafter DFly2 de 5 capas y 3.300 millones de parametros permite decodificacion especulativa en contexto largo a coste constante. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento y conocimiento general, con resultados destacados en MMLU y MMLU-Pro en su version base.
- Comprension de video mediante conversion de fotogramas a tokens visuales.
- Capacidades de computer use y vision para interaccion con interfaces.
- Desarrollo frontend y de videojuegos.
- Flujos de trabajo financieros y de oficina.
- Investigacion cientifica e I+D en IA.
- Asistente personal de horizonte largo, apoyado en el contexto de 1M tokens.
- Decodificacion especulativa integrada mediante DFly2.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Computer use y automatizacion de interfaces: el modelo procesa capturas de pantalla como tokens visuales y puede razonar sobre elementos de UI gracias a su ViT de resolucion dinamica y su contexto de 1M tokens.
- Desarrollo frontend y de videojuegos: genera codigo de interfaz y logica de juego a partir de descripciones e imagenes de referencia, aprovechando la ventana de contexto para mantener coherencia en proyectos extensos.
- Analisis de documentos financieros y flujos de oficina: procesa informes con tablas e imagenes junto a texto largo en una sola pasada, sin fragmentar el contexto.
- Asistente personal de horizonte largo: mantiene conversaciones multi-turno con historial extenso y archivos adjuntos gracias a los 1.048.576 tokens de contexto.
- Investigacion cientifica asistida: resume y razona sobre articulos con figuras, ecuaciones y referencias cruzadas dentro de una misma ventana.
- Agentes autonomos multi-paso: la decodificacion especulativa DFly2 reduce la latencia en generaciones largas, adecuada para bucles de planificacion y ejecucion.
- Analisis de video: extrae fotogramas como tokens visuales para describir o resumir contenido audiovisual.

## Benchmarks y rendimiento

Resultados few-shot de la version base (el resto de la tabla no esta disponible en la informacion proporcionada):

| Categoria | Benchmark | Shots | Hy4 Base | Hy4 flash Base | Hy3 preview Base | DeepSeek-V4-flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---:|---:|---:|---:|---:|---:|
| Conocimiento | MMLU | 5 | 91.6 | 88.7 | 87.5 | 89.7 | 91.1 |
| Conocimiento | MMLU-Pro | 5 | 73.9 | 71.1 | 65.8 | 68.6 | 73.4 |
| Conocimiento | MMLU-Redux | 5 | 90.6 | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks de la version instruct, ni de HumanEval, GSM8K u otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 770B parametros totales y 49B activos, la inferencia en precision completa requiere varios cientos de GB, mientras que las versiones GGUF cuantizadas del repositorio AngelSlim/Hy4-GGUF reducen el requisito.
- GPU recomendadas: no disponible; por escala, se orienta a despliegues multi-GPU de clase datacenter (A100, H100 o superiores).
- Cabe en GPU consumer: no disponible; el tamano del modelo (repo de 1.548,9 GB) lo hace inviable en GPUs consumer individuales.
- Opciones de despliegue: vLLM, SGLang, transformers; GGUF disponible para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible; la decodificacion especulativa DFly2 esta disenada para reducir latencia en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | MMLU-Pro (5-shot) | Licencia |
|---|---|---|---|---|---|
| Hy4 Base | 770B totales / 49B activos | 1M | 91.6 | 73.9 | Tencent Hy License |
| Hy4 flash Base | no disponible | no disponible | 88.7 | 71.1 | Tencent Hy License |
| Hy3 preview Base | no disponible | no disponible | 87.5 | 65.8 | no disponible |
| DeepSeek-V4-flash-Base | no disponible | no disponible | 89.7 | 68.6 | no disponible |
| DeepSeek-V4-Pro-Base | no disponible | no disponible | 91.1 | 73.4 | no disponible |

## Limitaciones y advertencias

- La model card incluye una seccion de limitaciones conocidas cuyo contenido no se ha proporcionado; se recomienda consultarla antes de desplegar.
- Riesgo de alucinacion: no disponible de forma explicita, aunque es un riesgo general en modelos de esta escala.
- Idiomas soportados: no disponible; la model card solo ofrece versiones en chino e ingles del README.
- Licencia Tencent Hy License (no estandar): es necesario revisar los terminos de uso comercial en el enlace de licencia antes de produccion.
- El tamano del repositorio (1.548,9 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- El modelo es multimodal y su evaluacion en tareas visuales no esta documentada en la informacion disponible.
- Las etiquetas think no aparecen mencionadas en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/yvfu/Hy4
- Hugging Face (Tencent oficial): https://huggingface.co/tencent/Hy4
- Licencia: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- GGUF: https://huggingface.co/AngelSlim/Hy4-GGUF
- GitHub: https://github.com/Tencent-Hunyuan/Hy4
- Web oficial: https://hy.tencent.ai/research/hy4
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4
- Paper Gated DeepSeek Sparse Attention: https://arxiv.org/abs/2512.02556
- Paper IndexCache: https://arxiv.org/abs/2603.12201
- Articulo iHC: https://zhuanlan.zhihu.com/p/2010852389670908320
