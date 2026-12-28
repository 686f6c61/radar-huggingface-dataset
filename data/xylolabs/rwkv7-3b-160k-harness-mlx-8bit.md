# Xylolabs/RWKV7-3B-160k-harness-MLX-8bit

## Resumen

RWKV7-3B-160k-harness-MLX-8bit es una cuantizacion en 8 bits, en formato MLX y safetensors, del modelo rwkv-org/RWKV7-3B-160k-harness, publicada por Xylolabs. El modelo base es un RNN lineal de la familia RWKV-7 orientado a chat, razonamiento, generacion de codigo y llamadas a funciones, con soporte nativo de cuatro niveles de esfuerzo de razonamiento (`off`, `low`, `medium`, `high`) y compatibilidad con harnesses agenticos de multiples turnos. El repositorio ocupa 3,2 GB y esta pensado para ejecutarse localmente en silicio Apple mediante la libreria mlx-lm.

Su relevancia radica en combinar una huella de memoria constante (O(1), sin cache KV) con una ventana de contexto declarada de 160 000 tokens, lo que reduce el coste de inferencia en contextos largos frente a transformers de tamano comparable. La cuantizacion de 8 bits mantiene una divergencia KL media de 0,0002 y un 99,3 % de coincidencia top-1 frente a los pesos BF16, segun los datos del autor.

El modelo esta destinado a desarrolladores e investigadores que quieran evaluar un modelo compacto (2,9 B parametros) con capacidades agenticas y de function calling en entornos locales, con licencia Apache 2.0 y soporte bilingue ingles-chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (RNN lineal, `RWKV7ForCausalLM`) |
| Parametros totales | 2,9 B (32 capas, hidden_size 2560, 40 cabezas, vocab 65536) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160 000 tokens (segun el identificador y la informacion del repositorio) |
| Tipos de cuantizacion | 8 bits en MLX (el autor publica tambien variantes de 6 y 4 bits) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

RWKV-7 es una arquitectura de red neuronal recurrente lineal que sustituye la atencion cuadratica de los transformers por un estado recurrente de tamano constante, de modo que la memoria de inferencia no crece con la longitud de la secuencia. El modelo base pertenece a la variante "harness", entrenada por rwkv-org para uso agentico: chat, razonamiento, generacion de codigo y ejecucion de llamadas a herramientas. Contiene 32 capas con `hidden_size` de 2560, 40 cabezas y un vocabulario de 65 536 tokens, con un total de 2,9 B parametros (aproximadamente 5,5 GiB en BF16).

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de ajuste (RLHF/DPO). Si se documenta que el modelo soporta control de esfuerzo de razonamiento en cuatro niveles (`off`, `low`, `medium`, `high`) mediante la plantilla de chat incluida (`chat_template.jinja`), y que es compatible con harnesses de multiples turnos estilo OpenAI (`<tool_call>`/`<tool_response>`, fusion automatica de mensajes `user` consecutivos y preservacion de etiquetas think entre turnos). El repositorio cuantizado es una conversion de peso de rwkv-org, sin cambio de arquitectura; la conversividad se hace con mlx-lm y se mide con divergencia KL frente a BF16.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en varios niveles: `reasoning_effort` en `off`, `low`, `medium` y `high`.
- Generacion de codigo (HumanEval pass@1 del 64,02 % con esfuerzo `medium` a `temperature=0.8, top_p=0.95`).
- Matematicas: GSM8K 78,06 % y MATH-500 63,20 % en modo `medium` (segun la model card del autor).
- Function calling y llamadas a herramientas: BFCL-13 estatico 69,72-70,92 %; BFCL agentic (memory) 20,43 %; BFCL multi-turn 6,75 %.
- Uso agentico multi-turno en harnesses `pi` y `dsh`, con tasa global avg@32 del 84,77 % (91,41 % en `pi`, 78,12 % en `dsh`).
- Compatible con etiquetas think (el modelo base las emplea para el modo de razonamiento).
- No se documentan capacidades de vision, audio ni codificacion multimodal.

## Casos de uso

- Chat local en Mac: la cuantizacion de 8 bits (3,25 GB) se ejecuta con mlx-lm en Apple Silicon, permitiendo conversaciones multi-turno sin GPU dedicada.
- Agente de codigo en terminal: el modelo se integra en harnesses tipo `pi`/`dsh` para leer un bug, escribir un test y editar un fichero, con tasas de exito superiores al 90 % en la tarea `t1_read_bug` y al 84 % en `t2_write_test` en `pi`.
- Atencion al cliente bilingue (EN/ZH): gestiona conversaciones con contexto largo sin coste de memoria creciente gracias al estado recurrente O(1).
- Extraccion y llamada de funciones en pipelines: BFCL-13 cercano al 70 % lo hace viable para automatizar consultas a APIs en tareas de una sola vuelta dentro de un flujo automatizado.
- Procesamiento de documentos largos: la ventana de 160 000 tokens permite resumir o responder preguntas sobre informes extensos en una sola pasada.
- Tareas de matematicas y razonamiento estructurado en produccion interna: util para validar respuestas de otros modelos o servir como motor en entornos sin nube (con esfuerzo `low`/`medium`).
- Evaluacion de tecnicas de cuantizacion: el benchmark KL/ top-1 publicado por el autor sirve como referencia reproducible para comparar tecnicas de cuantizacion en Apple Silicon.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (temperatura 0,8, top_p 0,95; estaticos con avg@3, harness agentico con avg@32):

| Benchmark | Esfuerzo `low` | Esfuerzo `medium` |
|---|---:|---:|
| GSM8K | 76,27 % ± 0,72 % | 78,06 % ± 1,07 % |
| MATH-500 | 62,20 % ± 1,31 % | 63,20 % ± 1,11 % |
| HumanEval (`pass@1`) | 55,89 % ± 2,54 % | 64,02 % ± 0,61 % |
| BFCL-13 (estatico) | 70,92 % ± 0,50 % | 69,72 % ± 0,80 % |
| BFCL agentic (memory) | 20,43 % | no disponible |
| BFCL multi-turno | 6,75 % | no disponible |
| `pi + dsh` global (avg@32) | 84,77 % (217/256) | 84,38 % (216/256) |
| `pi` (4 tareas) | 91,41 % | 91,41 % |
| `dsh` (4 tareas) | 78,12 % | 77,34 % |

Calidad de la cuantizacion 8 bits frente a BF16 en mlx-lm (hardware H200):

| Cuantizacion | Tamano | KL propias | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| 8 bits (este repo) | 3,25 GB | 0,0001 | 0,0002 | 0,0003 | 99,3 % |
| 6 bits | 2,72 GB | 0,0008 | 0,0013 | 0,0013 | 98,4 % |
| 4 bits | 2,06 GB | 0,0139 | 0,0257 | 0,0237 | 93,6 % |

## Requisitos de hardware

- **VRAM/RAM estimada**: pesas de 3,25 GB en 8 bits; con estado recurrente constante, el consumo adicional no escala con la longitud de secuencia. No se proporciona una medicion de pico de memoria total.
- **Apple Silicon**: es el entorno objetivo (`mlx-lm`); cabe en cualquier Mac con 8 GB o mas de memoria unificada, recomendable 16 GB para contexto largo.
- **GPUs de datacenter**: la medicion de referencia del autor se realizo en H200; no se publican cifras en A100, H100 ni RTX 4090.
- **Opciones de despliegue**: exclusivamente `mlx-lm` (la model card recomienda instalar con `pip install mlx-lm` usando `--trust-remote-code` para cargar el tokenizador `hf_rwkv_tokenizer.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- **Latencia y throughput**: no disponibles; el autor no publica tasas de tokens por segundo ni tiempos de primera respuesta.
- **Nota de formato**: el identificador del repo menciona "MLX", pero el tag de `tags` incluye `mlx` y `safetensors`; el uso directo en entornos CUDA no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso agentico | Disponibilidad |
|---|---:|---:|---|---|---|
| RWKV7-3B-160k-harness-MLX-8bit (este) | 2,9 B | 160 000 | Apache 2.0 | BFCL-13 ~70 %, harness `pi+dsh` 84,8 % | Hugging Face (Xylolabs) |
| RWKV7-3B-160k-harness-MLX-6bit (mismo autor) | 2,9 B | 160 000 | Apache 2.0 | Igual base | Hugging Face (2,72 GB) |
| RWKV7-3B-160k-harness-MLX-4bit (mismo autor) | 2,9 B | 160 000 | Apache 2.0 | Igual base | Hugging Face (2,06 GB) |
| rwkv-org/RWKV7-3B-160k-harness (BF16) | 2,9 B | 160 000 | Apache 2.0 | Material de referencia | Hugging Face |
| Modelos de 3B tipo transformer (p. ej. Qwen o Llama) | ~3 B | Variable, tipicamente 8-128 k | Variable | No comparable en la informacion | No incluido |

No se han incluido cifras de rendimiento de los modelos fuera de la familia RWKV7 porque no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino segun la información oficial; no hay evaluacion en castellano.
- BFCL multi-turno (6,75 %) y agentic memory (20,43 %) son bajos; en flujos agenticos complejos se esperan fallos en cadena.
- Riesgo de alucinacion inherente a modelos de 2,9 B; en tareas abiertas los resultados GSM8K/MATH-500 rondan el 63-78 %, no son aptos para razonamiento matematico de frontera.
- Requiere `--trust-remote-code` para cargar el tokenizador, lo que implica ejecutar codigo remoto y revisarlo antes de usar.
- Dependencia de `mlx-lm`; no hay pesos GGUF ni soporte documentado para CUDA/vLLM.
- La licencia Apache 2.0 permite uso comercial, pero la informacion del autor no documenta condiciones adicionales de redistribucion ni el origen del dataset de entrenamiento.
- Los benchmarks son mediciones del autor; no hay replicas independientes en la informacion disponible.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Variante 6 bits: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- Repositorio del autor (assets/codigo relacionado): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Benchmark detallado: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit/blob/main/LICENSE
