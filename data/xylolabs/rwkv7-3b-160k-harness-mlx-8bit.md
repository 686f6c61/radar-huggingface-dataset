# Xylolabs/RWKV7-3B-160k-harness-MLX-8bit

## Resumen
Xylolabs/RWKV7-3B-160k-harness-MLX-8bit es una cuantizacion en 8 bits del modelo RWKV-7 2.9B Agentic (rwkv-org/RWKV7-3B-160k-harness) en formato nativo de MLX para su uso con mlx-lm. El modelo original es una red neuronal recurrente lineal (RWKV-7, clase `RWKV7ForCausalLM`) especializada en chat, razonamiento, generacion de codigo y tool calling, con control de esfuerzo de razonamiento en cuatro niveles. Esta variante cuantizada ha sido producida por Xylolabs y mantiene una divergencia KL media de 0,0002 respecto a los pesos BF16, con un 99,3% de coincidencia top-1.

El modelo resulta relevante para desarrollo y experimentacion en inferseencia local sobre Apple Silicon: ocupa 3,25 GB en 8 bits y conserva la memoria de estado constante O(1) sin cache KV propia del diseno RWKV, lo que lo hace atractivo para contextos largos sin el coste cuadratico de memoria de los transformadores. La ventana nominal es de 160k tokens segun el nombre del checkpoint base, aunque la cuantizacion aguanta la precision hasta 64k tokens de forma estable. Es un modelo bilingue (ingles y chino) con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7, RNN lineal (`RWKV7ForCausalLM`) |
| Parametros totales | 2,9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160k (nombre del checkpoint); cuantizacion estable hasta 64k tokens |
| Tipos de cuantizacion | 8 bits MLX (repo tambien ofrece variantes 6-bit y 4-bit) |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo es una red recurrente lineal de la familia RWKV-7 (`rwkv7-g1m-2.9b`), con 32 capas, `hidden_size=2560`, 40 cabezas de atencion y `vocab_size=65536`, aproximadamente 5,5 GiB en BF16. A diferencia de un transformador, RWKV-7 mantiene un estado recurrente de tamano constante, por lo que la memoria de inferencia no crece con la longitud del contexto (sin cache KV de tipo transformer).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Si se documenta un ajuste orientado a agentes (harness) con soporte nativo de cuatro niveles de esfuerzo de razonamiento (`off`, `low`, `medium`, `high`) mediante `chat_template.jinja` con etiquetas think, compatibilidad con los harnesses `dsh`, `pi` y OpenAI-compatibles, fusion automatica de mensajes `user` consecutivos, manejo de `<tool_call>`/`<tool_response>` y preservacion del razonamiento multi-turno. La version actual reporta una reduccion del >65% en errores de tool call respecto a v1.0.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento controlable con cuatro niveles de esfuerzo (`off`, `low`, `medium`, `high`).
- Generacion y reparacion de codigo, con tareas de lectura de bugs, escritura de tests y edicion/fix.
- Function calling / tool calling con esquema OpenAI-compatible (`<tool_call>`/`<tool_response>`).
- Comportamiento agentico multi-paso compatible con harnesses tipo `pi` y `dsh`.
- Capacidad de decidir no invocar herramientas (`t4_no_tool`) y de operar sin tool calling.
- Preservacion de razonamiento entre turnos en flujos de agente.
- Inferencia de longitud de contexto larga con estado constante O(1).

## Casos de uso
- Agentes de codigo locales sobre Apple Silicon: el modelo puede leer un repositorio, escribir tests y proponer fixes dentro de harnesses compatibles (`pi`, `dsh`), con hasta 64k tokens de contexto fiable en la cuantizacion 8-bit; adecuado por su baja huella de memoria (3,25 GB).
- Autocompletado y asistencia de codigo en IDE con tool calling: el modelo puede invocar herramientas de busqueda o edicion en flujos multi-turno, integrándose en extensiones que hablan el esquema OpenAI-compatible.
- Chat de atencion al cliente bilingue (ingles/chino): explota la ventana de 160k nominal y el estado constante O(1) para conversaciones largas sin degradacion de memoria.
- Evaluacion de rutas de razonamiento economico: con `reasoning_effort=low` se obtiene un buen compromiso de precision (GSM8K 76,27%, HumanEval 55,89%) y menor coste de tokens; con `medium` se sube a 78,06% y 64,02%.
- Desarrollo de pipelines de agentes en entornos con memoria limitada: el modelo cabe en un portatil Apple Silicon (3,25 GB) y puede actuar como controlador de tareas simples (lectura de archivos, ejecucion de tests).
- Investigacion sobre modelos recurrentes lineales: util como referencia cuantizada reproducible para comparar latencia y memoria con transformadores de tamano similar.

## Benchmarks y rendimiento
Datos publicados en la model card para el modelo base (RWKV-7 2.9B Agentic). Muestreo unificado `temperature=0.8, top_p=0.95`. Las suites estaticas reportan `avg@3`, los harnesses agenticos `avg@32`.

| Benchmark | `low` | `medium` |
|---|---:|---:|
| GSM8K | 76,27% ± 0,72% | 78,06% ± 1,07% |
| MATH-500 | 62,20% ± 1,31% | 63,20% ± 1,11% |
| HumanEval (pass@1) | 55,89% ± 2,54% | 64,02% ± 0,61% |
| BFCL-13 (Static) | 70,92% ± 0,50% | 69,72% ± 0,80% |
| BFCL Agentic (Memory) | 20,43% | no disponible |
| BFCL Multi-Turn | 6,75% | no disponible |
| `pi + dsh` Overall (avg@32) | 84,77% (217/256) | 84,38% (216/256) |
| `pi` (4 tareas) | 91,41% | 91,41% |
| `dsh` (4 tareas) | 78,12% | 77,34% |

Desglose BFCL con estado (`low`): BFCL Agentic memory_kv 14,84%, memory_vector 17,42%, memory_rec_sum 29,03%; BFCL Multi-Turn base 9,00%, miss_func 4,50%, miss_param 8,50%, long_context 5,00%.

Fidelidad de la cuantizacion (divergencia KL frente a BF16 en mlx-lm sobre H200):

| Cuantizacion | Tamano | KL (respuestas propias) | KL (WikiText-2) | KL (held-out) | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,25 GB | 0,0001 | 0,0002 | 0,0003 | 99,3% |
| Xylolabs MLX 6-bit | 2,72 GB | 0,0008 | 0,0013 | 0,0013 | 98,4% |
| Xylolabs MLX 4-bit | 2,06 GB | 0,0139 | 0,0257 | 0,0237 | 93,6% |

## Requisitos de hardware
- VRAM/unified memory estimada: 3,25 GB de pesos + overhead de estado recurrente y buffers de trabajo; apto para equipos con 8-16 GB unificados.
- GPU recomendadas: Apple Silicon (M-series) con Metal; la medicion KL se realizo en NVIDIA H200 mediante mlx-lm.
- Cabe en consumer GPU: si, en Apple Silicon; no hay una ruta CUDA estandar para MLX, por lo que en GPUs NVIDIA no aplica directamente.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con `--trust-remote-code` para cargar el tokenizer de rwkv-org (`hf_rwkv_tokenizer.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles (solo se reporta la medicion de KL en H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Xylolabs RWKV7-3B-160k-harness MLX 8-bit | 2,9B | 160k nominal (estable a 64k) | Apache 2.0 | Hugging Face, mlx-lm | KL 0,0002, top-1 99,3% |
| Xylolabs RWKV7-3B-160k-harness MLX 6-bit | 2,9B | 160k nominal | Apache 2.0 | Hugging Face | 2,72 GB, KL 0,0013 |
| Xylolabs RWKV7-3B-160k-harness MLX 4-bit | 2,9B | 160k nominal | Apache 2.0 | Hugging Face | 2,06 GB, KL 0,0257 |
| rwkv-org/RWKV7-3B-160k-harness (BF16) | 2,9B | 160k | Apache 2.0 | Hugging Face | Referencia BF16 (~5,5 GiB) |

No se proporcionan comparativas con modelos de otras arquitecturas o familias en la informacion disponible.

## Limitaciones y advertencias
- Solo ingles y chino; no hay datos de rendimiento en castellano.
- Riesgo de alucinacion tipico de modelos de 2,9B, especialmente en MATH-500 y HumanEval, donde el rendimiento no es competitivo con modelos mucho mayores.
- BFCL Multi-Turn bajo (6,75%) y BFCL Agentic con memoria bajo (20,43%); el soporte agentico es funcional pero limitado en escenarios complejos.
- Requiere `--trust-remote-code` para cargar el tokenizer remoto (`hf_rwkv_tokenizer.py`); implica ejecutar codigo del autor del modelo.
- La ventana nominal es de 160k, pero la fidelidad de la cuantizacion solo se valida hasta 64k tokens.
- Solo disponible en MLX; no hay pesos GGUF ni ruta de despliegue estandar en CUDA.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la cadena de licencias desde el modelo base `rwkv-org/RWKV7-3B-160k-harness`.
- Repo creado el 24 de diciembre de 2026, con 98 descargas y 0 likes; ecosistema de uso aun reducido.

## Enlaces
- Modelo: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Variante 6-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/rwkv7-3b-160k-harness-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit/LICENSE
- Benchmarks detallados: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit/BENCHMARKS.md
