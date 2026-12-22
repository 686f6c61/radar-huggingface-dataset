# oneiron-dev/Gemma-4-E4B-it-SoloSpec-LoRA

## Resumen

Gemma-4-E4B-it-SoloSpec-LoRA es un adaptador LoRA de PEFT publicado por oneiron-dev que acelera la decodificación especulativa del modelo google/gemma-4-E4B-it mediante la técnica SoloSpec de NVIDIA. En lugar de cargar un modelo borrador independiente, el adaptador se activa únicamente en las filas de borrador y se desactiva en las filas de verificación dentro de una misma pasada de 16 filas, de modo que el modelo base actúa como su propio drafter.

El resultado declarado por el autor es un incremento de velocidad de 1,29x de extremo a extremo (333,35 frente a 258,35 tok/s) y de 1,3251x en decodificación (366,97 frente a 276,94 tok/s) sobre una RTX 4090 con decodificación codiciosa y un único usuario. El adaptador ocupa 101,5 MiB, se distribuye en formato safetensors y se publica bajo licencia Apache 2.0.

Es relevante porque demuestra que el speculative decoding puede aplicarse sin memoria adicional para un segundo modelo, algo especialmente útil en GPUs de consumo con 24 GiB. No obstante, su alcance es muy restringido: solo funciona con una revisión concreta del modelo base, no debe fusionarse con los pesos base y depende de un runner CUDA temporal incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Gemma 4 E4B; técnica SoloSpec de decodificación especulativa de NVIDIA |
| Parametros totales | No disponible (adaptador de 101,5 MiB; los parámetros del modelo base google/gemma-4-E4B-it no se detallan en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no se especifica; el autor advierte de que no se han probado contextos largos) |
| Tipos de cuantizacion | Runner CUDA W4A16 (4 bits de peso, 16 bits de activación) según la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica la metodología SoloSpec de NVIDIA sobre google/gemma-4-E4B-it, fijado a la revisión 4ecc2ba63bcac23ba4a767fc87025b1450f84c9c. En cada pasada de 16 filas, las filas destinadas a proponer tokens candidatos se evalúan con el adaptador activado y las filas de verificación se evalúan con el adaptador desactivado. Esto convierte al propio modelo base en drafter y verificador a la vez, evitando cargar un segundo modelo en la GPU. El adaptador pesa 101,5 MiB y, según el autor, nunca debe fusionarse con los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado.

No se detallan en la información disponible los datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si hubo etapas de RLHF o DPO. El autor indica que el adaptador está entrenado específicamente para esta revisión del modelo base y que no funcionará con otros modelos. El repositorio incluye un runner CUDA temporal para RTX 4090, ya que llama.cpp, vLLM, SGLang y mlx-lm no ofrecían soporte de SoloSpec para Gemma 4 en el momento de la publicación.

## Capacidades

- Generación de texto en inglés con decodificación codiciosa (greedy) en modo de usuario único.
- Aceleración de la inferencia mediante decodificación especulativa integrada en una sola pasada (SoloSpec).
- Ejecución con el adaptador activado en filas de borrador y desactivado en filas de verificación, sin cargar un modelo drafter adicional.
- Compatibilidad con el runner CUDA incluido en el repositorio para RTX 4090.
- No soporta, según el autor: muestreo no codicioso, múltiples usuarios simultáneos, contextos largos, modo thinking, entradas de imagen o audio, ni GPUs distintas de la RTX 4090.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Inferencia interactiva en una RTX 4090: el adaptador reduce el tiempo de respuesta en decodificación codiciosa de un único usuario, pasando de 258,35 a 333,35 tok/s de extremo a extremo, lo que mejora la experiencia en asistentes locales de texto.
- Evaluación comparativa de técnicas de decodificación especulativa: investigadores que quieran reproducir o comparar el impacto de SoloSpec frente a MTP o drafters separados pueden usar este adaptador y el runner incluido como referencia.
- Despliegue en entornos con memoria GPU limitada: al no requerir un segundo modelo drafter, el adaptador de 101,5 MiB permite acelerar la generación en tarjetas de 24 GiB donde no cabría un modelo asistente adicional.
- Generación de respuestas cortas en pipelines de texto: el panel de prueba incluye 541 prompts de IFEval, 20 de HumanEval y 20 de GSM8K con respuestas de hasta 64 tokens, un escenario representativo de tareas de instrucciones breves.
- Prototipado de runners CUDA personalizados: el repositorio incluye un runner temporal que sirve como base para integrar SoloSpec en otros entornos hasta que llegue el soporte upstream en llama.cpp, vLLM, SGLang o mlx-lm.
- Benchmarking de fidelidad de salida: el autor reporta 0 diferencias locales en 581 prompts replayed frente al baseline sin adaptador, lo que resulta útil para validar que la aceleración no altera los tokens emitidos en decodificación codiciosa.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en una RTX 4090 con CUDA, decodificación codiciosa, usuario único, hasta 64 tokens nuevos, panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput extremo a extremo (tok/s) | 333,35 |
| Speedup extremo a extremo vs decodificación simple | 1,2903x |
| Throughput en decodificación (tok/s) | 366,97 |
| Speedup en decodificación vs decodificación simple | 1,3251x |
| Tokens aceptados de media por ronda | 1,5056 |
| VRAM pico | 14926 MiB |
| Diferencias locales frente al baseline | 0 de 581 |

El baseline sin adaptador reportado por el autor es de 258,35 tok/s de extremo a extremo y 276,94 tok/s en decodificación. No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K como métricas de precisión) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14926 MiB de pico medidos en una RTX 4090 de 24 GiB, incluyendo el modelo base, el adaptador de 101,5 MiB y el runner.
- GPU recomendada: NVIDIA RTX 4090 (única GPU probada por el autor).
- No se ha probado en otras GPUs; el autor indica explícitamente que no se ha medido en hardware distinto de la RTX 4090.
- Opciones de despliegue: runner CUDA temporal incluido en el repositorio (infer.py). llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para Gemma 4 en el momento de la publicación.
- Latencia y throughput: 333,35 tok/s de extremo a extremo y 366,97 tok/s en decodificación con decodificación codiciosa y usuario único.
- El autor recomienda alternativas separadas para llama.cpp (oneiron-dev/gemma-4-E4B-it-MTP-GGUF) y Apple silicon MLX (oneiron-dev/gemma-4-E4B-it-MTP-MLX), aunque no se han comparado cara a cara con este adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-E4B-it-SoloSpec-LoRA | Adaptador LoRA SoloSpec | Adaptador de 101,5 MiB sobre Gemma 4 E4B | No disponible | 333,35 tok/s E2E, 1,29x sobre baseline | Apache 2.0 | Hugging Face, runner CUDA temporal |
| oneiron-dev/gemma-4-E4B-it-MTP-GGUF | Drafter MTP separado | No disponible | No disponible | No comparado cara a cara | No disponible | Hugging Face, llama.cpp |
| oneiron-dev/gemma-4-E4B-it-MTP-MLX | Drafter MTP separado | No disponible | No disponible | No comparado cara a cara | No disponible | Hugging Face, Apple silicon MLX |
| google/gemma-4-E4B-it | Modelo base | No disponible | No disponible | 258,35 tok/s E2E (baseline) | No disponible | Hugging Face |

No se dispone de datos comparativos con otros adaptadores SoloSpec o con técnicas de decodificación especulativa de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con google/gemma-4-E4B-it en la revisión 4ecc2ba63bcac23ba4a767fc87025b1450f84c9c; no es compatible con otros modelos.
- Nunca debe fusionarse con los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Solo se ha probado con decodificación codiciosa, usuario único, hasta 64 tokens nuevos, sin modo thinking y sin entradas de imagen o audio.
- No se ha probado con muestreo no codicioso, contextos largos, múltiples usuarios simultáneos ni GPUs distintas de la RTX 4090.
- El soporte en llama.cpp, vLLM, SGLang y mlx-lm no está disponible para SoloSpec en Gemma 4; el runner CUDA incluido es temporal.
- Las métricas de rendimiento son declaradas por el autor y no están verificadas (verified: false en el model-index).
- Las 0 diferencias locales se refieren únicamente a la comparación del runner consigo mismo con y sin adaptador, no frente a otro runtime, y no garantizan comportamiento en prompts no probados.
- El modelo está orientado a inglés; no se declara soporte multilingüe.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Restricciones de licencia: Apache 2.0 para el adaptador; las condiciones del modelo base google/gemma-4-E4B-it no se detallan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Gemma-4-E4B-it-SoloSpec-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Alternativa GGUF para llama.cpp: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-GGUF
- Alternativa MLX para Apple silicon: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-MLX
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Gemma-4-E4B-it-SoloSpec-LoRA/resolve/main/oneiron-release.json
