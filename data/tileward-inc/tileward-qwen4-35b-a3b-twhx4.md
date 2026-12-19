# Tileward-Inc/Tileward-Qwen4-35B-A3B-TWHX4

## Resumen

Tileward-Qwen4-35B-A3B-TWHX4 es una version comprimida y cuantizada a 4 bits del modelo Qwen4-35B-A3B de Qwen, publicada por Tileward-Inc. El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, y esta variante lo reduce a 45,36 GB en disco, un 60% menos (2,5x) que la publicacion original de Qwen (113,65 GB). La compresion se ha realizado con el esquema propietario TWHX4 de Tileward, orientado a inferencia en 4 bits.

La relevancia de esta build radica en que mantiene el rendimiento del original en conocimiento, ciencia, matematicas y llamadas a funciones, con una degradacion medible pero acotada en instrucciones, codigo y tareas de agente. Segun los datos del autor, la unica diferencia estadisticamente distinguible del azar frente a la release FP8 de Qwen es SWE-bench Verified, 2,3 puntos por debajo en dos ejecuciones.

El modelo esta pensado para despliegues en produccion con restricciones de memoria, ya que permite servir un MoE de 35B en una unica GPU profesional (RTX PRO 6000 Blackwell) con contexto de hasta 1.040.384 tokens segun las pruebas del autor. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 1.040.384 tokens (verificado por el autor en prueba de recuperacion de hechos ocultos) |
| Tipos de cuantizacion | 4 bits (esquema TWHX4 de Tileward); variantes TWX4 y TWFP4 disponibles por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamano en disco: 45,36 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Tileward aplica sobre el una compresion propietaria denominada TWHX4 que reduce el peso en disco de 113,65 GB a 45,36 GB, es decir, un 60% menos (factor 2,5x). No se dispone de detalles publicos sobre la composicion del dataset de entrenamiento original, el numero de tokens, ni sobre si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta build es el propio esquema de compresion TWHX4, que el autor compara con su release FP8 y con otras dos builds propias (TWX4, de 36,40 GB, y TWFP4, de 45,60 GB con activaciones en 4 bits). Segun las mediciones del autor, la fidelidad respecto al original medida como acuerdo de siguiente palabra es del 89,8%, y el modelo conserva capacidad de recuperacion de hechos ocultos hasta 1.040.384 tokens (80 de 80 encontrados). No se mencionan tecnicas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas concretos no disponibles).
- Razonamiento de multiples pasos, con modo de pensamiento (thinking) que puede activarse o desactivarse; los benchmarks de MMLU-Pro se reportan con thinking off.
- Conocimiento general y cientifico: MMLU 82,2 (5-shot) y GPQA Diamond 87,2.
- Matematicas de competicion: AIME 2025 con 96,7 de exactitud (ocho muestras por problema).
- Generacion de codigo: LiveCodeBench v6 con 69,7 pass@1.
- Tool calling y function calling: BFCL v4 con 71,3 de exactitud sobre 500 tareas, y 594 de 600 llamadas correctas con thinking activado en la comparativa frente al original.
- Capacidades de agente: SWE-bench Verified 73,2 resueltos (media de dos ejecuciones con mini-swe-agent), DeepSWE v1.1 48,7 resueltos, Terminal-Bench 2.0 66,3.
- Seguimiento de instrucciones: IFEval 81,7 (prompt-level strict).
- Contexto largo: recuperacion de hechos ocultos hasta 1.040.384 tokens.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.040.384 tokens verificados en recuperacion de hechos), lo que permite mantener historial extenso de cliente y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: con LiveCodeBench v6 de 69,7 pass@1 y soporte de tool calling (BFCL v4 71,3), puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de fallos.
- Agentes de resolucion de incidencias en repositorios: SWE-bench Verified de 73,2 con mini-swe-agent lo hace adecuado para agentes que localizan y corrigen bugs en bases de codigo reales, con un coste de memoria de solo 45,36 GB.
- Automatizacion de terminal y tareas de sistema: Terminal-Bench 2.0 de 66,3 permite usarlo en agentes que ejecutan comandos y resuelven tareas de administracion en entornos controlados.
- Asistencia matematica y cientifica: AIME 2025 de 96,7 y GPQA Diamond de 87,2 lo hacen util para tutoria de problemas de competicion, verificacion de derivaciones y apoyo a investigacion tecnica.
- Orquestacion de herramientas en asistentes empresariales: el rendimiento en BFCL v4 (71,3) y las 594 de 600 llamadas correctas con thinking activado permiten construir asistentes que invocan APIs y funciones de negocio con fiabilidad razonable.
- Despliegue en una unica GPU profesional: al ocupar 45,36 GB, cabe en una RTX PRO 6000 Blackwell (96 GB) con margen para cache KV y contexto largo, lo que simplifica la infraestructura frente a la release original de 113,65 GB.
- Analisis de documentos extensos: la ventana de mas de un millon de tokens permite procesar contratos, informes o bases de conocimiento completas en una sola pasada sin chunking agresivo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Tileward TWHX4 | Qwen FP8 | Qwen4-35B-A3B original |
|---|---|---|---|
| MMLU (5-shot) | 82,2 | 82,6 | 82,4 |
| MMLU-Pro (5-shot CoT, thinking off) | 80,6 | 81,1 / 80,7 | no disponible |
| GPQA Diamond (4 ejecuciones) | 87,2 | 87,2 | no disponible |
| AIME 2025 (8 muestras) | 96,7 | 95,4 | no disponible |
| AIME 2025 (segunda ejecucion, 16 problemas, tercera tarjeta) | 93,8 | 96,3 | no disponible |
| IFEval (prompt-level strict) | 81,7 | 83,7 | no disponible |
| LiveCodeBench v6 (175 problemas) | 69,7 | 72,0 | no disponible |
| BFCL v4 (500 tareas, 3 ejecuciones) | 71,3 | 71,2 | no disponible |
| Terminal-Bench 2.0 (80 tareas) | 66,3 (53/80) | 54/80 | no disponible |
| SWE-bench Verified (500 tareas, 2 ejecuciones) | 73,2 (364 y 368 resueltos) | 380 y 375 resueltos | no disponible |
| DeepSWE v1.1 (113 tareas) | 48,7 (55/113) | 61/113 | no disponible |

Otras metricas comparativas frente al original en una RTX PRO 6000 Blackwell:

| Metrica | Qwen4-35B-A3B | TWHX4 |
|---|---|---|
| Hechos inventados al redactar un documento (menor es mejor) | 5,0% | 4,4% |
| Llamadas a herramienta correctas de 600, con thinking | 590 | 594 |
| Acuerdo de siguiente palabra con el original | - | 89,8% |
| Hechos ocultos encontrados hasta 1.040.384 tokens | 80 de 80 | 80 de 80 |

Segun el autor, la unica diferencia distinguible del azar frente a la release FP8 es SWE-bench Verified, 2,3 puntos por debajo en dos ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 45,36 GB solo para pesos en 4 bits; hay que sumar cache KV y overhead de runtime, por lo que se recomienda un minimo de 64 GB de VRAM para contexto moderado y 96 GB para contexto largo.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), usada por el autor en sus pruebas; A100 80 GB y H100 80 GB son opciones validas por memoria.
- Cabe en consumer GPU: no en tarjetas de 24 GB (RTX 4090, RTX 3090) sin descarga a RAM o cuantizacion adicional; si cabe en GPUs profesionales de 80-96 GB.
- Opciones de despliegue: la model card incluye la etiqueta text-generation-inference (TGI); no se confirman otros runtimes como vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor reporta rendimiento de inferencia en una RTX PRO 6000 Blackwell, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| Tileward Qwen4-35B-A3B TWHX4 | 35B totales / 3B activos (MoE) | 1.040.384 tokens | 82,2 | Apache 2.0 | 45,36 GB |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos (MoE) | no disponible | 82,4 | Apache 2.0 | 113,65 GB |
| Qwen4-35B-A3B FP8 | 35B totales / 3B activos (MoE) | no disponible | 82,6 | Apache 2.0 | 60,17 GB |
| Tileward Qwen4-35B-A3B TWX4 | 35B totales / 3B activos (MoE) | no disponible | 82,3 | Apache 2.0 | 36,40 GB |
| Tileward Qwen4-35B-A3B TWFP4 | 35B totales / 3B activos (MoE) | no disponible | 82,0 | Apache 2.0 | 45,60 GB |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- Degradacion medible frente a la release FP8 de Qwen en instrucciones (IFEval 81,7 frente a 83,7), codigo (LiveCodeBench v6 69,7 frente a 72,0) y tareas de agente (DeepSWE v1.1 48,7 frente a 61 de 113; SWE-bench Verified 2,3 puntos por debajo).
- Riesgo de alucinacion: el autor reporta un 4,4% de hechos inventados al redactar un documento, ligeramente mejor que el original (5,0%), pero sigue siendo un riesgo relevante en produccion.
- El modo de pensamiento (thinking) afecta al rendimiento: algunos benchmarks se reportan con thinking off y otros con thinking on, por lo que las cifras no son directamente comparables entre si.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue fuera del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del esquema de compresion TWHX4 y del modelo base Qwen4-35B-A3B.
- El modelo se ha evaluado en una unica GPU (RTX PRO 6000 Blackwell); el comportamiento en otros entornos y con otras cuantizaciones no esta documentado.
- La ficha del modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWHX4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tileward Qwen4-35B-A3B TWX4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4
- Tileward Qwen4-35B-A3B TWFP4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWFP4
- Investigacion: https://tileward.com/research/a-smaller-qwen4-35b-a3b/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-qwen435ba3btwhx4
- Toda la investigacion de Tileward: https://tileward.com/research/
- Sitio de Tileward: https://tileward.com
