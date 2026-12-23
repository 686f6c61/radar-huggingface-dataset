# oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-MLX

## Resumen

`oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-MLX` es un modelo borrador (drafter) para decodificacion especulativa en Apple Silicon, disenado especificamente para acelerar la inferencia de `google/gemma-4-26B-A4B-it` bajo MLX. No es un modelo generativo autonomo: es un asistente pequeno que predice varios tokens futuros (hasta `n_max=4`) que el modelo objetivo verifica en un solo paso, aceptando los que coinciden. El autor reporta una mejora de velocidad de 1,58x (71,64 tok/s en modo plano frente a 113,28 tok/s con MTP) sobre un Apple M4 Max con decodificacion greedy.

El modelo se distribuye como pesos MLX en safetensors (repo de 0,3 GB) junto con un runner Python propio (`mlx_gemma4_mtp_engine.py`, `gemma4_weights.py`, `safetensors_np.py`) bajo licencia Apache-2.0. Su relevancia radica en que permite reducir la latencia de generacion de un modelo MoE de 26B parametros totales (A4B, ~4B activos) en hardware de consumo Apple, sin modificar los pesos del modelo objetivo ni degradar la salida en modo greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador MTP (multi-token prediction) para decodificacion especulativa sobre Gemma 4; arquitectura interna no detallada en la model card |
| Parametros totales | No disponible (el repo pesa 0,3 GB en 4-bit; el autor advierte que el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (aplica al modelo objetivo Gemma 4 26B A4B, no al drafter) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el drafter opera por rondas de decodificacion) |
| Tipos de cuantizacion | 4-bit (tag `4-bit`; pesos MLX en safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El drafter implementa prediccion multi-token (MTP) para decodificacion especulativa: en cada ronda propone hasta `n_max` tokens candidatos que Gemma 4 verifica en un unico forward pass, aceptando la secuencia coincidente. El autor menciona "ordered-view probe routing" como mecanismo interno del runner, pero no detalla la arquitectura del drafter (capas, dimensiones, atencion) ni los datos de entrenamiento, numero de tokens o si hubo destilacion desde el modelo objetivo. No se reporta RLHF ni DPO.

El modelo base declarado es `google/gemma-4-26B-A4B-it` con relacion `drafter`, lo que confirma que el drafter esta acoplado a ese checkpoint concreto y no funciona con otros modelos. El autor indica que tambien existe una variante equivalente para llama.cpp (`gemma-4-26B-A4B-it-MTP-GGUF`).

## Capacidades

- Prediccion especulativa de tokens para acelerar la decodificacion de Gemma 4 26B A4B en MLX.
- Verificacion en un solo paso por parte del modelo objetivo, con aceptacion de los tokens coincidentes.
- Preservacion de la salida en modo greedy: 0 de 32 prompts difirieron respecto a la decodificacion plana en las pruebas del autor.
- No es un modelo de generacion autonoma: no responde prompts por si mismo ni soporta tool calling, agentes o vision de forma independiente.
- Soporte linguistico limitado al ingles (heredado del modelo objetivo en la configuracion declarada).
- Requiere el runner Python incluido en el repositorio; un cargador MLX generico no obtiene la aceleracion medida.

## Casos de uso

- Aceleracion de inferencia local en Mac: ejecutar Gemma 4 26B A4B en un M4 Max con un 1,58x de throughput en decodificacion greedy, util para prototipado interactivo y demos en Apple Silicon.
- Asistentes de codigo en local: el modelo objetivo (Gemma 4) genera codigo y el drafter reduce la latencia percibida en tareas de autocompletado o generacion de funciones cortas.
- Chat interactivo de baja latencia: en escenarios de un prompt a la vez con respuestas de hasta 256 tokens, el drafter reduce el tiempo por ronda de 14,03 ms a valores inferiores, mejorando la fluidez percibida.
- Evaluacion y benchmarking de decodificacion especulativa: el repo incluye un protocolo reproducible (32 prompts held-out, bootstrap estratificado, bloques A/B/B/A) util para comparar drafters.
- Pipelines de generacion por lotes pequenos en estaciones de trabajo Apple: cuando el cuello de botella es la decodificacion autoregresiva y no el prefill.
- Integracion en herramientas de desarrollo para macOS: el runner Python y los pesos MLX permiten incrustar el drafter en scripts de generacion de texto con Gemma 4 sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Brazo | `n_max` | Tok/s generados | vs plano [IC 95%] | vs `mlx-community` [IC 95%] | Longitud aceptada | ms/ronda | Bytes del asistente | Diferencias greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `plain` (solo objetivo) | 0 | 71,64 | baseline | — | 1,00 | 14,03 | 0 | 0/32 |
| `plain_aa` (repeticion en frio; 0,51% A/A) | 0 | 72,00 | — | — | 1,00 | 13,96 | 0 | 0/32 |

El autor reporta en el texto de la model card 113,28 tok/s con MTP frente a 71,64 tok/s en modo plano (1,58x) y 108,76 tok/s para el drafter de `mlx-community`, pero la tabla de resultados incluida en la informacion proporcionada solo contiene las filas `plain` y `plain_aa`; las filas correspondientes a MTP y a `mlx-community` no estan disponibles en el extracto. Las mediciones se realizaron en un Apple M4 Max, MLX, 32 prompts held-out, greedy (`temperature=0`), hasta 256 tokens nuevos, un prompt a la vez y solo texto. No se midieron sampling, contextos largos, imagenes ni otros Macs.

## Requisitos de hardware

- Memoria: Gemma 4 26B A4B (4-bit MLX) junto con el drafter consumieron aproximadamente 19,9 GB en un M4 Max de 64 GB; se recomienda al menos 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con MLX (M4 Max medido); no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente (>= 24 GB); no esta pensado para RTX 4090 ni similares.
- Despliegue: exclusivamente mediante el runner incluido (`mlx_gemma4_mtp_engine.py`) con `mlx==0.33.0`, `numpy`, `tokenizers` y `huggingface_hub`. No es compatible con vLLM, TGI, Ollama ni llama.cpp (para llama.cpp existe la variante GGUF del mismo autor).
- Latencia y throughput: 14,03 ms/ronda en modo plano y 71,64 tok/s en M4 Max; con MTP el autor reporta 113,28 tok/s (1,58x), sin datos de latencia por ronda en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-MLX` | Drafter MLX | No disponible (repo 0,3 GB, 4-bit) | No disponible | 113,28 tok/s (M4 Max, greedy) | Apache-2.0 | Hugging Face, MLX |
| `mlx-community/gemma-4-26B-A4B-it-qat-assistant-4bit` | Drafter MLX | No disponible | No disponible | 108,76 tok/s (M4 Max, greedy) | No disponible en la informacion | Hugging Face, MLX |
| `oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF` | Drafter GGUF | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face, llama.cpp |
| `google/gemma-4-26B-A4B-it` (modelo objetivo) | MoE generativo | 26B totales / A4B activos | No disponible | 71,64 tok/s en plano (M4 Max) | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Acoplamiento estricto: el drafter solo funciona con `google/gemma-4-26B-A4B-it`; no es reutilizable con otros modelos.
- Requiere el runner Python del repositorio; cargadores MLX genericos no reproducen la aceleracion medida.
- Las mediciones son limitadas: un prompt a la vez, solo texto, greedy, hasta 256 tokens y en un unico M4 Max; no hay datos de sampling, contextos largos, vision ni otros equipos.
- La preservacion exacta de la salida (0/32 diferencias) se observo en 32 prompts y no constituye garantia para otros prompts.
- Idiomas: la configuracion declara solo ingles; el comportamiento multilingue depende del modelo objetivo y no esta verificado aqui.
- Riesgo de alucinacion: heredado del modelo objetivo; el drafter no lo mitiga ni lo agrava en modo greedy segun las pruebas del autor.
- Consumo de memoria: ~19,9 GB en conjunto, lo que excluye Mac con menos de 24 GB de memoria unificada.
- Licencia Apache-2.0 para el drafter y el runner; las condiciones del modelo objetivo Gemma 4 deben consultarse por separado antes de uso comercial.
- El recuento de parametros del drafter no esta verificado y no debe inferirse del tamano del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter de mlx-community: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-assistant-4bit
- Variante GGUF para llama.cpp: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX/resolve/main/oneiron-release.json
- Build 4-bit MLX de Gemma usada en las mediciones: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit
