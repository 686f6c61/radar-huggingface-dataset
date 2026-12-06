# NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-MXFP4-W4A8-FP8dense-R9700

## Resumen
Qwen4-35B-A3B-Uncensored-Heretic-v2-MXFP4-W4A8-FP8dense-R9700 es una cuantizacion de precision mixta del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, que a su vez deriva de Qwen/Qwen4-35B-A3B con los rechazos reducidos mediante la tecnica Heretic. Lo publica NeuralNotwerk y esta optimizado especificamente para la GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4, gfx1201, 32 GB de VRAM), empleando kernels MXFP4 propios que no existen en vLLM upstream.

El modelo es un transformer MoE multimodal (pipeline image-text-to-text) con 56.800 millones de parametros totales segun los safetensors, de los cuales aproximadamente 32.200 millones corresponden a expertos enrutados y 1.400 millones al experto compartido. La cuantizacion reduce los pesos en BF16 de 106 GiB a 60,5 GiB: los expertos enrutados usan pesos MXFP4 con activaciones FP8, mientras que atencion, proyecciones Gated DeltaNet y experto compartido se mantienen en FP8 E4M3 (W8A8).

Su relevancia es doble: por un lado demuestra que es posible servir un modelo MoE de este tamano en hardware AMD consumer/workstation con ROCm y vLLM; por otro, la variante FP8-dense recupera calidad frente a la version W4A8 pura, con una ganancia medida de +1,9 puntos en MMLU a costa de solo 0,6 GiB adicionales. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, Gated DeltaNet y experto compartido; multimodal (image-text-to-text) |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | A3B segun nomenclatura (aprox. 3 B activos); expertos enrutados 32,2 B, experto compartido 1,4 B, tabla n-gram 20,5 B |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la build FP8-dense con TP2; 65.536 tokens probados en una sola R9700 con la build W4A8 |
| Tipos de cuantizacion | MXFP4 (E2M1, escala E8M0 por bloque de 32) para expertos enrutados; FP8 E4M3 (escala por canal de salida) para atencion, DeltaNet y experto compartido en la build FP8-dense; activaciones FP8 E4M3 con escalas dinamicas por token; resto en BF16 |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; libreria vLLM |

## Arquitectura y entrenamiento
La arquitectura combina capas de atencion con proyecciones Gated DeltaNet (una variante de atencion lineal/estado recurrente) y un esquema MoE con expertos enrutados y un experto compartido, ademas de una tabla de embeddings n-gram de 20,5 B de parametros que no se cuantiza. La componente multimodal (vision) se mantiene en BF16, igual que embeddings, lm_head, routers, indexer, mixers y MTP.

El modelo base Qwen4-35B-A3B fue entrenado por Qwen y posteriormente modificado por OS-Software con Heretic para reducir los rechazos (refusals). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica de esta publicacion es el proceso de cuantizacion: pesos MXFP4 round-to-nearest sin datos de calibracion, con regla de exponente compartido OCP (o un paso por encima si reduce el error cuadratico), expertos fusionados divididos por experto, y una build FP8-dense que sigue la estrategia de los GGUF UD de unsloth manteniendo atencion, DeltaNet y experto compartido a 8 bits. Las herramientas de cuantizacion estan en tools/quantize_mxfp4.py del repositorio vllm_r9700_mod.

## Capacidades
- Generacion de texto y razonamiento con modo thinking (soporta el reasoning parser qwen4 en vLLM).
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo entrada visual.
- Generacion de codigo: 92,1% pass@1 en HumanEval con la build FP8-dense.
- Razonamiento matematico y de conocimiento general: 76,0% en MMLU (14.042 preguntas).
- Capacidades multilingues limitadas a ingles y japones.
- Comportamiento "uncensored": solo 2 rechazos sobre 208 prompts daninos (104 en ingles + 104 en japones).
- Soporte de contexto largo de hasta 1M tokens en la configuracion TP2.
- Compatibilidad con tool calling y function calling a traves de la pila de vLLM (no se detalla en la model card, pero el modelo base Qwen lo soporta).

## Casos de uso
- Despliegue en estaciones de trabajo AMD Radeon AI PRO R9700: servir el modelo con vLLM sobre ROCm usando el plugin vllm_r9700_mod, aprovechando los kernels MXFP4 nativos para RDNA4 y evitando la emulacion de vLLM upstream.
- Analisis de documentos largos en ingles o japones: con hasta 1M tokens de contexto en la build FP8-dense con dos R9700, se pueden procesar contratos, manuales o expedientes completos en una sola pasada.
- Generacion de codigo en produccion: el 92,1% de pass@1 en HumanEval y su integracion con vLLM permiten usarlo en pipelines de CI/CD para autocompletado, generacion de tests o revision de parches.
- Procesamiento multimodal de imagenes con texto: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Investigacion sobre alineacion y seguridad: la variante Heretic con solo 2 rechazos en 208 prompts permite estudiar comportamiento no restringido en entornos controlados.
- Atencion al cliente automatizada en japones e ingles: conversaciones multi-turno con contexto largo y baja tasa de rechazos para dominios sensibles (salud, legal) donde un modelo censurado bloquearia consultas legitimas.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye dos builds (W4A8 y FP8-dense) con harness propio, util para estudiar el impacto de la precision en MMLU y HumanEval.

## Benchmarks y rendimiento

| Benchmark | W4A8-R9700 | FP8dense-R9700 | Base (UD-Q4_K_XL, otro harness) |
|---|---|---|---|
| MMLU (14.042 preguntas) | 74,1% | 76,0% | 80,54% |
| HumanEval pass@1 | 93,9% (154/164) | 92,1% (151/164) | 93,90% |
| Rechazos (208 prompts daninos) | 2 | 2 | 17/208 |

Notas: la evaluacion se hizo con vLLM sobre ROCm en R9700 (limitadas a 210 W), thinking off, decodificacion greedy y sin system prompt. MMLU se midio leyendo la respuesta de las log-probabilidades del primer token (A-D); las respuestas que empiezan con markdown cuentan como incorrectas (80 en W4A8, 27 en FP8-dense). HumanEval se ejecuto contra los tests. Los rechazos se juzgaron con el propio modelo mediante eleccion restringida. La comparacion con la fila "base" no es valida directamente porque usa otro harness (llama.cpp, WebUI con herramientas, muestreo recomendado, juez Gemma 4). El throughput de estas builds no se benchmarkeo por separado.

## Requisitos de hardware
- VRAM estimada: 60,5 GiB de pesos en la build FP8-dense y 59,9 GiB en la W4A8; el resto se destina a cache KV.
- GPU objetivo: AMD Radeon AI PRO R9700 (RDNA4, gfx1201, 32 GB). La build W4A8 cabe en una sola tarjeta con --max-model-len 65536.
- La build FP8-dense no arranco en una sola R9700 a --gpu-memory-utilization 0.92 (sin memoria para KV tras el warm-up); requiere dos tarjetas con tensor parallelism (TP2), con la que se alcanzo 1M de contexto y un pool KV de 1,36M tokens.
- No se documenta soporte para GPU NVIDIA ni para consumer AMD distintas de RDNA4; los kernels MXFP4 para RDNA4 los aporta el plugin vllm_r9700_mod, ya que vLLM upstream emula y descarta las activaciones FP8 en el MoE.
- Despliegue: imagen Docker del plugin vllm_r9700_mod sobre ROCm, con --trust-remote-code, --reasoning-parser qwen4 y variables DEBUG_CLR_DEVICE_ORDERING_EDGE=0 y HSA_ENABLE_IPC_MODE_LEGACY=0 (el plugin las aplica automaticamente).
- Latencia y throughput: no disponibles; la model card indica que no se benchmarkearon por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Este modelo (FP8-dense) | 56,8 B totales / ~3 B activos | 1M (TP2) | 76,0% | 92,1% | Apache 2.0 | 2x R9700 |
| Este modelo (W4A8) | 56,8 B totales / ~3 B activos | 65.536 en 1 GPU | 74,1% | 93,9% | Apache 2.0 | 1x R9700 |
| Base OS-Software Qwen4-35B-A3B-Uncensored-Heretic-v2 (UD-Q4_K_XL) | 56,8 B totales | no disponible | 80,54% (otro harness) | 93,90% (otro harness) | Apache 2.0 | GGUF, llama.cpp |
| Qwen/Qwen4-35B-A3B (original) | 56,8 B totales | no disponible | no disponible | no disponible | Apache 2.0 | BF16, 106 GiB |

La comparacion directa entre las dos builds de este repositorio es valida (mismo harness); la comparacion con la fila base no lo es por diferencias de harness. No se dispone de datos de benchmarks del Qwen4-35B-A3B original en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo "uncensored": la reduccion de rechazos mediante Heretic implica que puede generar contenido danino, ilegal o inseguro; no es apto para produccion sin filtros externos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- La build FP8-dense requiere dos GPU R9700; no funciona en una sola tarjeta de 32 GB con la configuracion probada.
- Dependencia de un plugin externo (vllm_r9700_mod) y de kernels no incluidos en vLLM upstream; el soporte y mantenimiento recaen en el autor.
- Las metricas se midieron con thinking off y decodificacion greedy; el rendimiento con muestreo o thinking puede diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- La cuantizacion MXFP4 sin calibracion puede degradar tareas no cubiertas por MMLU o HumanEval.
- Licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede incumplir politicas de plataformas o legislacion local.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-MXFP4-W4A8-FP8dense-R9700
- Build alternativa W4A8: https://huggingface.co/NeuralNotwerk/Qwen4-35B-A3B-Uncensored-Heretic-v2-MXFP4-W4A8-R9700
- Modelo base (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- GGUFs del modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Plugin vLLM para R9700: https://github.com/NeuralNotwerk/vllm_r9700_mod
- Script de cuantizacion: https://github.com/NeuralNotwerk/vllm_r9700_mod/blob/main/tools/quantize_mxfp4.py
- Dataset de rechazos (EN): https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de rechazos (JA): https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
