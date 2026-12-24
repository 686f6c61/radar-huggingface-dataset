# yonasuriv/Hy4

## Resumen

Hy4 es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Tencent Hy, disenado para comprension conjunta de texto e imagen (pipeline image-text-to-text). El backbone de lenguaje cuenta con 770B parametros totales, de los cuales se activan 49B por token, distribuidos en 78 capas (una densa y 77 MoE). Incorpora ademas un encoder de vision (ViT) de 1,23B de parametros y un drafter DFly2 de 3,3B para decodificacion especulativa.

El modelo destaca por su ventana de contexto de 1M de tokens (1.048.576) y por una arquitectura de atencion basada en Gated DeepSeek Sparse Attention (Gated DSA) con IndexCache, junto con conexiones residuales iHC (identity Hyper-Connections) con 4 flujos residuales. La publicacion se acompana de los articulos arXiv 2512.02556 (DeepSeek Sparse Attention) y 2603.12201 (IndexCache).

Es relevante ahora por combinar escala de 770B con activacion dispersa de 49B, contexto de un millon de tokens y soporte multimodal texto-imagen, lo que lo posiciona para tareas de agentes de largo horizonte, computer use, desarrollo frontend y flujos de trabajo de oficina y finanzas. La licencia es Tencent Hy License (`tencent-hy-license`), de tipo "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con atencion Gated DeepSeek Sparse Attention (Gated DSA) + IndexCache, MLA e iHC; encoder de vision ViT; drafter DFly2 |
| Parametros totales | 770B (excluyendo ViT, adaptador y DFly2); 774.434.002.142 segun metadatos del Hub |
| Parametros activos | 49B texto + 1,23B vision por token (8 expertos enrutados + 1 compartido por capa) |
| Longitud de contexto | 1M (1.048.576 tokens) |
| Tipos de cuantizacion | GGUF disponible (repo AngelSlim/Hy4-GGUF); otros formatos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License (`tencent-hy-license`, license: other) |
| Formato de pesos | safetensors (library: transformers) |

Detalles adicionales del backbone: 78 capas (1 densa + 77 MoE), hidden size 6.144, vocabulario 120.832, 64 cabezas de atencion, MLA q_lora_rank 2.048, MLA kv_lora_rank 512, indexer con 32 cabezas y dimension 128, seleccion dispersa top-2.048 tokens. Cada capa MoE tiene 256 expertos enrutados y 1 compartido, con tamano intermedio de experto 2.048 y FFN denso intermedio de 18.432. Encoder de vision: 40 capas, hidden size 1.536, intermedio 6.144, 16 cabezas, patch 16x16, posicion 128x128 y fusion de features 2x2.

## Arquitectura y entrenamiento

Hy4 es un transformer MoE multimodal. El backbone de lenguaje tiene 78 capas: la primera usa una FFN densa y las 77 restantes FFN de tipo MoE, cada una con 256 expertos enrutados y 1 experto compartido; cada token activa los top-8 expertos enrutados mas el compartido. La atencion sigue la formulacion Multi-head Latent Attention (MLA) con 64 cabezas y se combina con Gated DeepSeek Sparse Attention (Gated DSA) e IndexCache para reutilizar indices dispersos entre capas, seleccionando mediante un indexer los top-2.048 tokens. Las conexiones residuales emplean iHC (identity Hyper-Connections) con 4 flujos residuales para ampliar el flujo de informacion entre capas.

El componente de vision es un ViT de 40 capas con resolucion dinamica de imagen; un adaptador convierte las features de imagenes y fotogramas de video en tokens visuales que el modelo de lenguaje procesa junto a los tokens de texto. Para decodificacion especulativa se integra DFly2, un drafter paralelo de 5 capas y 3,3B de parametros que reutiliza la cache KV e indices dispersos de Hy4 para decodificacion especulativa de contexto largo con coste constante y bajo.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo instruct/conversacional.
- Comprension de imagen (pipeline image-text-to-text) mediante ViT con resolucion dinamica.
- Procesamiento de fotogramas de video convertidos a tokens visuales por el adaptador.
- Razonamiento multi-paso y comportamiento de agente para tareas de largo horizonte (long-horizon personal assistant).
- Capacidades orientadas a vision y computer use (segun la model card).
- Desarrollo frontend y de videojuegos.
- Flujos de trabajo de finanzas y oficina.
- Investigacion cientifica e I+D en IA.
- Ventana de contexto de 1M de tokens para tareas de contexto largo.
- Decodificacion especulativa de bajo coste mediante el drafter DFly2 integrado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no disponibles en metadatos).
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Computer use y automatizacion visual: el modelo puede interpretar capturas de pantalla y elementos de interfaz gracias a su encoder ViT con resolucion dinamica, y planificar acciones multi-paso en contexto de agente.
- Desarrollo frontend y de videojuegos asistido: Hy4 puede generar y razonar sobre codigo de interfaz y logica de juego combinando entrada de texto e imagen, con contexto de 1M de tokens para mantener en memoria archivos y referencias visuales extensas.
- Flujos de trabajo financieros y de oficina: el modelo procesa documentos, tablas e imagenes (capturas, recibos, graficos) junto a texto instructivo para automatizar tareas de analisis y extraccion en un unico pipeline multimodal.
- Investigacion cientifica e I+D en IA: con contexto de 1M de tokens, puede trabajar sobre articulos largos, figuras y notas tecnicas simultaneamente, ayudando en revision de literatura y analisis de resultados.
- Asistente personal de largo horizonte: la ventana de 1M tokens permite mantener conversaciones y estado de tareas prolongadas, con memoria de contexto extenso y razonamiento multi-paso.
- Analisis de video: los fotogramas se convierten en tokens visuales, por lo que Hy4 puede resumir y responder preguntas sobre videos en tareas de monitorizacion o revision de contenido.
- Comprension de imagenes a escala: el ViT con resolucion dinamica y fusion 2x2 permite analizar documentos escaneados, diagramas y fotografias de alta resolucion para tareas de extraccion y clasificacion.

## Benchmarks y rendimiento

Resultados few-shot de pretrain recogidos en la model card (MMLU, MMLU-Pro y MMLU-Redux, 5 shots, cuanto mayor mejor):

| Benchmark | Hy4 Base | Hy4 flash Base | Hy3 preview Base | DeepSeek-V4-flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|---|
| MMLU† | 91,6 | 88,7 | 87,5 | 89,7 | 91,1 |
| MMLU-Pro† | 73,9 | 71,1 | 65,8 | 68,6 | 73,4 |
| MMLU-Redux† | 90,6 | no disponible | no disponible | no disponible | no disponible |

La model card incluye tambien una grafica de bits-per-byte (BPB) sobre validacion interna de codigo y agentes (menor es mejor) frente a parametros activos, pero los valores numericos no se detallan en la informacion proporcionada.

No se han publicado resultados de benchmarks instructivos (HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 770B parametros totales en precision completa, el peso del modelo supera varios cientos de GB (el repo pesa 1548,9 GB), por lo que la inferencia requiere despliegue multi-GPU o cuantizacion.
- GPU recomendadas: no especificadas. Por tamano, un despliegue en precision completa exige nodos multi-GPU de clase A100/H100; no se detalla configuracion concreta.
- Compatibilidad con GPU de consumo: no disponible; no se indica que quepa en RTX 4090 ni en GPU consumer, aunque existe repo GGUF (AngelSlim/Hy4-GGUF) que permitiria cuantizacion.
- Opciones de despliegue: vLLM y SGLang (secciones documentadas en la model card), transformers (library), GGUF mediante llama.cpp/Ollama. Se menciona DFly2 para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card afirma que DFly2 permite decodificacion especulativa de contexto largo con coste bajo y constante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | MMLU-Pro (5-shot) | Licencia |
|---|---|---|---|---|---|
| Hy4 Base | 770B (49B activos) | 1M | 91,6 | 73,9 | Tencent Hy License |
| Hy4 flash Base | no disponible | no disponible | 88,7 | 71,1 | Tencent Hy License |
| Hy3 preview Base | no disponible | no disponible | 87,5 | 65,8 | Tencent |
| DeepSeek-V4-flash-Base | no disponible | no disponible | 89,7 | 68,6 | no disponible |
| DeepSeek-V4-Pro-Base | no disponible | no disponible | 91,1 | 73,4 | no disponible |

Hy4 aparece como la variante con mayor puntuacion en MMLU y MMLU-Pro frente a las alternativas comparadas en la model card. No se dispone de datos de contexto, licencia o capacidades multimodales de los modelos de comparacion mas alla de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de extraccion visual o razonamiento legal/financiero.
- Limitaciones de contexto o idioma: aunque hay contexto de 1M tokens, la lista de idiomas soportados no esta disponible; no se garantiza cobertura multilingue.
- Restricciones de licencia: licencia Tencent Hy License (`tencent-hy-license`, license: other), con terminos especificos en el enlace de licencia; el uso comercial puede estar sujeto a condiciones (no detalladas en la informacion disponible).
- Tamano de despliegue: 770B parametros y repo de 1548,9 GB implican requisitos de infraestructura muy altos; sin cuantizacion no es viable en hardware de consumo.
- Advertencia sobre la ficha del Hub: el repo listado es `yonasuriv/Hy4` (0 descargas, 0 likes), mientras que la model card referencia el repositorio oficial `tencent/Hy4`; para produccion debe verificarse la fuente oficial y los pesos reales.
- No se dispone de informacion sobre tool calling ni sobre modo thinking, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face (repo de la ficha): https://huggingface.co/yonasuriv/Hy4
- Hugging Face (repo oficial referenciado): https://huggingface.co/tencent/Hy4
- Licencia: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- Model card en chino: https://huggingface.co/tencent/Hy4/blob/main/README_CN.md
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4
- Web oficial: https://hy.tencent.ai/research/hy4
- GitHub: https://github.com/Tencent-Hunyuan/Hy4
- GGUF: https://huggingface.co/AngelSlim/Hy4-GGUF
- Paper Gated DSA: https://arxiv.org/abs/2512.02556
- Paper IndexCache: https://arxiv.org/abs/2603.12201
- Articulo iHC: https://zhuanlan.zhihu.com/p/2010852389670908320
