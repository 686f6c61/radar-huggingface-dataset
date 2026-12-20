# Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF

## Resumen

Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF es una cuantizacion hibrida experimental de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de ~35B parametros totales y ~3B activos por token. La variante "D8H" (dense/head en Q8_0) sustituye las proyecciones densas, la cabeza de salida, la proyeccion down del experto de la capa 2 y la capa MTP por tensores Q8_0 extraidos de la cuantizacion de Unsloth, manteniendo el resto de expertos en IQ3_S del repositorio de ISTA-DASLab.

El objetivo es optimizar la inferencia en GPUs Pascal sin `dp4a` (concretamente una Tesla P100 de 16 GB), donde el cuello de botella es el desempeno de descompresion de pesos y no el ancho de banda. Segun el autor, alcanza ~92 tokens/s en chat y ~114 tokens/s generando codigo con 256k de contexto, un 22% mas rapido que la cuantizacion IQ3_S original.

Es un proyecto de aficionado con mediciones en una unica maquina y scripts mayoritariamente generados con asistencia de IA sin revision linea a linea. Su interes radica en documentar una tecnica de mezcla de cuantizaciones por tipo de tensor y en hacer viable un MoE de 35B en hardware de 16 GB, a costa de requerir ~41 GB adicionales de RAM del sistema para la tabla PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP para decodificacion especulativa; incluye tabla PLE (per-layer token embedding) tipo n-gram |
| Parametros totales | 56.376.690.560 (~56B contando ambos shards: ~35B del modelo, ~20B de la tabla PLE y capa MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 256k (segun el autor, con el motor Strata) |
| Tipos de cuantizacion | IQ3_S para expertos; Q8_0 para proyecciones densas, output head, `blk.2.ffn_down_exps` y capa MTP; tabla PLE en BF16 (opciones alternativas: IQ4_NL, Q8_0, Q5_0/Q5_1, Q4_0, FP8) |
| Idiomas soportados | no disponible (la evaluacion KL incluye aleman, frances, espanol, ruso, chino y japones, pero no se declara lista oficial) |
| Licencia | other / mixed-per-file (ver LICENSES/README.md en el repo) |
| Formato de pesos | GGUF, dividido en 2 shards (17,8 GB + 41 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE con ~3B parametros activos por token. Esta cuantizacion no modifica el entrenamiento ni los pesos del modelo base: parte de la cuantizacion GSQ-RCO IQ3_S de ISTA-DASLab y sustituye tensores concretos por copias byte a byte de la cuantizacion Q8_0 de Unsloth. Los cambios afectan a 74 proyecciones densas (`attn_qkv_gate`, `attn_q`, `attn_output`, `ssm_out`), a la cabeza de salida (`output.weight`, de Q6_K a Q8_0), a `blk.2.ffn_down_exps` (de IQ2_S a Q8_0, porque Strata no ejecuta proyecciones down IQ2_S en GPU) y a la capa MTP `blk.40` (de Q4_K a Q8_0).

La motivacion tecnica es que la P100 carece de `dp4a`, por lo que el coste dominante durante la generacion es desempaquetar pesos cuantizados, no leerlos de memoria. Los k-quants e i-quants son baratos en memoria pero caros de desempaquetar, mientras que Q8_0 tiene un kernel Pascal dedicado en el motor Strata. El autor verifico la compatibilidad de la mezcla: nombres, formas y pesos del router coinciden, los tensores sin cuantizar son identicos salvo `ssm_a` (diferencia ~1e-8 por redondeo en coma flotante) y los tensores del mismo tipo de cuantizacion son identicos byte a byte. La capa MTP aporta poco por si sola; la mayor parte de la mejora proviene de las capas densas.

## Capacidades

- Generacion de texto conversacional en modo chat, con rendimiento medido de ~92 tokens/s en una P100.
- Generacion de codigo, con ~114 tokens/s medidos en el mismo hardware.
- Razonamiento y procesamiento de contexto largo: la evaluacion KL demuestra degradacion estable hasta ventanas de 32k tokens con al menos 16k de contexto previo.
- Capacidad multilingue: la evaluacion de divergencia KL cubre aleman, frances, espanol, ruso, chino y japones, aunque no se publica una lista oficial de idiomas.
- Decodificacion especulativa mediante la capa MTP (`blk.40`) en Q8_0.
- Tabla PLE de tipo n-gram (~20B parametros) que permanece en RAM y se consulta fila a fila por token.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 35B en hardware legacy: el caso disenado explicitamente por el autor. Una Tesla P100 de 16 GB carga el primer shard (17,8 GB, con parte en VRAM y el resto gestionado por el motor) mientras la tabla PLE de 41 GB reside en RAM del sistema. Apropiado para laboratorios con GPUs Pascal que quieran ejecutar modelos de 35B sin adquirir hardware nuevo.
- Generacion de codigo asistida en local: con ~114 tokens/s en una P100 y calidad medida frente a la cuantizacion base (KL de 0,1049 frente a 0,1089 en C++ y 0,1241 frente a 0,1262 en Python), es adecuado para autocompletado y generacion de funciones en entornos sin acceso a la nube.
- Procesamiento de documentos largos: la ventana de 256k y la estabilidad de KL en contexto largo (0,0398 en codigo y 0,0655 en prosa a 32k) permiten resumir o consultar repositorios y documentacion extensa en una sola pasada.
- Entornos con restriccion de memoria de GPU: la separacion entre shard de modelo (17,8 GB) y tabla PLE en RAM (41 GB) permite ajustar el consumo de memoria del sistema con la variante IQ4_NL de la tabla (11,5 GB, ~29 GB menos de RAM, mismo rendimiento y ~2% mas de KL a contexto corto).
- Servicio conversacional multilingue: la evaluacion KL multilingue (0,0779 frente a 0,0832 de la base) respalda su uso en interfaces de chat con usuarios en varios idiomas, siempre que se valide en el idioma concreto.
- Evaluacion de tecnicas de cuantizacion hibrida: el repositorio documenta el metodo de mezcla y las mediciones en TUNING-P100.md, por lo que sirve como referencia reproducible para quien investigue cuantizacion por tipo de tensor en GPUs sin `dp4a`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente divergencia KL frente a la cuantizacion completa Q8_0 de Unsloth, medida con `llama-perplexity --kl-divergence` de llama.cpp sobre texto local (documentacion de Strata y llama.cpp, codigo C++, codigo Python y cadenas de interfaz multilingues).

Contexto corto (ventanas de 512 tokens, 32 por dominio):

| Modelo | Prosa | C++ | Python | Multilingue | Media | Mismo token top |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 0,0633 | 0,1089 | 0,1262 | 0,0832 | 0,0954 | 91,6% |
| Este modelo | 0,0602 | 0,1049 | 0,1241 | 0,0779 | 0,0918 | 91,7% |

Contexto largo (ventanas de 32k tokens, cada token puntuado con al menos 16k de contexto):

| Modelo | Codigo | Prosa | Media | Mismo token top |
|---|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 0,0413 | 0,0655 | 0,0534 | 92,4% |
| Este modelo | 0,0398 | 0,0655 (parcial) | no disponible | no disponible |

Rendimiento de generacion medido en una Tesla P100 de 16 GB con el motor Strata: ~92 tokens/s en chat y ~114 tokens/s en codigo, un 22% mas rapido que la cuantizacion IQ3_S base (20% en chat, 33% en codigo). En una RX 6600 XT, esta variante resulto ~12% mas lenta que la IQ3_S base.

## Requisitos de hardware

- VRAM: 16 GB para el primer shard (17,8 GB en disco, con parte gestionada fuera de la GPU segun el motor). El segundo shard (41 GB, tabla PLE en BF16) permanece en RAM del sistema, no en la GPU.
- RAM del sistema: ~41 GB con la tabla PLE en BF16; ~29 GB menos usando la copia IQ4_NL de Unsloth (11,5 GB), lo que permite encajar el modelo en una maquina de 64 GB. La copia Q8_0 (~21 GB) queda en un punto intermedio.
- GPU recomendadas: el caso objetivo es Tesla P100 de 16 GB. En GPUs con `dp4a` o tensor cores el autor recomienda usar la GSQ-RCO IQ3_S base o cuantizaciones superiores.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; en una RX 6600 XT esta variante es ~12% mas lenta que la base.
- Opciones de despliegue: motor Strata (con kernel Pascal dedicado para Q8_0). El autor menciona llama.cpp como herramienta de medicion, pero no confirma el soporte completo de esta mezcla en llama.cpp.
- Latencia y throughput: ~92 tokens/s en chat y ~114 tokens/s en codigo en una P100 con 256k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (D8H-P100) | ~56B totales (35B modelo + ~20B PLE + MTP), ~3B activos | 256k | GGUF (2 shards) | other / mixed-per-file | Optimizado para Pascal sin `dp4a`; ~92 t/s chat en P100 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ3_S base) | ~35B MoE, ~3B activos | no disponible | GGUF | no disponible | Referencia del autor; ~67 t/s en P100; mejor en GPUs con `dp4a` |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B MoE, ~3B activos | no disponible | GGUF | no disponible | Fuente de los tensores Q8_0; incluye copias IQ4_NL y Q8_0 de la tabla PLE |
| Qwen/Qwen4-35B-A3B | ~35B MoE, ~3B activos | no disponible | no disponible | no disponible | Modelo base original |

## Limitaciones y advertencias

- Proyecto de aficionado: las mediciones se realizaron en una unica maquina y el codigo original (parche de Strata y scripts) fue mayoritariamente generado con asistencia de IA sin revision linea a linea.
- Mezcla de cuantizaciones no estandar: aunque el autor verifico la compatibilidad byte a byte, la combinacion de IQ3_S y Q8_0 por tensor puede no estar soportada por todos los motores de inferencia.
- Licencia mixta por archivo: es necesario revisar LICENSES/README.md antes de cualquier uso comercial; no se declara una licencia unica.
- Dependencia de hardware: el rendimiento documentado (~92 t/s) es especifico de la P100 con Strata; en GPUs con `dp4a` o tensor cores la variante base es preferible, y en RX 6600 XT esta resulta ~12% mas lenta.
- Requisito de RAM elevado: 41 GB con la tabla PLE en BF16; sin la variante IQ4_NL no cabe en maquinas de 64 GB.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; no se han publicado evaluaciones de seguridad, sesgo ni tasas de alucinacion.
- Idiomas: no se declara una lista oficial de idiomas soportados; la cobertura multilingue solo esta respaldada por la evaluacion KL sobre cadenas de interfaz.
- Contexto: los 256k se afirman con el motor Strata; no se documenta el comportamiento con otros motores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Licencias del repositorio: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF/blob/main/LICENSES/README.md
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
