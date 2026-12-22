# oneiron-dev/Qwen3.5-4B-SoloSpec-LoRA

## Resumen

Qwen3.5-4B-SoloSpec-LoRA es un adaptador LoRA (PEFT) de 104 MiB desarrollado por oneiron-dev que se acopla sobre el modelo base Qwen/Qwen3.5-4B para acelerar la decodificacion autoregresiva mediante decodificacion especulativa con el metodo SoloSpec de NVIDIA. La idea es que el propio modelo actue como drafter y verificador en una misma pasada: el adaptador se activa en las filas de borrador (draft) y se desactiva en las filas de verificacion, de modo que no hace falta cargar un segundo modelo en la GPU.

Segun las mediciones del autor en una RTX 4090 con decodificacion greedy, batch 1 y respuestas de hasta 64 tokens, el adaptador eleva el rendimiento de extremo a extremo de 307,03 a 459,37 tok/s (1,50x) y el rendimiento de decode a 524,82 tok/s (1,58x), con una longitud media aceptada de 1,7874 tokens por ronda. El pico de VRAM conjunto (modelo base mas adaptador) fue de 9074 MiB.

Es relevante ahora porque demuestra una via practica para acelerar inferencia de un modelo de 4B en hardware de consumo sin duplicar el coste de memoria, aunque su alcance es deliberadamente estrecho: un unico usuario, greedy, contexto corto y una GPU concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; metodo SoloSpec de decodificacion especulativa |
| Parametros totales | No disponible (adaptador de 104,0 MiB; el modelo base Qwen3.5-4B no detalla parametros en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las pruebas se limitaron a respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | Runner CUDA W4A16 (4 bits de pesos, 16 bits de activaciones) segun la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); el modelo base se cachea por separado |

## Arquitectura y entrenamiento

El adaptador implementa SoloSpec, un esquema de decodificacion especulativa en el que un unico modelo base desempena dos papeles en la misma pasada de 16 filas: con el LoRA activado genera tokens candidatos (draft) y con el LoRA desactivado verifica los candidatos previos. El adaptador pesa 104,0 MiB y esta etiquetado con `base_model_relation: drafter` sobre Qwen/Qwen3.5-4B en la revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a.

La model card no documenta el proceso de entrenamiento del adaptador (numero de tokens, composicion del dataset, uso de RLHF/DPO ni hiperparametros). Indica que el adaptador no debe fusionarse nunca en los pesos base, porque las filas de verificacion deben ejecutarse con el adaptador desactivado. El repositorio incluye un runner CUDA temporal para RTX 4090 (SM 89) con compilacion mediante `build_w4.sh` e inferencia con `infer.py`, ya que llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para este layout de Qwen3.5 en la fecha de publicacion (22 de diciembre de 2026).

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3.5-4B, con aceleracion por decodificacion especulativa.
- Decodificacion especulativa de un solo modelo (draft y verificacion en la misma pasada, sin segundo modelo en GPU).
- Inferencia en modo greedy con batch 1 y respuestas de hasta 64 tokens nuevos.
- Ejecucion en una unica RTX 4090 con pico de VRAM de 9074 MiB (modelo base mas adaptador).
- Soporte de prompts de instrucciones y codigo, segun el panel de evaluacion (541 IFEval, 20 HumanEval, 20 GSM8K).
- No soporta (no probado o explicitamente excluido): sampling, multiples usuarios concurrentes, contextos largos, modo thinking, imagenes u otras GPU distintas de la RTX 4090.

## Casos de uso

- Aceleracion de inferencia local de Qwen3.5-4B en una RTX 4090: reduce el tiempo de generacion de extremo a extremo de 307,03 a 459,37 tok/s en decodificacion greedy, util para prototipos y demos interactivas de un solo usuario.
- Generacion de codigo asistida en local: el panel de evaluacion incluye 20 prompts de HumanEval; el adaptador acelera respuestas cortas de codigo sin cargar un segundo modelo en memoria.
- Evaluacion de instrucciones y tareas de formato: los 541 prompts de IFEval del panel muestran que el adaptador mantiene las salidas identicas al modelo base en tareas de seguimiento de instrucciones.
- Razonamiento matematico de respuesta corta: los 20 prompts de GSM8K del panel sirven para validar que la aceleracion no degrada la salida en problemas aritmeticos breves.
- Investigacion sobre decodificacion especulativa: el adaptador y el runner CUDA permiten reproducir y medir el metodo SoloSpec de NVIDIA sobre un modelo de 4B en hardware de consumo.
- Integracion en pipelines de generacion por lotes pequenos: al no requerir un modelo drafter adicional, simplifica el despliegue en entornos con VRAM limitada (9074 MiB pico).
- Comparativa de metodos de aceleracion: el autor referencia un adaptador alternativo (Qwen3.5-4B-DFlash2-GGUF) para llama.cpp con 2,15x en una prueba separada, util como referencia de evaluacion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), en RTX 4090 con runner CUDA W4A16, decodificacion greedy, batch 1, respuestas de hasta 64 tokens nuevos, panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput end-to-end (tok/s) | 459,37 |
| Aceleracion end-to-end vs decoding simple | 1,4962x |
| Throughput decode (tok/s) | 524,82 |
| Aceleracion decode vs decoding simple | 1,5765x |
| Longitud media aceptada por ronda | 1,7874 tokens |
| Diferencias de salida vs modelo base | 0 de 581 prompts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el panel de 581 prompts se uso para medir velocidad y consistencia de salida, no precision de tareas.

## Requisitos de hardware

- VRAM estimada: 9074 MiB de pico con el modelo base Qwen3.5-4B mas el adaptador (104,0 MiB) en el runner CUDA W4A16.
- GPU recomendada: NVIDIA RTX 4090 (SM 89), unica GPU probada por el autor.
- Cabe en GPU de consumo: si, en RTX 4090; no se probaron otras GPU.
- Opciones de despliegue: runner CUDA propio del repositorio (`build_w4.sh`, `infer.py`) con `hf download`; llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para este Qwen3.5 en la fecha de publicacion.
- Latencia y throughput: 459,37 tok/s end-to-end y 524,82 tok/s en decode, con 1,4962x y 1,5765x de aceleracion respectivamente frente a decodificacion simple.
- Requisito de version: Qwen/Qwen3.5-4B en revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a; el adaptador no funciona con otros modelos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-SoloSpec-LoRA (este) | LoRA SoloSpec sobre Qwen3.5-4B | Adaptador 104,0 MiB + base 4B | No disponible | 459,37 tok/s E2E (1,50x) en RTX 4090 | Apache-2.0 | Hugging Face, runner CUDA propio |
| Qwen3.5-4B-DFlash2-GGUF | Adaptador drafter GGUF para llama.cpp | No disponible | No disponible | 2,15x en prueba separada (no head to head) | No disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base, sin adaptador) | Modelo base | 4B (segun nombre) | No disponible | 307,03 tok/s E2E en el mismo panel | No disponible en la informacion | Hugging Face |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de las pruebas muy estrecho: un unico usuario, batch 1, decodificacion greedy, respuestas de hasta 64 tokens nuevos, modo thinking desactivado y una unica GPU (RTX 4090).
- No se probaron sampling, contextos largos, modo thinking, imagenes ni otras GPU; el autor recomienda no usar el adaptador en esos escenarios.
- La afirmacion de "0 diferencias" solo compara el runner del autor con el adaptador frente al mismo runner sin el adaptador en los 581 prompts del panel; no se comparo con otro programa ni garantiza nada fuera de esos prompts.
- El adaptador esta ligado a la revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a de Qwen/Qwen3.5-4B y no funciona con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificacion deben ejecutarse con el adaptador desactivado.
- Dependencia de un runner CUDA temporal propio; llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para este Qwen3.5 en la fecha de publicacion, por lo que la portabilidad es limitada hasta que llegue soporte upstream.
- Solo idioma ingles declarado.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Uso comercial permitido por la licencia Apache-2.0, pero sujeta a las condiciones de la licencia del modelo base y del metodo SoloSpec de NVIDIA.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el adaptador no modifica los pesos base, por lo que el comportamiento del modelo subyacente se mantiene.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Metodo SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Adaptador alternativo DFlash2-GGUF: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-4B-SoloSpec-LoRA/resolve/main/oneiron-release.json
