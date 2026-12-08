# Xylolabs/Muse-Glimmer-30B-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tensix-BFP4 es una cuantización de los pesos de meta-models/Muse-Glimmer-30B, un modelo multimodal de tipo image-text-to-text de aproximadamente 29.776 millones de parámetros, preparada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base se describe en el paper "Muse Glimmer 30B: An On-Device Agentic Model" (arXiv:2610.24628) como un modelo orientado a agentes que se ejecutan en dispositivo, y esta variante concreta aplica cuantización de bloque en coma flotante (block floating point, BFP) en formatos bfloat4_b y bfloat8_b sobre las capas de atención y MLP.

El interés de esta ficha no está en el modelo original sino en el proceso de compresión y empaquetado para hardware Tensix: Xylolabs publica dos carpetas de pesos (bfp4 y bfp8) con métricas de divergencia KL frente a BF16, scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`), y una integración con tt-metal y TTNN. Es, por tanto, una pieza de infraestructura para quien quiera servir un modelo de 30B multimodal en NPUs de Tenstorrent con huella de memoria reducida, no un modelo nuevo entrenado desde cero.

La relevancia actual es doble: por un lado, demuestra que la cuantización BFP4 con pérdida de calidad controlada (KL media de 0,03407) es viable en un modelo de 30B con visión; por otro, ofrece una alternativa de despliegue fuera del ecosistema NVIDIA, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers 5.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (clase `MuseGlimmerForConditionalGeneration`); detalles internos del bloque no disponibles |
| Parametros totales | 29.776.626.688 (29,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16) y BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | no disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors, con metadatos de cuantización en `quant4.json` y `model.safetensors.index.json`; pensado para TTNN (TILE_LAYOUT) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer multimodal que acepta entradas de imagen y texto y genera texto, según el pipeline declarado `image-text-to-text` y la clase de carga `AutoModelForImageTextToText`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; tampoco especifica innovaciones como decodificación especulativa o atención lineal. Lo que sí se sabe es que el modelo está integrado de forma nativa en transformers 5.x (a partir de 5.22.1) sin código remoto, lo que sugiere una arquitectura estable y bien documentada en la librería.

Esta variante no reentrena el modelo: aplica cuantización de bloque en coma flotante sobre los pesos de atención y MLP, manteniendo el resto en bf16. El proceso lo implementa el repositorio `XylolabsInc/tensix-bfp-gptq`, que empaqueta las matrices en el formato que TTNN espera en memoria (tiles) y verifica la ida y vuelta de los valores empaquetados. La carpeta BFP4 ocupa 19,537 GB empaquetados y la BFP8 32,119 GB; la calidad se mide con divergencia KL sobre 15.880 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y dentro de la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto a partir de prompts multimodales (imagen + texto) mediante `AutoModelForImageTextToText`.
- Procesamiento de imágenes y texto conjuntamente, según el pipeline `image-text-to-text`.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Ejecución en transformers 5.22.1 o superior sin código remoto.
- Despliegue en NPUs Tenstorrent Tensix (Wormhole, Blackhole) a través de tt-metal y TTNN, con soporte de empaquetado en `bfloat4_b` y `bfloat8_b`.
- Capacidades de agente en dispositivo, según el título del paper del modelo base ("An On-Device Agentic Model"); el detalle de tool calling, function calling o razonamiento multi-paso no está especificado en la model card.
- Idiomas: no se declara una lista oficial; la evaluación de calidad cubre inglés y coreano.

## Casos de uso

- Despliegue de un modelo multimodal de 30B en hardware Tenstorrent: la carpeta BFP4 (19,5 GB) permite cargar el modelo en NPUs Wormhole o Blackhole con una huella de memoria muy inferior a la de BF16, usando tt-metal y el demo `models/demos/muse_glimmer_30b/demo/text_demo.py`.
- Inferencia de visión y lenguaje en el borde: el modelo base está planteado como "on-device agentic model", por lo que encaja en escenarios donde la imagen y la consulta se procesan localmente sin depender de la nube.
- Servicio de chat multimodal con plantilla de chat: el ejemplo de la model card muestra cómo aplicar la plantilla y generar respuestas, lo que sirve como base para un endpoint conversacional con imágenes.
- Evaluación de calidad de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y comprobar la fidelidad de los pesos, útil para equipos que evalúan BFP4 frente a BFP8 antes de producción.
- Investigación en compresión para aceleradores: la métrica de KL frente a BF16 (0,03407 en BFP4, 0,00089 en BFP8) permite comparar estrategias de cuantización de bloque en modelos multimodales de 30B.
- Integración en pipelines de transformers: al cargarse con `AutoModelForImageTextToText` y transformers 5.22.1+, se puede incorporar en flujos existentes de Python sin código remoto, útil para prototipado rápido antes de portar a TTNN.
- Benchmarking de hardware alternativo: sirve para medir latencia y throughput de un 30B multimodal en Tensix frente a GPUs, con la salvedad de que la model card no publica cifras de rendimiento.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización (divergencia KL frente a BF16), no benchmarks de tareas como MMLU, HumanEval o GSM8K.

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfloat4_b en atención y MLP) | 19,537 | 0,03407 |
| BFP8 (bfloat8_b en atención y MLP) | 32,119 | 0,00089 |

La KL se calcula sobre 15.880 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: la carpeta BFP4 empaquetada ocupa 19,537 GB y la BFP8 32,119 GB; a ello hay que sumar activaciones y caché KV, cuyo tamaño no se especifica.
- Hardware objetivo: NPUs Tenstorrent Tensix de las familias Wormhole y Blackhole, con tt-metal v0.81.1 y TTNN.
- No se indica compatibilidad con GPU de consumo; el formato está pensado para TTNN (`TILE_LAYOUT`, `DRAM_MEMORY_CONFIG`), no para CUDA.
- Opciones de despliegue: transformers 5.22.1+ con `AutoModelForImageTextToText` (carga en bf16 y `device_map="auto"`), tt-metal con el demo `text_demo.py` y la variable `MESH_DEVICE`, y scripts de empaquetado y verificación del propio repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tensix-BFP4 (este) | 29,78 mil millones | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 160 descargas |
| Muse-Glimmer-30B (base) | 29,78 mil millones | no disponible | BF16, transformers | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-30B-Tensix-BFP8 | 29,78 mil millones | no disponible | BFP8 para Tensix | Apache 2.0 | Misma familia, carpeta `bfp8/` |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros fabricantes; la comparación disponible se limita a variantes del mismo modelo base y a la fidelidad de cuantización.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una cuantización, hereda los del original sin que se hayan caracterizado aquí.
- El riesgo de alucinación del modelo base no se cuantifica en la información disponible.
- La cuantización BFP4 introduce una divergencia KL media de 0,03407 frente a BF16, superior a la de BFP8 (0,00089); para tareas sensibles a la precisión conviene evaluar BFP8 o el modelo base.
- El contexto máximo no se especifica, lo que impide planificar cargas de trabajo con ventanas largas.
- Los idiomas soportados no se declaran formalmente; la única evidencia es la evaluación en inglés y coreano.
- La licencia es Apache 2.0, pero el modelo base incluye un `USAGE_POLICY.md` que debe revisarse antes de uso comercial.
- El despliegue está orientado a NPUs Tenstorrent; no se garantiza funcionamiento en GPU convencional con estos pesos empaquetados.
- El repositorio tiene 160 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.
- La model card menciona dos repositorios anteriores (BFP4 y BFP8 separados) fusionados el 2026-11-27; verificar rutas y nombres de carpeta al integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper del modelo base (arXiv:2610.24628): https://arxiv.org/abs/2610.24628
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Política de uso: USAGE_POLICY.md (en el repositorio de Hugging Face)
