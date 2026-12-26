# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp es una cuantización en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune del MoE multimodal Qwen/Qwen4-35B-A3B. La publica VeryBoringDataCo mediante el cuantizador de precisión mixta oQ integrado en oMLX (nivel oQ3.5e, variante "enhanced" con matriz de importancia) y está pensada para ejecutarse en equipos con Apple Silicon. Se conserva la cabeza de predicción multi-token (MTP) y la tabla n-gram del modelo original sin cuantizar; esta última ocupa unos 26 GB del total de 60 GB en disco.

El modelo base es un Qwen4 con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, con soporte de visión (pipeline image-text-to-text). Al mantener la cabeza MTP y la tabla n-gram a precisión original, esta cuantización aspira a conservar la decodificación especulativa y la aceleración por n-gram del modelo fuente, algo poco habitual en checkpoints cuantizados.

Es relevante como referencia para quienes descargan modelos Qwen4 en Mac: el autor publica todos los niveles oQ (de 2 a 4 bits) con la misma semilla de calibración y ofrece datos medidos de rendimiento y memoria en un Mac Studio, además de evaluaciones GPQA Diamond, LiveCodeBench v6 y SimpleQA (realizadas solo sobre la variante oQ4e).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabeza MTP y tabla n-gram |
| Parámetros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parámetros activos | 3B (según nombre del modelo base; sin verificar) |
| Longitud de contexto | No disponible (se han probado prompts de hasta 64K tokens) |
| Tipos de cuantización | oQ3.5e (3,5 bits con matriz de importancia, grupo 64); tabla n-gram sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (Apple Silicon); repositorio de 60,0 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantización pura de pesos: no hay fine-tuning ni cambios funcionales respecto a ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva del Qwen/Qwen4-35B-A3B original (revisión `1b5a2e9eaf9d`). La cuantización se realizó con oMLX v0.8.6rc2 a nivel oQ3.5e, que usa una matriz de importancia para asignar más bits a los tensores sensibles. La calibración empleó el conjunto `oqe_code_multilingual` de oMLX con muestras de 512 tokens, ampliadas en bloques de 128 hasta cubrir todos los expertos, con semilla 4002 compartida por todos los niveles. La asignación de bits por tensor está documentada en `config.json`.

Junto a los pesos cuantizados se incluyen la torre de visión, la cabeza de predicción multi-token (MTP) y la tabla n-gram almacenada sin cuantizar (aproximadamente 26 GB, mapeable desde disco). El modelo conserva el código de tokenizador y procesador personalizados del repositorio base, por lo que requiere `trust_remote_code` activado. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modalidad multimodal (entrada de imagen y texto) según `pipeline_tag: image-text-to-text`.
- Razonamiento: la evaluación se realizó con el modo thinking activado.
- Programación: se ha evaluado en LiveCodeBench v6 (57,1 % en la variante oQ4e).
- Decodificación especulativa mediante la cabeza MTP conservada y la tabla n-gram a precisión original.
- Capacidades multilingües: probable, dado que el conjunto de calibración es `oqe_code_multilingual`, aunque no se listan idiomas concretos.
- No disponible: soporte confirmado de tool calling, function calling, agentes o audio.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint usa el runtime de MLX y se carga directamente en oMLX; en un M5 Ultra con 256 GB consume entre 23 y 45 GB de pico según el contexto, lo que permite ejecutar un MoE de 35B en un sobremesa.
- Prototipado de asistentes multimodales: la torre de visión incluida permite procesar imagen y texto con el mismo modelo sin depender de la nube.
- Atención al cliente multi-turno con prompts largos: el modelo maneja bien prompts de 64K tokens (prefill ~9.567 tok/s a 1 petición en un M5 Ultra), aunque la velocidad de generación cae a ~91 tok/s a esa longitud.
- Evaluación o fine-tuning sobre base cuantizada: es un checkpoint de referencia para probar el impacto de oQ3.5e frente a otros niveles (oQ2e a oQ4e) del mismo modelo base.
- Generación de código asistida por IA en local: la evaluación de LiveCodeBench v6 sobre oQ4e (57,1 %) indica un nivel razonable para autocompletado y pequeñas tareas de programación.
- Despliegue acelerado con MTP y n-gram: la persistencia de la tabla n-gram y la cabeza MTP posibilita pipelines de generación con decodificación especulativa en oMLX, reduciendo latencia en tareas largas.
- Investigación sobre cuantización de MoE: los datos de tamaño (~26 GB para la tabla n-gram) y la matriz de importancia compartida sirven para análisis de sensibilidad de expertos.

## Benchmarks y rendimiento

Evaluación local de la variante **oQ4e**, no de esta (oQ3.5e). Modo thinking activado, temperatura 0, máximo 250.000 tokens de salida, 4 peticiones en paralelo, un solo paso. Los cortes por límite de tokens cuentan como fallo. SimpleQA sin herramientas ni búsqueda, corregido por Claude Sonnet 5.5.

| Benchmark | Puntuación | Cortados por límite | Duración (min) | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3 % | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1 % | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300) | 9,0 % | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

Velocidad y memoria (Mac Studio M5 Ultra, 256 GB, oMLX v0.8.6rc2, tabla n-gram mapeada desde disco; salida = 1.024 tokens por petición):

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 8.971 | 218 | 4,7 s | 23,2 GB |
| 8K | 8 | 7.176 | 368 | 22,3 s | 26,9 GB |
| 16K | 1 | 9.372 | 180 | 5,7 s | 24,2 GB |
| 32K | 1 | 9.417 | 137 | 7,5 s | 25,3 GB |
| 64K | 1 | 9.567 | 91 | 11,2 s | 27,4 GB |
| 64K | 8 | 7.444 | 97 | 84,8 s | 45,3 GB |

## Requisitos de hardware

- Memoria: pico de 23,2 GB para prompt de 8K, hasta 45,3 GB con prompt de 64K y 8 peticiones en paralelo, según las mediciones del autor en M5 Ultra.
- Tamaño en disco: 60,0 GB (de ellos, ~26 GB de tabla n-gram mapeable).
- GPU recomendadas: Apple Silicon con MLX (el autor ha probado Mac Studio M5 Ultra, 256 GB); no se documentan pruebas en GPU NVIDIA ni AMD.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en esta cuantización según los datos de memoria pico reportados; tampoco se han validado rutas CUDA.
- Runtime: oMLX v0.8.6rc2 (incluye el loader específico de la arquitectura); otros runtimes MLX no han sido probados. No hay GGUF ni soporte confirmado en vLLM, llama.cpp, Ollama o TGI.
- Límite de salida: la evaluación usó hasta 250.000 tokens de salida, lo que indica una ventana de contexto muy amplia, aunque no se explicita el máximo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (oQ3.5e) | 35B/3B activos | No disponible | oQ3.5e, tabla n-gram sin cuantizar | Apache 2.0 | 60,0 GB, MLX |
| VeryBoringDataCo oQ4e | 35B/3B activos | No disponible | oQ4e | Apache 2.0 | 63,4 GB, MLX |
| VeryBoringDataCo oQ2e | 35B/3B activos | No disponible | oQ2e | Apache 2.0 | 55,5 GB, MLX |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B/3B activos | No disponible | original (sin cuantizar) | Apache 2.0 | No disponible |
| Qwen/Qwen4-35B-A3B (origen) | 35B/3B activos | No disponible | original | Apache 2.0 | No disponible |

La variante oQ4e ha sido la única evaluada; oQ3.5e, oQ3e, oQ2.7e y oQ2.5e comparten configuración y semilla, pero no hay datos públicos de su rendimiento.

## Limitaciones y advertencias

- Es un derivado estrictamente cuantizado del modelo base: cualquier sesgo, alucinación o limitación de ukisai/Swift-Qwen4-35B-A3B se hereda sin corrección.
- Solo se ha evaluado la variante oQ4e, no esta oQ3.5e; el autor advierte que pasadas repetidas del mismo build pueden variar varios puntos, por lo que las diferencias pequeñas no son significativas.
- La puntuación en SimpleQA (9,0 %) es baja y refleja una limitada fiabilidad factual sin herramientas ni búsqueda.
- Requiere `trust_remote_code` activado en oMLX por el tokenizador y procesador personalizados; esto implica ejecutar código del repositorio.
- Solo está probado en oMLX v0.8.6rc2; otros runtimes MLX no han sido validados.
- La tabla n-gram de ~26 GB conviene mapearla desde disco; mantenerla en memoria elevaría mucho el consumo.
- Licencia Apache 2.0 sin restricciones de uso comercial conocidas, pero se remite a la model card del modelo base para uso previsto y limitaciones.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Origen Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oMLX: https://github.com/jundot/omlx
- Variante oQ2e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
- Variante oQ2.5e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp
- Variante oQ2.7e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp
- Variante oQ3e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp
- Variante oQ4e: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
