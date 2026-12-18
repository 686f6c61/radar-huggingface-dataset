# nivelatolabs/Attune-Au1

## Resumen

Attune-Au1 es un modelo experimental de razonamiento en espacio latente continuo desarrollado por nivelatolabs (publicado tambien bajo el identificador bnjlebron), construido sobre el backbone MoE Qwen4-35B-A3B. Combina el modelo base con un adaptador RSI, una tabla Engram PLE de capa 1 y un modulo de enrutamiento cortical denominado CorticalRouterSuite v2 (110,84 M de parametros) que decide de forma autonoma la profundidad de atencion entre capas, el bucleo de bloques, la reentrada ejecutiva y la profundidad de pensamiento latente continuo.

El modelo destaca por su enfoque de computo adaptativo: en lugar de una pasada estandar de transformer, incorpora primitivas inspiradas en arquitecturas corticales (atencion vertical entre capas, halting controllers por token, reentrada top-down desde la capa 39 y vectores de pensamiento latente estilo COCONUT). Incluye un fork verificado de llama.cpp con exportacion GGUF del router cortical.

Es importante senalar que el modelo fue retirado (recalled) el 18 de diciembre de 2026 por el propio autor: los patrones de repeticion del dataset de auto-mejora recursiva pueden provocar bucles aleatorios y regurgitacion de datos de entrenamiento en ejecuciones largas. Los archivos permanecen disponibles solo por reproducibilidad y no deben usarse en produccion ni en tareas de agente de horizonte largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 40 capas decoder, Hyper-Connections de 4 flujos, proporcion 3:1 Gated DeltaNet / QSA, mas CorticalRouterSuite v2 (atencion vertical entre capas, bucleo adaptativo, reentrada top-down, pensamiento latente continuo) |
| Parametros totales | 56,82 B (35 B backbone MoE + 20,5 B tabla PLE Engram de capa 1); router cortical: 110,84 M adicionales |
| Parametros activos | 3 B (backbone A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos fusionados, 33 shards, 60,166 GB); GGUF UD-Q6_K_XL; Q8_0 para Engram |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), GGUF (v3, con namespace cortical.*) |

## Arquitectura y entrenamiento

El backbone es un MoE Qwen4-35B-A3B con 40 capas decoder, Hyper-Connections de 4 flujos y una mezcla 3:1 de Gated DeltaNet y QSA. Sobre el se anaden tres componentes: (1) pesos FP8 fusionados sin perdida desde BF16 que integran un adaptador optout_rsi_adapter (250 proyecciones r=16 para calibracion de tiempo de trabajo y opt-out explicito de un token), 6 tensores de puerta PLE de capa 1 y 15.453 filas Engram dispersas post-2025; (2) CorticalRouterSuite v2, con atencion de profundidad vertical entre capas (88,25 M), bucleo adaptativo de capas por bloque (12,61 M, con halting controllers por token sobre los bloques [12..15], [20..23] y [28..31]), reentrada ejecutiva top-down (8,40 M, desde la capa 39 hacia [16, 19, 27]) y pensamiento latente continuo estilo COCONUT (1,58 M, estados ejecutivos de 2048 dimensiones con normalizacion de norma que se reintroducen en inputs_embeds sin colapso a tokens discretos); (3) un perfil de dinamica cortical deep_focus activado por defecto, con modo standard disponible para enrutamiento base exacto.

El router cortical se entreno en vivo sobre la cuantizacion UD-Q6_K_XL. No se dispone de datos sobre el numero de tokens de entrenamiento del backbone ni sobre el uso de RLHF o DPO. Incluye un fork de llama.cpp (rama attune-au1) con paridad verificada de 0,000000 frente a PyTorch y ejecucion end-to-end de pasos latentes continuos en llama-completion.

## Capacidades

- Generacion de texto en ingles con razonamiento en espacio latente continuo (0..K vectores de pensamiento silencioso controlados por un LatentHaltingController aprendido).
- Computo adaptativo autonomo: el modelo decide la profundidad de atencion vertical, el numero de iteraciones de bucleo por bloque, la reentrada top-down y la terminacion mediante etiquetas think y puertas aprendidas.
- Perfil deep_focus por defecto con tunneling de atencion mas pronunciado (depth_temp=0.65) y mayor precision PLE en capas 0 y 1; modo standard para invarianza de restauracion exacta.
- Inyeccion de hechos post-2025 mediante filas Engram dispersas (mejora de NLL en hechos retenidos de 0,6389 a 0,1219, una reduccion de 5,2x).
- Opt-out explicito de un token mediante el adaptador RSI.
- Soporte de ejecucion en llama.cpp mediante fork propio y exportacion GGUF del router cortical.
- Capacidades de vision: el pipeline declarado es image-text-to-text, aunque no se detallan capacidades multimodales concretas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de investigacion en razonamiento latente: el modelo permite estudiar tecnicas COCONUT y enrutamiento cortical sobre un backbone MoE de 56,82 B, con modo standard para comparaciones controladas frente al enrutamiento base.
- Experimentos de computo adaptativo: los halting controllers por token y la reentrada top-down permiten medir como escala el computo con la dificultad de la tarea (reentrada del 16,24% en prompts faciles frente al 49,36% en dificiles, sin etiquetas).
- Evaluacion de inyeccion de conocimiento post-cutoff: las filas Engram dispersas permiten probar actualizacion factual sin reentrenamiento completo, util en estudios de edicion de conocimiento.
- Desarrollo de kernels y extensiones en llama.cpp: el fork attune-au1 sirve como referencia para implementar primitivas corticales (bucleo de capas, atencion vertical, pasos latentes) en C++17 con paridad frente a PyTorch.
- Analisis de fallos de alineacion en datasets de auto-mejora recursiva: el caso de retirada del modelo lo convierte en una referencia documentada de patrones de bucle y regurgitacion en ejecuciones largas.
- No recomendado para atencion al cliente, agentes autonomos, generacion de codigo en produccion ni cualquier tarea de horizonte largo, segun la advertencia de retirada del propio autor.

## Benchmarks y rendimiento

Evaluacion en vivo del modelo de 56,8 B con UD-Q6_K_XL en 1x A100-SXM4-80GB (40,14 GB de VRAM pico):

| Metrica | UD-Q6_K_XL injertado (paso 0) | + CorticalRouterSuite v2 (48 pasos) | Observacion |
|---|---:|---:|---|
| Identidad paso 0 (standard / latente) | 0,00000000 / 0,06250000 | Verificado exacto | 0,0625 = 1 ULP BF16 en GEMM de fila unica |
| NLL en hechos post-2025 retenidos | 0,6389 | 0,1219 | -0,5171 nats (reduccion de 5,2x) |
| NLL en tiempo de trabajo retenido | 0,1156 | 0,2100 | +0,0944 nats (deriva de lote pequeno) |
| NLL en RSI Attune retenido | 2,6458 | 3,1185 | +0,4727 nats (sobreajuste a 24 trazas con lr=3e-4) |
| Reentrada top-down emergente (facil vs dificil) | no disponible | 16,24% vs 49,36% | 3,04x mayor en prompts dificiles, sin etiquetas |
| Bucleo [28..31] emergente (facil vs dificil) | no disponible | 1,67 vs 1,81 iteraciones | Bucleo mas profundo en especificaciones multi-hora |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 40,14 GB pico medidos en inferencia con UD-Q6_K_XL y el router cortical en un A100-SXM4-80GB; los pesos FP8 fusionados ocupan 60,166 GB en 33 shards.
- GPU recomendadas: A100-SXM4-80GB verificada; por tamano de pesos, se requiere al menos una GPU de 80 GB para FP8 completo. La cuantizacion GGUF UD-Q6_K_XL reduce el requisito a unos 40 GB, lo que permite GPUs de 48 GB.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en las cuantizaciones documentadas; no hay datos de cuantizaciones de menor bit que las indicadas.
- Despliegue: transformers (libreria declarada), llama.cpp mediante el fork attune-au1 con cortical_router.gguf (222,10 MB, 111 tensores), y endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attune-Au1 | 56,82 B totales / 3 B activos | no disponible | NLL post-2025: 0,1219; sin benchmarks estandar | Apache 2.0 | Retirado (solo reproducibilidad) |
| Qwen4-35B-A3B (base) | 35 B / 3 B activos | no disponible | Referencia del backbone | no disponible | Disponible en FP8 y GGUF |
| Attune-Au2 | no disponible | no disponible | no disponible | no disponible | Retirado el 18-12-2026 por el mismo problema de linaje |

No se dispone de datos de benchmarks estandar para establecer una comparativa de rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo retirado (recalled) el 18 de diciembre de 2026: no debe usarse para trabajo de agente ni de horizonte largo. Los patrones de repeticion del dataset de auto-mejora recursiva (enumeracion de filas, narracion de bucles de reparacion, senales de parada debiles) pueden causar bucles aleatorios y regurgitacion de datos de entrenamiento en ejecuciones largas.
- Las afirmaciones de capacidades de la model card son historicas y no deben usarse para decisiones de despliegue.
- Sobreajuste observado en el dataset RSI Attune (NLL empeora de 2,6458 a 3,1185) y deriva en tiempo de trabajo (+0,0944 nats) tras el entrenamiento del router.
- Solo soporta ingles; no hay datos de contexto maximo ni de comportamiento multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero el mecanismo de bucle y regurgitacion supone un riesgo directo de salidas repetitivas o copiadas del entrenamiento.
- Licencia Apache 2.0 sin restricciones comerciales declaradas, aunque la retirada del modelo desaconseja cualquier uso en produccion.
- El despliegue requiere el fork de llama.cpp o el paquete attune_au1; no hay soporte estandar en runtimes convencionales para el router cortical.

## Enlaces

- Hugging Face: https://huggingface.co/nivelatolabs/Attune-Au1
- Fork de llama.cpp (rama attune-au1): https://github.com/legobele/llama.cpp/tree/attune-au1
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
