# oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-MLX

## Resumen

`oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-MLX` es un modelo borrador (drafter) de predicción multi-token (MTP) para decodificación especulativa, empaquetado en formato MLX para Apple Silicon. No es un modelo generativo autónomo: se acopla como asistente al modelo objetivo `google/gemma-4-26B-A4B-it` (en su variante cuantizada QAT de 4 bits) para acelerar la inferencia sin modificar los pesos del objetivo. Lo desarrolla el usuario `oneiron-dev` y deriva del asistente oficial `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant` bajo licencia Apache-2.0.

El interés del modelo reside en su estrategia de compresión y enrutado: el cuerpo transformer de 4 capas se empaqueta a 4 bits afín con grupo 64 (`q4g64`), mientras que la cabeza de vocabulario compartida se empaqueta a 4 bits con grupo 32 (`h4`) y se reordena en 2048 clústeres balanceados. En tiempo de carga se construye una vista ordenada de la cabeza que ejecuta `mx.gather_qmm` fusionado sobre solo los 16 clústeres superiores (2048 filas candidatas), seleccionados mediante 32 filas sonda por clúster. Cada token emitido se verifica y confirma únicamente por el modelo objetivo completo, lo que garantiza equivalencia greedy con la decodificación plana.

El repositorio ocupa 0,3 GB e incluye un runner MLX autocontenido (`mlx_gemma4_mtp_engine.py`, `gemma4_weights.py`, `safetensors_np.py`) para ejecutarlo directamente en Apple Silicon. En la evaluación publicada por el autor sobre Apple M4 Max alcanza 113,28 tok/s frente a 71,64 tok/s del objetivo solo (1,581x) y 108,76 tok/s de un asistente rival público (1,042x), con 0/32 diferencias greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer asistente de 4 capas con cabeza de vocabulario compartida (drafter MTP para decodificacion especulativa) |
| Parametros totales | No disponible (el recuento de parametros de la plataforma figura como no verificado; tamano de pesos del asistente: 258.182.408 bytes) |
| Parametros activos | No disponible (no se indica que sea MoE; el objetivo base es 26B-A4B, pero el asistente no declara parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afin: cuerpo `q4g64` (grupo 64), cabeza `h4` (grupo 32); variantes exploradas en iteraciones: 3-bit (`q3g64`, `h3g64`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un asistente de decodificación especulativa basado en predicción multi-token. Su cuerpo es un transformer de 4 capas que propone varios tokens por ronda; el modelo objetivo `gemma-4-26B-A4B-it` verifica y confirma cada token, de modo que la salida final es idéntica a la decodificación greedy del objetivo. El asistente se deriva del checkpoint oficial de Google `gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant` (Apache-2.0) y se empaqueta a 4 bits.

La innovación técnica principal está en la cabeza de vocabulario: se reordena en 2048 clústeres balanceados y se consulta mediante enrutado por sonda. Con 32 filas sonda por clúster (65.536 filas sonda en total) se seleccionan los 16 clústeres superiores (2048 filas candidatas) y se ejecuta `mx.gather_qmm` fusionado sobre esa vista ordenada. Sobre 512 consultas de auditoría, la cabeza empaquetada completa coincide con el top-1 de la fuente en 0,988, la lista corta `p=32, k=16` logra 0,932 de recall top-1 y el error absoluto máximo de logits entre la vista ordenada y el gather canónico es 0,00117. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el asistente.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa MTP: propone hasta `n_max` tokens por ronda (el ajuste ganador usa `n_max=4`).
- Verificación exacta: cada token emitido se valida por el modelo objetivo, con 0/32 diferencias greedy respecto a la decodificación plana en la evaluación publicada.
- Enrutado eficiente de la cabeza de vocabulario mediante clústeres y filas sonda, con vista ordenada cargada en tiempo de ejecución.
- Generación de texto en inglés como parte del pipeline objetivo-asistente (el asistente no se usa de forma aislada).
- Ejecución nativa en Apple Silicon mediante MLX, con runner autocontenido incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para este asistente.

## Casos de uso

- Servicio de generación de texto local en Apple Silicon: acoplar el asistente al objetivo QAT de 4 bits para elevar el throughput de 71,64 a 113,28 tok/s en un M4 Max, útil para aplicaciones de chat o completado en estación de trabajo sin GPU dedicada.
- Asistentes de código en IDE con latencia reducida: la decodificación especulativa recorta el tiempo por token en tareas de autocompletado, donde el cuello de botella es la latencia percibida por el desarrollador.
- Procesamiento por lotes de prompts largos en local: el aumento de throughput (1,581x sobre plano) reduce el tiempo total de trabajos de resumen o extracción ejecutados en un equipo Mac de 64 GB.
- Evaluación e investigación en decodificación especulativa: el repositorio incluye runner, pesos y metodología de benchmark (bloques A/B/B/A, bootstrap estratificado), lo que facilita reproducir y comparar estrategias de drafter.
- Integración en pipelines MLX existentes: el runner autocontenido (`mlx_gemma4_mtp_engine.py`) permite invocar el par objetivo-asistente desde scripts Python sin modificar los pesos del objetivo.
- Comparación de políticas de compresión: las rondas documentadas (cuerpo 3-bit, enrutado direct-flat, cabeza 3-bit con expansión) sirven como referencia para estudiar el equilibrio entre tamaño del asistente y tasa de aceptación.

## Benchmarks y rendimiento

Evaluación del autor en Apple M4 Max (MLX), run sellado `M4-20261219-1832-06`, sobre `heldout-gemma4-mtp.jsonl` (32 prompts, greedy `temperature=0`, hasta 256 tokens nuevos incluyendo prefill, 4 bloques simétricos A/B/B/A, 10.000 remuestreos bootstrap estratificados):

| Brazo | `n_max` | tok/s generados | vs plano [IC 95%] | vs `mlx-community` [IC 95%] | Long. aceptada | ms/ronda | Bytes asistente | Difs. greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `plain` (solo objetivo) | 0 | 71,64 | baseline | — | 1,00 | 14,03 | 0 | 0/32 |
| `plain_aa` (repetición en frío; 0,51% A/A) | 0 | 72,00 | — | — | 1,00 | 13,96 | 0 | 0/32 |
| `mlx-community` (`gemma-4-26B-A4B-it-qat-assistant-4bit`) | 5 | 108,76 | — | baseline | 4,01 | 37,01 | 236.124.704 | 0/32 |
| **`s0_q4g64_h4_k16_p32_n4` (`v1`)** | **4** | **113,28** | **1,581x [1,453; 1,714]** | **1,042x [1,002; 1,078]** | **3,54** | **31,39** | **258.182.408** | **0/32** |

Rondas de iteración (candidato vs rival, tok/s): Round 1 `s0_q4g64_h4_k16_p32_n4` 113,28 vs 108,76 (1,042x, A/A 0,51%, publicada como `v1`); Round 2 `s0_q3g64_h4g64_p32_k16_n4` (cuerpo 3-bit) 99,77 vs 98,90 (1,009x, A/A 1,53%); Round 3 `s0_q4g64_h4g32_dir_p40_n4` (direct-flat) 77,30 vs 75,62 (1,022x, A/A 5,95%); Round 4 `s0_q4g64_h3g64_dir_p32_e128_n4` (cabeza 3-bit + expansión) 93,08 vs 92,03 (1,011x, A/A 2,66%). Ninguna ronda posterior superó en un 2% a la Round 1.

Memoria pico durante el run: 20.424 MiB de asignación MLX pico (18.943 MiB de RSS pico) con objetivo 26B-A4B de 4 bits y asistente cargados conjuntamente en un Apple M4 Max de 64 GB. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: el asistente pesa 258.182.408 bytes (unos 246 MiB); la memoria pico medida con el objetivo de 4 bits cargado es de 20.424 MiB de asignación MLX (18.943 MiB de RSS) en un M4 Max de 64 GB.
- GPU recomendadas: Apple Silicon con MLX (medido en Apple M4 Max). No se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el objetivo de 26B-A4B en 4 bits más el asistente; el run publicado usa un M4 Max de 64 GB.
- Opciones de despliegue: runner MLX incluido (`mlx_gemma4_mtp_engine.py`), con dependencias `mlx==0.33.0`, `numpy`, `tokenizers` y `huggingface_hub`; el objetivo debe descargarse por separado (`lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 113,28 tok/s con `n_max=4` y 31,39 ms/ronda en M4 Max; 71,64 tok/s y 14,03 ms/ronda para el objetivo solo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano asistente | tok/s (M4 Max) | Long. aceptada | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-MLX` | Drafter MTP MLX para Gemma-4-26B-A4B | 258.182.408 bytes | 113,28 | 3,54 | Apache-2.0 | Hugging Face (repo MLX) |
| `mlx-community/gemma-4-26B-A4B-it-qat-assistant-4bit` | Asistente QAT 4-bit MLX para el mismo objetivo | 236.124.704 bytes | 108,76 | 4,01 | No indicada en la informacion disponible | Hugging Face |
| Decodificacion plana (objetivo solo) | Sin asistente | 0 | 71,64 | 1,00 | Apache-2.0 (objetivo) | — |

El asistente `v1` supera al rival público en 1,042x (IC 95% [1,002; 1,078]) y al plano en 1,581x, con 0/32 diferencias greedy en ambos casos. El rival acepta más tokens por ronda (4,01 frente a 3,54) pero tarda más por ronda (37,01 frente a 31,39 ms). No se dispone de comparativas con asistentes para otros objetivos ni con drafters fuera del ecosistema MLX.

## Limitaciones y advertencias

- Solo funciona acoplado al objetivo `google/gemma-4-26B-A4B-it` en su variante QAT MLX de 4 bits; no es un modelo generativo independiente.
- Requiere Apple Silicon y MLX; no hay soporte documentado para CUDA, ROCm ni CPUs x86.
- Idioma limitado a inglés según la model card; no se declara cobertura multilingüe.
- Las ganancias de rendimiento se midieron en un único equipo (Apple M4 Max de 64 GB) con un conjunto de 32 prompts; la generalización a otros equipos o cargas no está verificada.
- El asistente rival logra mayor longitud de aceptación por ronda (4,01 frente a 3,54); la ventaja del `v1` proviene del menor coste por ronda, con un intervalo de confianza estrecho (1,002; 1,078).
- La licencia Apache-2.0 del asistente no exime de verificar los términos del modelo objetivo y del checkpoint base de Google antes de uso comercial.
- Riesgo de alucinación: al ser un drafter verificado por el objetivo, la calidad del texto depende del modelo objetivo; el asistente no introduce tokens no verificados, pero tampoco corrige los sesgos del objetivo.
- El recuento de parámetros de la plataforma figura como no verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Asistente base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- Objetivo QAT MLX de 4 bits: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-MLX-4bit
- Asistente rival público: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-assistant-4bit
