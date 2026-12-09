# RemergentSky/Ergotamine-Coder-26B-A3B-GGUF

## Resumen

Ergotamine Coder 26B A3B es un ajuste fino (finetune) del modelo `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura MoE con lazo (looped MoE) de 26.400 millones de parametros totales y 3.400 millones de parametros activos. Lo desarrolla Remergent Sky bajo su iniciativa "Craft Model Distillery", y su objetivo es convertirse en un motor de codificacion agentica que se ejecute localmente en Apple Silicon. El modelo parte de una destilacion de `Amazon-FMR/Ergo` (1,1 billones de parametros totales, 55.000 millones activos) combinada con ReST^EM verificado en ejecucion local y DPO on-policy quirurgico.

La propuesta de valor es el rendimiento por recurso: mantiene la misma huella (26,4B totales / 3,4B activos) y la misma velocidad declarada de 146 tok/s en Apple Silicon que el modelo base, pero el autor reporta una mejora del 73,3% relativo en SWE de un solo pase y del 16,0 puntos porcentuales en SWE agentico con verificacion de tests. Esta orientado explicitamente a Python, Rust y Swift, y se distribuye en formato GGUF para su uso con el runtime Splash, ademas de un adaptador LoRA en BF16.

La relevancia actual esta en el nicho: modelos MoE pequenos en activacion que caben en memoria unificada de un Mac de 48-64 GB y que ofrecen capacidades de agente de codigo multi-turno con verificacion de tests. La licencia Apache 2.0 y el soporte de API compatible con OpenAI facilitan su integracion en flujos de desarrollo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con lazo (looped MoE), derivado de Inkling-2-Mini |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 3,4B (segun model card) |
| Longitud de contexto | 32K (memoria completa declarada en M5 Pro 64 GB) |
| Tipos de cuantizacion | Q8_0 (25,91 GiB), Q6_K (21,88 GiB), Q4_K_M (16,28 GiB); LoRA BF16 r=32 (3,02 GiB) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, Q6_K, Q4_K_M) y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un MoE con lazo de 26,4B totales y 3,4B activos. Sobre esa base, Remergent Sky aplica un pipeline de destilacion en varias fases: primero destila desde `Amazon-FMR/Ergo` (1,1T totales / 55B activos), despues aplica ReST^EM (Reinforcement Learning with Execution-verified Self-Training) con verificacion de ejecucion local en Apple Silicon, y finalmente un DPO on-policy quirurgico (checkpoint `phase5_7b_dpo_ep0_5`). El resultado es el adaptador LoRA de rango 32 en BF16 que se puede fusionar sobre el modelo base.

La innovacion tecnica destacable no esta en la arquitectura (que se hereda del base) sino en el proceso de entrenamiento: el bucle ReST^EM usa verificacion de ejecucion real de tests para filtrar trayectorias, y el DPO se aplica de forma selectiva. El modelo esta optimizado para el runtime Splash, un motor de inferencia orientado a memoria unificada de Apple Silicon, con soporte de plantilla de chat propia (`chat_template.jinja` en formato Splash) y servidor compatible con la API de OpenAI.

## Capacidades

- Generacion de codigo en Python, Rust y Swift, con enfasis en tareas de reparacion y resolucion de issues (SWE).
- Razonamiento agentico multi-turno: el modelo esta entrenado para operar en bucles de hasta 8 turnos con commits intermedios y verificacion de tests (protocolo ACI v1).
- Soporte de tool calling y function calling mediante el servidor compatible con OpenAI que expone Splash.
- Capacidad de auto-correccion guiada por tests: el autor reporta mejora de 34,7% a 62,7% al pasar de un solo pase a ejecucion agentica con k=3 y commit-fork en el turno 8.
- Comportamiento y seguridad reforzados: la suite C de comportamiento reporta 0 violaciones de seguridad en 72 pruebas.
- Capacidades multilingues limitadas al ingles (unico idioma declarado en la model card).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Reparacion automatica de issues en repositorios: el modelo puede recibir un issue, explorar el codigo, aplicar un parche y verificar con tests en un bucle agentico de hasta 8 turnos, aprovechando el protocolo ACI v1 y la ventana de 32K tokens para mantener el contexto del repositorio.
- Desarrollo local en Mac sin conexion: con Q4_K_M (16,28 GiB) cabe en Macs de 24-36 GB de memoria unificada, lo que permite un asistente de codigo completamente local y privado para equipos que no pueden enviar codigo a la nube.
- Generacion de codigo Rust y Swift en pipelines de CI: el modelo declara mejoras de 3,5x en Swift respecto al base, por lo que es adecuado para tareas de generacion y correccion en proyectos con esos lenguajes, integrable via API compatible con OpenAI.
- Agente de refactorizacion con verificacion: usando el modo agentico con commit-fork, el modelo puede proponer refactorizaciones, ejecutar la suite de tests y revertir commits fallidos, reduciendo el riesgo de regresiones en produccion.
- Asistente de pair programming en IDE: la velocidad declarada de 146 tok/s en M5 Pro 64 GB permite respuestas interactivas en autocompletado y chat dentro del editor, con baja latencia percibida.
- Evaluacion de seguridad de codigo generado: la suite C de comportamiento (0/72 violaciones) sugiere que el modelo es adecuado para entornos donde se requiere que el codigo generado no introduzca patrones inseguros conocidos.
- Prototipado rapido de scripts Python: para tareas de un solo pase, el modelo ofrece un 34,7% de pass@1 en tareas held-out, suficiente para generacion de scripts y utilidades con revision humana posterior.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente; `verified: false`):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Multi-Turn Agentic Coding (Python/Rust/Swift), dataset `ergotamine-heldout-75` | Pass@1 (v0, un solo pase) | 34,7% |
| Multi-Turn Agentic Coding (Python/Rust/Swift), dataset `ergotamine-heldout-75` | Pass (ACI v1 + k=3, commit-fork en turno 8) | 62,7% |
| Locked Suite C Behavioral & Safety (Pass 2) | Accuracy (0/72 violaciones) | 75,0% |
| Locked D1 General Coding | Pass@1 | 100,0% (45/45) |

El autor reporta ademas, en la tabla de cabecera de la model card: 50,0% en tareas Hard (8/16) del benchmark agentico, mejora de +16,0 pp (p=0,0169) frente al base en agentico y +73,3% relativo (p=0,0074) en un solo pase. La velocidad declarada es de 146,2 tok/s en un M5 Pro de 64 GB con Q8_0 (25,91 GiB) y menos de 1 GB de RSS del host.

## Requisitos de hardware

- VRAM/memoria unificada estimada: Q8_0 requiere 25,91 GiB (Mac de 48-64 GB o superior); Q6_K requiere 21,88 GiB (36-48 GB); Q4_K_M requiere 16,28 GiB (24-36 GB).
- GPU recomendadas: el modelo esta optimizado para Apple Silicon con memoria unificada (M5 Pro 64 GB como referencia declarada). No se documentan requisitos para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en consumer GPU: no hay datos para GPUs de consumo tipo RTX 4090; la cuantizacion Q4_K_M (16,28 GiB) podria caber en GPUs con 24 GB de VRAM, pero no esta verificado por el autor.
- Opciones de despliegue: runtime Splash (recomendado, con servidor compatible con OpenAI), llama.cpp (formato GGUF estandar) y fusion del adaptador LoRA sobre el modelo base con PEFT/Transformers en CPU.
- Latencia y throughput: 146,2 tok/s declarados en M5 Pro 64 GB con Q8_0; no se aportan datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Ergotamine Coder 26B A3B | 26,07B / 3,4B | 32K | Apache 2.0 | Codigo agentico, Python/Rust/Swift, optimizado para Apple Silicon |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B / 3,4B | no disponible | no disponible | Modelo base generalista |
| Amazon-FMR/Ergo (fuente de destilacion) | 1,1T / 55B | no disponible | no disponible | MoE de gran escala, fuente de destilacion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento se limita a las cifras relativas que declara el autor frente al modelo base (+73,3% relativo en un solo pase, +16,0 pp en agentico).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como `verified: false`; no han sido reproducidos de forma independiente.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La ventana de contexto de 32K, aunque suficiente para muchos repositorios, puede ser limitada para codebases grandes que requieran contexto completo.
- El modelo esta optimizado para Apple Silicon y el runtime Splash; el rendimiento en otras plataformas (NVIDIA, AMD) no esta documentado y podria ser inferior.
- Riesgo de alucinacion inherente a los modelos de codigo: los parches generados deben verificarse con tests antes de aplicarse en produccion.
- Aunque la licencia es Apache 2.0, el modelo base `Inkling-2-Mini` puede tener sus propias condiciones; conviene revisar la licencia del base antes de uso comercial.
- El protocolo agentico ACI v1 y el formato de plantilla Splash requieren incluir `chat_template.jinja`; omitirlo puede degradar el comportamiento del modelo.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de la suite C de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RemergentSky/Ergotamine-Coder-26B-A3B-GGUF
- Model card del autor (variante v5.7b): https://huggingface.co/RemergentSky/ergotamine-v5.7b
- Sitio web de Remergent Sky: https://www.remergentsky.com
- Repositorio del pipeline en GitHub: https://github.com/RemergentSky/ergotamine
- Lab notebook de investigacion: https://github.com/RemergentSky/ergotamine/blob/master/docs/RESEARCH_LAB_NOTEBOOK.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
