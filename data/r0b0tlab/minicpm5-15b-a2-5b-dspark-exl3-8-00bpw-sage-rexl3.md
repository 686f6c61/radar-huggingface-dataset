# r0b0tlab/MiniCPM5-15B-A2.5B-DSpark-EXL3-8.00bpw-SAGE-REXL3

## Resumen

MiniCPM5-15B-A2.5B-DSpark-EXL3-8.00bpw-SAGE-REXL3 es una cuantizacion en formato EXL3 del drafter de decodificacion especulativa DSpark que OpenBMB publico como complemento de MiniCPM5-15B-A2.5B. El modelo base es openbmb/MiniCPM5-15B-A2.5B-DSpark, un modelo borrador disenado para acelerar la inferencia del modelo objetivo MiniCPM5-15B-A2.5B mediante decodificacion especulativa. Esta version la ha producido el usuario r0b0tlab aplicando su cuantizador REXL3 con el metodo propietario SAGE de precision mixta, sin reentrenar ningun peso.

La relevancia de este artefacto es practica: no es un modelo de lenguaje autonomo, sino un componente de aceleracion que se sirve junto al pack objetivo r0b0tlab/MiniCPM5-15B-A2.5B-EXL3-8.00bpw-SAGE-REXL3. El drafter carece de tabla de embeddings y de cabeza de salida propias; lee los embeddings y el lm_head del objetivo, y consume los estados ocultos de las capas 1, 7, 13, 19 y 25 del modelo grande. Su funcion es proponer borradores de tokens que el objetivo verifica, de modo que el texto generado es identico al que produciria el objetivo sin drafter.

El pack ocupa 0,5 GiB en disco con 8,00 bits por peso sobre las capas lineales cuantizadas, y esta pensado para servirse con REXL3 sobre una unica NVIDIA DGX Spark (GB10). La licencia es Apache 2.0, heredada del modelo base de OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (decodificacion especulativa semi-autorregresiva con cabeza de confianza); transformer derivado de MiniCPM5, 5 capas con proyeccion de contexto |
| Parametros totales | 248.004.609 (segun safetensors); el nombre comercial indica 15B-A2.5B para el modelo objetivo, no para el drafter |
| Parametros activos | no disponible (el drafter no es MoE; el sufijo A2.5B corresponde al objetivo MiniCPM5-15B-A2.5B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1` a 8,00 bits por peso (8 bits en fc, q/k/v/o y gate/up/down); cabezas Markov y de confianza en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, manifest `rexl3-pack.json`), libreria `rexl3` |

## Arquitectura y entrenamiento

El drafter sigue la arquitectura DSpark descrita en el paper arXiv:2607.05147 (2026): decodificacion especulativa con generacion semi-autorregresiva y una cabeza de confianza que permite al runtime decidir cuantos borradores verificar en cada ronda. Consta de 5 capas transformer con atencion q/k/v/o y MLP gate/up/down, mas una proyeccion de contexto `fc` que adapta los estados ocultos del objetivo. Incluye una cabeza Markov con tablas `markov_w1` y `markov_w2` de 130.560 x 256, y una cabeza de confianza. El modelo base fue entrenado por OpenBMB; esta version no ha sido reentrenada.

La cuantizacion aplica EXL3 a 36 capas lineales (la proyeccion `fc` y las proyecciones de las 5 capas) a 8,00 bits por peso. Las tablas Markov, la cabeza de confianza y las normas se conservan en bf16 sin cambios. La calibracion se realizo con las entradas de capa propias del drafter, calculadas a partir de estados ocultos del objetivo sobre 64 filas de 2.048 tokens. El metodo SAGE de precision mixta es propio del autor y no esta publicado. El pack incluye una huella de verificacion sha256:df2d0e2fc13b27a005ae89da08bf456387a05d895402b451c4804a6fa709c96a.

## Capacidades

- Aceleracion de decodificacion especulativa: propone hasta 7 borradores por ronda que el modelo objetivo verifica, incrementando la longitud de aceptacion y el throughput.
- Generacion de texto identica al objetivo: al verificar el objetivo cada borrador, el texto producido es identico al de la inferencia sin drafter.
- Soporte de modo thinking: la evaluacion del autor cubre decodificacion con thinking activado y desactivado.
- Adaptacion a dominios de matematicas (GSM8K), codigo (HumanEval) e instrucciones generales (IFEval), con longitudes de aceptacion distintas por dominio.
- Idiomas: ingles y chino, heredados del modelo base.
- No soporta tool calling, function calling ni uso como agente por si mismo: no es un modelo autonomo.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Servicio de inferencia de MiniCPM5-15B-A2.5B en una unica DGX Spark: el drafter se sirve junto al pack objetivo con `rexl3-serve --model <pack objetivo> --draft <este pack> --spec auto` para elevar el throughput de decodificacion.
- Generacion de codigo de baja latencia: con HumanEval sin thinking se alcanzan 211,6 tok/s frente a 61,8 tok/s sin drafter, adecuado para asistentes de autocompletado en IDE.
- Razonamiento matematico interactivo: en GSM8K sin thinking la longitud de aceptacion es 5,81 y el throughput sube de 62,7 a 168,6 tok/s, util para tutoria o resolucion de problemas paso a paso.
- Atencion a instrucciones en produccion: en IFEval la aceptacion es menor (2,17 sin thinking) pero el throughput aun sube de 61,0 a 83,8 tok/s, suficiente para tareas de formato y validacion.
- Despliegue con thinking activado para tareas de razonamiento largo: con thinking on se obtiene 128,7 tok/s de media frente a 59,7 sin drafter, con aceptacion media de 4,10.
- Investigacion en decodificacion especulativa: permite medir el impacto de la cabeza de confianza y del presupuesto de borradores sobre la aceptacion por dominio, con un pack reproducible y huella verificable.
- Evaluacion comparativa de cuantizacion: sirve para estudiar como una cuantizacion EXL3 a 8,00 bpw afecta a la tasa de aceptacion del drafter frente al modelo original en bf16.

## Benchmarks y rendimiento

Medido con REXL3 (rama de desarrollo, commit 1f966191) sobre una GB10, una peticion a la vez, greedy (T=0), con el pack objetivo r0b0tlab/MiniCPM5-15B-A2.5B-EXL3-8.00bpw-SAGE-REXL3 y presupuesto de hasta 7 borradores por ronda. La longitud de aceptacion cuenta el token propio del objetivo en cada ronda (maximo 8 con 7 borradores).

| Thinking | Dominio | Prompts | Tokens | Longitud de aceptacion | tok/s sin drafter | tok/s con drafter |
|---|---|---|---|---|---|---|
| off | math (GSM8K) | 14 | 2.265 | 5,81 | 62,7 | 168,6 |
| off | code (HumanEval) | 13 | 1.837 | 7,59 | 61,8 | 211,6 |
| off | general (IFEval) | 13 | 4.962 | 2,17 | 61,0 | 83,8 |
| off | todos | 40 | 9.064 | 3,11 | 61,6 | 111,4 |
| on | math (GSM8K) | 14 | 10.143 | 4,89 | 60,1 | 142,4 |
| on | code (HumanEval) | 13 | 11.409 | 4,38 | 59,7 | 134,5 |
| on | general (IFEval) | 13 | 21.133 | 3,69 | 59,5 | 120,4 |
| on | todos | 40 | 42.685 | 4,10 | 59,7 | 128,7 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K como tareas de evaluacion del drafter) en la informacion disponible; los datos anteriores miden exclusivamente velocidad de decodificacion y aceptacion.

## Requisitos de hardware

- VRAM estimada del drafter: aproximadamente 0,5 GiB en disco a 8,00 bpw; el consumo en VRAM depende del runtime y del pack objetivo cargado junto a el.
- Hardware de referencia: una unica NVIDIA DGX Spark (GB10), configuracion en la que se midieron los benchmarks.
- GPU recomendadas: GB10 (referencia del autor); el resto de GPU no se ha probado segun la model card.
- Cabe en GPU de consumo: no confirmado; el drafter es pequeno (0,5 GiB) pero requiere el objetivo MiniCPM5-15B-A2.5B cuantizado en paralelo.
- Opciones de despliegue: REXL3 (`rexl3-serve --model <pack objetivo> --draft <este pack> --spec auto`), usando la rama de desarrollo; no se ha probado con otros runtimes.
- Latencia y throughput: 111,4 tok/s de media sin thinking y 128,7 tok/s con thinking en GB10, frente a 61,6 y 59,7 tok/s respectivamente sin drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este drafter (EXL3 8,00 bpw) | 248 M | no disponible | Apache 2.0 | Hugging Face, runtime REXL3 | Requiere pack objetivo; aceleracion medida en GB10 |
| openbmb/MiniCPM5-15B-A2.5B-DSpark (original) | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base en bf16; sin cuantizar |
| Pack objetivo r0b0tlab/MiniCPM5-15B-A2.5B-EXL3-8.00bpw-SAGE-REXL3 | 15B (A2.5B activos) | no disponible | Apache 2.0 | Hugging Face | Modelo verificado; necesario para usar el drafter |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el pack objetivo no puede generar texto; no tiene embeddings ni lm_head propios.
- Dependencia estricta de runtime: el pack esta disenado para el cargador de drafts de REXL3 y no se ha probado con otros runtimes.
- El soporte de MiniCPM5 esta en la rama de desarrollo de REXL3 y no en una version publicada, lo que implica riesgo de cambios e inestabilidad.
- El metodo de cuantizacion SAGE no esta publicado, lo que dificulta auditar el proceso de cuantizacion.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Riesgo de alucinacion y sesgos: los del modelo base OpenBMB, cuyas limitaciones y descargo de responsabilidad se aplican a este derivado.
- La longitud de aceptacion varia mucho por dominio (2,17 en IFEval frente a 7,59 en HumanEval), por lo que la ganancia de velocidad no es uniforme.
- Licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de atribucion y documentar modificaciones (seccion 4(b)).
- Solo hay datos de rendimiento en una GB10; el comportamiento en otras GPU no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/r0b0tlab/MiniCPM5-15B-A2.5B-DSpark-EXL3-8.00bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo objetivo MiniCPM5-15B-A2.5B: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pack objetivo: https://huggingface.co/r0b0tlab/MiniCPM5-15B-A2.5B-EXL3-8.00bpw-SAGE-REXL3
- REXL3 (repositorio): https://github.com/REXL3/REXL3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Paper DSpark: arXiv:2607.05147 (2026)
- Paper MiniCPM4: arXiv:2506.07900 (2025)
