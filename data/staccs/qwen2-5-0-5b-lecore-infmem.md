# staccs/Qwen2.5-0.5B-lecore-infmem

## Resumen

`staccs/Qwen2.5-0.5B-lecore-infmem` es un repositorio experimental publicado por el usuario `staccs` que toma como base el modelo `Qwen/Qwen2.5-0.5B` de Alibaba Qwen y lo somete a un proceso que el autor denomina "open bake", orientado a inyectar mecanismos de memoria asociativa (delta memory) mediante destilación y entrenamiento supervisado sobre tareas de recuperación de pares clave-valor. El modelo base es un transformer de tipo `Qwen2ForCausalLM` con 0,5 mil millones de parámetros y una ventana de contexto nativa de 32 768 tokens.

El interés del repositorio no reside en su rendimiento —no hay pesos en formato safetensors ni GGUF listos para usar con `transformers`, y la propia model card declara el estado como "WIP"— sino en la metodología descrita: cinco etapas de entrenamiento que combinan destilación de conocimiento, ejemplos sintéticos de recuperación de información a larga distancia (needle > 256 tokens) y una arquitectura de memoria delta con proyecciones de escritura aprendidas y un kernel de atención lineal con compuerta (`chunk_gated_delta_rule`).

Es relevante ahora como artefacto de investigación reproducible sobre memoria de largo alcance en modelos pequeños, pero no como modelo listo para producción: la propia "gate" de verificación del autor marca la fila `forward-reads-circuit` como fallida, indica que no hay mapa de pesos en el checkpoint y que no se ha generado ningún token desde ningún checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen2ForCausalLM`, `model_type: qwen2`) con modificaciones de memoria delta en la variante entrenada |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B; el checkpoint `student6.pt` ocupa 1,22 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base; el entrenamiento se realizó con secuencias de 2K y 4K tokens |
| Tipos de cuantizacion | No disponible (la model card indica "none in this repo") |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay safetensors ni GGUF en el repositorio; el artefacto principal es `student6.pt` (PyTorch, 1,22 GB) mas scripts de soporte |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer causal estándar con atención completa, y le añade en las etapas finales un mecanismo de memoria delta (`MEM=delta2`). Ese mecanismo incorpora proyecciones de escritura aprendidas e independientes para query, key y value (inicializadas desde `q_proj`, `k_proj` y `v_proj`), una convolución depthwise causal de anchura 4 sobre q/k/v para dar contexto de desplazamiento de tokens, una compuerta de escritura dependiente de los datos (`b_t`) con decaimiento, y un kernel fusionado de atención lineal con compuerta (`chunk_gated_delta_rule`, del estilo flash-linear-attention). El resultado es un estado recurrente de tamaño fijo independiente de la longitud de la secuencia, tal como refleja la API `stream_logits_last(m, input_ids, chunk=2048)`.

El entrenamiento consta de cinco etapas documentadas: (1) destilación KD del modelo original sobre FineWeb-Edu con 2K secuencias; (2) memoria delta más KD con un 50 % de ejemplos sintéticos de passkey único (needle siempre a más de 256 tokens de la pregunta), 2K secuencias, 24 minutos en una RTX PRO 5000; (3) lo mismo con 1-8 pares clave:valor, 5 plantillas variadas y texto real de FineWeb como relleno, 30 minutos; (4) arquitectura `delta2` completa con 4K secuencias, 70 % de datos de recuperación y peso de pérdida de respuesta 2, 35 minutos; (5) mismo esquema con 2-12 hechos intercalados, 5 marcos x 18 palabras de relación, peso de pérdida 3, 38 minutos, dando lugar al checkpoint `student6.pt`. Las claves de evaluación (12 palabras reservadas) nunca se usaron en entrenamiento, aunque la etapa 5 sí incluyó el marco "The {relation} for {key} is" y la palabra de relación "code", por lo que la evaluación mide generalización a claves no vistas, no a formulaciones no vistas.

## Capacidades

- Generación de texto en inglés sobre el modelo base Qwen2.5-0.5B (capacidad heredada, no verificada en el checkpoint publicado).
- Recuperación de información a larga distancia (needle-in-a-haystack) mediante el mecanismo de memoria delta entrenado en las etapas 2 a 5.
- Almacenamiento y recuperación de múltiples pares clave:valor intercalados (hasta 12 hechos por secuencia en la etapa 5).
- Inferencia con estado recurrente de tamaño fijo a cualquier longitud mediante `stream_logits_last`, lo que evita el crecimiento cuadrático del coste de atención.
- Soporte de tool calling / function calling: no disponible (la model card indica "Chat template: none upstream").
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponibles.

## Casos de uso

- Investigación sobre memoria de largo alcance en LLM pequeños: el repositorio permite reproducir las cinco etapas de entrenamiento (`train3.py`, `train4.py`, `train6.py`) y comparar la recuperación de passkeys con y sin el mecanismo delta.
- Experimentos de atención lineal y kernels fusionados: el script `hrr_swa.py` y el uso de `chunk_gated_delta_rule` sirven como banco de pruebas para evaluar el coste y la precisión de estados recurrentes de tamaño fijo frente a atención completa.
- Evaluación de generalización a claves no vistas: el conjunto de 12 palabras reservadas permite medir si el modelo memoriza o generaliza en tareas de recuperación de hechos.
- Prototipado de asistentes con memoria persistente: el estado recurrente de tamaño fijo es conceptualmente adecuado para mantener contexto de conversación larga sin crecer en VRAM, aunque el checkpoint actual no está validado para ello.
- Docencia y divulgación sobre destilación de conocimiento: las etapas 1 a 3 documentan un flujo completo de KD con datos sintéticos y texto real de FineWeb-Edu en menos de una hora de GPU por etapa.
- Base para fine-tuning posterior: al partir de Qwen2.5-0.5B con licencia Apache 2.0, el modelo puede servir como punto de partida para tareas de generación de texto en inglés, siempre que se cargue el checkpoint con el script de conversión proporcionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de recuperación (passkey accuracy) para `student6.pt`, y la propia tabla de verificación ("Gate") marca como `fail` la fila `forward-reads-circuit` y como `pending` las de `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint `student6.pt` pesa 1,22 GB; en bfloat16 el modelo base de 0,5B ocupa aproximadamente 1 GB de pesos, por lo que la inferencia cabe holgadamente en 4-6 GB de VRAM incluyendo estados y buffers.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el autor entrenó en una RTX PRO 5000 (48 GB) con tiempos de 24 a 38 minutos por etapa.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; también en Apple Silicon vía MPS, aunque la model card indica que los loaders de TensorFold para ROCm, MLX y MPS están en PRs abiertos y que "no token has been generated from any checkpoint yet".
- Opciones de despliegue: no hay pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama y TGI no pueden cargar el repositorio directamente. El único camino documentado es cargar `Qwen/Qwen2.5-0.5B` con `transformers`, ejecutar `convert(m, 256)` desde `hrr_swa.py` y hacer `load_state_dict(torch.load("student6.pt"), strict=False)` con la variable de entorno `MEM=delta2` definida antes de importar `hrr_swa`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `staccs/Qwen2.5-0.5B-lecore-infmem` | 0,5B | 32 768 (base) | Memoria delta + atención lineal con compuerta | Apache 2.0 | Solo `student6.pt` y scripts; sin safetensors ni GGUF |
| `Qwen/Qwen2.5-0.5B` | 0,5B | 32 768 | Transformer decoder-only estándar | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| `Qwen/Qwen2.5-1.5B` | 1,5B | 32 768 | Transformer decoder-only estándar | Apache 2.0 | Safetensors y GGUF en Hugging Face |
| `meta-llama/Llama-3.2-1B` | 1,2B | 131 072 | Transformer decoder-only con GQA | Llama 3.2 Community License | Safetensors en Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos en safetensors ni GGUF: no es cargable con `AutoModelForCausalLM.from_pretrained` de forma directa y requiere el script `hrr_swa.py` y la variable `MEM=delta2`.
- La tabla de verificación del autor marca `forward-reads-circuit` como `fail` y afirma que "the staged checkpoint has no weight map; a construction that produced no tensors is not a bake"; además, "no token has been generated from any checkpoint yet".
- La model card retira explícitamente afirmaciones de versiones anteriores (fleet bookends, secciones de circuito generadas y la existencia de un circuito SHA-256, QWork/1 o Leanify/1 en los pesos).
- El entrenamiento se limita a inglés y a tareas sintéticas de recuperación de pares clave:valor; no hay evidencia de capacidades generales de razonamiento, código o matemáticas en el checkpoint.
- La evaluación de la etapa 5 solo mide generalización a claves no vistas, no a formulaciones no vistas, porque el marco de evaluación y la palabra de relación "code" aparecieron en entrenamiento.
- Riesgo de alucinación: no evaluado; al ser un modelo de 0,5B con fine-tuning sobre datos sintéticos, es esperable un comportamiento frágil fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de pesos estándar desaconsejan su uso en producción.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen2.5-0.5B-lecore-infmem
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor: https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
