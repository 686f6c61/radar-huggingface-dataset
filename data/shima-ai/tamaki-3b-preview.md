# shima-ai/Tamaki-3B-Preview

## Resumen

Tamaki-3B-Preview es un modelo de generacion de texto de 4.170 millones de parametros publicado por shima-ai como vista previa de investigacion (v0.1). Se trata de una variante de atencion hibrida derivada de Nanbeige/Nanbeige4.3-3B que comprime la cache KV alrededor de un 77% mediante una combinacion de atencion global completa, ventanas deslizantes con tokens sink fijados y comparticion de cache KV entre bucles. El modelo hereda la arquitectura base con 22 capas fisicas y dos bucles logicos (44 slots logicos) y pesos de 8 cabezas KV con head_dim 128.

El problema que resuelve es el coste de memoria de la cache KV en contextos largos (hasta 524.288 posiciones): con la configuracion hibrida, una ventana de 128K requiere 5,40 GiB frente a los 22,00 GiB del modelo base con atencion global completa. El modelo esta orientado a recuperacion de informacion en contexto largo y despliegue compatible con llama.cpp mediante un fork dedicado, aunque el propio autor advierte de que la precision en razonamiento de frontera queda por detras del base full-attention. Requiere `trust_remote_code=True` por su codigo personalizado y se distribuye en BF16, FP8, NVFP4, NF4 y proximamente GGUF, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion global completa, sliding-window attention con attention sink y loop sharing (10G_loopshare_8KV, W=4096, sink=256) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 524.288 tokens (max_position_embeddings); 22 capas fisicas x num_loops=2 = 44 slots logicos; 8 cabezas KV, head_dim=128, rope_theta=120.000.000 |
| Tipos de cuantizacion | BF16, TorchAO float8_e4m3fn WO (FP8), TorchAO NVFP4, bitsandbytes NF4 (INT4), GGUF Q8_0 y Q4_K_M (anunciados como proximos) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, `trust_remote_code=True`); GGUF (llama.cpp, proximamente) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige/Nanbeige4.3-3B y reorganiza la cache KV en tres tipos de buffer: 10 buffers globales de atencion completa, 23 buffers de ventana deslizante con sliding_window=4096 y sliding_window_sink_tokens=256 (anillo sobre 3840 posiciones recientes con las posiciones <256 fijadas como sink) y 11 slots logicos de KV compartida sin buffer adicional, que reutilizan KV de otros bucles (incluidas capas deslizantes que leen de slots globales aplicando la mascara sliding+sink). Los pesos fisicos no se duplican: el repo contiene 201 tensores con la misma huella que el modelo base.

El entrenamiento se realizo por destilacion off-policy con aproximadamente 300M de tokens (250M en Stage 1 y 49,55M en Stage 2 v2). No se documenta en la informacion disponible el uso de RLHF o DPO. Entre las innovaciones destacables estan la comparticion de cache KV entre bucles, el anclaje de tokens sink para preservar recuperacion a largo plazo y la paridad verificada con llama.cpp en un fork (shima-ai-labs/llama.cpp, rama feat/tamaki-hybrid-kv, commit 5586e7c): 8/8 tokens identicos en prompt corto con coseno de logits 0,999986 y 40/40 en prompt con wrap de anillo con coseno 0,999982.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo thinking (enable_thinking=True); la model card advierte de que la precision en razonamiento de frontera queda por detras del modelo base full-attention.
- Recuperacion de informacion en contexto largo: en una prueba con 5.074 tokens, tanto BF16 como Q4_K_M recordaron las 3 claves colocadas en posiciones sink, global y ventana reciente.
- Soporte de compresion de cache KV: reduccion del 47,9% en 8K (medido, de 1.408 MiB a 734 MiB en f16), 62,6% en 16K, 75,4% en 128K y 76,8% en 512K.
- Inferencia nativa en llama.cpp con el fork propuesto (llama-cli y llama-server con API compatible con OpenAI), incluidas cuantizaciones K y V (q8_0) y sway full=false para el anillo compacto de 4.608 celdas.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Recuperacion de informacion en documentos largos: el modelo mantiene hasta 524.288 tokens de contexto con la cache KV comprimida, lo que permite recuperar datos situados al principio del prompt (tokens sink fijados) sin coste de memoria desproporcionado.
- Servidores de chat compatibles con OpenAI: llama-server permite desplegar el modelo con API OpenAI-compatible en puerto 8080, util como backend conversacional de bajo coste con cuantizacion Q4_K_M.
- Despliegue en GPUs de gama media: con cuantizacion INT4 (NF4, 3,43 GiB) o NVFP4 (3,57 GiB) cabe en tarjetas consumer de 8 GB o incluso menos, manteniendo cosenos frente a BF16 de 0,995 y 0,996.
- Evaluacion de tecnicas de compresion de cache KV: el modelo sirve como banco de pruebas para investigar sliding-window attention, attention sink y loop sharing con paridad verificada frente a la implementacion stock.
- Procesamiento por lotes de prompts largos en servidores con VRAM limitada: la reduccion de 22,00 a 5,40 GiB en 128K permite atender contextos de tres ordenes de magnitud mayor en la misma GPU.
- Integracion en pipelines de investigación con transformers: aunque requiere trust_remote_code, ofrece pesos safetensors directos para fine-tuning y experimentacion (con la advertencia de que la precisión en razonamiento es inferior al base).
- Despliegue offline en llama.cpp: el fork permite ejecutar llama-cli y llama-server en entornos sin GPU NVIDIA (compilacion con GGML_CUDA=ON opcional), con cuantizaciones Q8_0 (4,2 GB) y Q4_K_M (2,4 GB).

## Benchmarks y rendimiento

La unica evaluacion completa publicada en la informacion disponible es GPQA-Diamond (n=198, pass@1, enable_thinking=True, temp=0,6, top_p=0,95, top_k=20):

| Benchmark | @ 16K | @ 48K | @ 131.072 (final) | Finished Acc | Trunc @ 131K | Rep loops | Base upstream |
|---|---|---|---|---|---|---|---|
| GPQA-Diamond (n=198) | 111/198 (56,06%) | 117/198 (59,09%) | 122/198 (61,62%) | 109/168 (64,88%) | 30 (15,2%) | 4 | 89,40% (-27,8 pt) |

Adicionalmente, en pruebas de recuperacion con 5.074 tokens, BF16 y Q4_K_M recuperaron las 3 claves (482917 / 739204 / 615832) situadas en posicion 30 (sink), 634 (region global) y 2550 (ventana reciente).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 7,78 GiB (repo de 8,4 GB); FP8 4,85 GiB; NVFP4 3,57 GiB; INT4 NF4 3,43 GiB. A esto hay que anadir la cache KV: 734 MiB en 8K con KV f16 (389,94 MiB con q8_0), 1,03 GiB en 16K, 5,40 GiB en 128K y 20,40 GiB en 512K.
- GPUs recomendadas: no se especifican modelos concretos; la model card menciona compilacion con GGML_CUDA=ON para GPUs NVIDIA. A partir de los datos de VRAM, modelos con 24 GB o mas (A100, H100, RTX 4090) son seguros; las tarjetas consumer de 8-16 GB son viables con INT4/NVFP4 o Q4_K_M y contextos moderados.
- Si cabe en consumer GPU: si, con cuantizacion INT4 (3,43 GiB) o NVFP4 (3,57 GiB) mas cache KV reducida; con 8 GB y 8K de contexto la huella total ronda los 4,5 GiB.
- Opciones de despliegue: llama.cpp mediante el fork shima-ai-labs/llama.cpp (rama feat/tamaki-hybrid-kv, commit 5586e7c) con llama-cli y llama-server; transformers con trust_remote_code=True; no se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tanque KV | Licencia | Notas |
|---|---|---|---|---|---|
| Tamaki-3B-Preview | 4,17B | 524.288 | 5,40 GiB @128K (f16) | Apache 2.0 | Compresion hibrida, destilacion de ~300M tokens, GPQA-Diamond 61,62% |
| Nanbeige/Nanbeige4.3-3B | ~3B | 524.288 | 22,00 GiB @128K (44 capas globales) | No disponible | Modelo base; GPQA-Diamond 89,40% segun la model card de Tamaki |
| Otros modelos de contexto largo de ~3-4B | no disponible | no disponible | no disponible | no disponible | No se especifican alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Vista previa de investigacion (v0.1): el propio autor advierte de que la precision en razonamiento de frontera queda significativamente por detras del base full-attention (GPQA-Diamond 61,62% frente a 89,40%, una caida de 27,8 puntos).
- Riesgo de alucinacion: no se documentan tasas, pero el entrenamiento por destilacion con solo ~300M de tokens es limitado y puede degradar la coherencia en tareas complejas; en la evaluacion se registraron 4 bucles de repeticion y 30 truncamientos (15,2%) a 131K tokens.
- Idiomas: solo ingles y chino; no hay soporte documentado de otros idiomas.
- Compatibilidad: llama.cpp stock no soporta todavia ventanas deslizantes por slot con sink fijado y comparticion de KV entre bucles; es necesario usar el fork shima-ai-labs/llama.cpp o esperar la revision del PR.
- Requiere trust_remote_code=True en transformers, lo que implica ejecutar codigo personalizado del repositorio.
- Los pesos GGUF (BF16, Q8_0, Q4_K_M) estan anunciados como "coming soon"; en el momento de la informacion proporcionada solo estan disponibles los safetensors.
- La cache KV analitica para 16K, 128K y 512K no ha sido medida empiricamente (solo 8K esta medido).
- Licencia Apache 2.0, que permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B-Preview
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repo FP8: https://huggingface.co/shima-ai/Tamaki-3B-Preview-FP8
- Repo NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-Preview-NVFP4
- Repo INT4: https://huggingface.co/shima-ai/Tamaki-3B-Preview-INT4
- Fork de llama.cpp: https://github.com/shima-ai-labs/llama.cpp/tree/feat/tamaki-hybrid-kv
- No se dispone de paper, blog ni demo adicionales en la informacion proporcionada.
