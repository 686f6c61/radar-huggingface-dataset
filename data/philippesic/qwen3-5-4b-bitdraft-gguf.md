# philippesic/Qwen3.5-4B-BitDraft-GGUF

## Resumen

BitDraft W1_M WSP es un modelo borrador de decodificacion especulativa para Qwen3.5-4B, publicado por el usuario philippesic sobre el modelo base z-lab/Qwen3.5-4B-DFlash y distribuido en formato GGUF. Su funcion no es generar respuestas finales de forma autonoma, sino proponer bloques de tokens que el modelo objetivo Qwen3.5-4B verifica; el objetivo conserva la capacidad de emitir cualquier token, por lo que la salida final mantiene la distribucion del modelo grande.

La variante WSP (weight-space programming) aplica compresion adicional sobre las proyecciones de atencion, la fusion de caracteristicas del objetivo y el vocabulario compartido, reduciendo el archivo de 279 MB (W1_M original) a 166 MB, un 40,6 % menos, mientras mantiene las capas feed-forward de un bit. Segun las mediciones del autor en una RTX 5080 con objetivo Qwen3.5-4B Q4_K_M, alcanza 343 tokens/s en prompts generales, 1,586 veces la velocidad del objetivo en solitario, a costa de un 4,7 % de rendimiento general y 1,6 puntos porcentuales de tasa de aceptacion frente a W1_M.

Es relevante porque demuestra que un borrador de un bit puede acelerar la inferencia de un modelo de 4B en GPUs de consumo con un coste de almacenamiento de 166 MB, aunque requiere un fork especifico de llama.cpp (runtime v13) y no funciona con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas para borrador especulativo (dflash), lee 8 capas de caracteristicas del objetivo y propone bloques de hasta 3 tokens en una pasada |
| Parametros totales | 141.516.288 (metadatos del Hub); el archivo GGUF WSP ocupa 166 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada de forma nativa; las pruebas del autor usan 32K de contexto del objetivo |
| Tipos de cuantizacion | Feed-forward de 1 bit (un bit de signo por peso con escala y offset por fila); activaciones 4 bits (gate/up) y 8 bits (down); atencion de 2 a 4 bits con correcciones FP16; fusion de caracteristicas de 1 a 4 bits con correcciones FP16; vocabulario compartido de 24.576 filas Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere el fork BitDraft de llama.cpp, runtime v13; no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

W1_M es un modelo borrador (draft model) de tipo dflash que consume caracteristicas de 8 capas del modelo objetivo Qwen3.5-4B y genera un bloque de tokens en una sola pasada por 6 capas transformer. Las capas feed-forward usan pesos de un bit con escala y desplazamiento por fila, mientras que las activaciones se cuantizan a 4 bits en gate y up y a 8 bits en down. El vocabulario esta atado (tied) al del objetivo: 65.536 filas Q4_K en W1_M original, reducidas a 24.576 filas Q4_K en WSP.

El entrenamiento original de W1_M consistio en 825.000 actualizaciones sobre 100.000 respuestas generadas por el objetivo, con un presupuesto de datos que incluye Nemotron-Post-Training-Dataset-v2, WildChat-4.8M, self-oss-instruct-sc2, SWE-rebench-openhands-trajectories, qasper, oasst2, aya_dataset, ToolACE, glaive-function-calling-v2, hermes-function-calling-v1, pg19, orca-math-word-problems-200k, gsm8k y govreport-summarization. Para WSP se congelaron las capas de un bit y se entreno el modelo comprimido para igualar los estados ocultos de W1_M, con un vocabulario modificado y 80 pasos adicionales de entrenamiento. La decodificacion especulativa es la innovacion central: el borrador propone hasta tres tokens por paso y el verificador nativo del objetivo acepta o rechaza cada uno.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Qwen3.5-4B, con verificacion por parte del modelo objetivo.
- Aceleracion de inferencia en prompts generales, modo thinking, muestreo, entradas largas, replay agentico y llamadas a herramientas.
- Coincidencia exacta con el texto del objetivo en los 1.680 casos codiciosos de una sola peticion probados por el autor.
- Soporte de llamadas a herramientas mediante el borrador, con tasas de aceptacion medidas en formatos de herramienta vistos y no vistos.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- No es un modelo conversacional autonomo: no se debe usar como generador independiente, solo como drafter emparejado con Qwen3.5-4B.

## Casos de uso

- Aceleracion de servidores de inferencia con Qwen3.5-4B en GPUs de consumo: cargar el borrador WSP de 166 MB junto al objetivo Q4_K_M para aumentar el throughput de decodificacion con un coste minimo de VRAM.
- Asistentes de codigo en local: el borrador mantiene tasas de aceptacion cercanas a las de W1_M en prompts generales y de codigo, reduciendo la latencia percibida en autocompletado.
- Agentes con llamadas a herramientas: en las pruebas del autor, WSP logra 1,238 veces la velocidad del objetivo en tareas de tool calling con un 87,7 % de aceptacion, adecuado para bucles agenticos de varios pasos.
- Replay de trazas agenticas: el escenario de agentic replay muestra 1,058 veces la velocidad del objetivo con un 75,0 % de aceptacion, util para reproducir conversaciones largas de agentes.
- Despliegue en entornos con VRAM limitada: al ocupar solo 166 MB, deja mas memoria disponible para el modelo objetivo y la cache KV en contextos de 32K.
- Evaluacion comparativa de decodificacion especulativa: sirve como referencia reproducible para investigar cuantizacion extrema de borradores (un bit) frente a controles de 4 bits.
- Inferencia por lotes pequenos: con 1 a 4 peticiones concurrentes WSP supera al objetivo (1,549x con 1 peticion, 1,243x con 2, 1,045x con 4), adecuado para estaciones de trabajo individuales.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5080 con objetivo Qwen3.5-4B Q4_K_M, contexto de 32K, runtime v13 y consistencia 32. Cada celda muestra la velocidad relativa frente al DFlash publicado y la tasa de aceptacion entre parentesis.

| Borrador | Tamano | General (880) | Thinking (320) | Muestreo (242 x 3) | Entrada larga (180) | Replay agentico (60) | Tool calls (120) | Formato no visto (120) |
|---|---:|---|---|---|---|---|---|---|
| DFlash Q4_K_M publicado | 381 MB | 1,000x (57,0 %) | 1,000x (73,6 %) | 1,000x (51,8 %) | 1,000x (53,4 %) | 1,000x (52,0 %) | 1,000x (63,9 %) | 1,000x (72,0 %) |
| Solo objetivo | — | 0,635x | 0,540x | 0,740x | 0,795x | 0,934x | 0,644x | 0,565x |
| DFlash IQ1_S | 145 MB | 0,881x (46,8 %) | 0,894x (63,2 %) | 0,918x (43,0 %) | 0,887x (38,3 %) | 0,941x (35,3 %) | 0,881x (50,5 %) | 0,908x (62,9 %) |
| Control 4 bits | 381 MB | 0,998x (51,8 %) | 1,011x (68,9 %) | 1,001x (47,1 %) | 0,999x (49,1 %) | 1,063x (75,4 %) | 1,233x (89,4 %) | 1,014x (68,0 %) |
| BitDraft W1_M | 279 MB | 1,057x (51,8 %) | 1,081x (69,7 %) | 1,041x (46,9 %) | 1,028x (49,6 %) | 1,074x (76,9 %) | 1,288x (89,9 %) | 1,071x (68,0 %) |
| BitDraft W1_M WSP | 166 MB | 1,007x (50,2 %) | 1,036x (68,4 %) | 1,007x (45,6 %) | 0,986x (47,2 %) | 1,058x (75,0 %) | 1,238x (87,7 %) | 1,027x (66,6 %) |

Rendimiento con tamano de lote (64 peticiones mixtas de hasta 128 tokens, tokens/s agregados):

| Peticiones concurrentes | Solo objetivo | Control 4 bits | W1_M | W1_M WSP | WSP vs objetivo |
|---:|---:|---:|---:|---:|---:|
| 1 | 196,3 | 309,3 | 320,7 | 304,2 | 1,549x |
| 2 | 328,6 | 416,7 | 430,7 | 408,4 | 1,243x |
| 4 | 475,3 | 517,6 | 530,8 | 496,9 | 1,045x |
| 6 | 563,8 | 564,7 | 575,9 | 545,4 | 0,967x |
| 8 | 643,2 | 583,5 | 588,2 | 558,6 | 0,868x |
| 12 | 702,1 | 586,5 | 579,8 | 553,0 | 0,788x |

En un estudio previo con borradores especializados W1_M (no WSP), el autor reporta 1,091x en codigo de llama.cpp, 1,082x en turnos de asistente de codigo y 0,990x en documentos frente a controles de 4 bits.

## Requisitos de hardware

- VRAM del borrador: 166 MB en disco y en memoria para WSP; el objetivo Qwen3.5-4B Q4_K_M consume ademas su propio espacio (no cuantificado en la informacion disponible).
- GPU probada: una RTX 5080 con CUDA 13.1 y descarga completa en una sola GPU.
- Compatibilidad con GPU de consumo: si, segun el autor el diseno apunta a GPUs de consumo; solo se documenta la RTX 5080.
- Despliegue: exclusivamente con el fork BitDraft de llama.cpp (rama bitdraft-runtime-v13) compilado con GGML_CUDA; llama.cpp estandar no puede leer el modelo empaquetado. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 343 tokens/s en prompts generales en RTX 5080 (1,586x frente al objetivo en solitario); 304,2 tokens/s agregados con 1 peticion concurrente y 496,9 con 4 en el test de lote.
- Escalado: WSP supera al objetivo hasta 4 peticiones concurrentes y queda por debajo a partir de 6, por lo que no es adecuado para lotes grandes.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | Velocidad general vs DFlash | Aceptacion general | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| BitDraft W1_M WSP | 166 MB | Borrador 1 bit + WSP | 1,007x | 50,2 % | Apache 2.0 | GGUF, fork BitDraft |
| BitDraft W1_M | 279 MB | Borrador 1 bit | 1,057x | 51,8 % | Apache 2.0 | GGUF, fork BitDraft |
| DFlash Q4_K_M publicado | 381 MB | Borrador 4 bits | 1,000x | 57,0 % | no disponible | GGUF |
| DFlash IQ1_S | 145 MB | Borrador 1 bit (IQ1_S) | 0,881x | 46,8 % | no disponible | GGUF |
| Control 4 bits | 381 MB | Borrador 4 bits | 0,998x | 51,8 % | no disponible | GGUF |

WSP ofrece el mejor equilibrio tamano/rendimiento frente a IQ1_S (166 MB frente a 145 MB, con 1,007x frente a 0,881x en general) y sacrifica un 4,7 % de velocidad frente a W1_M a cambio de un 40,6 % menos de almacenamiento.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con Qwen3.5-4B y verificado por el; usarlo como generador independiente produce salidas no validas.
- Requiere un fork no estandar de llama.cpp (bitdraft-runtime-v13) en Linux con CUDA; llama.cpp estandar no lee el formato empaquetado.
- Con lotes grandes (6 o mas peticiones concurrentes) el borrador rinde por debajo del objetivo en solitario (0,967x a 6, 0,788x a 12).
- En texto codicioso concurrente la salida puede diferir del objetivo en solitario incluso con consistencia activada.
- La comparacion WSP frente a W1_M mide un cambio completo de modelo (vocabulario distinto y 80 pasos extra), no solo la compresion.
- No hay mediciones especializadas de WSP; las cifras especializadas citadas corresponden al W1_M original.
- Riesgo de alucinacion: propio del modelo objetivo Qwen3.5-4B; el borrador no lo agrava porque el verificador puede rechazar cualquier propuesta.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el runtime fork debe revisarse por si impone condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF
- Modelo base: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Data card: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF/blob/main/DATA_CARD.md
- Repositorio BitDraft: https://github.com/philippesic/BitDraft
- Registro de mediciones WSP: https://github.com/philippesic/BitDraft/blob/main/results/wsp-release/result.md
- Estudio de borradores especializados: https://github.com/philippesic/BitDraft/blob/main/release/SUPPLEMENT.md
- Guia del modelo: https://github.com/philippesic/BitDraft/blob/main/docs/model.md
- Decodificador de referencia WSP: https://github.com/philippesic/BitDraft/blob/main/release/wsp/README.md
- Fork de llama.cpp (runtime v13): https://github.com/philippesic/llama.cpp/tree/bitdraft-runtime-v13
