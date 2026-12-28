# Xylolabs/RWKV7-3B-160k-harness-MLX-4bit

## Resumen

RWKV7-3B-160k-harness-MLX-4bit es una cuantización en 4 bits para MLX de rwkv-org/RWKV7-3B-160k-harness, publicada por Xylolabs el 24 de diciembre de 2026. El modelo base es un RWKV-7 de 2,9B parámetros, una red neuronal recurrente lineal (`RWKV7ForCausalLM`) entrenada para chat, razonamiento, código y uso de herramientas (function calling), con soporte nativo de cuatro niveles de esfuerzo de razonamiento (`reasoning_effort`: off, low, medium y high) mediante etiquetas think en su plantilla de chat.

La relevancia de esta ficha está en el compromiso entre memoria y calidad: los pesos ocupan 2,06 GB en 4 bits, y el autor reporta una divergencia KL de 0,0139 frente a los pesos BF16 en respuestas propias (0,052 con un redondeo 4-bit estándar de mlx-lm), manteniéndose estable hasta 64k tokens de contexto. Al tratarse de un RWKV-7, la inferencia mantiene un estado recurrente de coste constante, sin caché KV que crezca con la longitud de la secuencia, lo que facilita ventanas largas (160k en el nombre del modelo) en hardware Apple.

El modelo está orientado a desarrolladores que quieran ejecutar un agente conversacional con tool calling en un Mac con memoria unificada, y cubre inglés y chino con licencia Apache 2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 (linear RNN, `RWKV7ForCausalLM`), 32 capas, hidden_size 2560, 40 cabezas, vocab 65536 |
| Parámetros totales | 2,9B (modelo base); el alcance del recuento de parámetros de esta cuantización no está verificado |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 160k (según el nombre del modelo base); estabilidad de la cuantización verificada hasta 64k tokens |
| Tipos de cuantización | 4-bit (MLX); el autor publica también variantes MLX de 6-bit y 8-bit |
| Idiomas soportados | inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (2,06 GB); librería `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un RWKV-7, una red recurrente lineal que sustituye la atención cuadrática de los transformers por un estado recurrente de tamaño constante, lo que elimina la caché KV y mantiene un coste de memoria O(1) durante la generación, independientemente de la longitud de la secuencia. Según la model card, se construyó sobre `rwkv7-g1m-2.9b` y cuenta con 32 capas, `hidden_size=2560`, 40 cabezas y un vocabulario de 65536 tokens; en BF16 ocupa aproximadamente 5,5 GiB.

El modelo fue ajustado para comportamiento agéntico: control nativo de cuatro niveles de esfuerzo de razonamiento (`off`, `low`, `medium`, `high`), compatibilidad con los arneses de agente `dsh` y `pi` (merged de mensajes de usuario consecutivos, formato `<tool_call>`/`<tool_response>`, preservación del razonamiento entre turnos) y compatibilidad con interfaces tipo OpenAI. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens ni el uso de RLHF o DPO.

La cuantización a 4 bits de Xylolabs se ha comparado frente al redondeo 4-bit estándar de mlx-lm usando divergencia KL respecto a los pesos BF16 en un H200: 0,0139 frente a 0,052 en respuestas propias, con un acuerdo top-1 del 93,6 % frente al BF16.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con esfuerzo controlable: `off`, `low`, `medium` (por defecto) y `high` mediante plantilla de chat con etiquetas think.
- Function calling y tool calling con formato `<tool_call>`/`<tool_response>`.
- Uso en arneses agénticos (`pi`, `dsh`, interfaces compatibles con OpenAI).
- Generación de código (HumanEval pass@1 del 64,02 % en ajuste medium sobre el modelo base).
- Razonamiento matemático (GSM8K 78,06 %, MATH-500 63,20 % en ajuste medium).
- Ejecución en MLX con estado recurrente sin caché KV, adecuada para contextos largos.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Agentes de edición de código en local: el modelo ha sido evaluado en tareas de leer bugs, escribir tests y editar correcciones sobre los arneses `pi` y `dsh` (84,77 % avg@32), por lo que encaja en un flujo donde un agente investiga un repositorio y propone parches desde un Mac.
- Asistente de programación integrado en CLI: el soporte nativo de `<tool_call>`/`<tool_response>` y el merged de mensajes consecutivos permiten conectarlo a un bucle de herramientas (lectura de ficheros, ejecución de comandos) sin adaptadores adicionales.
- Automatización de respuesta a clientes en inglés o chino: la ventana de 160k y el estado recurrente O(1) hacen viable mantener conversaciones muy largas sin que el coste de memoria crezca por turno.
- Análisis de documentos largos en local: la cuantización mantiene la divergencia KL estable hasta 64k tokens, lo que permite resumir o consultar textos extensos en un portátil Apple con 16–24 GB de memoria unificada.
- Generación de tests y corrección bugeada en pipelines de revisión: con `reasoning_effort=low` se obtiene un 81,2 % en `t3_edit_fix` sobre `pi` y 100 % en `t4_no_tool`, útil para tareas con presupuesto de cómputo ajustado.
- Tutor educativo de matemáticas en inglés o chino: con `reasoning_effort=medium` responde con pasos intermedios y obtiene 78 % en GSM8K y 63 % en MATH-500 sobre el base, suficiente para ejercicios de secundaria.
- Prototipado de agentes con memoria en un Mac: aunque BFCL Agentic es bajo (20,43 %), sirve para pruebas de concepto de flujos con llamadas a función antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Resultados del modelo base (no de la cuantización) bajo `temperature=0.8, top_p=0.95`. Las suites estáticas reportan avg@3; los arneses de agente reportan avg@32 sobre 256 ejecuciones (8 tareas × 32).

| Benchmark | low | medium |
|---|---:|---:|
| GSM8K | 76,27 % ± 0,72 % | 78,06 % ± 1,07 % |
| MATH-500 | 62,20 % ± 1,31 % | 63,20 % ± 1,11 % |
| HumanEval (pass@1) | 55,89 % ± 2,54 % | 64,02 % ± 0,61 % |
| BFCL-13 (estático) | 70,92 % ± 0,50 % | 69,72 % ± 0,80 % |
| BFCL Agentic (memoria) | 20,43 % | no disponible |
| BFCL Multi-Turn | 6,75 % | no disponible |
| `pi + dsh` overall (avg@32) | 84,77 % (217/256) | 84,38 % (216/256) |
| `pi` (4 tareas) | 91,41 % | 91,41 % |
| `dsh` (4 tareas) | 78,12 % | 77,34 % |

Desglose por tarea en `pi + dsh` (low / medium): `t1_read_bug` 100 %/100 % (pi), 96,9 %/96,9 % (dsh); `t2_write_test` 84,4 %/90,6 % (pi), 56,2 %/53,1 % (dsh); `t3_edit_fix` 81,2 %/75,0 % (pi), 59,4 %/62,5 % (dsh); `t4_no_tool` 100 %/100 % (pi), 100 %/96,9 % (dsh).

Calidad de la cuantización 4-bit frente a BF16 (H200, mlx-lm):

| Cuantización | Tamaño | KL respuestas propias | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| 8-bit | 3,25 GB | 0,0001 | 0,0002 | 0,0003 | 99,3 % |
| 6-bit | 2,72 GB | 0,0008 | 0,0013 | 0,0013 | 98,4 % |
| 4-bit (este repo) | 2,06 GB | 0,0139 | 0,0257 | 0,0237 | 93,6 % |

No se han publicado resultados de benchmarks del propio checkpoint cuantizado a 4 bits más allá de las métricas de divergencia KL y top-1 indicadas.

## Requisitos de hardware

- VRAM equivalente: 2,06 GB de pesos en 4-bit; con overhead de MLX se recomienda al menos 4 GB de memoria unificada libre.
- Plataforma: MLX requiere Apple Silicon (serie M). El autor reporta que la evaluación se hizo en un H200 con mlx-lm, pero el destino natural es Mac.
- No cabe en GPU NVIDIA en este formato sin reconvertir a otro runtime; el modelo base en BF16 (~5,5 GiB) puede cargarse en tarjetas con al menos 12 GB.
- Despliegue: `mlx-lm` (recomendado por el autor), con `--trust-remote-code` porque carga el tokenizador `hf_rwkv_tokenizer.py` de rwkv-org. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; el beneficio estructural del RWKV-7 es que la memoria no crece con la secuencia, por lo que la decodificación a 64k tokens o más no requiere caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---:|---|---|---|---|
| RWKV7-3B-160k-harness-MLX-4bit | 2,9B base (no verificado tras cuantizar) | 160k (estabilidad verificada a 64k) | Apache 2.0 | Hugging Face (MLX safetensors) | Cuantización 4-bit para Apple Silicon |
| RWKV7-3B-160k-harness-MLX-6bit | 2,9B base | 160k | Apache 2.0 | Hugging Face | 2,72 GB, KL 0,0008 en respuestas propias |
| RWKV7-3B-160k-harness-MLX-8bit | 2,9B base | 160k | Apache 2.0 | Hugging Face | 3,25 GB, KL 0,0001, top-1 99,3 % |
| rwkv-org/RWKV7-3B-160k-harness (BF16) | 2,9B | 160k | Apache 2.0 | Hugging Face | Modelo de referencia, ~5,5 GiB |

No se han proporcionado resultados de modelos de la competencia (Llama, Qwen, etc.) en la información disponible; la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El modelo solo cubre inglés y chino; otros idiomas no están evaluados.
- Riesgo de alucinación: no se han publicado tasas de alucinación. El rendimiento en BFCL Multi-Turn es bajo (6,75 %), por lo que el uso de herramientas en conversaciones multi-turno complejas puede fallar más de lo deseable.
- BFCL Agentic (memoria) también es bajo (20,43 %), lo que limita tareas de memoria persistente entre llamadas.
- La cuantización 4-bit introduce una divergencia KL de 0,0139 frente a BF16 en respuestas propias, con top-1 de 93,6 %; para usos donde se requiera fidelidad al modelo original se recomienda la variante de 6 u 8 bits.
- Solo funciona en MLX (Apple Silicon). No hay versión GGUF ni soporte indicado para GPU NVIDIA.
- Requiere `--trust-remote-code`, porque la carga del tokenizador ejecuta código remoto de rwkv-org.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de la licencia del modelo base en rwkv-org.
- No se señalan capacidades multimodales (visión, audio).
- La cuantización se publica sin verificar el recuento de parámetros reales del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Variante 8-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit
- Licencia: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit/blob/main/LICENSE
- Benchmarks del autor: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio Xylolabs (tag y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
