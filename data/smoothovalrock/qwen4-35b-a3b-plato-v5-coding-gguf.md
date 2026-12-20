# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5-Coding-GGUF es una cuantizacion GGUF de un ajuste fino (finetune) del modelo MoE Qwen4-35B-A3B, publicado por el usuario smoothovalrock (Clifford Swartz). El ajuste Plato v5 destila capacidades de codigo y tool calling en paralelo de DeepSeek-V4.1-Flash-1214 sobre la base Qwen4-35B-A3B, con el objetivo declarado de reducir el "bloat" de las etiquetas think entre un 28 % y un 53 % y acelerar las respuestas entre 1,4x y 2,1x en GPU y CPU.

El modelo esta pensado para agentes de programacion locales (OpenCode, Cline, Roo Code, LM Studio) que necesitan llamadas a herramientas en paralelo, razonamiento token-efficient y salidas con formato estricto. La arquitectura es MoE con 35B parametros totales y 3B activos, lo que permite ejecutarlo en GPUs de consumo de 24 GB o incluso en configuraciones hibridas GPU+CPU.

El repositorio contiene los pesos ya cuantizados en multiples niveles (UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS) listos para llama.cpp y LM Studio, con un shard adicional de 10,73 GiB correspondiente a la tabla PLE que se recomienda mantener en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | 3B (segun nombre del modelo y model card) |
| Longitud de contexto | No disponible de forma explicita; la configuracion de ejemplo usa 65536 tokens |
| Tipos de cuantizacion | UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS, shard PLE en IQ4_NL |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas, cuantizacion y model card; pesos base Qwen4-35B-A3B en Apache-2.0 |
| Formato de pesos | GGUF (dividido en dos shards: 00001 y 00002) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. Sobre esa base, el autor aplica un ajuste fino denominado Plato v5 que destila comportamiento de codigo y tool calling en paralelo desde DeepSeek-V4.1-Flash-1214. Segun la model card, la modificacion afecta solo a 410 matrices densas del tronco (en Q8_0/Q6_K) y a 40 routers MoE en FP32, sin tocar los expertos enrutados cuantizados, lo que evita perdida por re-cuantizacion de expertos.

La cuantizacion emplea tecnicas mixtas (imatrix, GSQ-RCO, ISTA-DASLab mixed-precision) y separa la tabla PLE (per-layer token embedding) en un shard IQ4_NL de 10,73 GiB que se recomienda cargar en RAM del sistema mediante `-ot per_layer_token_embd=CPU`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion de codigo en Python y Verilog (evaluado en BigCodeBench-Hard y VerilogEval).
- Tool calling y function calling, con enfasis en llamadas a herramientas en paralelo (BFCL Parallel Tool Calling).
- Comportamiento agentico multi-paso orientado a entornos como OpenCode, Cline y Roo Code.
- Salidas con formato estricto (IFEval Strict Formatting).
- Modo de razonamiento eficiente en tokens ("efficient-thinking"): reduce el consumo de etiquetas think respecto al modelo base.
- No se declaran capacidades de vision, audio ni multilingues mas alla del ingles.

## Casos de uso

- Agentes de programacion locales en IDE: el modelo puede actuar como backend de OpenCode, Cline o Roo Code mediante `llama-server` con `--jinja`, gestionando tool calling en paralelo y contexto de hasta 64K tokens, lo que permite mantener el historial del proyecto en una sola sesion.
- Generacion de codigo en pipelines de CI/CD: con salidas de formato estricto (IFEval 100 %) y menor consumo de tokens, encaja en tareas automatizadas de generacion de tests o parches donde el coste por token importa.
- Sintesis de RTL en Verilog: la evaluacion en VerilogEval (85,9 %) lo hace adecuado para flujos de diseno de hardware asistido por LLM donde se parte de una especificacion en lenguaje natural.
- Asistentes de refactorizacion sobre repositorios medianos: la ventana de 64K y el modo de razonamiento token-efficient reducen el tiempo de respuesta en tareas de edicion multi-archivo.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: la cuantizacion UD-Q4_K_M (22 GiB) permite ejecutar el modelo completo en una RTX 3090/4090/5090 con llama.cpp o LM Studio.
- Ejecucion hibrida en portatiles de 8 GB de VRAM: con GSQ-RCO-Q3_K y `--n-cpu-moe 99` se mantiene la atencion en GPU y los expertos en RAM, habilitando agentes de codigo en equipos modestos.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye varios niveles (Q4, IQ4, Q3, IQ2) y un shard PLE separado, util para investigar el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

La model card reporta comparativas entre el modelo base Qwen4-35B-A3B y Plato v5 en tareas held-out:

| Benchmark | Base | Plato v5 | Cambio |
|---|---|---|---|
| BFCL Parallel Tool Calling | 76,6 % | 89,1 % | +12,5 pp, -16 % tokens |
| IFEval Strict Formatting | 95,3 % | 100,0 % | +4,7 pp, -47 % tokens |
| BigCodeBench-Hard | 20,3 % | 21,9 % | +1,6 pp, -53 % tokens |
| VerilogEval Spec-to-RTL | 82,8 % | 85,9 % | +3,1 pp, -39 % tokens |
| LiveCodeBench v6 | 10,9 % | 18,8 % | +7,9 pp (+71 % relativo) |
| Overall (384 tareas) | 62,24 % | 67,19 % | +4,95 pp, -27,5 % tokens, McNemar p = 0,00794 |

En el ejemplo de la model card sobre BigCodeBench-Hard #53, el modelo base consume 1.636 tokens (54,5 s a 30 tok/s) frente a 329 tokens de Plato v5 (11,0 s), una mejora de 5,0x en tiempo.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (shard 00001; el shard PLE de 10,73 GiB va en RAM):
  - UD-Q4_K_M: 22,0 GiB (recomendado para 24-32 GB VRAM).
  - UD-IQ4_XS: 19,1 GiB (20-24 GB VRAM, con margen para KV cache de 64K+).
  - GSQ-RCO-Q3_K: 15,5 GiB (16-20 GB VRAM).
  - UD-IQ2_XXS: 11,1 GiB (12-16 GB VRAM o solo CPU).
- GPU recomendadas: RTX 3090, 4090, 5090, RX 7900 XTX para Q4; RTX 4080, 4070 Ti Super, 5070 Ti para Q3; Mac con 36 GB o mas para Q4.
- Configuracion hibrida para portatiles de 8 GB VRAM con 32-48 GB de RAM: GSQ-RCO-Q3_K con `--n-cpu-moe 99` (unos 3,5 GiB en GPU).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio (auto-deteccion por ficheros en raiz), y en general cualquier runtime compatible con GGUF.
- Latencia y throughput: la model card cita 30 tok/s en el hardware de la demo y un bundle `.q4iq` de 525 tok/s; no se especifica la GPU usada para esa cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | BFCL 76,6 %, IFEval 95,3 %, BigCodeBench-Hard 20,3 % | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Plato-v5 (este) | 35B totales / 3B activos | 64K en configuracion de ejemplo | BFCL 89,1 %, IFEval 100 %, BigCodeBench-Hard 21,9 % | MITNC-1.0 (deltas) + Apache-2.0 (base) | Hugging Face (GGUF) |
| Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face (GGUF) |

No se dispone de datos de benchmarks frente a otros modelos MoE de tamano similar (por ejemplo, variantes de DeepSeek o Mixtral) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Al ser un finetune sobre una base MoE, los sesgos heredados de Qwen4-35B-A3B no se documentan en la model card.
- Riesgo de alucinacion no cuantificado; las tareas de codigo pueden producir APIs o funciones inexistentes si no se validan con tests.
- La licencia MITNC-1.0 (MIT + No Claude) restringe el uso con productos de Anthropic; para uso comercial hay que revisar el texto completo de la licencia en el repositorio.
- Los pesos base siguen bajo Apache-2.0, pero los deltas y la cuantizacion bajo MITNC-1.0, lo que obliga a cumplir ambas condiciones.
- El shard PLE (10,73 GiB) debe residir en RAM del sistema; no cargarlo correctamente degrada el rendimiento o impide la carga.
- La model card no documenta el dataset de entrenamiento ni si hubo RLHF/DPO, lo que dificulta auditar el comportamiento del ajuste.
- La cifra de parametros totales en metadatos del Hub (56,38B) no coincide con el nombre comercial (35B); conviene verificar el conteo real antes de planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Repo canonico con deltas y evaluaciones: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Version Heretic Uncensored: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Codigo: https://github.com/Clifford-Swartz/platos-key
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
