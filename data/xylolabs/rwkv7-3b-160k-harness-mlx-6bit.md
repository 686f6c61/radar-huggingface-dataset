# Xylolabs/RWKV7-3B-160k-harness-MLX-6bit

## Resumen

RWKV7-3B-160k-harness-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo RWKV7-3B-160k-harness, publicado por Xylolabs a partir de los pesos oficiales de rwkv-org. Se trata de una variante de RWKV-7, una arquitectura de red neuronal recurrente lineal (linear RNN) disenada para mantener un coste de memoria constante en inferencia independientemente de la longitud de la secuencia, con una ventana de contexto declarada de 160.000 tokens.

El modelo base esta orientado a chat, razonamiento, programacion y uso de herramientas (function calling), con soporte bilingue ingles y chino. Su rasgo diferencial es un control nativo del esfuerzo de razonamiento en cuatro niveles (`off`, `low`, `medium`, `high`) mediante etiquetas think en la plantilla de chat, junto con compatibilidad con harnesses agenticos multi-turno compatibles con OpenAI.

Esta ficha es relevante para desarrolladores que quieran ejecutar un modelo de ~3B de parametros con contexto muy largo en hardware Apple Silicon (formato MLX) sin degradar demasiado la fidelidad respecto a los pesos BF16, gracias a una cuantizacion de 6 bits con divergencia KL baja segun los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linear RNN RWKV-7 (`RWKV7ForCausalLM`), 32 capas, `hidden_size=2560`, `num_heads=40` |
| Parametros totales | 2,9B en el modelo base (3B en la denominacion); el recuento de parametros de esta cuantizacion no ha sido verificado por el autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160.000 tokens (segun la denominacion del modelo); los datos de precision publicados cubren hasta 64k tokens |
| Tipos de cuantizacion | 6 bits en MLX (existen variantes de 8 y 4 bits del mismo autor) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 2,72 GB) |

Datos adicionales de la model card: `vocab_size=65536`, modelo base `rwkv-org/RWKV7-3B-160k-harness` (commit `a6d3a750c9`), libreria `mlx`, prueba inicial sobre `mlx-lm 0.32.2`.

## Arquitectura y entrenamiento

RWKV-7 es una red neuronal recurrente lineal con huella de memoria constante O(1) y sin cache KV, lo que la diferencia de los transformers clasicos. Esto permite inferencia con memoria estable en secuencias muy largas (hasta 160k tokens en el modelo base). El modelo cuenta con 32 capas, dimension oculta de 2560 y 40 cabezas de atencion dentro del esquema RWKV7ForCausalLM.

El modelo base esta construido sobre `rwkv7-g1m-2.9b` y orientado a tareas agenticas: razonamiento con niveles de esfuerzo configurables, codigo y tool calling multi-turno. La model card menciona mejoras sobre la version 1.0 en harnesses de agentes de codigo (`pi` y `dsh`), con reduccion de >65% en errores de tool call. No se dispone de datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

La cuantizacion de Xylolabs anade un detalle tecnico: la primera capa de normalizacion se almacena en FP32, con lo que `mlx-lm` mantiene el estado recurrente tambien en FP32. Segun el autor, la divergencia KL respecto a BF16 no crece con la longitud hasta 64k tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento con esfuerzo controlable en cuatro niveles: `off`, `low`, `medium` (por defecto) y `high`, mediante etiquetas think en la plantilla de chat.
- Function calling y tool calling multi-turno con formato `<tool_call>`/`<tool_response>`, compatible con harnesses estilo OpenAI, `pi` y `dsh`.
- Agentic coding: lectura, escritura de tests y edicion de codigo dentro de harnesses (tareas `t1_read_bug`, `t2_write_test`, `t3_edit_fix`, `t4_no_tool`).
- Matematicas y resolucion de problemas (GSM8K, MATH-500).
- Programacion y generacion de codigo (HumanEval).
- Fusion automatica de mensajes `user` consecutivos y preservacion del razonamiento en multiple turno (segun la model card).
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse en harnesses agenticos como `pi` o `dsh` para leer bugs, escribir tests y editar ficheros; los datos publicados reportan un 84,77% de tasa de exito `avg@32` en el conjunto combinado.
- Asistente de programacion dentro del IDE: con soporte de function calling y tool calling, se puede usar para consultar documentacion, ejecutar comandos y modificar codigo en flujos multi-paso.
- Generacion de codigo en produccion asistida: HumanEval `pass@1` de 64,02% en nivel `medium`, adecuado para autocompletado y generacion de funciones unitarias con revision humana.
- Atencion al cliente o asistente conversacional en ingles y chino: la arquitectura recurrente mantiene memoria constante, lo que lo hacia viable para conversaciones largas en dispositivos con RAM limitada (Apple Silicon).
- Tutoria matematica y resolucion de problemas paso a paso: GSM8K de 78,06% y MATH-500 de 63,20% con esfuerzo `medium`, util para asistentes educativos con razonamiento explicado.
- Analisis de documentos largos: la ventana nominal de 160k tokens permite resumir, interpretar o buscar informacion en contratos, logs o informes extensos, aunque el propio autor solo valida la precision hasta 64k.
- Sistemas embebidos o en local para privacidad: al pesar 2,72 GB y ejecutarse con MLX, se puede desplegar en portatiles Apple sin enviar datos a servicios externos.
- Automatizacion de pipelines con tool calling: el modelo puede orquestar llamadas a herramientas en cadenas de varios pasos (consultas a APIs, generacion de ficheros, ejecucion de tests).

## Benchmarks y rendimiento

Resultados del modelo base (evaluados con `temperature=0.8`, `top_p=0.95`; `avg@3` en suites estaticas, `avg@32` en harnesses agenticos):

| Benchmark | `low` | `medium` |
|---|---:|---:|
| GSM8K | 76,27% ± 0,72% | 78,06% ± 1,07% |
| MATH-500 | 62,20% ± 1,31% | 63,20% ± 1,11% |
| HumanEval (`pass@1`) | 55,89% ± 2,54% | 64,02% ± 0,61% |
| BFCL-13 (estatico) | 70,92% ± 0,50% | 69,72% ± 0,80% |
| BFCL Agentic (Memory) | 20,43% | — |
| BFCL Multi-Turn | 6,75% | — |
| `pi + dsh` combinado (`avg@32`, 256 ejecuciones) | 84,77% (217/256) | 84,38% (216/256) |
| `pi` (4 tareas, `avg@32`) | 91,41% | 91,41% |
| `dsh` (4 tareas, `avg@32`) | 78,12% | 77,34% |

Desglose por tarea (`pi + dsh`, `avg@32`):

| Harness | Tarea | `low` | `medium` |
|---|---|---:|---:|
| `pi` | `t1_read_bug` | 100,0% (32/32) | 100,0% (32/32) |
| `pi` | `t2_write_test` | 84,4% (27/32) | 90,6% (29/32) |
| `pi` | `t3_edit_fix` | 81,2% (26/32) | 75,0% (24/32) |
| `pi` | `t4_no_tool` | 100,0% (32/32) | 100,0% (32/32) |
| `dsh` | `t1_read_bug` | 96,9% (31/32) | 96,9% (31/32) |
| `dsh` | `t2_write_test` | 56,2% (18/32) | 53,1% (17/32) |
| `dsh` | `t3_edit_fix` | 59,4% (19/32) | 62,5% (20/32) |
| `dsh` | `t4_no_tool` | 100,0% (32/32) | 96,9% (31/32) |

Precision de la cuantizacion 6 bits frente a BF16 (medida con `mlx-lm` sobre H200; KL menor es mejor; "respuestas propias" = 148 respuestas del modelo BF16 con todos los niveles de razonamiento, algunas con herramientas):

| Cuantizacion | Tamano | KL respuestas propias | top-1 | KL WikiText-2 | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 bits | 3,25 GB | 0,00011 | 99,59% | 0,00021 | 99,15% | 0,00027 | 99,18% |
| 6 bits (esta) | 2,72 GB | 0,00083 | 98,87% | 0,00130 | 98,10% | 0,00125 | 98,33% |
| 4 bits | 2,06 GB | 0,01390 | 95,42% | 0,02566 | 92,40% | 0,02369 | 92,85% |

Detalles adicionales: `BFCL Agentic (20,43%)` desglosado incluye `memory_kv 14,84%` (resto no disponible por truncado de la model card). La KL no crece con la longitud hasta 64k tokens segun el autor. No se han publicado porcentajes de recuperacion de cuantizacion sobre benchmarks de tareas finales (GSM8K, HumanEval, etc.) en la informacion disponible; los datos anteriores corresponden al modelo base BF16.

## Requisitos de hardware

- Peso del repositorio: 2,72 GB (6 bits MLX), por lo que el modelo cabe en los 8 GB de memoria unificada de un Apple Silicon base, aunque con margen justo para contexto largo.
- Ejecucion con `mlx-lm 0.32.2`; segun el autor, se ha probado sobre CUDA con GPU NVIDIA H200 y "todavia no en Mac", por lo que el soporte de inferencia en Apple Silicon esta pendiente de validacion formal.
- La primera capa de normalizacion en FP32 obliga a mantener el estado recurrente en FP32, lo que reduce ahorro de memoria pero mantiene precision.
- El modelo base en BF16 ocupa ~5,5 GiB, lo que da una referencia de memoria para la variante sin cuantizar.
- Alternativas de despliegue: `mlx-lm` (recomendado en la model card), y potencialmente otros backends RWKV-7 que acepten GGUF/safetensors, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Solo se indica que el modelo base conserva "fast long-context inference" por la arquitectura recurrente y que la cuantizacion mide con `mlx-lm` en H200.
- No hay datos sobre VRAM exacta por nivel de cuantizacion para GPUs dedicadas; la variante 6 bits ocupa 2,72 GB de pesos, y habria que sumar estado recurrente FP32 y overhead del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-3B-160k-harness-MLX-6bit (esta) | ~3B (2,9B base) | 160k nominal, validado hasta 64k | Linear RNN RWKV-7, 6-bit MLX | Apache 2.0 | Hugging Face (MLX) |
| RWKV7-3B-160k-harness-MLX-8bit | ~3B | 160k | RWKV-7, 8-bit MLX (3,25 GB) | Apache 2.0 | Hugging Face |
| RWKV7-3B-160k-harness-MLX-4bit | ~3B | 160k | RWKV-7, 4-bit MLX (2,06 GB) | Apache 2.0 | Hugging Face |
| rwkv-org/RWKV7-3B-160k-harness (BF16) | 2,9B | 160k | RWKV-7 BF16 (~5,5 GiB) | Apache 2.0 | Hugging Face |

No se conocen comparativas publicadas frente a modelos de otros fabricantes (por ejemplo, Qwen, Llama o Gemma de tamano similar) en la informacion disponible. Tampoco hay datos de benchmarks de la cuantizacion 6 bits frente a otros formatos de cuantizacion (GGUF, GPTQ, AWQ) del mismo modelo.

## Limitaciones y advertencias

- La model card advierte de que el modelo se ejecuto en `mlx-lm` sobre CUDA (H200) y "todavia no en Mac": la inferencia en Apple Silicon no esta validada.
- Requiere `--trust-remote-code`, lo que ejecuta un fichero Python del repositorio (`hf_rwkv_tokenizer.py`, tokenizer de rwkv-org); hay que revisarlo antes de ejecutar en entornos sensibles.
- Solo soporta ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- El entrenamiento del modelo base no esta documentado en la model card (tokens, dataset, RLHF/DPO): no disponibles.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks reportados no incluyen evaluaciones de factualidad.
- Rendimiento en BFCL Multi-Turn bajo (6,75%) y BFCL Agentic Memory bajo (20,43%), lo que limita su uso en tareas con memoria persistente o multi-turno compleja.
- Los datos de precision de cuantizacion estan medidos hasta 64k tokens, aunque la ventana nominal sea de 160k; no hay validacion de precision por encima de 64k.
- La cuantizacion de 6 bits introduce una divergencia KL de 0,00083 en respuestas propias (98,87% top-1), mayor que la de 8 bits pero menor que la de 4 bits; para aplicaciones sensibles a la fidelidad numerica se recomienda la variante de 8 bits.
- El recuento de parametros del repositorio no ha sido verificado por el autor; no se debe inferir VRAM a partir de esa cifra sin medir.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a rwkv-org y su licencia debe respetarse igualmente en redistribuciones.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar, por lo que no hay evidencia de batalla ni soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Variante 8 bits: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit/blob/main/accuracy-by-size.csv
- Imagen de KL media por tamano: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit/resolve/main/accuracy-mean-kl-dark.png
- Imagen de top-1 por tamano: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit/resolve/main/accuracy-top1-dark.png
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
