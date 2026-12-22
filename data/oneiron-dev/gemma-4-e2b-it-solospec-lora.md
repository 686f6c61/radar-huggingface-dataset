# oneiron-dev/Gemma-4-E2B-it-SoloSpec-LoRA

## Resumen

Gemma-4-E2B-it-SoloSpec-LoRA es un adaptador LoRA (PEFT) de 68,3 MiB publicado por oneiron-dev que se acopla al modelo base google/gemma-4-E2B-it para acelerar la decodificación mediante speculative decoding de una sola pasada (método SoloSpec de NVIDIA). En lugar de cargar un segundo modelo borrador en la GPU, el adaptador se activa únicamente en las filas de borrador y se desactiva en las filas de verificación dentro de un mismo forward pass de 16 filas.

El resultado declarado por el autor es una mejora de 1,26x en extremo a extremo (551,40 frente a 438,73 tok/s) y de 1,29x en decodificación (604,50 frente a 469,93 tok/s) sobre una RTX 4090 con decodificación greedy, un solo usuario y respuestas de hasta 64 tokens nuevos. El pico de VRAM del conjunto (modelo base, adaptador y runner) es de 9722 MiB en una tarjeta de 24 GiB.

Su relevancia es acotada pero clara: demuestra que es posible obtener aceleración especulativa sin duplicar el peso del modelo en memoria, algo útil en despliegues de un solo usuario con VRAM limitada. No obstante, es un artefacto experimental con runner CUDA propio y sin soporte en los motores de inferencia habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E2B; draft-only, para speculative decoding SoloSpec |
| Parametros totales | No disponible (adaptador de 68,3 MiB; el modelo base google/gemma-4-E2B-it no detalla su conteo en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor indica que no se probaron contextos largos) |
| Tipos de cuantizacion | Runner CUDA con cuantizacion W4A16 (segun la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); requiere el modelo base google/gemma-4-E2B-it en revision 4adf15748de9e1a0097b6274cee9c15836c41c37 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo drafter que se aplica sobre el modelo base google/gemma-4-E2B-it. La innovación principal es el uso de SoloSpec, un método de NVIDIA para speculative decoding en una sola pasada: el mismo modelo base genera tokens candidatos con el adaptador activado (filas de borrador) y verifica los tokens aceptados con el adaptador desactivado (filas de verificación), todo dentro de un único forward pass de 16 filas. Esto evita mantener un segundo modelo borrador en memoria.

El adaptador no debe fusionarse nunca en los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye un runner CUDA temporal para RTX 4090, ya que llama.cpp, vLLM, SGLang y mlx-lm no soportan todavía SoloSpec para Gemma 4.

## Capacidades

- Aceleración de la decodificación autoregresiva mediante speculative decoding de una pasada (SoloSpec) sobre Gemma 4 E2B.
- Generación de texto greedy con un solo usuario (batch 1) y respuestas de hasta 64 tokens nuevos.
- Reutilización del modelo base sin cargar un segundo modelo borrador en la GPU.
- Mantenimiento de la fidelidad de salida: 0 diferencias locales en los 581 prompts replayed frente al baseline sin adaptador en el mismo runner.
- No soporta (según el autor): muestreo no greedy, múltiples usuarios concurrentes, contextos largos, modo thinking, entradas de imagen o audio, ni GPUs distintas de la RTX 4090.
- Soporte multilingüe: únicamente inglés.

## Casos de uso

- Aceleración de inferencia en estaciones de trabajo con una sola RTX 4090: el adaptador reduce el tiempo de respuesta en decodificación greedy de un solo usuario, útil para asistentes locales interactivos donde la latencia percibida importa y el presupuesto de VRAM es de 24 GiB.
- Evaluación de técnicas de speculative decoding: investigadores que quieran reproducir o comparar SoloSpec frente a drafters MTP separados (los repositorios MTP-GGUF y MTP-MLX del mismo autor) en un entorno controlado.
- Prototipado de pipelines de generación de texto en CUDA: el runner incluido permite validar el flujo de borrador/verificación antes de que el soporte llegue a motores como vLLM o SGLang.
- Generación de código en local con baja latencia: los benchmarks incluyen 20 prompts de HumanEval, por lo que el adaptador es adecuado para autocompletado o generación de fragmentos cortos de código en un entorno de desarrollo individual.
- Tareas de instrucción corta (IFEval): con 541 de los 581 prompts del panel siendo IFEval, el adaptador está orientado a respuestas breves que siguen instrucciones, como asistentes de consulta rápida.
- Investigación sobre cuantización W4A16 combinada con decodificación especulativa: permite medir el impacto conjunto de ambas técnicas en throughput y uso de memoria en una GPU consumer.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en un panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificación greedy, un solo usuario, hasta 64 tokens nuevos, RTX 4090 con CUDA y runner W4A16:

| Metrica | Valor |
|---|---|
| Throughput extremo a extremo (tok/s) | 551,40 |
| Speedup extremo a extremo vs decodificacion simple | 1,2568x |
| Throughput de decodificacion (tok/s) | 604,50 |
| Speedup de decodificacion vs decodificacion simple | 1,2864x |
| Tokens aceptados de media por ronda | 1,476 |
| Baseline extremo a extremo (tok/s) | 438,73 |
| Baseline decodificacion (tok/s) | 469,93 |
| Pico de VRAM | 9722 MiB |
| Diferencias locales frente al baseline | 0 / 581 |

## Requisitos de hardware

- VRAM estimada: 9722 MiB de pico para el conjunto (Gemma 4 E2B + adaptador de 68,3 MiB + runner) en cuantización W4A16.
- GPU recomendada: NVIDIA RTX 4090 (24 GiB). El autor indica explícitamente que no se probaron otras GPUs.
- Cabe en GPU consumer: sí, en RTX 4090; no hay datos para otras tarjetas consumer.
- Opciones de despliegue: runner CUDA temporal incluido en el repositorio (infer.py); llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para Gemma 4 en la fecha de publicación. Para esos motores, el autor sugiere los drafters MTP separados (GGUF y MLX).
- Latencia y throughput: 551,40 tok/s extremo a extremo y 604,50 tok/s en decodificación, con 1,476 tokens aceptados por ronda en el panel de prueba.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del adaptador | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-E2B-it-SoloSpec-LoRA | LoRA draft-only (SoloSpec) | 68,3 MiB | No disponible | 551,40 tok/s E2E, 1,26x en RTX 4090 | Apache 2.0 | Hugging Face + runner CUDA propio |
| oneiron-dev/gemma-4-E2B-it-MTP-GGUF | Drafter MTP separado | No disponible | No disponible | No comparado head to head con SoloSpec | No disponible en la informacion | llama.cpp |
| oneiron-dev/gemma-4-E2B-it-MTP-MLX | Drafter MTP separado | No disponible | No disponible | No comparado head to head con SoloSpec | No disponible en la informacion | Apple silicon MLX |

Nota: los tres artefactos del mismo autor no se han comparado entre sí en la información disponible; el autor indica que los MTP se probaron en sus propios runtimes y paneles.

## Limitaciones y advertencias

- Solo funciona con google/gemma-4-E2B-it en la revisión 4adf15748de9e1a0097b6274cee9c15836c41c37; no es compatible con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificación requieren el adaptador desactivado.
- Solo se ha medido con decodificación greedy, un único usuario (batch 1), hasta 64 tokens nuevos y modo thinking desactivado. No hay datos para muestreo, contextos largos, thinking mode, imagen o audio.
- Solo se ha probado en una RTX 4090; el rendimiento en otras GPUs es desconocido.
- La verificación de "0 diferencias" compara el runner consigo mismo (con y sin adaptador), no con otro runtime, y no garantiza nada para prompts fuera del panel probado.
- Los motores estándar (llama.cpp, vLLM, SGLang, mlx-lm) no soportan SoloSpec para Gemma 4; el runner CUDA incluido es temporal.
- Solo soporta inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto muy reciente y sin validación comunitaria.
- Los benchmarks declarados están marcados como no verificados (verified: false) en el model-index.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Gemma-4-E2B-it-SoloSpec-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Drafter MTP GGUF: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-GGUF
- Drafter MTP MLX: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-MLX
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Gemma-4-E2B-it-SoloSpec-LoRA/resolve/main/oneiron-release.json
