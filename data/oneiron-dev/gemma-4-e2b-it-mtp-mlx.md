# oneiron-dev/gemma-4-E2B-it-MTP-MLX

## Resumen

`oneiron-dev/gemma-4-E2B-it-MTP-MLX` es un borrador (drafter) de decodificacion especulativa basado en prediccion multi-token (MTP) para el modelo objetivo `google/gemma-4-E2B-it`, distribuido en formato MLX de 4 bits para Apple Silicon. Lo publica el usuario `oneiron-dev` bajo licencia Apache-2.0 y deriva del asistente oficial de Google `google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant`. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, de modo que solo el objetivo emite los tokens finales.

La propuesta tecnica consiste en destilar en politica (on-policy) el asistente sin cuantizar de Google contra el modelo objetivo ya cuantizado a 4 bits, de forma que el borrador se adapte al desplazamiento de estados ocultos que introduce la cuantizacion. El cuerpo del asistente tiene 4 capas y ancho 256, con una tabla de embeddings congelada, 2.048 centroides de enrutado y un router nativo de dos etapas top-32 sobre un vocabulario de 262.144 tokens.

Su relevancia es practica: en una evaluacion sellada sobre Apple M4 Max de 64 GB con un panel de 32 prompts no vistos, el borrador alcanza 185,918 tok/s frente a 99,774 tok/s de la decodificacion plana del objetivo, lo que supone una aceleracion de 1,8634x. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente MTP (multi-token prediction) para decodificacion especulativa; cuerpo de 4 capas y ancho 256, con router de dos etapas top-32 sobre 2.048 centroides |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado; el repo ocupa 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (layout MLX `public-bf16` de 98 tensores, 44.791.016 bytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX 4-bit (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un drafter MTP que se empareja con el objetivo `lmstudio-community/gemma-4-E2B-it-MLX-4bit` (revision `31512dab743c73974a99795270031a6f85072d94`) sobre Apple Silicon con MLX. Parte del asistente oficial sin cuantizar de Google, `google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant` (revision `ebc7e1a211354561464cb82ed6d886792138dcb6`), y se exporta al layout MLX 4-bit de 98 tensores con SHA-256 `6d49404d68b36b28b94cc2213b6d1462ace7b5c3255aad606f26c4c61130a48d`. Durante el entrenamiento se congelan la tabla de embeddings de 4 bits, los 2.048 centroides del router y el orden de tokens: los 7 tensores congelados coinciden byte a byte con el control de recuantizacion `stock_bf16`, manteniendo alcanzables los 262.144 tokens del vocabulario mediante el router nativo de dos etapas top-32.

El entrenamiento se realizo en dos A100 con destilacion de conocimiento on-policy en dos etapas contra el objetivo emparejado: la etapa R9 (1.200 pasos, paso conservado 1050, semilla R9 `4a3a7b73...`) y la etapa R10 de destilacion de prefijos de stream (1.440 pasos, `peak_lr=1.5e-05`, checkpoint EMA conservado en el paso 960 por menor numero de rondas en dev: 5.810 a 5.689 sobre un conjunto de desarrollo de 64 prompts). En la comprobacion de promocion previa en el equipo de entrenamiento (64 prompts emparejados, `n=3`, 10.734 tokens), el checkpoint EMA de R10 paso frente a `stock_bf16` (5.276 a 5.116 rondas, reduccion relativa del 3,03 %, cota inferior unilateral del 95 % emparejada de +2,22 %), pero no supero el umbral de promocion del 2 % frente a la semilla R9 (`promotion.passed: false`, `improved: false`; 5.191 a 5.116 rondas, reduccion relativa del 1,44 %, cota inferior unilateral del 95 % emparejada de +0,76 % > 0). Se acepto para confirmacion sellada en M4 bajo `allow_stat_sig_vs_seed`. Dado que solo el modelo objetivo confirma tokens, las salidas greedy coinciden con la decodificacion plana (0 de 32 prompts con diferencias).

## Capacidades

- Generacion de texto como borrador especulativo: propone tokens candidatos que el modelo objetivo `gemma-4-E2B-it` verifica; no genera texto de forma autonoma.
- Decodificacion especulativa con profundidad fija `n_max=3` en la evaluacion publicada.
- Preservacion de la distribucion greedy del objetivo: 0 de 32 prompts con diferencias frente a la decodificacion plana.
- Router de vocabulario completo: los 262.144 tokens siguen siendo alcanzables mediante el router de dos etapas top-32.
- Soporte de inferencia en Apple Silicon mediante MLX (`mlx==0.33.0`), con scripts incluidos `example_mlx.py` y `run_drafter.py`.
- Capacidades de tool calling, agentes, vision, audio, modo thinking o multilingue: no disponibles en la informacion proporcionada; el modelo esta etiquetado solo para ingles.

## Casos de uso

- Aceleracion de inferencia local en Mac con Apple Silicon: cargando el objetivo `lmstudio-community/gemma-4-E2B-it-MLX-4bit` y este drafter con `example_mlx.py`, se obtiene una aceleracion de 1,8634x frente a la decodificacion plana en M4 Max, lo que reduce la latencia percibida en asistentes interactivos ejecutados en el propio portatil.
- Servicio de chat de un solo usuario con presupuesto de latencia ajustado: la evaluacion publicada corresponde a un usuario unico con decodificacion greedy, escenario tipico de aplicaciones de escritorio o CLI donde el cuello de botella es la velocidad de decodificacion.
- Pipelines de generacion por lotes en estaciones de trabajo Mac: al mantener 0 de 32 prompts con diferencias frente a la decodificacion plana, el drafter puede insertarse en flujos existentes sin alterar las salidas esperadas en modo greedy.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye un protocolo reproducible con bloques ABBA simetricos, dispersion A/A del 0,016 % y panel de 32 prompts no vistos, util para investigadores que quieran replicar o contrastar borradores.
- Sustitucion de borradores cuantizados sin reentrenamiento: frente a `mlx-community/gemma-4-E2B-it-qat-assistant-4bit` ofrece 1,0278x de aceleracion y 2,593 frente a 2,524 tokens aceptados por ronda, por lo que sirve como reemplazo directo en configuraciones MLX ya existentes.
- Despliegue en equipos con memoria unificada limitada: el drafter ocupa 44.791.016 bytes en disco, de modo que el coste adicional de memoria frente al objetivo es minimo y permite habilitar decodificacion especulativa en Mac de gama alta con 64 GB o similar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en una evaluacion sellada en Apple M4 Max de 64 GB, decodificacion especulativa de un solo usuario en modo greedy (`temperature=0`), hasta 256 tokens generados incluido el prefill, cuatro bloques ABBA simetricos, dispersion A/A del 0,016 %, mismo runtime `slab_take` y profundidad fija `n_max=3` para todos los brazos especulativos.

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion (tok/s) | 185,918 |
| Aceleracion frente a decodificacion plana | 1,8634x (IC bootstrap emparejado del 95 %: [1,7589, 1,9719]x) |
| Aceleracion frente a `mlx-community/gemma-4-E2B-it-qat-assistant-4bit` | 1,0278x (IC emparejado del 95 %: [1,0138, 1,0419]x) |
| Tokens aceptados por ronda (media) | 2,593 (frente a 2,524 del asistente de mlx-community) |
| Prompts con diferencias frente a decodificacion plana | 0 de 32 |
| Velocidad de referencia de decodificacion plana | 99,774 tok/s |
| Velocidad de referencia del asistente de mlx-community | 180,892 tok/s |

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma oficial; el drafter pesa 44.791.016 bytes (unos 44,8 MB) en disco en formato MLX 4-bit, a lo que hay que sumar la memoria del modelo objetivo `gemma-4-E2B-it` en 4 bits.
- GPU recomendadas: Apple Silicon con MLX; la evaluacion publicada se realizo en un Apple M4 Max de 64 GB de memoria unificada.
- Compatibilidad con GPU consumer: no hay datos para GPU NVIDIA o AMD; el modelo esta empaquetado exclusivamente en formato MLX y depende de la libreria `mlx`.
- Opciones de despliegue: MLX con los scripts incluidos `example_mlx.py` y `run_drafter.py`; dependencias `mlx==0.33.0`, `numpy==2.5.3`, `tokenizers==0.22.2` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 185,918 tok/s en decodificacion especulativa greedy con un usuario en M4 Max, frente a 99,774 tok/s en decodificacion plana.

## Comparativa con modelos similares

| Modelo | Rol | Cuantizacion | Velocidad (tok/s, M4 Max) | Tokens aceptados por ronda | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-E2B-it-MTP-MLX` | Drafter MTP para gemma-4-E2B-it | 4 bits MLX | 185,918 | 2,593 | Apache-2.0 | Hugging Face (0 descargas) |
| `mlx-community/gemma-4-E2B-it-qat-assistant-4bit` | Asistente 4-bit para gemma-4-E2B-it | 4 bits MLX | 180,892 | 2,524 | No disponible | Hugging Face |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant` | Asistente sin cuantizar de Google | Sin cuantizar (bf16) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Decodificacion plana de `lmstudio-community/gemma-4-E2B-it-MLX-4bit` | Objetivo sin especulacion | 4 bits MLX | 99,774 | No aplica | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el objetivo `lmstudio-community/gemma-4-E2B-it-MLX-4bit` en la revision exacta `31512dab743c73974a99795270031a6f85072d94`; los pesos y tokenizadores del objetivo no se redistribuyen en este repositorio.
- Dependencia de plataforma: solo funciona con Apple Silicon y MLX; no hay exportaciones GGUF, safetensors para transformers ni soporte para CUDA.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); la evaluacion se limita a un unico equipo (M4 Max), un unico usuario y decodificacion greedy.
- El checkpoint aceptado no supero el umbral interno de promocion del 2 % frente a la semilla R9 (reduccion relativa del 1,44 %), por lo que la mejora frente a esa semilla es modesta.
- La aceleracion frente al asistente de mlx-community es pequena (1,0278x, IC del 95 % [1,0138, 1,0419]x); el beneficio principal se obtiene frente a la decodificacion plana.
- Solo ingles: la etiqueta de idioma del modelo es `en`.
- No hay informacion sobre sesgos, tasas de alucinacion, comportamiento con temperatura mayor que cero ni rendimiento en contextos largos.
- El repositorio tiene 0 descargas y 0 likes, y el recuento de parametros del Hub no esta verificado; no se debe inferir el tamano de pesos ni los requisitos de VRAM a partir de ese dato.
- Restricciones de licencia: Apache-2.0 en este repositorio; deben revisarse tambien `NOTICE` y `LICENSE` incluidos, asi como la licencia del modelo objetivo emparejado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-MLX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Asistente de origen: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized-assistant
- Objetivo emparejado: https://huggingface.co/lmstudio-community/gemma-4-E2B-it-MLX-4bit
- Asistente de comparacion: https://huggingface.co/mlx-community/gemma-4-E2B-it-qat-assistant-4bit
- Evaluacion sellada en M4 Max (M4-20261220-2029-03): https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-MLX
