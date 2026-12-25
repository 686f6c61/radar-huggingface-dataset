# Xylolabs/RWKV7-3B-160k-harness-MLX-8bit

## Resumen

RWKV7-3B-160k-harness-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo rwkv-org/RWKV7-3B-160k-harness, publicada por Xylolabs. El modelo base es un RWKV-7 de 2,9 mil millones de parametros, una red neuronal recurrente lineal (linear RNN) disenada para generacion de texto, razonamiento, codigo y uso de herramientas, con control de esfuerzo de razonamiento en cuatro niveles y soporte bilingue ingles-chino.

La relevancia de esta version reside en que permite ejecutar el modelo en entornos Apple MLX con un repositorio de 3,2 GB, manteniendo una divergencia KL de 0,00011 frente a los pesos BF16 en las respuestas propias del modelo y una tasa de coincidencia top-1 del 99,59%. La arquitectura RWKV-7 ofrece una huella de memoria constante O(1) sin cache KV, lo que facilita la inferencia en contextos largos.

Esta ficha se centra en la cuantizacion MLX de 8 bits; los datos de arquitectura y entrenamiento del modelo base se han tomado de la model card incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (linear RNN / RWKV7ForCausalLM), 32 capas, hidden_size=2560, num_heads=40 |
| Parametros totales | 2,9B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160k (segun el nombre del modelo base); la KL no crece hasta 64k tokens |
| Tipos de cuantizacion | 8-bit MLX (existen variantes 6-bit y 4-bit del mismo autor) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion MLX), 3,25 GB |
| Vocabulario | 65.536 tokens |
| Libreria | mlx-lm (probado en mlx-lm 0.32.2) |
| Modelo base | rwkv-org/RWKV7-3B-160k-harness (commit a6d3a750c9) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura RWKV-7, una red recurrente lineal (linear RNN) con estado recurrente de tamano constante y sin cache KV, lo que le permite mantener un coste de memoria O(1) independiente de la longitud de la secuencia. Cuenta con 32 capas, dimension oculta de 2560, 40 cabezas de atencion y un vocabulario de 65.536 tokens. El modelo completa pesa aproximadamente 5,5 GiB en BF16.

La model card del modelo base indica que fue construido sobre rwkv7-g1m-2.9b y que se entreno para tareas de chat, razonamiento, codigo y uso de herramientas, incluyendo compatibilidad con harnesses agénticos de multiples turnos (dsh, pi y compatibles con OpenAI), fusion automatica de mensajes de usuario consecutivos, soporte de tool_call/tool_response y preservacion del razonamiento entre turnos. No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

En esta version cuantizada, el primer norm se almacena en FP32, por lo que mlx-lm mantiene tambien el estado recurrente en FP32. La cuantizacion a 8 bits se realizo con MLX y fue validada frente a los pesos BF16 en una NVIDIA H200.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento controlable en cuatro niveles de esfuerzo (off, low, medium y high) mediante la etiqueta de razonamiento del chat template; medium es el nivel por defecto.
- Generacion de codigo, con resultados medidos en HumanEval.
- Resolucion de problemas matematicos (GSM8K, MATH-500).
- Function calling y tool calling con soporte de tool_call y tool_response.
- Ejecucion en harnesses agénticos multi-turno compatibles con dsh, pi y OpenAI.
- Fusion automatica de mensajes de usuario consecutivos y preservacion del contexto de razonamiento entre turnos.
- Inferencia con huella de memoria constante gracias a la arquitectura linear RNN sin cache KV.
- Compatibilidad con mlx-lm y con el tokenizer propio del repositorio (hf_rwkv_tokenizer.py).

## Casos de uso

- Asistente conversacional multi-turno: el modelo gestiona conversaciones largas con un contexto de 160k tokens y memoria O(1), adecuado para sesiones extensas sin crecimiento del estado.
- Agente de codigo en pipelines de CI/CD: el soporte de function calling y de harnesses como pi y dsh permite automatizar tareas de lectura de bugs, escritura de tests y edicion de codigo con una tasa de exito medible (84,77% avg@32 en el conjunto pi+dsh).
- Atencion al cliente bilingue: el soporte de ingles y chino con razonamiento configurable permite ajustar el coste de inferencia segun la complejidad de la consulta.
- Tutoria matematica: los resultados en GSM8K (78,06%) y MATH-500 (63,20%) lo hacen util para asistencia en ejercicios con explicaciones paso a paso.
- Automatizacion de herramientas internas: el tool calling permite conectar el modelo a APIs y sistemas internos con extraccion estructurada de llamadas.
- Despliegue local en entornos Apple: la cuantizacion MLX de 8 bits (3,25 GB) permite ejecutar el modelo en equipos con memoria unificada moderada.
- Generacion de codigo asistida en entornos de desarrollo: HumanEval pass@1 del 64,02% en nivel medium lo hace viable para autocompletado y generacion de funciones.

## Benchmarks y rendimiento

Resultados del modelo base (model card), con temperatura 0,8 y top_p 0,95; suites estaticas con avg@3 y harnesses con avg@32:

| Benchmark | Nivel low | Nivel medium |
|---|---:|---:|
| GSM8K | 76,27% ± 0,72% | 78,06% ± 1,07% |
| MATH-500 | 62,20% ± 1,31% | 63,20% ± 1,11% |
| HumanEval pass@1 | 55,89% ± 2,54% | 64,02% ± 0,61% |
| BFCL-13 (estatico) | 70,92% ± 0,50% | 69,72% ± 0,80% |
| BFCL agéntico (memoria) | 20,43% | no disponible |
| BFCL multi-turno | 6,75% | no disponible |
| pi + dsh overall (avg@32) | 84,77% (217/256) | 84,38% (216/256) |
| pi (4 tareas) | 91,41% | 91,41% |
| dsh (4 tareas) | 78,12% | 77,34% |

Precision de la cuantizacion frente a BF16 (medida con mlx-lm en una NVIDIA H200):

| Cuantizacion | Tamano | KL respuestas propias | top-1 | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8-bit (este repo) | 3,25 GB | 0,00011 | 99,59% | 0,00021 | 99,15% | 0,00027 | 99,18% |
| 6-bit | 2,72 GB | 0,00083 | 98,87% | 0,00130 | 98,10% | 0,00125 | 98,33% |
| 4-bit | 2,06 GB | 0,01390 | 95,42% | 0,02566 | 92,40% | 0,02369 | 92,85% |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 3,25 GB en 8-bit, mas el estado recurrente en FP32 y el overhead de mlx-lm.
- GPU recomendadas: el autor indica que los archivos se probaron en mlx-lm 0.32.2 sobre CUDA en una NVIDIA H200, pero no se ha publicado una lista de GPU recomendadas; todavia no se ha probado en Mac.
- Compatibilidad con GPU de consumo: no hay datos publicados sobre ejecucion en GPU de consumo; el tamano de 3,25 GB sugiere que cabe en GPU con 6-8 GB o mas, pero no esta confirmado.
- Opciones de despliegue: mlx-lm con --trust-remote-code (requiere ejecutar hf_rwkv_tokenizer.py del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo base ofrece inferencia de contexto largo rapida con memoria O(1), pero no hay cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Rendimiento |
|---|---|---|---|---|---|
| RWKV7-3B-160k-harness-MLX-8bit (este) | 2,9B | 160k | Apache 2.0 | 8-bit MLX, 3,25 GB | KL 0,00011 frente a BF16 |
| RWKV7-3B-160k-harness-MLX-6bit | 2,9B | 160k | Apache 2.0 | 6-bit MLX, 2,72 GB | KL 0,00083 |
| RWKV7-3B-160k-harness-MLX-4bit | 2,9B | 160k | Apache 2.0 | 4-bit MLX, 2,06 GB | KL 0,01390 |
| Modelos comparables de otro autor | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de otros autores de la misma categoria (linear RNN de ~3B orientados a razonamiento y tool calling); los unicos comparables directos son las variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- El modelo base esta limitado a ingles y chino; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion no cuantificado especificamente; los benchmarks de razonamiento y codigo no eliminan este riesgo en produccion.
- Los benchmarks BFCL multi-turno (6,75%) y agéntico con memoria (20,43%) muestran un rendimiento bajo en tareas de memoria y multiples turnos complejos.
- El rendimiento en harnesses agénticos depende del harness: pi alcanza 91,41% mientras que dsh se queda en 78,12%.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificarla y cumplir sus atribuciones.
- Requiere --trust-remote-code, que ejecuta un archivo Python del repositorio (hf_rwkv_tokenizer.py); esto supone un riesgo de seguridad que debe evaluarse en entornos sensibles.
- No se ha probado aun en Mac segun el autor; la solucion esta validada en CUDA con mlx-lm 0.32.2.
- No hay datos publicados de latencia, throughput ni requisitos de hardware mas alla del tamano de los pesos.
- El estado recurrente se mantiene en FP32, lo que anade consumo de memoria no incluido en el tamano del repositorio.
- No se han publicado detalles del entrenamiento (tokens, datos, alineacion), lo que dificulta evaluar sesgos y comportamiento fuera de los benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Variante 6-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit/blob/main/accuracy-by-size.csv
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria mlx-lm: https://pypi.org/project/mlx-lm/
