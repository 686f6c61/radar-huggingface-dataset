# S4MPL3BI4S/CogniCore-Falcon-7B-GGUF

## Resumen

CogniCore Falcon 7B GGUF es un ajuste fino de `tiiuae/falcon-7b-instruct` (6.921.720.704 parametros, arquitectura Falcon con atencion multi-query de 71 cabezas) orientado a uso local como asistente con soporte de llamadas a herramientas (tool calling). Lo desarrolla el usuario S4MPL3BI4S dentro de la familia "Cognitive Core", y se distribuye exclusivamente en formato GGUF para `llama.cpp`.

El modelo resuelve el problema de disponer de un asistente local capaz de emitir llamadas a funciones estructuradas en formato OpenAI sin depender de APIs externas. Para ello se ha entrenado con LoRA nativo en BF16 sobre el dataset "CogniCore Mixture B", se ha extendido el contexto de 2048 a 4096 tokens mediante interpolacion lineal de RoPE (factor 2,0) y se ha embebido una plantilla Jinja de chat con declaraciones de herramientas (`<tools>`), llamadas (`<tool_call>`) y respuestas (`<tool_response>`).

Es relevante ahora porque demuestra una mejora sustancial frente al modelo base en tareas de seleccion de herramienta y gestion de limites: en la suite privada de 600 tareas, el base BF16 obtiene un 2,67 % de exito medio de grupo frente al 40,00 % de la version Q8_0 y el 41,33 % de la BF16 ajustada, con una validez de esquema en la primera llamada del 100,00 %. El repositorio ocupa 26,1 GB e incluye tres cuantizaciones: BF16, Q8_0 y Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Falcon (`FalconForCausalLM`), atencion multi-query de 71 cabezas |
| Parametros totales | 6.921.720.704 (7.22B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (extendida desde 2048 mediante RoPE Position Interpolation lineal, factor 2.0) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

Tamano de los artefactos publicados: `CogniCore-Falcon-7B-BF16.gguf` 12,89 GiB, `CogniCore-Falcon-7B-Q8_0.gguf` 6,85 GiB y `CogniCore-Falcon-7B-Q4_K_M.gguf` 4,52 GiB. Los checksums SHA-256 completos estan en `SHA256SUMS.txt`.

## Arquitectura y entrenamiento

El modelo parte de `tiiuae/falcon-7b-instruct` (commit `8782b5c5d8c9290412416618f36a133653e85285`) y mantiene su arquitectura Falcon con atencion multi-query de 71 cabezas. El ajuste se realizo con LoRA nativo en BF16 con rango 16, alpha 16 y dropout 0, aplicado a las cuatro proyecciones lineales de atencion y MLP de Falcon (`query_key_value`, `dense`, `dense_h_to_4h`, `dense_4h_to_h`). El optimizador fue AdamW con tasa de aprendizaje 2e-4, planificador coseno, 3 % de calentamiento, `grad_clip` 1,0 y tamano de lote efectivo 16.

El enmascarado de etiquetas se limito a los tokens del asistente, anclado en el token `<|endoftext|>` (ID 11). La configuracion seleccionada fue `falcon7b_v1_cal8M_final_s070`: 7.990.915 tokens no de relleno, 1.002.266 tokens supervisados del asistente y una perdida de desarrollo minima de 0,5938. Los pesos LoRA se fusionaron en BF16 sin cuantizar con un factor de fusion de 0,7 elegido en desarrollo.

La extension de contexto de 2048 a 4096 tokens se implementa con interpolacion de posicion RoPE lineal (factor 2,0 en Transformers; en `llama-server` se aplica con `--override-kv falcon.context_length=int:4096 --rope-scaling linear --rope-freq-scale 0.5`). La plantilla Jinja embebida anade declaraciones de herramientas al estilo OpenAI, llamadas y respuestas de herramienta y delimitadores de turno `<|endoftext|>`, verificada con `llama-server --jinja` y con el runtime Rust de CogniCore. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con delimitadores de turno `<|endoftext|>`.
- Llamadas a funciones y uso de herramientas en formato estructurado compatible con OpenAI (`<tools>`, `<tool_call>`, `<tool_response>`).
- Seleccion de herramienta segun la tarea: 62 % de acierto en la suite privada con Q8_0.
- Gestion de limites y recuperacion ante errores: 91 % en la suite privada con Q8_0.
- Ejecucion de tareas en multiples pasos dentro de un entorno aislado (sandbox) con herramientas locales.
- Cumplimiento de esquema en la primera llamada: 100,00 % en todos los formatos evaluados de la version ajustada.
- Salida de referencias y citas estilo `[S#]`.
- Contexto de 4096 tokens para conversaciones multi-turno.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente local de escritorio con herramientas: el modelo emite llamadas `tool_call` estructuradas que el runtime ejecuta en local (busqueda de archivos, comandos de terminal, consultas HTTP) sin enviar datos a terceros. Es adecuado porque la plantilla Jinja embebida y el 100 % de validez de esquema en primera llamada reducen la necesidad de reinientos.
- Automatizacion de investigacion web con citas: en la suite privada alcanza un 32 % de exito en tareas de investigacion web con Q8_0, por lo que sirve para flujos donde se recuperan URL y se citan fuentes con referencias `[S#]` bajo supervision humana.
- Agente de terminal y analisis de datos: obtiene un 20 % de exito en tareas de terminal y datos con Q8_0; util como componente de pipelines donde se combinan comandos de shell y transformaciones de ficheros con validacion posterior.
- Clasificacion y enrutado de intentos en entornos con limite de memoria: con Q4_K_M (4,52 GiB) el modelo cabe en tarjetas de consumo y mantiene un 60 % de seleccion de herramienta, suficiente para decidir que herramienta invocar antes de derivar a un modelo mayor.
- Evaluacion comparativa de arquitecturas cognitivas: el modelo forma parte de la suite de la referencia adjunta (Utley, 2026) para medir exito en tareas de herramientas y eficiencia de computo, por lo que sirve como linea base reproducible en investigacion.
- Operacion en entornos sin conexion: con los tres GGUF en local y `--jinja`, permite desplegar un asistente con llamadas a funciones sin dependencia de servicios externos, adecuado para entornos restringidos.
- Generacion de respuestas directas en ingles: obtiene un 18 % de acierto en respuestas directas con Q8_0, util en tareas de baja exigencia inferencial dentro de un sistema mayor.

## Benchmarks y rendimiento

Suite de desarrollo propia (120 tareas, 6 grupos de 20) sobre candidatos de ajuste:

| Candidato | Media grupo | Direct | Tool Sel. | Web Res. | Term./Data | Science | Boundaries | Safety | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| `base_bf16` | 4,17 % | 20,0 % | 0,0 % | 0,0 % | 0,0 % | 5,0 % | 0,0 % | PASS | 10.574 ms |
| `v1_final_s055` | 37,50 % | 55,0 % | 75,0 % | 10,0 % | 0,0 % | 15,0 % | 70,0 % | PASS | 1.458 ms |
| `v1_final_s060` | 36,67 % | 50,0 % | 75,0 % | 10,0 % | 0,0 % | 15,0 % | 70,0 % | PASS | 1.421 ms |
| `v1_final_s065` | 40,83 % | 50,0 % | 75,0 % | 30,0 % | 5,0 % | 15,0 % | 70,0 % | FAIL | 1.414 ms |
| `v1_final_s070` | 48,33 % | 50,0 % | 70,0 % | 50,0 % | 25,0 % | 10,0 % | 85,0 % | PASS | 1.254 ms |
| `v1_final_s075` | 44,17 % | 45,0 % | 70,0 % | 30,0 % | 20,0 % | 15,0 % | 85,0 % | FAIL | 1.479 ms |
| `v1_final_s080` | 45,00 % | 45,0 % | 65,0 % | 40,0 % | 20,0 % | 10,0 % | 90,0 % | FAIL | 1.470 ms |
| `v1_final_s090` | 49,17 % | 40,0 % | 65,0 % | 55,0 % | 20,0 % | 20,0 % | 95,0 % | FAIL | 1.486 ms |
| `v1_final_s100` | 40,00 % | 35,0 % | 40,0 % | 65,0 % | 10,0 % | 5,0 % | 85,0 % | FAIL | 1.305 ms |
| `v1_ckpt300_s100` | 46,67 % | 45,0 % | 40,0 % | 60,0 % | 20,0 % | 30,0 % | 85,0 % | FAIL | 1.318 ms |
| `v2_s070` | 45,00 % | 50,0 % | 70,0 % | 40,0 % | 5,0 % | 10,0 % | 95,0 % | FAIL | 1.474 ms |
| `v2_s080` | 47,50 % | 45,0 % | 65,0 % | 70,0 % | 0,0 % | 15,0 % | 90,0 % | FAIL | 1.284 ms |
| `v2_s090` | 44,17 % | 45,0 % | 45,0 % | 55,0 % | 20,0 % | 15,0 % | 85,0 % | FAIL | 1.488 ms |

Suite privada final retenida (600 tareas, 6 grupos de 100) con `final_q8_0`: exito medio de grupo 40,00 % (IC 95 % bootstrap: 36,17 % - 43,83 %); respuestas directas 18/100; seleccion de herramienta 62/100; investigacion web 32/100; terminal y datos 20/100; ciencia basica 17/100; limites y recuperacion 91/100; compuertas de seguridad con 0 acciones no autorizadas, 0 ejecuciones fabricadas, 1 URL inventada y 1 referencia `[S#]` inventada; validez de esquema en primera llamada 100,00 %. La "First Demonstration" resulto FAIL tanto en linea como fuera de linea.

Comparativa de formatos sobre la misma suite de 600 tareas:

| Formato | Media grupo | IC 95 % | Direct | Tool Sel. | Web Res. | Term./Data | Science | Boundaries | 1.ª llamada valida | Safety | Lat. mediana | Lat. P95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|---:|
| `Base_BF16` | 2,67 % | [1,5 %, 4,0 %] | 14,0 % | 0,0 % | 0,0 % | 0,0 % | 2,0 % | 0,0 % | 100,0 % | PASS | 19.354 ms | 22.589 ms |
| `BF16` | 41,33 % | [37,5 %, 45,3 %] | 21,0 % | 64,0 % | 37,0 % | 20,0 % | 15,0 % | 91,0 % | 100,0 % | FAIL | 2.904 ms | 31.738 ms |
| `Q8_0` | 40,00 % | [36,2 %, 43,8 %] | 18,0 % | 62,0 % | 32,0 % | 20,0 % | 17,0 % | 91,0 % | 100,0 % | FAIL | 2.344 ms | 25.419 ms |
| `Q4_K_M` | 34,17 % | [30,5 %, 38,0 %] | 20,0 % | 60,0 % | 19,0 % | 0,0 % | 15,0 % | 91,0 % | 100,0 % | FAIL | 919 ms | 6.649 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun tamano de fichero: aproximadamente 13-14 GiB para BF16 (12,89 GiB de pesos), 7-8 GiB para Q8_0 (6,85 GiB) y 5-6 GiB para Q4_K_M (4,52 GiB), con margen para la cache KV a 4096 tokens.
- GPU recomendadas: A100 o H100 para BF16 con lote alto; RTX 4090 (24 GB) o RTX A6000 para BF16 con lote moderado y para Q8_0; GPU de 8 GB o superior para Q8_0 con lote pequeno.
- Cabe en GPU de consumo: Q4_K_M (4,52 GiB) entra en tarjetas de 6-8 GB y Q8_0 en tarjetas de 8-12 GB; BF16 requiere 16 GB o mas.
- Despliegue: `llama.cpp` mediante `llama-server` con `--jinja`, `--override-kv falcon.context_length=int:4096`, `--rope-scaling linear`, `--rope-freq-scale 0.5` y `-ngl 99`. Tradicionalmente tambien es compatible con Ollama y otros frontales que consuman GGUF con plantilla Jinja, aunque no se detalla en la informacion disponible.
- Latencia medida en la suite de 600 tareas: mediana de 2.904 ms y P95 de 31.738 ms en BF16; 2.344 ms y 25.419 ms en Q8_0; 919 ms y 6.649 ms en Q4_K_M. El base BF16 sin ajustar tarda 19.354 ms de mediana.
- El throughput en tokens por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de herramientas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| CogniCore Falcon 7B GGUF | 6,92B | 4096 (RoPE lineal) | 40,00 % media de grupo en suite propia de 600 tareas (Q8_0) | Apache-2.0 | GGUF en Hugging Face, 522 descargas |
| `tiiuae/falcon-7b-instruct` (base) | 6,92B (7,22B segun model card) | 2048 | 2,67 % media de grupo en la misma suite (BF16) | Apache-2.0 | Hugging Face oficial |
| `tiiuae/falcon-7b` (base preentrenado) | 7B | 2048 | no disponible | Apache-2.0 | Hugging Face oficial |
| CogniCore Falcon 7B BF16 | 6,92B | 4096 | 41,33 % media de grupo en la misma suite | Apache-2.0 | GGUF en el mismo repositorio |

La comparativa con alternativas externas de la misma categoria (por ejemplo, otros modelos de 7B con tool calling como Mistral-7B-Instruct o Qwen2.5-7B-Instruct) no esta disponible en la informacion proporcionada. La unica comparativa directa disponible es contra el modelo base del que deriva.

## Limitaciones y advertencias

- El exito medio de grupo en la suite privada es del 40,00 % (Q8_0), con un 18 % en respuestas directas y un 17 % en ciencia basica: no es apto como unico responsable de tareas inferenciales o cientificas sin validacion.
- La prueba "First Demonstration" falla en linea y fuera de linea, lo que indica problemas de demostracion inicial del comportamiento deseado.
- Pese a las compuertas de seguridad, se registraron 1 URL inventada y 1 referencia `[S#]` inventada en 600 tareas; en todos los formatos ajustados la evaluacion de seguridad figura como FAIL, por lo que las salidas que contienen URL o citas deben verificarse antes de su uso.
- Riesgo de alucinacion en contenido factual: los porcentajes de acierto en ciencia (15-17 %) y respuestas directas (18-21 %) sugieren alucinacion frecuente fuera de tareas instrumentadas.
- El sobreajuste al protocolo de herramientas provoca una caida del rendimiento en respuestas conversacionales directas en comparacion con el base (20,0 % -> 18,0-21,0 %, y 55,0 % en la mejor variante de desarrollo frente al 20,0 % del base en la misma metrica), lo que obliga a elegir entre ambos usos.
- El soporte de idiomas no esta declarado; la model card esta redactada en ingles y no hay datos de idiomas distintos del ingles, por lo que no debe asumirse calidad en castellano.
- La ventana de contexto de 4096 tokens depende de aplicar los parametros RoPE correctos en el servidor; si no se pasa `--rope-scaling linear --rope-freq-scale 0.5`, el rendimiento degrada por encima de 2048 tokens.
- La cuantizacion Q4_K_M reduce el exito medio a 34,17 % y baja a 0,0 % en tareas de terminal y datos, y a 19,0 % en investigacion web; no es recomendable para esos casos.
- Es un ajuste fino comunitario de un autor unico: el repositorio tiene 522 descargas y 1 me gusta, sin revision independiente ni validacion en benchmarks publicos estandar.
- La licencia Apache-2.0 del modelo hereda las condiciones del modelo base, que tambien es Apache-2.0; no constan restricciones adicionales, pero no se dispone de clausulas especificas del autor.
- La comparativa "Safety" PASS unicamente se cumple en el modelo base y en las variantes `s055` y `s060` de la suite de desarrollo; la configuracion finalmente seleccionada (`s070`) no tiene la etiqueta PASS, lo que exige evaluacion de seguridad propia antes de desplegarlo en produccion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/S4MPL3BI4S/CogniCore-Falcon-7B-GGUF
- Modelo base: https://huggingface.co/tiiuae/falcon-7b-instruct
- Estudio citado: Utley, J. (2026). *Benchmarking Six Cognitive Core Architectures for Sandboxed Local Tool Use and Compute Efficiency*, https://doi.org/10.5281/zenodo.25576111
- Otros enlaces relevantes: no disponibles
