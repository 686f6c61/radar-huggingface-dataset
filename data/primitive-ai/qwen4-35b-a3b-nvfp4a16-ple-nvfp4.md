# primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4 es una cuantizacion de Qwen4-35B-A3B, el modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La variante la publica primitive-ai, un tercero independiente, y aplica cuantizacion NVFP4 a los pesos de los expertos enrutados y a la tabla de embeddings n-gram, manteniendo el resto de componentes en BF16. El objetivo es reducir el peso del modelo de 113,65 GB (BF16) a 37,91 GB sin degradar de forma apreciable la calidad.

El modelo base es un transformer MoE con 40 capas, 256 expertos enrutados por capa y una tabla de embeddings n-gram de 20.000 millones de parametros, lo que explica que los parametros totales reales (46.583.032.467) superen ampliamente los 35.000 millones que sugiere el nombre. La pipeline es image-text-to-text, por lo que incorpora un codificador de vision. Esta build esta pensada para servir en vLLM sobre GPUs Blackwell con soporte de FP4 nativo.

La relevancia de esta ficha es practica: permite ejecutar un MoE multimodal de ~46.000 millones de parametros en una sola tarjeta de 96 GB con una ventana de 32.768 tokens y un pool de KV cache de 4.434.027 tokens, algo imposible con la release BF16 en las mismas condiciones. La deriva medida respecto a BF16 es de +21,00e-3 nats por token, con una concordancia top-1 del 94,5%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de vision, 40 capas, 256 expertos enrutados por capa, expertos compartidos, routers, hyper-connections y capa MTP |
| Parametros totales | 46.583.032.467 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3.000 millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio medida; maxima nativa no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 por cada 16 valores y escala global FP32) en expertos enrutados y tabla n-gram; resto BF16; KV cache en NVFP4; indexer KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), library_name vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas. Cada capa contiene 256 expertos enrutados mas expertos compartidos, con routers que seleccionan los expertos por token. Incorpora ademas hyper-connections, una capa MTP (multi-token prediction) usada para decodificacion especulativa y un codificador de vision que habilita la entrada image-text-to-text. Una particularidad estructural es la tabla de embeddings n-gram de 20.000 millones de parametros, que en esta build se cuantiza a NVFP4 (E2M1, escala E4M3 por cada 16 valores, escala global FP32) a partir de la tabla BF16 de la release original.

En esta build de primitive-ai solo se cuantizan los pesos de los expertos enrutados (W4A16: pesos 4 bits, activaciones BF16) y la tabla n-gram. Permanecen en BF16 e identicos byte a byte a la release: atencion, expertos compartidos, routers, hyper-connections, capa MTP, embeddings, LM head y codificador de vision. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (parser `qwen4` en vLLM y SGLang).
- Procesamiento de imagen y texto (pipeline image-text-to-text, codificador de vision en BF16).
- Tool calling y function calling, con parser dedicado y auto tool choice en vLLM.
- Razonamiento multi-paso y flujos de agente, con soporte de decodificacion especulativa MTP de 3 tokens borrador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento separable (split reasoning) segun la receta de servicio.
- Comportamiento de absteiner (abstain) medido en 67,5 sobre la suite de evaluacion del autor.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, facturas, fotos de producto) y una ventana de 32.768 tokens, suficiente para historiales largos con contexto visual.
- Agente de automatizacion con tool calling: el parser `qwen4` y `--enable-auto-tool-choice` permiten encadenar llamadas a APIs externas en pipelines de agentes sin capa de orquestacion adicional.
- Generacion de codigo asistida por imagen: al aceptar image-text-to-text, puede transcribir diagramas o mockups a codigo en entornos de desarrollo integrado.
- Analisis documental con vision: extraccion de datos estructurados de documentos escaneados combinando el codificador de vision con el razonamiento del MoE, con KV cache NVFP4 para soportar lotes grandes.
- Servicio de inferencia de alto throughput: con 1.002 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, es adecuado para backends de chat o generacion masiva por lotes en una sola tarjeta.
- Razonamiento con modo thinking para tareas de analisis: util en asistentes de investigacion que necesitan trazas de razonamiento separables y presupuesto de 16.384 tokens de pensamiento.
- Despliegue en hardware limitado: la reduccion a 37,91 GB permite servir el modelo en una GPU de 48 GB o 96 GB consumer/prosumer con cuantizacion NVFP4, alli donde BF16 no cabe.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una RTX PRO 6000 Blackwell (96 GB), suite de conocimiento de 1.170 items y suite de tool calling de 200 items, temperatura 0,6 / top_p 0,95 / top_k 20 con thinking activo, presupuesto de 16.384 tokens y concurrencia 32. Throughput con 8K de entrada y 512 de salida, sin prefix cache.

| Build | Formato | Tamano | Deriva (x10^-3 nats/token) | Concordancia top-1 | Conocimiento | Tool call | Abstain | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 139,0 | 700 |
| NVFP4, tabla NVFP4 (W4A4) | NVFP4 W4A4 expertos, tabla NVFP4 | 37,92 GB | +34,01 | 93,5% | 92,6 | 82,1 | 68,3 | 148,2 | 1.073 |
| **Esta build** | NVFP4 W4A16 expertos, tabla NVFP4 | 37,91 GB | +21,00 | 94,5% | 92,1 | 81,7 | 67,5 | 157,9 | 1.002 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son evaluaciones propias del autor de la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 37,91 GB de pesos; con KV cache NVFP4 y ventana de 32.768 tokens, el autor reporta un pool de 4.434.027 tokens en una tarjeta de 96 GB con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la unica verificada por el autor; se requiere soporte de FP4 nativo (arquitectura Blackwell) para el formato NVFP4.
- Cabe en GPU consumer: no confirmado en la informacion; teoricamente requiere al menos 48 GB de VRAM para pesos mas cache, por lo que queda fuera de RTX 4090 (24 GB). No se dispone de datos para RTX 5090 u otras consumer Blackwell.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soportado de serie) y SGLang con la imagen `lmsysorg/sglang:qwen4` mas el parche `sglang/qwen4_exp.py` del repo o el PR sgl-project/sglang#41624. llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Memoria host adicional: la imagen de vLLM mantiene la tabla n-gram en memoria de host por defecto, unos 11,5 GB.
- Latencia y throughput: 157,9 tok/s a un solo stream y 1.002 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, frente a 139,0 y 700 del BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 46.583.032.467 | no disponible (32.768 en servicio) | BF16, 113,65 GB | Apache 2.0 | Referencia de calidad; 139,0 / 700 tok/s |
| primitive-ai NVFP4 W4A4 (tabla NVFP4) | 46.583.032.467 | 32.768 | NVFP4, 37,92 GB | Apache 2.0 | Mayor deriva (+34,01e-3) pero mayor throughput (1.073 tok/s @32) |
| primitive-ai NVFP4A16 (tabla FP8) | 46.583.032.467 | 32.768 | NVFP4 + tabla FP8 | Apache 2.0 | Compatible con SGLang sin parche; resto de metricas no disponible |
| primitive-ai mixed NVFP4/FP8 | 46.583.032.467 | no disponible | mixto | Apache 2.0 | Datos de rendimiento no disponibles en la informacion |

## Limitaciones y advertencias

- Deriva medible respecto a BF16: +21,00e-3 nats por token y concordancia top-1 del 94,5%, lo que implica pequenas divergencias en generaciones largas.
- Requiere hardware Blackwell con soporte FP4; no funciona en GPUs Ampere, Ada ni Hopper sin conversion previa.
- Dependencia de imagenes especificas de vLLM (`vllm/vllm-openai:qwen4`) y SGLang (`lmsysorg/sglang:qwen4`); en SGLang hace falta parchear el codigo del modelo hasta que se fusione el PR sgl-project/sglang#41624.
- La tabla n-gram en memoria de host anade ~11,5 GB de RAM y puede afectar a entornos con memoria limitada.
- Riesgo de alucinacion inherente al modelo base; la metrica de abstain (67,5) sugiere margen de mejora en la deteccion de incertidumbre.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Idiomas soportados no confirmados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene validar la calidad en el dominio propio antes de produccion.
- El formato NVFP4 de la KV cache es el que Qwen entreno para el modelo, pero su combinacion con `--attention-config.indexer_kv_dtype fp8` debe replicarse exactamente para obtener las cifras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4A16 con tabla FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Variante NVFP4 W4A4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4
- Variante mixta NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4
- Pull request de SGLang para tablas NVFP4: https://github.com/sgl-project/sglang/pull/41624
- Web del autor: https://primitive.com
