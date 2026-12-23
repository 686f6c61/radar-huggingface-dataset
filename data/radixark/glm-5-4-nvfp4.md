# RadixArk/GLM-5.4-NVFP4

## Resumen

GLM-5.4-NVFP4 es una cuantización de precisión mixta NVFP4 del modelo multimodal GLM-5.4 de zai-org, publicada por RadixArk. Se trata de un modelo de lenguaje y visión (image-text-to-text) con arquitectura `GlmLoopForConditionalGeneration`, pensada para razonamiento y agentes, que mantiene una ventana de contexto nativa de 1.048.576 tokens. La conversión se realizó directamente desde los pesos BF16 originales con NVIDIA Model Optimizer 0.48.0, calibrando las escalas de entrada con 1.048.576 tokens reales.

El checkpoint cuantiza únicamente las proyecciones de los expertos enrutados de las capas 3 a 77 (57.600 proyecciones, W4A4, group_size=16), mientras que el codificador visual, las proyecciones de atención MLA, los expertos compartidos, las capas densas 0-2, los routers, el indexador DSA y la capa borrador NextN/MTP conservan sus pesos BF16 byte a byte. El resultado es un payload de 434,18 GiB (466.107.107.332 bytes en 282 shards safetensors), un 69,1 % menor que BF16 y un 40,3 % menor que MXFP8.

Su relevancia actual radica en que permite servir un modelo MoE multimodal de contexto de un millón de tokens en nodos de 8 GPU NVIDIA Blackwell (B300/GB300) con SGLang, manteniendo métricas de razonamiento y tool calling prácticamente idénticas a la versión MXFP8, e incluyendo decodificación especulativa EAGLE con la capa borrador integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlmLoopForConditionalGeneration (transformer MoE con bucle de capas; 78 capas físicas, 106 slots efectivos de bucle, 256 expertos enrutados por capa MoE, capa borrador NextN/MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4, group_size=16) en expertos enrutados de capas 3-77; BF16 en el resto; formato `modelopt_mixed` (MIXED_PRECISION); KV cache compatible con fp8_e4m3 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (282 shards, 466.107.107.332 bytes) |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 emplea una arquitectura de bucle (`glm_loop`) con 78 capas físicas que se recorren generando 106 slots efectivos, y capas MoE con 256 expertos enrutados cada una. Incluye atención MLA, un indexador DSA, expertos compartidos, capas densas en las primeras tres capas y una capa borrador NextN/MTP integrada que habilita decodificación especulativa EAGLE. El pipeline es multimodal image-text-to-text, con un codificador visual propio (`model.visual.*`).

La cuantización NVFP4 se aplicó exclusivamente a las 57.600 proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados de las capas 3 a 77, con `weight_scale_2` compartida entre `gate_proj` y `up_proj` de cada experto. Las escalas de entrada se calibraron con 1.048.576 tokens reales empaquetados de seis dominios no de test, cubriendo 19.200 de 19.200 expertos enrutados en ambas pasadas del bucle sin fallbacks. La auditoría estructural confirma 232.736 tensores, 45.300 millones de escalas FP8 E4M3 finitas y positivas, y ratios máximos de 2,58× en gate/up y 1,26× entre medianas de capas vecinas en down. No se proporciona información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text).
- Razonamiento matemático de alto nivel: GSM8K y AIME 2025 con resultados superiores al 90 % en avg@4.
- Razonamiento de largo alcance: 0 de 32 bucles de razonamiento repetidos en prompts de salida larga.
- Tool calling y function calling: 100 de 100 trayectorias válidas de `tool_calls` en pruebas multi-turno.
- Uso como agente en entornos de terminal: Terminal-Bench 2.1 con hasta 77,53 % en GB300.
- Contexto largo nativo de 1.048.576 tokens, con recuperación exacta (NIAH 3/3 en todas las ejecuciones entre 256K y 1.023.907 tokens).
- Decodificación especulativa EAGLE mediante la capa borrador MTP integrada.
- Parsers automáticos de razonamiento y tool calling en SGLang (`--reasoning-parser auto --tool-call-parser auto`).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy extenso gracias a su ventana nativa de 1.048.576 tokens, sin truncar el contexto y con tool calling validado al 100 % para consultar sistemas internos (pedidos, tickets, CRM).
- Agentes de terminal y automatización de operaciones: con un 77,53 % en Terminal-Bench 2.1 sobre GB300, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en pipelines de despliegue o mantenimiento de infraestructura.
- Análisis de documentos e imágenes de gran volumen: al ser image-text-to-text con contexto de un millón de tokens, permite procesar informes extensos con figuras, capturas de pantalla o diagramas en una sola pasada, por ejemplo auditoría de contratos con anexos escaneados.
- Razonamiento matemático y financiero: los resultados de GSM8K (97,57 %) y AIME 2025 (90,83 % avg@4, 100 % pass@4) lo hacen apto para resolución de problemas cuantitativos, validación de cálculos y generación de explicaciones paso a paso.
- Generación y revisión de código asistida por agente: combinando tool calling y contexto largo, puede integrarse en pipelines de CI/CD para revisar diffs, ejecutar tests mediante herramientas y proponer parches con el historial completo del repositorio en contexto.
- Búsqueda y síntesis sobre corpus masivos: la recuperación exacta en NIAH hasta 1.023.907 tokens permite tareas de question answering sobre bases documentales completas sin fragmentación agresiva, útil en legal, sanitario o investigación.
- Servicio de inferencia de alta concurrencia: el modo DEP8 con MegaMoE y `--max-running-requests 256` está pensado para despliegues con muchas peticiones simultáneas en nodos de 8 GPU Blackwell.

## Benchmarks y rendimiento

| Benchmark | Ajuste | NVFP4 | MXFP8 |
|---|---|---:|---:|
| GSM8K | TP8, 1.319 problemas | 97,57 % (1.287), 100 % stop | 97,35 % (1.284), 100 % stop |
| GSM8K | DEP8, 1.319 problemas | 97,12 % (1.281), 100 % stop | 97,35 % (1.284), 100 % stop |
| AIME 2025 | DEP8, 30 problemas × 4 muestras, avg@4 | 90,83 %, 95,00 % stop | 90,00 %, 91,67 % stop |
| AIME 2025 | maj@4 / pass@4 | 100 % / 100 % | 100 % / 100 % |
| Terminal-Bench 2.1 | TP8, 8× B300 | 71,91 % (64/89) | 73,03 % (65/89) |
| Terminal-Bench 2.1 | TP8, 2×4 GB300 | 77,53 % (69/89) | no disponible |
| Terminal-Bench 2.1 | NVFP4 avg@2 en ambos sistemas | 74,72 % (133/178) | no disponible |
| Long-context NIAH | TP8 con context parallelism de 8 vías, 256K–1.023.907 tokens | 3/3 exacto en las 8 ejecuciones | 3/3 exacto en las 8 ejecuciones |
| Multi-turn tool calling | Trayectorias `tool_calls` válidas | 100/100 | 100/100 |
| Reasoning | Bucles de razonamiento repetidos en 32 prompts de salida larga | 0/32 | 0/32 |

Las evaluaciones se realizaron con SGLang, ventana de contexto nativa completa y KV cache `fp8_e4m3`. GSM8K y AIME usaron temperatura 1,0, top-p 0,95 y límite de salida de 32.768 tokens. La comparación pareada de Terminal-Bench empleó las mismas ocho GPU B300 y un intento por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de pesos es de 434,18 GiB, por lo que no cabe en una GPU individual; el despliegue de referencia usa nodos de 8 GPU NVIDIA Blackwell (B300 o GB300). No se dispone de estimaciones para cuantizaciones adicionales.
- GPU recomendadas: NVIDIA B300 y GB300 (8 GPU por nodo, con TP8 o DEP8). No hay datos de compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo; el tamaño del checkpoint (466,2 GB de repositorio) lo descarta.
- Opciones de despliegue: SGLang dentro de la imagen `lmsysorg/sglang:glm-5.4`, con `--trust-remote-code`, KV cache `fp8_e4m3`, decodificación especulativa EAGLE (3 pasos, top-k 1, 4 tokens borrador) usando el propio checkpoint como modelo borrador. Dos configuraciones documentadas: TP8 para baja latencia (`--mem-fraction-static 0.90`) y DEP8 con MegaMoE para alta concurrencia (`--ep-size 8 --attn-dp-size 8 --enable-dp-lm-head --moe-a2a-backend megamoe --mem-fraction-static 0.86 --max-running-requests 256 --chunked-prefill-size 65536`). No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras de latencia ni tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.4-NVFP4 (este) | no disponible | 1.048.576 | NVFP4 W4A4 en expertos enrutados, resto BF16 | GSM8K 97,57 %; AIME 2025 90,83 %; Terminal-Bench 2.1 71,91–77,53 % | MIT | Hugging Face (RadixArk/GLM-5.4-NVFP4) |
| GLM-5.4 MXFP8 | no disponible | 1.048.576 | MXFP8 | GSM8K 97,35 %; AIME 2025 90,00 %; Terminal-Bench 2.1 73,03 % | no disponible en la información | no disponible en la información |
| GLM-5.4 BF16 (base) | no disponible | 1.048.576 | BF16 | no disponible | no disponible en la información | Hugging Face (zai-org/GLM-5.4) |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal con contexto de un millón de tokens) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 solo es aplicable en hardware NVIDIA Blackwell; no hay soporte documentado para arquitecturas anteriores.
- El checkpoint requiere `--trust-remote-code` y la imagen específica `lmsysorg/sglang:glm-5.4`; no se documenta compatibilidad con otros motores de inferencia.
- El tamaño de 434,18 GiB obliga a despliegues multi-GPU (8 GPU por nodo en las configuraciones probadas), lo que excluye entornos de una sola GPU.
- Los resultados de Terminal-Bench 2.1 muestran una ligera caída frente a MXFP8 en B300 (71,91 % frente a 73,03 %), aunque la media de NVFP4 en ambos sistemas sube a 74,72 %.
- La política de escalas KV es `forbidden` (sin tensores `.k_scale` ni `.v_scale`), por lo que la KV cache debe gestionarse con `fp8_e4m3` en SGLang.
- No se publican datos sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia MIT permite uso comercial, pero el modelo base y la conversión deben verificarse por separado en cuanto a atribuciones y avisos de terceros.
- La evaluación de razonamiento se limita a 32 prompts de salida larga; no hay evidencia publicada sobre otros dominios de fallo.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Repositorio de SGLang (imagen `lmsysorg/sglang:glm-5.4`): no se proporciona URL en la información disponible
- Paper, blog o demo: no disponible
