# sho0501/Lumine2-EN-W4A16

## Resumen

Lumine2-EN-W4A16 es un checkpoint cuantizado a 4 bits del modelo LumineResearch/Lumine2-EN, un modelo multimodal image-text-to-text disenado especificamente como agente de juego capaz de controlar teclado y raton en tiempo real. Lo publica el usuario sho0501 como una version pre-cuantizada orientada a inferencia de baja latencia en GPUs de consumo, concretamente las series RTX 30 y 40 de NVIDIA, con un peso total en disco de aproximadamente 6,1 GB y 10.670 millones de parametros totales.

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`) y se distribuye bajo licencia Apache-2.0. Su proposito es resolver el problema de desplegar un agente visual de juego en hardware asequible: la cuantizacion W4A16 con Marlin permite ejecutar el modelo en una RTX 4070 de 12 GB manteniendo latencias de centenares de milisegundos por paso, lo que lo hace viable para bucles de decision en videojuegos.

La relevancia actual radica en que combina tres piezas poco habituales: cuantizacion GPTQ simetrica INT4 para las capas lineales del LLM, W8A16 para el ViT y el lm_head, y un runtime precompilado para Windows nativo sin necesidad de Visual Studio ni CUDA Toolkit. Esto reduce drasticamente la barrera de entrada para experimentar con agentes visuales de juego en un PC de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag `qwen3_5`); ViT + LLM con capas lineales cuantizadas |
| Parametros totales | 10.670.223.088 (~10,67 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (`MAX_LEN=16384` en el runtime) |
| Tipos de cuantizacion | W4A16 (GPTQ simetrico INT4, `group_size=128`) para LLM; W8A16 para ViT, `embed_tokens` y `lm_head`; FP8 para KV cache y prefill |
| Idiomas soportados | no disponible (el sufijo EN sugiere ingles, pero no se confirma en la informacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`) |
| Tamano en disco | ~6,1 GB de pesos; repo de 15,1 GB |
| Modelo base | LumineResearch/Lumine2-EN |
| Dataset de entrenamiento | LumineResearch/Lumine2-data |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo image-text-to-text: combina un codificador visual (ViT) con un LLM de la familia Qwen3.5 para producir acciones de teclado y raton a partir de capturas de pantalla. La version W4A16 aplica cuantizacion GPTQ simetrica de 4 bits con `group_size=128` exclusivamente a las capas lineales del LLM, mientras que el ViT, la capa de embeddings y el `lm_head` se mantienen en W8A16 para preservar la calidad de la representacion visual y de la proyeccion de salida. El runtime usa kernels CUDA Marlin para las matmuls INT4 y FP8 para el prefill y la KV cache.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset (LumineResearch/Lumine2-data) ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona innovaciones de inferencia mas que de entrenamiento: decodificacion con MTP (multi-token prediction) reportada al 97% en L4, una gramatica de acciones (Action Grammar) que restringe la salida a acciones validas, y dos optimizaciones de vision: GeoPrune + STC-Pruner (podado de tokens visuales con compensacion tipo DriveSink) y STC-Cacher (reutilizacion de parches ViT sin cambios entre frames).

## Capacidades

- Generacion de acciones de teclado y raton a partir de imagenes de pantalla en un bucle de juego en tiempo real.
- Comprension de imagen y texto (pipeline image-text-to-text) con contexto conversacional multi-turno.
- Razonamiento de varios pasos orientado a objetivos de juego ("Explore nearby area", etc.).
- Salida estructurada mediante gramatica de acciones (Action Grammar), lo que restringe las predicciones a comandos validos.
- Decodificacion multi-token prediction (MTP) para reducir latencia por paso.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Agentes de juego en tiempo real en PC de consumo: el modelo controla teclado y raton a partir de capturas de pantalla; con 348,6 ms de latencia media en una RTX 4070 de 12 GB es adecuado para juegos con bucles de decision de fracciones de segundo.
- Automatizacion de tareas repetitivas en videojuegos (farmeo, exploracion, recoleccion): el modo `--max-steps 0` del cliente permite bucles indefinidos con instrucciones de alto nivel como "Explore nearby area".
- Investigacion en agentes visuales: el checkpoint cuantizado sirve como banco de pruebas de bajo coste para estudiar poda de tokens visuales, caching entre frames y gramaticas de accion sin necesidad de GPUs de datacenter.
- Evaluacion de tecnicas de cuantizacion: al comparar W4A16 frente al modelo base FP8 se puede medir el impacto de la cuantizacion en la precision de acciones (la model card reporta Key F1 1.000 y Exact 1.000 en L4 con las optimizaciones activas).
- Despliegue en portatiles con GPU RTX 3060/4070 para demos y prototipos: el instalador para Windows nativo elimina la necesidad de compilar CUDA, lo que facilita entornos de demostracion.
- Procesamiento de videojuegos en la nube de bajo coste: el checkpoint cabe en una L4 de 24 GB (16,4 GB de VRAM pico) o en una A100, lo que permite servir el agente desde Modal u otros proveedores con GPUs asequibles.
- Integracion en pipelines de investigacion sobre control visual: la API compatible con `/v1/chat/completions` permite conectar el servidor a clientes propios que no sean el cliente de referencia.

## Benchmarks y rendimiento

Resultados de latencia y VRAM reportados en la model card (bucle continuo a 720p):

| Configuracion | Plataforma | Latencia media en caliente | Notas | VRAM pico |
|---|---|---:|---|---:|
| RTX 4070 12 GB (Streaming FP8 Prefill + Marlin) | Windows nativo | 348,6 ms (mejor 328,9 ms) | decode = 49,0 ms, `MAX_LEN=16384` | 11,0 GB (9,0 GB con `EMBED_TOKENS_CPU=1`) |
| RTX 4070 12 GB + Prune 0.50 + STC-Cacher 0.60 | Windows nativo | 197,6 ms (mejor 190,1 ms) estatico; ~260-275 ms en movimiento | mediciones de 261,9-287,9 ms en movimiento | 11,0 GB (9,0 GB con `EMBED_TOKENS_CPU=1`) |
| Modal L4 24 GB (Resident FP8 Prefill + Marlin) | Linux | 366,7 ms (P50 368,3 ms) | decode = 81,8 ms, MTP 97%, Action Grammar 100% | 16,4 GB |
| RTX 5090 D v2 oficial (FP8 upstream) | Linux | 136 ms | baseline oficial | 14,1 GB |

Mediciones de las optimizaciones de vision en Modal L4 (FP8 KV, segmentos de alto movimiento, 40 pasos): prefill total 406,9 -> 302,9 ms (-25,6%), ViT 72,4 -> 47,7 ms (-34%), KL 0,0526, Key F1 1,000, Exact 1,000, action grammar 40/40.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~11,0 GB en RTX 4070 12 GB con la configuracion por defecto; ~9,0 GB si se activa `EMBED_TOKENS_CPU=1`; 16,4 GB en L4 24 GB; 14,1 GB en la configuracion oficial FP8 sobre RTX 5090.
- GPUs recomendadas: RTX 4070 12 GB (objetivo principal), RTX 3060 12 GB, L4 24 GB, A100; arquitecturas sm80, sm86 y sm89 (Ampere y Ada).
- Cabe en GPU de consumo: si, en RTX 3060/4070 de 12 GB y superiores de la serie 30/40; no se garantiza en GPUs con menos de 12 GB.
- Opciones de despliegue: servidor propio del repositorio sho0501/Lumine2-sm80-4bit (Windows nativo con `start_windows.bat`, Linux/WSL2 con `start_linux.sh`, Google Colab con notebook dedicado); API compatible con `/v1/chat/completions`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 348,6 ms de latencia media (decode 49,0 ms) en RTX 4070 sin optimizaciones; 197,6 ms en escenas estaticas y ~260-275 ms en movimiento con poda y caching activados; 366,7 ms en L4; 136 ms en RTX 5090 con FP8 oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia reportada | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Lumine2-EN-W4A16 (este) | ~10,67 B | 16.384 | 348,6 ms (RTX 4070); 197,6 ms con optimizaciones | Apache-2.0 | Hugging Face + repo de runtime |
| Lumine2-EN (base, FP8) | no disponible | no disponible | 136 ms (RTX 5090 D v2) | Apache-2.0 | Hugging Face |
| Modelos de agente de juego comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de agente de juego con los que comparar parametros, contexto o rendimiento; la unica comparacion documentada es contra el propio modelo base en FP8.

## Limitaciones y advertencias

- La cuantizacion W4A16 puede degradar la precision en tareas distintas del control de juego; la model card solo valida metricas de accion (Key F1, Exact) en el escenario de juego.
- El modelo esta orientado a un dominio muy concreto (control de teclado y raton en videojuegos); su utilidad fuera de ese dominio no esta documentada.
- Idiomas soportados no confirmados: el sufijo EN sugiere ingles, pero no se garantiza un rendimiento multilingue.
- Riesgo de alucinacion y de acciones erroneas en escenas no vistas durante el entrenamiento; la gramatica de acciones mitiga pero no elimina este riesgo.
- Requiere al menos 12 GB de VRAM para funcionar con comodidad; por debajo de ese umbral el despliegue no esta validado.
- El runtime depende de un DLL precompilado (`lumine2_marlin_win64.dll`) especifico para sm80/sm86/sm89; otras arquitecturas no estan cubiertas.
- Las optimizaciones de poda de vision y STC-Cacher estan activadas por defecto en los lanzadores y alteran la precision; para restaurar el 100% hay que fijar `VISION_PRUNE_KEEP_RATIO=1.0` y `STC_CACHER_ENABLE=0`.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del mismo.
- No se han publicado benchmarks academicos estandar, por lo que la evaluacion comparativa con otros modelos es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/sho0501/Lumine2-EN-W4A16
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Repositorio de runtime: https://github.com/sho0501/Lumine2-sm80-4bit
- Notebook de Colab: https://github.com/sho0501/Lumine2-sm80-4bit/blob/main/colab/test_lumine2_sm80_colab.ipynb
- Paper tecnico: https://arxiv.org/abs/2612.02332
- Dataset: LumineResearch/Lumine2-data (referenciado en la model card)
- Documentacion de `uv`: https://docs.astral.sh/uv/
