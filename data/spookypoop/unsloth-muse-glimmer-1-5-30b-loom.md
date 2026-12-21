# spookypoop/unsloth-Muse-Glimmer-1.5-30B-loom

## Resumen

Muse-Glimmer-1.5-30B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-1.5-30B-GGUF`, concretamente la cuantizacion `UD-Q4_K_XL`. Lo publica el usuario `spookypoop` y esta pensado para ejecutarse sobre GPU AMD Radeon AI PRO R9700 mediante el runtime Loom (`hrx-loom`), una alternativa a llama.cpp orientada a acelerar la inferencia con decodificacion especulativa DFlash y kernels generados para `gfx1201`.

El modelo subyacente es un transformer de 30.000 millones de parametros (segun la nomenclatura del checkpoint) con una ventana de contexto declarada de 260.096 tokens por peticion, soporte de tool calling estilo OpenAI y modo de razonamiento siempre activo. El paquete no modifica los pesos: solo los empaqueta y anade la configuracion de servidor, el drafter de decodificacion especulativa y las pruebas de correctitud frente a llama.cpp ROCm.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para medir el rendimiento de Loom frente a llama.cpp ROCm sobre hardware AMD de consumo profesional, y como ejemplo de empaquetado de un GGUF de 30B en un formato de servidor con API compatible con OpenAI. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los artefactos no estan materializados o que las metricas no se han actualizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del checkpoint base; no se detalla en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del checkpoint; no se desglosa en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 260.096 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | unsloth/Muse-Glimmer-1.5-30B-GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Decodificacion especulativa | DFlash, profundidad 3, activada por defecto |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se indica si emplea atencion completa, atencion lineal, mezcla de expertos ni el esquema de normalizacion. Lo unico deducible es que se trata de un transformer de aproximadamente 30.000 millones de parametros, a juzgar por la nomenclatura del checkpoint `Muse-Glimmer-1.5-30B` y por el hecho de que el paquete Loom lo sirve con un drafter de decodificacion especulativa del mismo repositorio base.

Tampoco se documentan los datos de entrenamiento: numero de tokens, composicion del corpus, tecnicas de alineacion (RLHF, DPO) o si hubo fases de razonamiento supervisado. El paquete Loom anade, eso si, una innovacion de despliegue relevante: decodificacion especulativa DFlash con profundidad 3 activada por defecto, usando un drafter derivado del mismo checkpoint GGUF, y kernels compilados especificamente para la arquitectura `gfx1201` de la Radeon AI PRO R9700, validados con 80 de 80 tests unitarios frente a implementaciones de referencia.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con `/v1/chat/completions`.
- Tool calling estilo OpenAI, con campos `tools` y `tool_calls`.
- Modo de razonamiento siempre activo (no configurable; el campo de esfuerzo de razonamiento no aplica).
- Contexto de hasta 260.096 tokens por peticion, adecuado para documentos largos.
- Decodificacion especulativa DFlash con profundidad 3 para reducir la latencia de generacion.
- Concurrencia de hasta 4 peticiones simultaneas.
- Parametros de muestreo: `temperature`, `top_p`, `top_k` y `seed`.
- Entrada de imagen: no determinada en la informacion disponible.
- Entrada o salida de audio: no determinada en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de chat autohospedado en GPU AMD: el paquete se levanta con `loom-serve` y expone un endpoint compatible con OpenAI, por lo que puede sustituir a un servidor llama.cpp sin cambiar el codigo cliente que ya usa `/v1/chat/completions`.
- Procesamiento de documentos largos: con 260.096 tokens de contexto por peticion, el modelo puede ingerir contratos, informes o expedientes completos en una sola llamada, evitando troceado y recuperacion externa.
- Asistentes con razonamiento encadenado: el modo de razonamiento siempre activo lo hace util para tareas de analisis donde se requiere un borrador interno antes de la respuesta final, aunque no permite ajustar el esfuerzo de razonamiento.
- Integracion de agentes con herramientas: el soporte de `tools` y `tool_calls` permite conectar el modelo a funciones externas (busqueda, calculo, acceso a bases de datos) en flujos de varios pasos.
- Evaluacion comparativa de motores de inferencia: el paquete incluye una metodologia reproducible frente a llama.cpp ROCm (mismos prompts, mismo GGUF, mismas condiciones de carga), lo que lo convierte en un banco de pruebas para medir el rendimiento de Loom en R9700.
- Generacion de codigo asistida en entornos con GPU AMD: al ejecutarse sobre Radeon AI PRO R9700 con 32 GB de VRAM, puede servir como backend local de un asistente de programacion sin depender de GPUs NVIDIA.
- Despliegue en produccion con baja latencia: la decodificacion especulativa DFlash de profundidad 3 y los kernels especificos para `gfx1201` estan orientados a reducir el tiempo por token en cargas de un solo flujo.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento frente a llama.cpp ROCm, pero todas las celdas medidas de ambos motores aparecen vacias ("—"), por lo que no hay cifras comparativas publicadas. Solo se reportan los techos de roofline calculados para la Radeon AI PRO R9700S (gfx1201, 32 GB, 2,35 GHz, 613 GB/s y 214 TFLOP/s):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | — | — | — | 41,1 | — |
| Decode tok/s, contexto 2k | — | — | — | 40,8 | — |
| Decode tok/s, contexto 32k | — | — | — | 39,7 | — |
| Prefill tok/s, documento 1k | — | — | — | 4216,5 | — |
| Prefill tok/s, documento 2k | — | — | — | 4181,4 | — |
| Prefill tok/s, documento 8k | — | — | — | 4077,1 | — |
| Prefill tok/s, documento 16k | — | — | — | 4012,0 | — |
| Prefill tok/s, documento 32k | — | — | — | 3887,8 | — |
| 4 flujos, decode agregado tok/s | — | — | — | 163,8 | — |
| Decodificacion especulativa, tokens aceptados | no aplica | — | no aplica | no aplica | no aplica |

Correctitud frente a llama.cpp (referencia grabada sobre el mismo GGUF):

| Puerta | Descripcion | Resultado |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | Pasa (80/80 en gfx1201 / R9700) |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp, prompts cortos y documentos de 1k a 32k | Pasa (24 prompts hasta 32k, llama.cpp ROCm b12973) |
| `compare` | Salida greedy frente a la referencia, token a token | Pasa (17/24 exactos 64/64, mediana 64, diferencia maxima 0,114, 0 fallos) |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | No aplica |
| `consistency` | Concurrencia | No disponible (texto truncado en la model card) |

## Requisitos de hardware

- VRAM estimada: el checkpoint es de 30B en cuantizacion Q4_K_XL, lo que situa el peso de los pesos en torno a 17-18 GB; con la cache KV para 260.096 tokens de contexto el consumo crece de forma significativa, por lo que el preset esta disenado para una GPU de 32 GB.
- GPU objetivo: AMD Radeon AI PRO R9700 / R9700S (gfx1201, 32 GB, 2,35 GHz), unica plataforma sobre la que se han generado los kernels y medido la roofline.
- Compatibilidad con GPU de consumo: no hay datos para GPUs NVIDIA ni para Radeon de gama consumidor; los kernels generados son especificos de `gfx1201`.
- Opciones de despliegue: `hrx-loom` (version 0.2.0), con `loom-fetch` para descargar el paquete y `loom-serve` para servir la API. El checkpoint GGUF base puede servirse por separado con llama.cpp ROCm o Vulkan, que se usan como referencia de comparacion.
- Ajustes del preset: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo), `--pool_backing=fixed` (reserva el pool de memoria por adelantado) y `--parameter_mode=preload` (solo cambia la carga de pesos en host).
- Latencia y throughput: no hay valores medidos publicados; solo los techos de roofline de la tabla anterior (hasta 41,1 tok/s de decode en un flujo y 163,8 tok/s agregados en cuatro flujos).
- Nota de reproducibilidad: las mediciones se hicieron en runners AMD DevLab Dispatch R9700, y la propia model card advierte de que los runners difieren entre sesiones, lo que limita la comparabilidad entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-loom (este) | 30B | 260.096 tokens | Paquete Loom + GGUF Q4_K_XL | MIT | Hugging Face, 0 descargas |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (base) | 30B | no disponible en la informacion proporcionada | GGUF | no disponible en la informacion proporcionada | Hugging Face, repo base |
| llama.cpp ROCm (motor, no modelo) | no aplica | configurable | GGUF | MIT (proyecto) | Referencia usada en la comparativa de rendimiento |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base como para establecer una comparativa de rendimiento entre alternativas. La unica comparacion documentada es de motor de inferencia (Loom frente a llama.cpp ROCm) y, como se ha indicado, sin valores medidos.

## Limitaciones y advertencias

- Los datos de rendimiento de la model card estan vacios: no hay cifras medidas de Loom ni de llama.cpp, solo techos de roofline. No se puede afirmar ninguna mejora de velocidad sin medirla.
- La tabla de rendimiento compara Loom con decodificacion especulativa activada frente a llama.cpp sin drafting, lo que no es una comparacion equivalente; la propia model card lo senala.
- Los kernels generados son especificos de `gfx1201` (Radeon AI PRO R9700). El paquete no es portable a otras GPUs sin regenerar los kernels.
- El contexto de 260.096 tokens es el limite por peticion; en una GPU de 32 GB con un modelo de 30B en Q4, el contexto efectivo utilizable dependera de la memoria disponible para cache KV y del preset de pool fijo.
- El modo de razonamiento es siempre activo y no se puede reducir su esfuerzo, lo que anade tokens de salida y coste en tareas simples.
- No se han determinado las capacidades de entrada de imagen ni de audio; las pruebas de vision no aplican en este paquete.
- No hay informacion sobre idiomas soportados ni sobre sesgos del modelo base.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base `unsloth/Muse-Glimmer-1.5-30B-GGUF` no aparece en la informacion proporcionada: conviene verificarla antes de uso comercial.
- El repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB, lo que indica que el paquete no esta validado por la comunidad y que los artefactos pueden no estar disponibles o no haberse subido completos.
- La metodologia de medicion usa espera activa en GPU, que consume CPU de forma continua; en produccion puede ser preferible la espera pasiva a costa de latencia.
- La puerta de consistencia bajo concurrencia aparece truncada en la model card, por lo que no hay confirmacion publicada de comportamiento correcto con 4 peticiones simultaneas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spookypoop/unsloth-Muse-Glimmer-1.5-30B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
