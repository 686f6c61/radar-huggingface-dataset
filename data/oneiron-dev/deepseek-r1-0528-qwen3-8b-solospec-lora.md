# oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA

## Resumen

DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA es un adaptador LoRA (PEFT) publicado por oneiron-dev que acelera la inferencia del modelo base deepseek-ai/DeepSeek-R1-0528-Qwen3-8B mediante decodificacion especulativa con el metodo SoloSpec de NVIDIA. En lugar de cargar un segundo modelo borrador independiente, el adaptador actua como borrador y verificador dentro del mismo modelo base: se activa para las filas de borrador y se desactiva para las de verificacion en una unica pasada.

El adaptador ocupa 468,0 MiB y, segun el autor, eleva el rendimiento de extremo a extremo de 194,15 a 321,92 tokens por segundo (1,66x) en una RTX 4090 con decodificacion greedy y un usuario, manteniendo el pico de VRAM en 16.272 MiB. Es relevante porque demuestra una via para acelerar modelos de razonamiento de 8B en hardware de consumo sin duplicar el peso del modelo en memoria.

El repositorio incluye un runner CUDA temporal para RTX 4090, ya que llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para este modelo a fecha de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3 de 8B con layout YaRN; metodo SoloSpec de decodificacion especulativa |
| Parametros totales | No disponible (adaptador de 468,0 MiB; el modelo base es de 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor no probo contextos largos) |
| Tipos de cuantizacion | W4A16 en el runner CUDA incluido |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-0528-Qwen3-8B (revision 6e8885a6ff5c1dc5201574c8fd700323f23c25fa) y no funciona con otros modelos. Su funcion es servir de borrador dentro del esquema SoloSpec: en una pasada de 16 filas, el adaptador se activa para las filas de borrador y se desactiva para las filas de verificacion, de modo que el mismo modelo base genera candidatos y los valida sin necesitar un segundo modelo en GPU.

No se dispone de informacion sobre el proceso de entrenamiento del adaptador (datos, tokens, metodo de ajuste) en la model card. El autor advierte explicitamente que el adaptador nunca debe fusionarse en los pesos base, porque las filas de verificacion deben ejecutarse con el adaptador desactivado. El runner incluido realiza una compilacion NVRTC offline y ejecuta `infer.py` sobre RTX 4090.

## Capacidades

- Decodificacion especulativa de un solo usuario con el modelo base DeepSeek-R1-0528-Qwen3-8B.
- Generacion de texto en ingles con plantilla de roles nativa y tokenizador nativo.
- Aceleracion de inferencia en una unica pasada (borrador y verificacion en el mismo modelo).
- Compatible con decodificacion greedy (unico modo probado por el autor).
- No soporta sampling, multiples usuarios simultaneos ni contextos largos segun las pruebas realizadas.
- No soporta tool calling, agentes ni capacidades multimodales de forma documentada.

## Casos de uso

- Aceleracion de inferencia local en RTX 4090: el adaptador permite pasar de 194,15 a 321,92 tok/s en generacion greedy de un usuario, adecuado para prototipado y pruebas de razonamiento en hardware de consumo.
- Evaluacion de decodificacion especulativa: util para investigadores que quieran reproducir y medir el metodo SoloSpec de NVIDIA sobre un modelo de 8B sin cargar un segundo modelo borrador.
- Generacion de respuestas cortas en ingles (hasta 64 tokens nuevos): el caso medido por el autor, con prompts de IFEval, HumanEval y GSM8K.
- Investigacion sobre LoRA como borrador: el adaptador sirve como referencia para estudiar el uso de adaptadores PEFT en lugar de modelos borrador dedicados.
- Benchmarking de runners CUDA: el repositorio incluye un runner temporal que puede usarse como base para pruebas de rendimiento en RTX 4090.
- Comparacion con DFlash2: el autor menciona DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF como alternativa para llama.cpp con un borrador separado (1,77x en una prueba previa no comparativa).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en una RTX 4090 con CUDA, decodificacion greedy, un usuario, hasta 64 tokens nuevos, panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput de extremo a extremo (tok/s) | 321,92 |
| Speedup de extremo a extremo vs decodificacion simple | 1,6581x |
| Throughput de decodificacion (tok/s) | 354,58 |
| Speedup de decodificacion vs decodificacion simple | 1,7377x |
| Tokens aceptados de media por ronda | 1,9679 |
| Pico de VRAM | 16.272 MiB |
| Diferencias de tokens vs runner sin adaptador | 0/581 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; los prompts de esos conjuntos se usaron solo para medir velocidad.

## Requisitos de hardware

- VRAM estimada: 16.272 MiB de pico con el modelo base y el adaptador juntos en el runner W4A16 del autor.
- GPU recomendada: NVIDIA RTX 4090 (unica GPU probada por el autor).
- No cabe en GPUs consumer de menor VRAM segun los datos disponibles; no se probaron otras GPUs.
- Opciones de despliegue: runner CUDA propio incluido en el repositorio (compilacion NVRTC offline y `infer.py`). llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para este modelo a fecha de publicacion.
- Latencia y throughput: 321,92 tok/s de extremo a extremo y 354,58 tok/s en decodificacion, en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA | Adaptador 468,0 MiB sobre 8B | No disponible | 321,92 tok/s (1,66x) en RTX 4090 | Apache 2.0 | Hugging Face |
| DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF | Borrador separado sobre 8B | No disponible | 1,77x en prueba previa no comparativa | No disponible | Hugging Face |
| DeepSeek-R1-0528-Qwen3-8B (base) | 8B | No disponible | 194,15 tok/s en RTX 4090 | No disponible | Hugging Face |

No se dispone de otros adaptadores SoloSpec publicos para este modelo base segun el autor.

## Limitaciones y advertencias

- Solo se probo decodificacion greedy, un usuario y respuestas de hasta 64 tokens; no hay datos para sampling, multiples usuarios ni contextos largos.
- Solo se probo en RTX 4090; el rendimiento en otras GPUs es desconocido.
- El adaptador esta vinculado a una revision concreta del modelo base y no funciona con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificacion requieren el adaptador desactivado.
- Las herramientas habituales (llama.cpp, vLLM, SGLang, mlx-lm) no soportan SoloSpec para este modelo; el runner incluido es temporal.
- "Cero diferencias" significa que el runner con y sin adaptador produjo los mismos tokens en los 581 prompts probados; no se comparo con otro programa ni garantiza resultados en prompts no probados.
- El modelo solo declara soporte de ingles.
- Los datos de rendimiento no estan verificados por un tercero.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Metodo SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Alternativa DFlash2 GGUF: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-SoloSpec-LoRA/resolve/main/oneiron-release.json
