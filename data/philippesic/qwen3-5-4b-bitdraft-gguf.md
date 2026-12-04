# philippesic/Qwen3.5-4B-BitDraft-GGUF

## Resumen

BitDraft W1_M es un modelo borrador (*draft model*) para decodificacion especulativa sobre Qwen3.5-4B en cuantizacion Q4_K_M. Lo publica el usuario philippesic y no es un modelo de lenguaje autonomo: su unica funcion es proponer tokens candidatos que el modelo objetivo Qwen3.5-4B verifica despues. El modelo objetivo comprueba cada token propuesto, de modo que el borrador solo altera la velocidad de generacion, no la correccion del resultado.

La relevancia tecnica esta en la compresion extrema: aplica pesos de una sola precision (W1) en las capas feed-forward del borrador, con 1,03 bits por peso en esas capas y 2,7 bits por peso en el archivo completo, lo que deja el GGUF en 279,4 MB frente a los 381 MB del borrador DFlash Q4_K_M original. Segun el autor, esto se traduce en 1,058 veces mas velocidad que el DFlash publicado en peticiones generales y 1,201 veces frente a la cuantizacion estandar IQ1_S de llama.cpp sobre el mismo borrador.

El modelo se deriva del borrador DFlash de z-lab (z-lab/Qwen3.5-4B-DFlash, Apache-2.0) mediante conversion y un ajuste fino de 825.000 actualizaciones sobre 100.000 prompts auditados en licencia. Requiere un runtime modificado de llama.cpp (BitDraft runtime v10) y una GPU NVIDIA con compute capability 8.0 o superior; no carga en llama.cpp, Ollama o LM Studio estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W1_M, borrador por bloques estilo DFlash con pesos feed-forward de un bit y precision mixta en el resto |
| Parametros totales | 391.118.336 (dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de la configuracion de referencia; el borrador hereda la ventana del objetivo) |
| Tipos de cuantizacion | W1 en capas feed-forward (1,03 bits/peso con escalas), Q4_K en atencion y fusion de entrada, Q6_K en algunas proyecciones de valor, vocabulario Q4_K restringido a 65.536 tokens; 2,7 bits/peso en el archivo completo (2,2 sin la cabeza de vocabulario) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo Qwen3.5-4B-BitDraft-W1_M.gguf, 279,4 MB) |

## Arquitectura y entrenamiento

El modelo es un borrador por bloques de estilo DFlash: predice varios tokens futuros de golpe para que el modelo objetivo los verifique en paralelo. La innovacion principal es la representacion de pesos: las capas feed-forward almacenan un signo mas una escala y un desplazamiento aprendidos por fila, con las entradas de gate y up redondeadas a 4 bits y las de la proyeccion down a 8 bits. La atencion y la capa de fusion de entrada usan Q4_K, con algunas proyecciones de valor en Q6_K, y la tabla de vocabulario esta restringida a una lista corta de 65.536 tokens a la que se anaden en tiempo de peticion los tokens presentes en la solicitud.

El entrenamiento parte del borrador DFlash publicado (z-lab/Qwen3.5-4B-DFlash) y no se hizo desde cero: se convirtio y se ajusto durante 825.000 actualizaciones sobre 100.000 prompts con licencia auditada. Todas las respuestas de entrenamiento fueron generadas por el propio modelo objetivo, segun la data card del autor. Los datasets declarados cubren instruccion general (Nemotron-Post-Training-Dataset-v2, WildChat-4.8M, OpenAssistant/oasst2), codigo y trayectorias de agentes (self-oss-instruct-sc2, SWE-rebench-openhands-trajectories), matematicas (orca-math-word-problems-200k, gsm8k), tool calling (ToolACE, glaive-function-calling-v2, hermes-function-calling-v1), multilingue (aya_dataset), documentos largos (pg19, govreport-summarization) y QA cientifico (qasper).

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para Qwen3.5-4B Q4_K_M, que los verifica uno a uno.
- Salida identica al objetivo en modo greedy cuando se activa `GGML_CUDA_DECODE_CONSISTENT=32`; en muestreo, la salida sigue la distribucion del modelo objetivo.
- No es un modelo de lenguaje autonomo: no genera texto por si mismo ni responde peticiones sin el modelo objetivo.
- No soporta tool calling, agentes ni razonamiento propios; esas capacidades pertenecen al modelo objetivo Qwen3.5-4B.
- Capacidades multilingues: no disponibles como capacidad propia del borrador.
- Perfil de rendimiento medido en peticiones generales, de codigo y de tool calling (los prompts del benchmark proceden de SPEED-Bench, SWE-rebench y BFCL).

## Casos de uso

- Aceleracion de inferencia local de Qwen3.5-4B: desplegar el borrador junto al objetivo en llama.cpp con el runtime BitDraft reduce el tiempo por token generado entre un 3 y un 20 por ciento segun el escenario, con un coste de VRAM adicional de solo 279 MB.
- Servidores de un solo usuario en GPU de consumo: en una RTX 5080, con `-np 1` y contexto de 32.768, el borrador aporta velocidad sin cambiar la salida del objetivo, lo que lo hace adecuado para asistentes personales o entornos de desarrollo locales.
- Generacion de codigo asistida: los prompts de SWE-rebench del benchmark muestran que el borrador mantiene su ventaja en peticiones de codigo, por lo que encaja en flujos de autocompletado y refactorizacion ejecutados en local.
- Agentes con tool calling: el benchmark incluye peticiones de BFCL y el borrador acelera tambien ese tipo de turnos, util en pipelines de agentes que encadenan llamadas a funciones sobre Qwen3.5-4B.
- Evaluacion de tecnicas de cuantizacion extrema: sirve como referencia reproducible para investigar pesos de un bit en capas feed-forward dentro de un runtime de decodificacion especulativa.
- Despliegue con requisitos estrictos de memoria: al ocupar 279,4 MB frente a los 381 MB del DFlash Q4_K_M, deja mas VRAM libre para el contexto KV o para el propio modelo objetivo en GPUs con poca memoria.
- Reproduccion de benchmarks de decodificacion especulativa: el autor publica el conjunto de 1.922 prompts congelado antes del entrenamiento, lo que permite replicar las mediciones de velocidad y tasa de aceptacion.

## Benchmarks y rendimiento

El autor reporta resultados sobre 1.922 prompts de SPEED-Bench, SWE-rebench y BFCL, congelados antes del entrenamiento, ejecutados en una RTX 5080 con batch uno, contexto de 32.768 y cache de prompt desactivada. Cada celda es la velocidad relativa al borrador DFlash Q4_K_M publicado, con la tasa de tokens aceptados entre parentesis cuando esta disponible en la informacion.

| Comparacion | Velocidad relativa | Ambito |
|---|---|---|
| Frente a DFlash Q4_K_M publicado | 1,058x | peticiones generales |
| Frente a DFlash Q4_K_M publicado | mas rapido en todos los escenarios probados | global |
| Frente a IQ1_S de llama.cpp sobre el mismo DFlash | 1,201x | peticiones generales |
| Frente a IQ1_S de llama.cpp sobre el mismo DFlash | 1,14x - 1,45x | todos los escenarios |
| Frente a control DFlash Q4_K_M ajustado con los mismos datos y actualizaciones | 1,061x | no especificado |
| Frente a DFlash con el objetivo Unsloth actual (40 prompts) | 1,029x | peticiones generales |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no genera respuestas propias: la calidad depende integramente del objetivo Qwen3.5-4B.

## Requisitos de hardware

- VRAM adicional para el borrador: 279,4 MB en el archivo GGUF, mas las estructuras del runtime.
- GPU obligatoria: NVIDIA con compute capability 8.0 o superior (RTX 30 series, A100 o posteriores). Probado en RTX 5080 con CUDA 13.1 y `sm_120a`. En GPUs anteriores el kernel de tensor cores de un bit no existe, las propuestas del borrador son erroneas y la decodificacion solo ralentiza al objetivo.
- Cabe en GPU de consumo: si, en cualquier RTX 30 series o superior, siempre que quepa tambien el objetivo Qwen3.5-4B Q4_K_M.
- Despliegue: exclusivamente con el runtime BitDraft de llama.cpp (rama `bitdraft-runtime-v10`, basada en el commit upstream `792fcf4e7` mas un commit con los cambios DFlash, kernel W1_M y lista corta de vocabulario). No funciona en llama.cpp, Ollama, LM Studio ni otras aplicaciones GGUF estandar.
- Configuracion de referencia: `--spec-type draft-dflash --spec-draft-n-max 3 --spec-draft-n-min 0 --spec-draft-p-min 0 -np 1 -ngl 99 -ngld 99 -c 32768 -fa on --jinja`, con `GGML_CUDA_DECODE_CONSISTENT=32` (cuesta entre un 3 y un 7 por ciento de velocidad pero garantiza salida byte a byte identica al objetivo en greedy).
- Latencia y throughput: no se publican valores absolutos de tokens por segundo, solo ratios relativos. La profundidad de borrador optima medida es 3. El servicio concurrente no esta medido; `-np 1` sirve una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits por peso | Tamano | Licencia | Runtime |
|---|---|---|---|---|---|---|
| BitDraft W1_M (este) | 391 M | 32.768 | 1,03 en FF, 2,7 global | 279,4 MB | Apache-2.0 | BitDraft llama.cpp v10 |
| DFlash Q4_K_M (z-lab) | no disponible | no disponible | 4 bits aprox. | 381 MB | Apache-2.0 | llama.cpp con soporte DFlash |
| DFlash IQ1_S (llama.cpp) | no disponible | no disponible | 1 bit aprox. | no disponible | Apache-2.0 | llama.cpp estandar |
| Control DFlash Q4_K_M ajustado | no disponible | no disponible | 4 bits aprox. | no disponible | Apache-2.0 | llama.cpp con soporte DFlash |

El borrador BitDraft supera en velocidad a las tres alternativas en los escenarios medidos, pero exige un runtime modificado y hardware con compute capability 8.0 o superior, mientras que las versiones DFlash estandar funcionan en el llama.cpp upstream.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen3.5-4B Q4_K_M no produce ninguna salida util.
- No carga en llama.cpp, Ollama, LM Studio ni otras aplicaciones GGUF estandar; requiere compilar el runtime BitDraft v10 para CUDA.
- En GPUs con compute capability inferior a 8.0 el borrador no acelera y puede ralentizar la generacion, aunque la salida sigue siendo correcta.
- Sin `GGML_CUDA_DECODE_CONSISTENT=32`, las respuestas largas en greedy pueden diferir del objetivo tras un empate cercano de tokens (29 de 40 comprobadas); el autor senala que ninguna de las dos variantes es mas correcta, pero la reproducibilidad exige activar la variable.
- El servicio concurrente no esta medido; los resultados corresponden a una sola peticion simultanea.
- Las mediciones de referencia se hicieron con una build de Unsloth del objetivo que ya no esta publicada; con la build actual la ventaja baja de 1,035x a 1,029x, segun el autor.
- El nombre interno del GGUF es `Qwen3.5 4B DFlash`, heredado de la conversion, lo que puede confundir en herramientas de inspeccion.
- Riesgo de alucinacion y sesgos: dependen exclusivamente del modelo objetivo; el borrador no introduce contenido propio, pero tampoco lo filtra.
- Licencia Apache-2.0 permite uso comercial; el modelo base DFlash tambien es Apache-2.0.
- El repositorio tiene solo 4 descargas y 0 likes en el momento de la consulta, por lo que la validacion por terceros es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF
- Modelo base DFlash: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Modelo objetivo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF Q4_K_M del objetivo (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/main/Qwen3.5-4B-Q4_K_M.gguf
- Runtime BitDraft en GitHub: https://github.com/philippesic/llama.cpp/tree/bitdraft-runtime-v10
- Commit upstream de llama.cpp de referencia: https://github.com/ggml-org/llama.cpp/commit/792fcf4e7501972b595d3aeeb85153f9926f6aef
- Instrucciones de compilacion del runtime: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF/blob/main/runtime/README.md
- Data card del entrenamiento: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF/blob/main/DATA_CARD.md
