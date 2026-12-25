# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer.all

## Resumen

Looped-Qwen4-35B-A3B-Adapter-NInfer.all es un adaptador de reconstruccion recurrente (looped transformer) publicado por el usuario WaveCut para el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador, de solo 12,8 millones de parametros FP32 (46 tensores), anade una entrada y cuatro mezcladores entre pasadas sobre la pila de capas centrales (12-27) y las cuatro capas de atencion dispersa, de modo que el modelo puede re-ejecutar sus capas centrales tres veces por token sin modificar los pesos base.

El objetivo es reducir la longitud de las cadenas de razonamiento en tareas de planificacion y depuracion de codigo (hasta un 49 % y un 46 % menos de tokens, respectivamente) manteniendo la precision (82,57 % frente a 81,98 % del modelo base, p = 0,795 sobre ocho conjuntos de prueba). Es relevante porque demuestra una alternativa economica al escalado en profundidad: un adaptador de 0,05 GiB reutiliza las capas ya entrenadas en lugar de anadir parametros nuevos.

La pega principal es que este paquete concreto solo funciona sobre NInfer-all (version 2026-12-17.1 o posterior), un motor de inferencia propietario de WaveCut, por lo que no es portable a vLLM, llama.cpp ni transformers sin trabajo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de transformer recurrente (looped) sobre base MoE; entrada y mezcladores cross-pass con rango 128 sobre pila de 4 flujos (hyper-connections), delante de las capas 15, 19, 23 y 27 |
| Parametros totales | 12,8 millones en el adaptador (FP32); el modelo base Qwen4-35B-A3B tiene 35.000 millones totales |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las evaluaciones usan hasta 28.672 tokens de razonamiento) |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; los artefactos base compatibles incluyen UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0, GSQ-RCO, QUASAR y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (Looped-Qwen4-35B-A3B-adapter-ninferall-v4.ninfer, 51.261.440 bytes); los bases usan bloques GGUF de Unsloth Dynamic |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre el modelo base. La pila central de Qwen4-35B-A3B (capas 12 a 27) se ejecuta tres veces por token por defecto; en cada pasada posterior, la salida de la pasada anterior reentra en el nucleo a traves de una proyeccion de entrada y cuatro mezcladores cross-pass (uno antes de cada capa de atencion dispersa), todo ello sobre una pila de hyper-connections de cuatro flujos con 8.192 valores. El adaptador incluye 46 tensores FP32 con sus normas y compuertas condicionadas por pasada. Ningun peso base se modifica, de modo que cada pasada ejecuta los kernels propios del artefacto base y no se necesita reentrenar el modelo de 35.000 millones de parametros.

El adaptador corresponde a la version 2.2 (`ckpt_best`) de la publicacion de Jason Titus. Los datos de entrenamiento del adaptador (tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La evaluacion se hizo con el artefacto UD-IQ4_XS; los demas artefactos compatibles comparten la misma geometria. Los artefactos Qwen3.8-Flash-Next son incompatibles porque su pila tiene 4 x 2560 valores frente a los 4 x 2048 del adaptador.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento (hasta 28.672 tokens de razonamiento en las pruebas publicadas).
- Planificacion multi-paso y depuracion de codigo, donde la recurrencia reduce la longitud de la traza de razonamiento (49 % y 46 % respectivamente).
- Razonamiento matematico abierto y programacion competitiva: el adaptador no ahorra tokens en promedio y aumenta el tiempo de ejecucion unas 1,8 veces; para estas tareas se recomienda ejecutar con una sola pasada (`--loop-passes 1`), es decir, el modelo base.
- Conserva las capacidades heredadas del base al no tocar sus pesos: MTP (multitoken prediction) y vision, segun la tabla de artefactos compatibles de la model card.
- Compatibilidad con decodificacion especulativa mediante el drafter DFlash2 en los artefactos GSQ-RCO, QUASAR y NVFP4.
- Soporte de tool calling, agentes y multilingueismo: no disponible en la informacion proporcionada (dependera de Qwen4-35B-A3B).

## Casos de uso

- Depuracion automatizada de codigo: el adaptador reduce un 46 % los tokens de razonamiento en tareas de bug fixing, lo que abarata la generacion de parches en pipelines de revision de pull requests donde la cadena de diagnostico suele ser larga.
- Planificacion de tareas de agentes: con un 49 % menos de tokens en pruebas de planning, encaja en agentes que deben descomponer objetivos en pasos antes de invocar herramientas, con menor coste por iteracion.
- Atencion al cliente multi-turno con razonamiento oculto: se puede activar el bucle de tres pasadas en turnos complejos (reclamaciones, diagnosticos) y volver a una pasada si el coste de latencia no compensa.
- Clasificacion y extraccion sobre documentos de hasta 28.672 tokens de razonamiento: util en revision de contratos o informes donde la precision importa mas que la latencia y el modelo base necesita cadenas muy largas.
- Investigacion sobre arquitecturas recurrentes: el adaptador de 46 tensores es un caso de estudio reproducible para medir el efecto de la profundidad recurrente sin reentrenar el modelo base.
- Servicio de inferencia local con cuantizacion agresiva: combinado con artefactos UD-IQ1_S o UD-IQ4_XS de Qwen4-35B-A3B en NInfer-all permite desplegar el modelo en GPU de consumo con el adaptador como un fichero adicional de 0,05 GiB.
- Evaluacion comparativa de tecnicas de adaptacion: permite contrastar pasadas 1/3 y LoopCD frente a modelos densos del mismo rendimiento en tareas de razonamiento.

## Benchmarks y rendimiento

| Conjunto | Modelo base (1 pasada) | Con adaptador (3 pasadas) | Diferencia |
|---|---|---|---|
| Precision agregada en 8 conjuntos de prueba (hasta 28.672 tokens) | 81,98 % | 82,57 % | +0,59 pp, p = 0,795 |
| Tokens de razonamiento en planning | referencia | -49 % | ahorro de tokens |
| Tokens de razonamiento en bug fixing | referencia | -46 % | ahorro de tokens |
| Tokens en matematicas abiertas y programacion competitiva | referencia | ~0 % | sin ahorro; ~1,8x tiempo de ejecucion |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,05 GiB (51.261.440 bytes) en FP32 y se superpone al artefacto base; no requiere VRAM adicional apreciable.
- La VRAM real depende del artefacto base elegido: UD-IQ1_S es la variante mas pequena (apta para GPU de consumo), UD-IQ4_XS y UD-Q4_K_M son intermedias y Q8_0 es la mas exigente de las compatibles.
- Requiere NInfer-all 2026-12-17.1 o posterior; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Imagen Docker disponible: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta).
- Es imprescindible descargar la tabla n-gram BF16 de 38,15 GiB (Las tablas Q8_0 e IQ4_NL del mismo repositorio no se recomiendan salvo falta de espacio).
- Latencia y throughput: con 3 pasadas, las tareas de matematicas abiertas y programacion competitiva tardan unas 1,8 veces mas que el modelo base; en planning y bug fixing el ahorro de tokens compensa el coste de la tercera pasada, aunque no se publican cifras absolutas de tokens por segundo.
- El adaptador se rechaza automaticamente si se carga sobre un artefacto Qwen3.8-Flash-Next, por discrepancia de dimensiones (4 x 2560 frente a 4 x 2048).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B (adaptador NInfer.all) | 12,8 M (adaptador) + 35 B base | no disponible | 82,57 % en 8 pruebas; -46/-49 % tokens en bug fixing y planning | MIT | Solo NInfer-all |
| Qwen4-35B-A3B (base) | 35 B totales / 3 B activos | no disponible | 81,98 % en las mismas 8 pruebas | MIT | GGUF y otros formatos, amplio soporte |
| Looped-Qwen4-35B-A3B (adapter original de Jason Titus) | 12,8 M FP32 | no disponible | Mismas cifras; version 2.2 | no disponible en la informacion proporcionada | Segun su card |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible; incompatible con el adaptador |

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el formato `.ninfer` y el flag `--loop-adapter` solo existen en ese motor, lo que impide usar vLLM, llama.cpp u otras soluciones estandar.
- Aumento de coste en tareas de matematicas abiertas y programacion competitiva: sin ahorro de tokens y con un coste aproximadamente 1,8 veces mayor en tiempo; hay que pasar a una sola pasada.
- La mejora de precision (+0,59 pp) no es estadisticamente significativa (p = 0,795), por lo que el beneficio real es la reduccion de longitud de razonamiento, no la exactitud.
- El adaptador no aporta tokenizador ni pesos; el modelo base, la tabla n-gram BF16 de 38,15 GiB y el motor son imprescindibles, lo que eleva mucho el peso en disco frente a los 0,05 GiB del adaptador.
- El repositorio tiene un tamano declarado de 0,1 GB, pero el fichero del adaptador en si es de 0,05 GiB.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible; los propios del modelo base Qwen4-35B-A3B se heredan sin cambios.
- Idiomas soportados no documentados en esta card.
- El autor solicita patrocinio para sufragar alquileres de GPU (cientos de dolares al mes), lo que es una senal de sostenibilidad del proyecto.
- Requiere una version minima concreta (2026-12-17.1) y comprobar la SHA-256 `076305023d720a22e188eeab6505ec2ea05e894870afbd2d7303eb363c63841b` del fichero antes de usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer.all
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Documentacion de NInfer-all sobre Looped Qwen4: https://iamwavecut.github.io/ninfer-all/docs/looped-qwen4.html#looped-qwen4-35b-a3b
- Lista de artefactos Qwen4-35B-A3B compatibles: https://iamwavecut.github.io/ninfer-all/docs/models.html#qwen4-35b-a3b
- Proyecto NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Ultimas versiones de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto de patrocinio: https://selit.ski/#contact
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefactos base compatibles: UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0 y tabla n-gram BF16 en el espacio de WaveCut (enlaces completos en la model card)
