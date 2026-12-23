# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5-Coding-GGUF es una cuantizacion GGUF de un fine-tuning del modelo MoE Qwen4-35B-A3B (35B parametros totales, 3B activos) desarrollado por smoothovalrock (Clifford Swartz). El ajuste destila capacidades de codigo y de llamada a herramientas en paralelo de DeepSeek-V4.1-Flash-1214 sobre la base Qwen, con el objetivo de reducir el "bloat" de razonamiento (etiquetas think) y acelerar las respuestas.

El modelo esta orientado a agentes de programacion locales (OpenCode, Cline, Roo, LM Studio) y se distribuye en multiples niveles de cuantizacion (UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS) con un shard adicional IQ4_NL para la tabla PLE (n-gram) y un proyector de vision mmproj-BF16. Segun la model card, reduce entre un 28% y un 53% los tokens de razonamiento y acelera las respuestas entre 1,4x y 2,1x respecto al modelo base.

La relevancia actual radica en que permite ejecutar un MoE de 35B con solo 3B activos en GPUs de consumo (desde 8 GB de VRAM con offload de expertos a CPU), manteniendo mejoras medibles en benchmarks de codigo y tool calling frente al Qwen4-35B-A3B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, con tabla PLE (n-gram) y proyector de vision |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B nominales segun nombre del modelo |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | No disponible (la model card menciona soporte para 64K+ de KV cache en configuraciones de 20-24 GB) |
| Tipos de cuantizacion | UD-Q4_K_M (22,0 GiB), UD-IQ4_XS (19,1 GiB), GSQ-RCO-Q3_K (15,5 GiB), UD-IQ2_XXS (11,1 GiB), shard PLE IQ4_NL (10,73 GiB), proyector mmproj-BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas, cuantizacion y trabajo derivado; pesos base Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards divididos en 00001-of-00002 y 00002-of-00002 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 35B parametros totales y 3B activos. Sobre esa base, el autor aplica un fine-tuning que destila comportamiento de codigo y llamada a herramientas en paralelo desde DeepSeek-V4.1-Flash-1214. Segun la model card, el ajuste modifica solo 410 matrices densas del tronco (en Q8_0/Q6_K) y 40 routers MoE en FP32, sin tocar los expertos enrutados cuantizados, lo que evita perdida por re-cuantizacion de expertos.

El objetivo del ajuste es reducir la verbosidad en las etiquetas think y mejorar la eficiencia de tokens en tareas de codigo, formato estricto y tool calling. La model card reporta reducciones de entre 28% y 53% en tokens de razonamiento y aceleraciones de 1,4x a 2,1x. El repo incluye tambien un proyector de vision (mmproj-BF16.gguf), lo que indica soporte multimodal heredado de la base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think reducidas).
- Generacion de codigo en multiples lenguajes, incluyendo Python y Verilog (spec-to-RTL).
- Llamada a herramientas en paralelo (parallel tool calling), con mejora reportada de 76,6% a 89,1% en BFCL.
- Cumplimiento estricto de formato (IFEval 100,0% tras el ajuste).
- Soporte de agentes y razonamiento multi-paso, orientado a entornos como OpenCode, Cline y Roo.
- Capacidades de vision mediante el proyector mmproj-BF16 incluido en el repo.
- Soporte multilingue limitado al ingles segun los metadatos del modelo.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp / LM Studio.

## Casos de uso

- Agentes de programacion locales: el modelo puede integrarse en OpenCode, Cline o Roo para generar y editar codigo con tool calling en paralelo, aprovechando su bajo consumo de tokens de razonamiento y su ventana de contexto amplia.
- Generacion de codigo en pipelines de CI/CD: con IFEval al 100% y soporte de formato estricto, es adecuado para producir parches y scripts con salida JSON verificable.
- Diseno de hardware (spec-to-RTL): su rendimiento en VerilogEval (85,9%) lo hace util para generar modulos Verilog a partir de especificaciones.
- Asistentes de codigo en estaciones de trabajo con GPU de consumo: las cuantizaciones UD-Q4_K_M (22 GiB) y GSQ-RCO-Q3_K (15,5 GiB) permiten ejecutarlo en RTX 4090, 3090 o 5090 con latencia aceptable.
- Despliegue en portatiles con 8 GB de VRAM: con GSQ-RCO-Q3_K y `--n-cpu-moe 99`, la atencion queda en GPU y los expertos en RAM, habilitando inferencia local en equipos modestos.
- Evaluacion de agentes multi-paso: su mejora en BFCL y LiveCodeBench v6 (+71% relativo) lo hace candidato para prototipos de agentes que encadenan llamadas a herramientas.
- Analisis de imagenes con el proyector de vision: el mmproj-BF16 permite tareas multimodales basicas junto con el modelo de texto.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B base | Plato v5 | Mejora |
|---|---|---|---|
| BFCL (parallel tool calling) | 76,6% | 89,1% | -16% tokens |
| IFEval (strict formatting) | 95,3% | 100,0% | -47% tokens (1,9x mas rapido) |
| BigCodeBench-Hard | 20,3% | 21,9% | -53% tokens (2,1x mas rapido, 0 truncamientos) |
| VerilogEval (spec-to-RTL) | 82,8% | 85,9% | -39% tokens (1,6x mas rapido) |
| LiveCodeBench v6 | 10,9% | 18,8% | +71% relativo |
| Overall (384 tareas held-out) | 62,24% | 67,19% | +19 solves netos, McNemar p=0,00794, -27,5% tokens |

La model card reporta tambien un ejemplo cualitativo en BigCodeBench-Hard #53: el modelo base consume 1.636 tokens (54,5 s a 30 tok/s) frente a 329 tokens (11,0 s) de Plato v5, una aceleracion de 5,0x.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - UD-Q4_K_M: 22,0 GiB (opcion por defecto para 24 GB).
  - UD-IQ4_XS: 19,1 GiB (margen para KV cache de 64K+).
  - GSQ-RCO-Q3_K: 15,5 GiB.
  - UD-IQ2_XXS: 11,1 GiB.
- El shard 00002 (10,73 GiB, tabla PLE IQ4_NL) se recomienda cargar en RAM del sistema con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: RTX 3090, 4090, 5090, RX 7900 XTX para UD-Q4_K_M; RTX 4080, 4070 TiS, 5070 Ti, RX 7800 XT, 9070 XT para GSQ-RCO-Q3_K; portatiles con 8 GB de VRAM y 32-48 GB de RAM para GSQ-RCO-Q3_K con `--n-cpu-moe 99`.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio (auto-deteccion de los GGUF en raiz), OpenCode, Cline, Roo, JAC.
- Samplers recomendados: temperature 0,6 (0,0 para CI/benchmarks), top_k 20, top_p 0,95, min_p 0,0, repeat_penalty 1,0 (desactivado).
- Latencia y throughput: la model card cita 30 tok/s en el hardware del ejemplo comparativo; no se detallan mas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v5 (este) | 35B totales / 3B activos | No disponible (64K+ KV cache) | Overall 67,19% en 384 tareas; BFCL 89,1%; IFEval 100% | MITNC-1.0 (deltas) / Apache-2.0 (base) | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Overall 62,24%; BFCL 76,6%; IFEval 95,3% | Apache-2.0 | HF |
| Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF | 35B totales / 3B activos | No disponible | No disponible | No disponible | GGUF en HF |
| Muse-Glimmer-1.5-30B-Plato-v2-GGUF (denso) | 30B densos | No disponible | No disponible | No disponible | GGUF en HF |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- La licencia MITNC-1.0 incluye la clausula "No Claude", que restringe el uso del trabajo derivado en productos o servicios de Anthropic; los pesos base siguen bajo Apache-2.0.
- El ajuste se basa en destilacion desde DeepSeek-V4.1-Flash-1214; no se detallan sesgos especificos introducidos por el proceso.
- Riesgo de alucinacion inherente a modelos de 35B en tareas de codigo y tool calling; la model card no reporta tasas de error en produccion.
- El uso de `repeat_penalty > 1.0` degrada la indentacion, identificadores y argumentos JSON en modelos MoE de codigo; se recomienda desactivarlo.
- La longitud de contexto maxima no esta especificada; las recomendaciones de KV cache de 64K+ son orientativas.
- El shard PLE de 10,73 GiB debe residir en RAM del sistema, lo que incrementa los requisitos de memoria total.
- No se han publicado datos de sesgos, toxicidad ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Repositorio canonico (deltas + informes): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Variante uncensored: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Hermano denso 30B: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Codigo (platos-key): https://github.com/Clifford-Swartz/platos-key
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Demo en video: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF/resolve/main/assets/plato-v5-demo-7x.mp4
