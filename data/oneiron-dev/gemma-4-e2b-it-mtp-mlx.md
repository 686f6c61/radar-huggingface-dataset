# oneiron-dev/gemma-4-E2B-it-MTP-MLX

## Resumen

`oneiron-dev/gemma-4-E2B-it-MTP-MLX` es un modelo *drafter* (borrador) para decodificación especulativa sobre `google/gemma-4-E2B-it`, publicado por el usuario oneiron-dev. No es un modelo generativo completo: su función es proponer hasta tres tokens adelantados que el modelo objetivo (Gemma 4 E2B cuantizado a 4 bits en MLX) verifica en un solo paso, acelerando la generación en Apple Silicon.

El drafter ocupa 44,8 MB en cuantización de 4 bits y se construye a partir del asistente no cuantizado de Google, congelando la tabla de embeddings y un router de 2.048 centroides, y destilando un cuerpo de 4 capas directamente contra el objetivo MLX de 4 bits. Según el autor, alcanza 185,918 tok/s en un M4 Max de 64 GB (1,86x frente a decodificación plana y 1,0278x frente al asistente 4-bit de mlx-community).

Su relevancia radica en que demuestra una vía práctica de aceleración de inferencia local en Mac sin cambiar el modelo objetivo ni perder fidelidad en decodificación greedy (0 diferencias en 32 prompts). Está pensado exclusivamente para Gemma 4 E2B y requiere el runner MLX incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer destilado de 4 capas con router de 2.048 centroides y embeddings congelados (drafter MTP para decodificacion especulativa) |
| Parametros totales | no disponible (tamano del repo: 44,8 MB en 4 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no se probaron contextos largos) |
| Tipos de cuantizacion | 4 bits (unica variante publicada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un *multi-token prediction drafter* (MTP) disenado para decodificacion especulativa. Parte del asistente no cuantizado de Google para Gemma 4 E2B, congela la tabla de embeddings y el router de 2.048 centroides, y destila un cuerpo de 4 capas contra el objetivo Gemma 4 E2B cuantizado a 4 bits en MLX. El router permite seleccionar centroides para la prediccion de tokens candidatos, lo que explica que un cargador MLX generico no pueda usar esta arquitectura: hace falta el runner incluido en el repositorio.

El entrenamiento se realizo en politica (*on-policy*) contra el objetivo cuantizado, de modo que el drafter aprende a proponer tokens que el modelo 4-bit aceptara. En cada ronda propone hasta tres tokens adelantados; el objetivo los verifica en un paso y conserva el prefijo coincidente. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa para Gemma 4 E2B en Apple Silicon mediante MLX.
- Propuesta de hasta tres tokens candidatos por ronda (n_max=3).
- Verificacion en un solo paso por parte del modelo objetivo, con conservacion del prefijo coincidente.
- Fidelidad en decodificacion greedy: 0 diferencias frente a decodificacion plana en los 32 prompts del panel de evaluacion.
- Soporte de ejecucion mediante el runner Python incluido (`example_mlx.py` y `run_drafter.py`).
- No es un modelo de proposito general: no genera texto de forma autonoma ni soporta tool calling, agentes, vision o audio.
- No se probaron muestreo no greedy, contextos largos ni entradas multimodales.

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar Gemma 4 E2B cuantizado a 4 bits en un M4 Max y anadir este drafter para pasar de 99,774 a 185,918 tok/s en decodificacion greedy, con un coste de memoria adicional de 44,8 MB.
- Asistentes de escritorio y aplicaciones CLI en Apple Silicon: integrar el runner MLX en herramientas locales que necesiten respuestas rapidas de un modelo pequeno sin depender de la nube.
- Generacion de codigo asistida en local: usar Gemma 4 E2B con este drafter para autocompletado o generacion de fragmentos cortos (hasta 256 tokens) donde la latencia por token es critica.
- Chat interactivo de un solo usuario: escenarios de conversacion donde un unico usuario consume el modelo en tiempo real y la decodificacion especulativa reduce la latencia percibida.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible para comparar drafters MTP frente a asistentes 4-bit convencionales.
- Prototipado de pipelines de inferencia en MLX: validar la integracion de un drafter con router de centroides y cuerpo destilado antes de adaptar la tecnica a otros modelos.
- Despliegue en entornos con memoria limitada: el par objetivo mas drafter pico en 4.254,3 MiB de memoria MLX (4.342,3 MiB RSS) en un M4 Max de 64 GB, lo que deja margen para otras cargas en equipos de gama alta.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en un panel de 32 prompts reservados, decodificacion greedy, un solo usuario, Apple M4 Max de 64 GB con MLX, hasta 256 tokens incluyendo prefill:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion | 185,918 tok/s |
| Aceleracion frente a decodificacion plana | 1,8634x |
| Aceleracion frente a asistente 4-bit de mlx-community | 1,0278x |
| Tokens aceptados medios por ronda | 2,593 |
| Tasa de aceptacion | 53,40% |
| Diferencias greedy frente a decodificacion plana | 0/32 |
| Velocidad de decodificacion plana (referencia) | 99,774 tok/s |
| Velocidad del asistente 4-bit de mlx-community (referencia) | 180,892 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el par objetivo 4-bit mas drafter pico en 4.254,3 MiB de memoria MLX (4.342,3 MiB RSS) en un M4 Max de 64 GB. El drafter por si solo ocupa 44,8 MB.
- GPU recomendadas: Apple Silicon con MLX; el autor solo valido en Apple M4 Max de 64 GB.
- Cabe en GPU consumer: si, en chips Apple Silicon; no se probaron otros chips Apple ni GPUs NVIDIA o AMD.
- Opciones de despliegue: MLX (unica via soportada) mediante el runner Python incluido en el repositorio (`example_mlx.py` o `run_drafter.py`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en esta variante MLX; para llama.cpp existe una variante separada en `oneiron-dev/gemma-4-E2B-it-MTP-GGUF`.
- Latencia y throughput: 185,918 tok/s en decodificacion greedy con un usuario en M4 Max; no se reportan datos de latencia por peticion ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento (tok/s, M4 Max) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/gemma-4-E2B-it-MTP-MLX | Drafter MTP 4-bit para MLX | 44,8 MB | no disponible | 185,918 (greedy) | apache-2.0 | Hugging Face |
| mlx-community/gemma-4-E2B-it-qat-assistant-4bit | Asistente 4-bit para MLX | no disponible | no disponible | 180,892 (greedy) | no disponible | Hugging Face |
| oneiron-dev/gemma-4-E2B-it-MTP-GGUF | Drafter MTP para llama.cpp | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-E2B-it (objetivo) | Modelo generativo base | no disponible | no disponible | 99,774 (plano, 4-bit MLX) | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo ecosistema Gemma 4 E2B; no se dispone de datos de drafters equivalentes para otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con Gemma 4 E2B; no es compatible con otros modelos.
- Requiere el runner Python incluido en el repositorio: un cargador MLX generico no interpreta la arquitectura del router.
- No se probaron muestreo no greedy, contextos largos ni entradas multimodales; el comportamiento en esos regimenes es desconocido.
- La evaluacion se realizo con un solo usuario, solo texto, decodificacion greedy y hasta 256 tokens incluyendo prefill; no hay datos de concurrencia ni de latencia en produccion.
- Solo se valido en Apple M4 Max de 64 GB; no hay datos para otros chips Apple Silicon.
- La fidelidad greedy (0/32 diferencias) es valida para esa ejecucion concreta y no garantiza el mismo resultado en cualquier prompt.
- Riesgo de alucinacion: no evaluado de forma independiente; el drafter hereda el comportamiento del objetivo Gemma 4 E2B.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 para el drafter; el uso comercial del modelo objetivo Gemma 4 E2B depende de su propia licencia, no disponible en la informacion proporcionada.
- Los resultados de rendimiento estan declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-MLX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Asistente 4-bit de mlx-community: https://huggingface.co/mlx-community/gemma-4-E2B-it-qat-assistant-4bit
- Variante GGUF para llama.cpp: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-GGUF
- Ficha de version en JSON: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-MLX/resolve/main/oneiron-release.json
