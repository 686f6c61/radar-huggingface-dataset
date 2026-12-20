# smoothovalrock/Qwen4-35B-A3B-Plato-v3

## Resumen

Qwen4-35B-A3B-Plato-v3 es un ajuste fino de tipo destilación del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario smoothovalrock (Clifford Swartz). El modelo se distribuye exclusivamente en formato GGUF (cuantizaciones UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_M y UD-Q4_K_XL) y también como deltas quirúrgicos en safetensors de 1,6 GB que se aplican sobre el GGUF oficial de Qwen4-35B-A3B sin tocar los expertos enrutados del MoE.

El objetivo declarado es mejorar la eficiencia de tokens ("faster thinking") manteniendo la precisión del modelo base, mediante destilación Procrustes de tres profundidades desde DeepSeek-V4.1-Flash-1017 y dos rondas de Dr. GRPO con penalización de longitud. El repositorio incluye dos variantes: una "Clean" (segura, orientada a agentes y tool calling) y una "Heretic v2" con ablación de rechazos (abliterated).

Es relevante porque demuestra una técnica de ajuste que evita la re-cuantización de los expertos MoE (un problema habitual al modificar modelos MoE cuantizados) y porque incluye evaluaciones reproducibles sobre 384 tareas held-out con métricas de ahorro de tokens. El nombre "35B-A3B" indica 35.000 millones de parámetros totales y 3.000 millones activos por token, aunque el autor advierte que el recuento de parámetros no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B; los deltas afectan solo a 410 matrices densas del tronco |
| Parametros totales | 35B (según nomenclatura del nombre; recuento no verificado por el autor) |
| Parametros activos | 3B (según nomenclatura del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_M, UD-Q4_K_XL (cada una en variante Clean y Heretic v2) |
| Idiomas soportados | en (inglés) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas, cuantización, RL y ablación; pesos base Qwen/Qwen4-35B-A3B bajo Apache-2.0 |
| Formato de pesos | GGUF (pre-construidos, en dos shards con PLE) y safetensors (deltas de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. El ajuste se realiza mediante deltas quirúrgicos que modifican únicamente 410 matrices densas del tronco, dejando intactos los expertos enrutados (routed MoE experts). Esto permite aplicar los deltas sobre un GGUF existente en unos 18 segundos en CPU y evitar la pérdida por re-cuantización de los expertos.

El entrenamiento combina dos técnicas: destilación Procrustes de tres profundidades entre familias desde DeepSeek-V4.1-Flash-1017, con 1.609 soluciones verificadas de traza más corta y 21.301 anclas; y dos rondas de Dr. GRPO on-policy con penalización de longitud. La variante Clean tiene un delta relativo máximo del 0,70 %. La variante Heretic v2 aplica además una ablación iterativa de dos pasadas con norma preservada y proyección biyectiva (script `diy_heretic_qwen4_v2.py`), con delta relativo máximo del 5,26 % y KL de 0,1067 frente al modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y resolución de problemas STEM (evaluado en MMLU-Pro STEM MCQ).
- Generación de código (BigCodeBench Hard, LiveCodeBench v6) y de RTL Verilog a partir de especificaciones (VerilogEval).
- Tool calling y llamadas paralelas a funciones (evaluado en BFCL).
- Seguimiento estricto de instrucciones con restricciones (IFEval, 100 % en ambas variantes).
- Flujos agénticos, shell y uso de herramientas MCP (recomendado para la variante Clean).
- Modo de razonamiento extendido con reducción de tokens de pensamiento (etiquetas think), con ahorros medidos de entre el 15,6 % y el 20,0 % en tokens totales.
- Variante Heretic v2 con menor tasa de rechazos (4,69 % en modo no-thinking) para uso interactivo, coding e investigación.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés con tool calling para consultar sistemas internos; la variante Clean mantiene el comportamiento seguro del modelo base y reduce el consumo de tokens por respuesta.
- Agentes de shell y MCP: la variante Clean está optimizada para flujos agénticos con herramientas externas; el ahorro de tokens en BFCL (85,9 % de acierto con un 21,2 % menos de tokens) reduce coste y latencia en bucles multi-paso.
- Generación de código en producción: soporta tool calling y generación de código evaluada en BigCodeBench Hard y LiveCodeBench v6; puede integrarse en pipelines de CI/CD para sugerencias de parche o generación de tests.
- Generación de RTL Verilog: el modelo obtiene un 82,8 % en VerilogEval (spec-to-RTL) en la variante Clean, adecuado para prototipado de hardware a partir de especificaciones en lenguaje natural.
- Asistentes con instrucciones estrictas: con un 100 % en IFEval, es útil en tareas donde el formato de salida o las restricciones son críticas (extracción estructurada, informes con plantilla).
- Investigación sobre seguridad y alineación: la variante Heretic v2, con ablación documentada y script reproducible, sirve para estudiar el efecto de la ablación de rechazos sobre el rendimiento y la tasa de negativas.
- Despliegue local en estaciones de trabajo: las cuantizaciones UD-IQ4_XS (29,84 GB) y UD-IQ4_NL (30,83 GB) permiten ejecutar el modelo en equipos con GPU de 32-48 GB de VRAM mediante llama.cpp o LM Studio.

## Benchmarks y rendimiento

Evaluación sobre 384 tareas held-out disjuntas, greedy (temp=0), límite de 8192 tokens. Se muestra el acierto y, entre paréntesis, la media de tokens generados.

| Tarea (64 tareas cada una) | Qwen4-35B-A3B base | Plato-v3 Clean | Plato-v3 Heretic v2 |
|---|---|---|---|
| BFCL (tool calls paralelas) | 49/64 (76,6 %), 185 tok | 55/64 (85,9 %), 146 tok (-21,2 %) | 56/64 (87,5 %), 139 tok (-24,7 %) |
| BigCodeBench Hard | 13/64 (20,3 %), 2.011 tok | 12/64 (18,8 %), 1.255 tok (-37,6 %) | 14/64 (21,9 %), 894 tok (-55,5 %) |
| LiveCodeBench v6 | 7/64 (10,9 %), 7.524 tok | 8/64 (12,5 %), 6.925 tok (-8,0 %) | 10/64 (15,6 %), 6.815 tok (-9,4 %) |
| VerilogEval (spec-to-RTL) | 53/64 (82,8 %), 268 tok | 53/64 (82,8 %), 199 tok (-25,8 %) | 51/64 (79,7 %), 195 tok (-27,1 %) |
| IFEval (restricciones estrictas) | 61/64 (95,3 %), 432 tok | 64/64 (100 %), 231 tok (-46,5 %) | 64/64 (100 %), 248 tok (-42,7 %) |
| MMLU-Pro STEM MCQ | 56/64 (87,5 %), 531 tok | 56/64 (87,5 %), 486 tok (-8,5 %) | 57/64 (89,1 %), 469 tok (-11,8 %) |
| Global (384 tareas) | 239/384 (62,24 %), 1.825 tok | 248/384 (64,58 %), 1.540 tok (-15,6 %) | 252/384 (65,62 %), 1.460 tok (-20,0 %) |

La variante Heretic v2 muestra una mejora neta de +13 tareas (p=0,053) frente al base. Los datos provienen del informe `reports/qwen4_v3_final_report.json` del propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: las cuantizaciones IQ4 ocupan 29,84-30,83 GB y las Q4_K 32,77-33,75 GB en disco, por lo que se necesita VRAM equivalente más overhead de contexto KV cache; no se especifica el overhead concreto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, encajan tarjetas con 32-48 GB (por ejemplo, A6000, L40S, RTX A6000) o configuraciones multi-GPU.
- GPU de consumo: las cuantizaciones IQ4 no caben en tarjetas de 24 GB sin offload a CPU; no se confirma compatibilidad con RTX 4090 sin partición.
- Opciones de despliegue: llama.cpp (`llama-server --jinja -ngl 99`), LM Studio (repos "1-click") y cualquier runtime compatible con GGUF; la aplicación de deltas se hace en CPU en unos 18 segundos.
- Latencia y throughput: no disponible; el ahorro de tokens medido (15,6-20,0 %) implica una reducción proporcional de tiempo de generación a igual throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Plato-v3 | 35B totales / 3B activos (no verificado) | no disponible | 65,62 % global (Heretic v2), 64,58 % (Clean) en 384 tareas | MITNC-1.0 (deltas) + Apache-2.0 (base) | GGUF y deltas safetensors en HF |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | 62,24 % global en las mismas 384 tareas | Apache-2.0 | HF oficial de Qwen |
| Qwen4-35B-A3B-Plato-v5 | no disponible (mismo base) | no disponible | 89,1 % BFCL, 100 % IFEval, +71 % LiveCodeBench v6 (según el autor) | no disponible | GGUF en HF (sucesor de v3) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado por el autor.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- La variante Heretic v2 reduce los rechazos (4,69 % en modo no-thinking), lo que implica un menor filtrado de contenido sensible; debe revisarse antes de uso en producción.
- La licencia MITNC-1.0 incluye la cláusula "No Claude", que restringe el uso con determinados sistemas; los pesos base siguen bajo Apache-2.0, por lo que las obligaciones de ambas licencias deben revisarse.
- El modelo está marcado como "superseded" por Plato-v5, que según el autor mejora BFCL, IFEval y LiveCodeBench; v3 puede no recibir mantenimiento.
- Los benchmarks se limitan a 64 tareas por categoría con decodificación greedy; la varianza estadística es apreciable (la mejora global de Heretic v2 tiene p=0,053).
- Riesgo de alucinación no cuantificado en la información disponible.
- El repositorio ocupa 196,7 GB, por lo que la descarga completa de todas las cuantizaciones es pesada; conviene descargar solo la variante necesaria.
- No se especifica la longitud de contexto efectiva ni el comportamiento con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial del base (fuente de las cuantizaciones): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Sucesor Plato-v5: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Plato-v5 Coding GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Plato-v5 Heretic Uncensored GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Colección Plato: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
