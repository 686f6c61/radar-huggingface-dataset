# oneiron-dev/Qwen3-4B-SoloSpec-LoRA

## Resumen

Qwen3-4B-SoloSpec-LoRA es un adaptador LoRA (PEFT) de 360,0 MiB desarrollado por oneiron-dev que se acopla sobre el modelo base Qwen/Qwen3-4B (revisión 1cfa9a7208912126459214e8b04321603b3df60c) para acelerar la decodificación especulativa mediante el método SoloSpec de NVIDIA. La idea central es que un único modelo base, con el adaptador activado durante las filas de borrador (draft) y desactivado durante la verificación, actúe como modelo borrador y verificador a la vez, evitando tener que cargar un segundo modelo en la GPU.

El adaptador está pensado para inferencia de un solo usuario, batch 1, decodificación greedy, sin modo thinking y con respuestas de hasta 64 tokens nuevos, sobre una única RTX 4090. En ese escenario declara pasar de 336,54 a 492,27 tok/s de extremo a extremo (1,46x) y 546,65 tok/s en decodificación (1,52x), con un pico de 10.518 MiB de VRAM y cero diferencias de tokens frente a la decodificación sin adaptador en 581 prompts. Es relevante ahora porque SoloSpec no está soportado todavía en llama.cpp, vLLM, SGLang ni mlx-lm para esta arquitectura de Qwen3, por lo que el repositorio incluye un runner CUDA propio y temporal para RTX 4090.

El adaptador no debe fusionarse en los pesos base: las filas de verificación tienen que ejecutarse con el adaptador desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-4B; método de decodificación especulativa SoloSpec (NVIDIA) |
| Parametros totales | No disponible (adaptador de 360,0 MiB; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor indica que no se probaron contextos largos) |
| Tipos de cuantizacion | Runner CUDA W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); runner CUDA propio en el repositorio |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 360,0 MiB que se aplica sobre Qwen/Qwen3-4B y funciona como borrador (drafter) dentro del esquema SoloSpec de NVIDIA. En cada pasada de 16 filas, el adaptador se activa para las filas de borrador y se desactiva para las filas de verificación, de modo que el mismo modelo base propone tokens candidatos y los valida en una sola pasada. Esta es la innovación principal frente a la decodificación especulativa clásica, que requiere un modelo borrador independiente y, por tanto, memoria adicional.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, la composición de los datos ni si hubo etapas de RLHF o DPO. El autor indica que el adaptador está vinculado a una revisión concreta del modelo base y que no funciona con otros modelos.

## Capacidades

- Generación de texto autoregresiva sobre Qwen/Qwen3-4B en inglés.
- Aceleración de decodificación especulativa con SoloSpec: borrador y verificación en una misma pasada con el adaptador conmutado por filas.
- Decodificación greedy en modo single-user, batch 1.
- Respuestas de hasta 64 tokens nuevos en las pruebas realizadas.
- Modo thinking desactivado en las pruebas (el autor indica que no se probó el modo thinking).
- No hay datos sobre tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés declarado.

## Casos de uso

- Servicio de inferencia de baja latencia para un único usuario: el adaptador reduce el tiempo por token en un 46% de extremo a extremo en una RTX 4090, lo que resulta adecuado para asistentes interactivos con respuestas cortas (hasta 64 tokens) y decodificación greedy.
- Evaluación de decodificación especulativa en investigación: permite reproducir el esquema SoloSpec sobre Qwen3-4B con un runner CUDA incluido y comparar tasas de aceptación (1,7811 tokens aceptados por ronda) sin montar un segundo modelo.
- Prototipado de pipelines de generación determinista: al ser greedy y con cero diferencias de tokens frente a la decodificación sin adaptador en 581 prompts, encaja en entornos donde se exige reproducibilidad exacta de la salida.
- Benchmarking de hardware en una sola GPU: el runner mide throughput y VRAM pico (10.518 MiB) en RTX 4090, útil para caracterizar el impacto de SoloSpec antes de que llegue el soporte upstream.
- Generación de código y matemáticas en modo corto: el panel de evaluación incluye 20 prompts de HumanEval y 20 de GSM8K, por lo que el adaptador se ha validado en tareas de código y razonamiento matemático con respuestas breves.
- Integración futura en servidores de inferencia: el autor recomienda migrar a soporte upstream (llama.cpp, vLLM, SGLang, mlx-lm) cuando esté disponible, por lo que el adaptador sirve como referencia para validar esa integración.
- Alternativa para entornos con VRAM limitada: al no requerir un modelo borrador separado, es adecuado cuando no hay espacio para cargar dos modelos en la GPU.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en un panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificación especulativa greedy, un solo usuario, RTX 4090 con CUDA:

| Metrica | Valor | Notas |
|---|---|---|
| Throughput extremo a extremo (tok/s) | 492,27 | Incluye prefill; frente a 336,54 sin adaptador |
| Speedup extremo a extremo | 1,4628x | vs decodificación simple |
| Throughput de decodificación (tok/s) | 546,65 | |
| Speedup de decodificación | 1,5225x | vs decodificación simple |
| Tokens aceptados por ronda (media) | 1,7811 | accept_len |
| VRAM pico | 10.518 MiB | Qwen3-4B + adaptador |
| Diferencias de tokens | 0/581 | Runner con adaptador vs runner sin adaptador |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son métricas de rendimiento de decodificación, no de calidad.

## Requisitos de hardware

- VRAM estimada: 10.518 MiB en pico para Qwen3-4B más el adaptador con el runner CUDA W4A16 en RTX 4090.
- GPU recomendada: NVIDIA RTX 4090 (SM 89). El autor indica explícitamente que no se probaron otras GPU.
- No cabe en GPU de consumo distintas de la RTX 4090 según la información disponible; no hay datos para otras tarjetas.
- Entorno: Linux, Python 3.12, CUDA 12.8 con NVRTC (libnvrtc.so.12).
- Despliegue: runner CUDA propio incluido en el repositorio (infer.py, compilación NVRTC offline). llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para este Qwen3 en la fecha de publicación (22 de diciembre de 2026).
- Latencia y throughput: 492,27 tok/s de extremo a extremo y 546,65 tok/s en decodificación, con 1,7811 tokens aceptados por ronda en el escenario medido.
- Alternativa mencionada por el autor: Qwen3-4B-DFlash2-GGUF alcanzó 1,91x en una prueba anterior medida por separado, no head to head, para llama.cpp con un drafter separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SoloSpec-LoRA | Adaptador 360,0 MiB sobre Qwen3-4B (4B) | No disponible | 492,27 tok/s E2E, 1,46x en RTX 4090 (greedy, 581 prompts) | apache-2.0 | Hugging Face (oneiron-dev) |
| Qwen/Qwen3-4B (sin adaptador) | 4B | No disponible | 336,54 tok/s E2E en el mismo panel | apache-2.0 | Hugging Face |
| Qwen3-4B-DFlash2-GGUF | Drafter separado sobre Qwen3-4B | No disponible | 1,91x en prueba anterior medida por separado (no head to head) | No disponible | Hugging Face (oneiron-dev) |

No se dispone de datos de otros adaptadores SoloSpec públicos para Qwen/Qwen3-4B; el autor indica que no encontró ninguno en Hugging Face el 22 de diciembre de 2026.

## Limitaciones y advertencias

- Solo está validado para Qwen/Qwen3-4B en la revisión 1cfa9a7208912126459214e8b04321603b3df60c; no funciona con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Solo se midió un usuario a la vez, batch 1, decodificación greedy, sin modo thinking y con hasta 64 tokens nuevos.
- No se probaron sampling, contextos largos, modo thinking ni otras GPU distintas de la RTX 4090.
- El soporte de SoloSpec no existe todavía en llama.cpp, vLLM, SGLang ni mlx-lm para esta arquitectura; el runner CUDA incluido es temporal.
- Las métricas declaradas no están verificadas (verified: false en el model-index).
- Las cero diferencias de tokens se refieren únicamente a la comparación del runner consigo mismo (con y sin adaptador) en 581 prompts; no se comparó con otro programa ni garantiza nada fuera del panel probado.
- Idioma declarado: únicamente inglés.
- Riesgo de sesgos y alucinación: no hay información específica publicada para este adaptador; al compartir pesos con Qwen3-4B, hereda las características del modelo base, no documentadas en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y de SoloSpec (método de NVIDIA).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Alternativa GGUF: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF
- Método SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-4B-SoloSpec-LoRA/resolve/main/oneiron-release.json
