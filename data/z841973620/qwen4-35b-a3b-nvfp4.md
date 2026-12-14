# Z841973620/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de precisión mixta del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una variante "abliterated" (sin censura) de la familia Qwen4. El autor del repositorio, Z841973620, aplica cuantización NVFP4 (FP4 E2M1 con escalas de grupo) a los expertos enrutados y a la tabla de embeddings PLE n-gram, MXFP8 a las proyecciones densas y W4A16 NVFP4 a la torre visual, manteniendo el cabezal MTP en BF16. El resultado es un checkpoint de aproximadamente 33,57 GiB distribuido en 11 fragmentos, pensado para servir el modelo en hardware con memoria limitada sin renunciar a la ventana de contexto de 1M tokens.

El modelo conserva la arquitectura MoE del original (40 capas, 256 expertos por capa, 3B de parámetros activos según el nombre) y añade capacidades multimodales de imagen a texto, además de una tabla PLE (probabilistic lookup embedding) n-gram de 160 millones de filas que actúa como memoria léxica de gran tamaño. La cuantización reduce esa tabla de unos 41 GB en BF16 a unos 11,5 GB, lo que hace viable el despliegue en dispositivos como un DGX Spark o una Jetson AGX Thor.

Es relevante porque demuestra un pipeline de cuantización mixta reproducible con modelopt 0.48.0 y ofrece un formato de pesos compatible con el método de lectura `Qwen4ExpPLENvFp4EmbeddingMethod` de vLLM, lo que permite servirlo con decodificación especulativa MTP y caché KV en NVFP4. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "abliterated" del modelo base implica consideraciones éticas y de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal/híbrida, torre visual y tabla PLE n-gram; cabezal MTP para decodificación especulativa |
| Parametros totales | 35B (según denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (según denominación A3B; no verificado) |
| Longitud de contexto | 1.048.576 tokens (1M, según ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, tabla PLE, fc2 visual W4A16), MXFP8 (proyecciones densas), BF16 (MTP, lm_head, embeddings, routers, norms) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con configuración modelopt (`hf_quant_config.json`), 11 fragmentos, ~33,57 GiB, 94.132 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 40 capas y 256 expertos por capa, con proyecciones gate/up/down por experto (30.720 matrices en total, 92.160 tensores). Incorpora componentes de atención lineal (`linear_attn`), atención estándar (`self_attn`), un módulo `indexer`, expertos compartidos (`shared_expert`) y mecanismos de "hyper-connection". La torre visual procesa imágenes para la tarea image-text-to-text. Destaca la tabla PLE n-gram de la primera capa, con 160.003.584 filas de 128 dimensiones, que funciona como memoria de lookup léxico de gran escala.

El proceso de cuantización es determinista, sin calibración de activaciones ni ajuste por MSE: las escalas globales se calculan como `amax/2688` (compartida entre gate y up, separada para down) y las escalas de bloque como `E4M3(amax/16/(6·g))`. Los pesos usan FP4 E2M1 con grupo de 16, escala de grupo FP8 E4M3 y escala global FP32. Las proyecciones densas (403 módulos, incluyendo 83 de la torre visual) usan MXFP8 W8A8 dinámico con grupo 32, y el fc2 visual usa W4A16 NVFP4 con grupo 16. Se preservan en precisión original 206 reglas de exclusión (lm_head, embed_tokens, routers, hyper-connection, conv1d, norms, patch_embed, pos_embed). No se dispone de información sobre el dataset de entrenamiento original ni sobre procesos de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen a texto (pipeline image-text-to-text) mediante torre visual cuantizada.
- Razonamiento multi-paso y modo de razonamiento (parser `qwen4` en vLLM).
- Tool calling y function calling nativos (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Decodificación especulativa mediante cabezal MTP (3 tokens especulativos en la configuración de ejemplo).
- Memoria léxica extensa vía tabla PLE n-gram de 160M de entradas.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Variante "abliterated"/"uncensored": el modelo base ha sido modificado para eliminar mecanismos de rechazo.

## Casos de uso

- Asistencia conversacional de contexto largo: la ventana de 1M tokens permite mantener conversaciones con documentos extensos o historiales largos sin truncar, adecuado para atención al cliente con base de conocimiento adjunta.
- Procesamiento de documentos multimodal: al aceptar imagen y texto, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos en un mismo flujo.
- Agentes con tool calling: la integración con parsers `qwen4` en vLLM permite construir agentes que invocan funciones externas (APIs, bases de datos) en pipelines multi-paso.
- Despliegue en hardware de borde: con ~33,57 GiB de pesos y cuantización NVFP4, cabe en dispositivos como DGX Spark o Jetson AGX Thor, habilitando inferencia local de un MoE de 35B.
- Generación de código asistida: el modo de razonamiento y el soporte de tool calling permiten integrarlo en asistentes de programación que consultan documentación o ejecutan tests.
- Investigación sobre cuantización: el checkpoint sirve como referencia reproducible de pipeline modelopt con precisión mixta (NVFP4 + MXFP8 + BF16) para estudiar el impacto de la cuantización en MoE.
- Servicio de alto rendimiento con caché KV en NVFP4 y prefix caching, orientado a cargas con prompts repetidos o largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la cuantización de la tabla PLE: error relativo 0,0951 y similitud coseno 0,9955 respecto a la versión BF16.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan ~33,57 GiB; con caché KV en NVFP4 y `gpu-memory-utilization 0.8` se recomienda al menos 48 GB de memoria unificada o VRAM para contexto moderado, y más para aprovechar 1M tokens.
- GPU recomendadas: DGX Spark y Jetson AGX Thor son los objetivos citados por el autor; para servidores, GPUs con soporte FP4 (Blackwell, como B200) o A100/H100 con vLLM 0.32.0-cu130.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (24 GB) por el tamaño de pesos; sería necesario offload o contextos muy reducidos.
- Despliegue: vLLM 0.32.0-cu130-py3.12 con `--trust-remote-code`, decodificación especulativa MTP, `--kv-cache-dtype nvfp4` y `--enable-chunked-prefill`. No se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales / 3B activos (no verificado) | 1M | NVFP4 + MXFP8 + BF16 | Apache 2.0 | Hugging Face, 77 descargas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B / 3B | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Variantes Qwen4-35B-A3B sin cuantizar | 35B / 3B | no disponible | BF16/FP16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es "abliterated"/"uncensored": se han eliminado los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva a FP4 puede amplificar errores en tareas de precisión.
- La cuantización de la tabla PLE introduce un error relativo de 0,0951 (similitud coseno 0,9955), que puede afectar a la fidelidad de recuperación léxica.
- No se especifican idiomas soportados; el rendimiento multilingüe es desconocido.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño real de pesos ni la VRAM a partir de la denominación.
- Requiere `--trust-remote-code` y una versión específica de vLLM (0.32.0-cu130); la compatibilidad con otros frameworks no está documentada.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura conlleva responsabilidad legal y reputacional; conviene auditar las salidas en producción.
- El repositorio tiene muy poca tracción (77 descargas, 0 likes) y fue creado en diciembre de 2026; la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Z841973620/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
