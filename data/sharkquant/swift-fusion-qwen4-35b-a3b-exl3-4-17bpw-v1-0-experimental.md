# SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental

## Resumen

Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental es un checkpoint experimental publicado por SharkQuant, derivado de SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16, en el que se ha fusionado un blend de cuatro adaptadores de codigo (Fable 5, DeepSeek V4.1 Flash, GLM 5.2 y Kimi K3) sobre las proyecciones Gated DeltaNet de la arquitectura base Qwen4-35B-A3B. El resultado es un modelo de tipo mixture-of-experts cuantizado en EXL3 a 4,17 bits por peso (bpw), orientado a inferencia local sobre GPU Intel Arc, en concreto una Intel Arc Pro B70.

La relevancia de esta publicacion radica en su caracter comparativo y experimental: el autor publica metricas side-by-side frente a un checkpoint baseline (Swift-Qwen4-35B-A3B-EXL3-4.17bpw) y un hermano de mayor calidad (Mako-Pro), con intervalos de confianza bootstrap pareados. En concreto, frente a Swift, este build reporta un +9,13% de respuestas correctas por minuto, -9,53% de tokens de razonamiento y -8,26% de energia GPU por respuesta correcta, a costa de una caida relativa de la precision global del -1,11%.

El repo ocupa 21,3 GB, contiene tres ficheros safetensors indexados mas tokenizer y metadata de cuantizacion (20,28 GB de checkpoint declarados), y esta liberado bajo licencia Apache 2.0. El modelo esta marcado como experimental y no dispone de resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K), solo evaluaciones sinteticas internas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con proyecciones Gated DeltaNet (hibrida, variante Qwen4) |
| Parametros totales | 35B (segun nomenclatura 35B-A3B) |
| Parametros activos | 3B (segun nomenclatura 35B-A3B) |
| Longitud de contexto | No especificada en el modelo; en los tests del autor se usaron 524.288 tokens compartidos entre 8 slots (65.536 por slot) |
| Tipos de cuantizacion | EXL3 4,17 bpw (unico formato publicado); el BF16 existe como modelo base separado |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres ficheros indexados) |

## Arquitectura y entrenamiento

El modelo base es un MoE Qwen4 de 35B parametros totales con 3B activos, cuya arquitectura concreta combina bloques de atencion estandar (cuyos pesos el autor deja intactos) con 90 proyecciones Gated DeltaNet (una variante de capas recurrentes con estado, tipo State Space / linear attention). El pipeline de fusion aplica un blend de cuatro adaptadores de codigo en partes iguales -uno por cada uno de Fable 5, DeepSeek V4.1 Flash, GLM 5.2 y Kimi K3- con una fuerza de 1,50x sobre esas 90 proyecciones Gated DeltaNet exclusivamente. Los pesos de atencion y de los expertos no se tocan.

No se requiere LoRA en tiempo de inferencia: los pesos fusionados quedan incorporados en el checkpoint cuantizado. El autor no detalla datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) ni del proceso de fusion mas alla de los adaptadores y su fuerza. La tecnica destacable es precisamente esta fusion selectiva de proyecciones Gated DeltaNet, que permite ajustar el comportamiento de razonamiento y codigo con cambios de bajo rango sin modificar el resto del grafo. El checkpoint se ha cuantizado a EXL3 4,17 bpw, un esquema de cuantizacion pensado para servir sobre Intel Arc con el runtime xe-serve. El test comparativo del autor uso decodificacion especulativa ("Glimpse adaptativo", techo de draft de siete tokens), KV cache INT8 y chunked prefill de 4.096 tokens.

## Capacidades

- Generacion de texto en lenguaje natural y tareas de razonamiento multi-step.
- Generacion de codigo y depuracion multi-fichero (dominio declarado como "coding and multi-file debugging" en las evaluaciones del autor).
- Razonamiento matematico y cientifico (dominios evaluados por el autor).
- Planificacion de tareas y razonamiento cuantitativo aplicado a finanzas.
- Uso de herramientas: la evaluacion incluye un dominio "exact tool use" (llamada a funciones / tool calling).
- Modo de razonamiento con esfuerzo configurable (en los tests se uso "low reasoning effort"). El modelo emite tokens de razonamiento; en la model card se refieren como "reasoning tokens".
- Capacidades multilingues: no documentadas en la informacion disponible.
- Soporte de vision, audio o modalidades adicionales: no documentado.
- Integracion con el runtime xe-serve (pensado para GPU Intel Arc) mediante los metadatos de cuantizacion EXL3.

## Casos de uso

- Asistentes de codigo en local sobre Intel Arc Pro B70: el checkpoint EXL3 4,17 bpw esta disenado explicitamente para correr en una unica B70 con 20,28 GB de checkpoint, por lo que es adecuado para entornos air-gapped o de privacidad estricta donde no se quiera enviar codigo a la nube.
- Depuracion multi-fichero asistida: el blend de adaptadores de codigo incide sobre las proyecciones Gated DeltaNet, y las pruebas del autor muestran una precision de depuracion multi-fichero ligeramente superior a Swift (+1,08% relativo), lo que lo hace adecuado para agentes que inspeccionan varios ficheros de un repositorio.
- Agentes con uso de herramientas en pipelines internos: el modelo soporta tool calling y decodificacion especulativa con "Glimpse", lo que permite integrarlo como backend de agentes que ejecutan comandos o consultan APIs internas, revisando siempre las llamadas generadas antes de su ejecucion.
- Generacion de codigo en produccion asistida: si bien la precision de codigo en este build cae un -1,38% relativo frente a Swift, el mayor throughput (+9,13% respuestas correctas/min) lo hace util para batch generation de tests, scaffolding o migraciones donde prime la velocidad por encima de la precision maxima.
- Servicio de chat multi-cliente con contexto largo: el test del autor uso 524.288 tokens de contexto compartidos entre 8 slots, por lo que el checkpoint soporta despliegues multi-sesion con ventanas muy largas (en torno a 65.000 tokens por slot) si el runtime lo configura asi.
- Evaluacion de bajo consumo energetico en edge/on-prem: la reduccion de -8,26% de energia GPU por respuesta correcta y -9,53% de tokens de razonamiento lo hace interesante para despliegues con presupuesto termico o energetico restringido.
- Razonamiento matematico o cientifico en entornos docentes o de investigacion: disponible como endpoint interno con el runtime xe-serve, aceptando que la precision puede degradarse respecto al baseline BF16 y a Swift.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.).

El autor publica, sin embargo, una evaluacion comparativa interna sobre prompts sinteticos en siete dominios igualmente ponderados, ejecutada en una Intel Arc Pro B70 con EXL3 4,17 bpw, xe-serve 0.16.0, KV cache INT8, temperatura 0, seed 472, limite de 512 tokens y "low reasoning effort". Los resultados son cambios relativos frente al baseline Swift:

| Metrica | Mako Pro | Mako Speed (= este linaje) |
|---|---:|---:|
| Respuestas correctas por minuto | +7,16% | +9,13% |
| Energia GPU por respuesta correcta | -6,51% | -8,26% |
| Tokens de razonamiento | -7,45% | -9,53% |
| Precision en codigo y depuracion | +3,03% | 0,00% |
| Precision global | -0,17% | -1,11% |

| Dominio (relativo a Swift) | Mako Speed |
|---|---:|
| Codigo | -1,38% |
| Depuracion multi-fichero | +1,08% |
| Matematicas | -3,41% |
| Ciencia | +3,85% |
| Finanzas cuantitativas | -1,68% |
| Planificacion | -3,47% |
| Uso exacto de herramientas | -3,21% |

Los intervalos de confianza al 95% pareados para Speed frente a Swift son: respuestas correctas/minuto entre +4,84% y +13,60%; energia GPU por respuesta correcta entre -11,83% y -4,56%; precision global entre -2,50 y +0,71 puntos porcentuales. El propio autor advierte que el intervalo de precision global incluye cero y que esta ejecucion no permitiria declarar un ganador en precision.

## Requisitos de hardware

- VRAM estimada: 20,28 GB de checkpoint (repo completo de 21,3 GB) mas memoria adicional para KV cache y buffers del runtime; el autor menciona aproximadamente 22,5 GB de "external assets" necesarios para el setup en B70.
- GPU oficialmente probada: una unica Intel Arc Pro B70 (la comparativa completa se ejecuto sobre esa tarjeta).
- GPU recomendadas: Intel Arc Pro B70 (minimo verificado). Para GPUs NVIDIA o AMD el checkpoint EXL3 no esta validado por el autor en la informacion disponible; no hay confirmacion de compatibilidad con A100, H100 o RTX 4090.
- Cabida en consumer GPU: el checkpoint ocupa mas de 20 GB en disco, por lo que una RTX 4090 (24 GB) podria caber en teoria, pero la cuantizacion EXL3 esta orientada a Intel Arc y no hay evidencia publicada de ejecucion en 4090. En tarjetas de 16 GB no cabe.
- Opciones de despliegue: runtime xe-serve (integracion oficial indicada por el autor, version 0.16.0 usada en tests). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Contexto de ejecucion verificado: INT8 KV, chunked prefill de 4.096 tokens, 8 slots compartiendo 524.288 tokens, snapshots de prefijo de host deshabilitados.
- Latencia y throughput: no se publican cifras absolutas en tokens/s; solo cambios relativos (+9,13% respuestas correctas/min frente a Swift, con decodificacion por debajo del 1% de mejora por token). La decodificacion especulativa "Glimpse" con techo de 7 tokens formo parte de la configuracion de test.

## Comparativa con modelos similares

Modelos de la misma familia SharkQuant (todos Qwen4-35B-A3B en EXL3 4,17 bpw, ejecutadas sobre la misma B70):

| Modelo | Parametros | Contexto | Licencia | Precision global vs Swift | Respuestas/min vs Swift | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-EXL3-4.17bpw (baseline) | 35B totales / 3B activos | 512k en tests multi-slot | Apache 2.0 | 0% (baseline) | 0% | Publico en HF (SharkQuant) |
| Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw | 35B / 3B | 512k en tests | Apache 2.0 | -0,17% | +7,16% | Publico en HF (SharkQuant) |
| Swift-Fusion (este modelo) | 35B / 3B | 512k en tests | Apache 2.0 | -1,11% | +9,13% | Publico en HF (SharkQuant) |
| Mako-Speed-Qwen4-35B-A3B-BF16 | 35B / 3B | no disponible | Apache 2.0 | N/A (referencia BF16) | N/A | Publico en HF (SharkQuant) |

Posicionamiento segun el propio autor: Mako-Pro lidera en precision de codigo y depuracion multi-fichero; Mako-Speed (linaje de este checkpoint) lidera en respuestas correctas por minuto y energia por respuesta; Swift lidera en precision global.

## Limitaciones y advertencias

- Checkpoint experimental con una unica ejecucion de evaluacion; el propio autor indica que los intervalos de confianza de precision global incluyen cero y que no se puede declarar ganador.
- La precision global cae un -1,11% relativo frente a Swift; caidas mas notables en matematicas (-3,41%), planificacion (-3,47%) y uso exacto de herramientas (-3,21%). Revisar siempre codigo y llamadas a herramientas generadas antes de usarlas en produccion.
- Sesgos conocidos del modelo: no documentados en la informacion disponible. Al ser un blend de cuatro adaptadores cuyos datos de entrenamiento no se detallan, los sesgos heredados no son verificables.
- Riesgo de alucinacion: no cuantificado. Los tests se limitaron a prompts sinteticos con grading estricto/tolerante a formato y limite de 512 tokens, sin caracterizacion de alucinacion.
- Idiomas soportados no documentados; el modelo se ha evaluado solo en dominios en ingles/tecnicos sin detalle explicito.
- La cuantizacion EXL3 4,17 bpw es propietaria del ecosistema SharkQuant/xe-serve; la portabilidad a otros runtimes no esta demostrada.
- La arquitectura hibrida con Gated DeltaNet exige runtimes que soporten esas proyecciones; no se garantiza el funcionamiento en motores genericos de transformers.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16 y los adaptadores fusionados podrian tener condiciones adicionales no detalladas en la informacion disponible; conviene revisar el repo del modelo base antes de uso comercial.
- Los tests del autor no establecen aptitud para decisiones de alto riesgo (trading u otras decisiones criticas); el propio autor lo advierte explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Swift-Fusion-Qwen4-35B-A3B-EXL3-4.17bpw-v1.0-Experimental
- Modelo base BF16: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
- Baseline Swift (EXL3 4,17 bpw): https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Hermano Mako-Pro (EXL3 4,17 bpw): https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Coleccion SharkQuant Mako-Qwen4-Fusion-Series: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Carpeta del checkpoint (Mako-Speed EXL3): https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw/tree/main/v1.0-experimental/model
- Paper, blog o repositorio externo: no disponible.
