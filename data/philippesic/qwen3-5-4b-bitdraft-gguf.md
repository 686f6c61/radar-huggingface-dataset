# philippesic/Qwen3.5-4B-BitDraft-GGUF

## Resumen

BitDraft W1_M es un modelo borrador (draft model) para decodificación especulativa sobre Qwen3.5-4B en cuantización Q4_K_M, publicado por el usuario philippesic en Hugging Face. No es un modelo de lenguaje autónomo: su única función es proponer tokens candidatos que el modelo objetivo verifica, de modo que solo acelera la generación sin alterar la distribución de salida del objetivo. Deriva de z-lab/Qwen3.5-4B-DFlash (Apache-2.0), convertido y reentrenado durante 825.000 actualizaciones sobre 100.000 prompts con auditoría de licencia.

Su rasgo distintivo es el formato W1_M: pesos feed-forward de un bit (signo más escala y offset aprendidos por fila) combinados con capas de atención e input fusion en Q4_K (algunas proyecciones de valor en Q6_K) y una tabla de vocabulario Q4_K restringida a una lista corta de 65.536 tokens. El archivo GGUF pesa 279,4 MB, frente a los 381 MB del borrador DFlash Q4_K_M publicado, con 1,03 bits por peso en las capas feed-forward y 2,7 bits por peso en el archivo completo (2,2 sin la cabeza de vocabulario).

Es relevante porque demuestra que un borrador de un bit puede igualar la tasa de aceptación de un control de 4 bits entrenado con los mismos datos (diferencia de aproximadamente un punto en siete escenarios) y superar en velocidad a la cuantización IQ1_S estándar de llama.cpp con matriz de importancia real. Requiere, eso sí, un runtime modificado de llama.cpp (BitDraft runtime v10) y GPU NVIDIA con compute capability 8.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | W1_M: borrador por bloques estilo DFlash, con pesos feed-forward de un bit y precisión mixta en el resto |
| Parametros totales | 391.118.336 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `-c 32768` |
| Tipos de cuantizacion | W1_M propietario: 1,03 bits/peso en feed-forward (incluidas escalas), 2,7 bits/peso en el archivo completo, 2,2 sin cabeza de vocabulario; atención e input fusion en Q4_K, algunas proyecciones de valor en Q6_K, vocabulario en Q4_K sobre lista corta de 65.536 tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B-BitDraft-W1_M.gguf`, 279,4 MB) |

## Arquitectura y entrenamiento

El modelo es un borrador por bloques de estilo DFlash: predice varios tokens por paso para que el objetivo los verifique en paralelo, y se usa específicamente con Qwen3.5-4B Q4_K_M. La innovación central es el esquema W1_M: los pesos feed-forward se representan como un signo más una escala y un offset aprendidos por fila, con las entradas de gate y up redondeadas a 4 bits y las de la proyección down a 8 bits. Atención y capa de fusión de entrada usan Q4_K, con algunas proyecciones de valor en Q6_K. La tabla de vocabulario está en Q4_K y limitada a una lista corta de 65.536 tokens, a la que se añaden en tiempo de petición los tokens presentes en la solicitud. El kernel de tensor cores INT8 para los pesos de un bit es 2,1× más rápido que la alternativa.

El entrenamiento parte del borrador DFlash publicado (z-lab/Qwen3.5-4B-DFlash, Apache-2.0), convertido al formato W1_M y entrenado durante 825.000 actualizaciones sobre 100.000 prompts con licencias auditadas; todas las respuestas de entrenamiento fueron generadas por el propio modelo objetivo. No se entrenó desde cero. Los datasets declarados en el Hub incluyen Nemotron-Post-Training-Dataset-v2, WildChat-4.8M, self-oss-instruct-sc2-exec-filter-50k, SWE-rebench-openhands-trajectories, qasper, oasst2, aya_dataset, ToolACE, glaive-function-calling-v2, hermes-function-calling-v1, pg19, orca-math-word-problems-200k, gsm8k y govreport-summarization. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Qwen3.5-4B Q4_K_M.
- Verificación por parte del objetivo: con el ajuste `GGML_CUDA_DECODE_CONSISTENT=32`, la salida greedy es idéntica byte a byte a la del objetivo solo, y la salida muestreada sigue la distribución del objetivo.
- Aceleración medida de 1,061× en peticiones generales frente al control DFlash Q4_K_M (rango 1,011–1,072× en siete escenarios), 1,201× frente a IQ1_S de llama.cpp con matriz de importancia (rango 1,14–1,45×) y 1,058× frente al borrador DFlash publicado (1,271× en llamadas a herramientas nativas).
- Soporte de profundidad de borrado configurable (`--spec-draft-n-max 3` como mejor valor medido en RTX 5080).
- No es un modelo de chat ni de razonamiento autónomo: no ofrece tool calling, agentes, visión ni capacidades multilingües por sí mismo; hereda el comportamiento del objetivo.

## Casos de uso

- Aceleración de inferencia local de Qwen3.5-4B Q4_K_M en una RTX 5080 o superior: se carga el objetivo y este borrador con `--spec-type draft-dflash` para reducir la latencia de generación manteniendo la salida idéntica a la del objetivo solo.
- Servicio de un solo usuario con contexto largo (32.768 tokens) en un servidor llama.cpp: el ejemplo de la model card usa `-c 32768 -fa on --jinja -np 1`, adecuado para asistentes personales o herramientas de escritorio con un único flujo de peticiones.
- Flujos con llamadas a herramientas: el escenario de tool calls nativos muestra la mayor ganancia (1,271× frente al borrador DFlash publicado), por lo que encaja en pipelines de agentes que emiten JSON estructurado con el objetivo.
- Evaluación comparativa de esquemas de cuantización extrema: sirve como referencia reproducible (SHA256 del archivo y del objetivo medido) para medir tasas de aceptación de borradores de un bit frente a Q4_K_M e IQ1_S.
- Reducción de huella en disco y memoria del borrador: 279,4 MB frente a 381 MB del DFlash Q4_K_M, útil en entornos con VRAM ajustada donde el objetivo Q4_K_M ocupa la mayor parte.
- Investigación en decodificación especulativa: el código del runtime (`bitdraft-runtime-v10`) permite experimentar con profundidad de borrado, caché de prompt desactivada (`--cache-ram 0`) y consistencia de decodificación CUDA.

## Benchmarks y rendimiento

La model card no publica tablas de MMLU, HumanEval o GSM8K; los resultados son de velocidad y aceptación sobre un benchmark congelado de 1.922 prompts (SPEED-Bench, SWE-rebench y BFCL) ejecutado en RTX 5080 con batch uno, contexto 32.768 y caché de prompt desactivada.

| Comparación | Velocidad relativa en peticiones generales | Rango en siete escenarios |
|---|---|---|
| Frente a control DFlash Q4_K_M (mismos datos) | 1,061× | 1,011–1,072× |
| Frente a IQ1_S de llama.cpp con matriz de importancia | 1,201× | 1,14–1,45× |
| Frente al borrador DFlash publicado | 1,058× (1,271× en tool calls nativos) | más rápido en todos los escenarios probados |

La tasa de aceptación iguala a la del control de 4 bits dentro de aproximadamente un punto en los siete escenarios. Con el objetivo Unsloth actual Q4_K_M (`00fe7986…`) sobre 40 prompts generales, el resultado fue 1,029× DFlash frente a 1,035× con el objetivo medido originalmente, con salidas idénticas byte a byte.

## Requisitos de hardware

- GPU NVIDIA con compute capability 8.0 o superior (RTX 30 series, A100 o posteriores); probado en RTX 5080. En GPUs anteriores no existe el kernel de tensor cores de un bit: la salida sigue siendo correcta pero el borrado ralentiza al objetivo.
- El archivo del borrador ocupa 279,4 MB; la VRAM total depende del objetivo Qwen3.5-4B Q4_K_M y de la ventana de contexto configurada (32.768 tokens en el ejemplo).
- No funciona en llama.cpp estándar, Ollama, LM Studio ni otras aplicaciones GGUF: requiere el runtime BitDraft v10 (rama `bitdraft-runtime-v10` o carpeta `runtime/` del repositorio), compilado para CUDA (probado con CUDA 13.1, `sm_120a`).
- Despliegue mediante `llama-server` del runtime modificado con `-md` apuntando al borrador, `--spec-type draft-dflash`, `-ngl 99 -ngld 99`, `-fa on` y `--jinja`.
- El ajuste `GGML_CUDA_DECODE_CONSISTENT=32` cuesta un 3–7 % de velocidad; sin él, las respuestas largas suelen diferir del objetivo solo tras un empate casi exacto de tokens (29 de 40 en una comprobación).
- Servicio concurrente (`-np` mayor que 1) no medido; los resultados corresponden a `-np 1`.
- Latencia y throughput absolutos no disponibles; solo se publican ratios relativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BitDraft W1_M (este) | 391.118.336 | no disponible (ejemplo a 32.768) | 1,061× frente a DFlash Q4_K_M; 1,201× frente a IQ1_S | Apache-2.0 | GGUF con runtime BitDraft v10 |
| DFlash Q4_K_M (z-lab/Qwen3.5-4B-DFlash) | no disponible | no disponible | referencia (1,0×) | Apache-2.0 | GGUF, 381 MB, runtime DFlash |
| IQ1_S con matriz de importancia (llama.cpp) | no disponible | no disponible | 0,83× frente a este modelo (1/1,201) | MIT (llama.cpp) | llama.cpp estándar |

## Limitaciones y advertencias

- No es un modelo independiente: solo genera borradores para Qwen3.5-4B Q4_K_M y no produce respuestas por sí mismo.
- Incompatible con llama.cpp estándar, Ollama, LM Studio y otras aplicaciones GGUF; requiere compilar el runtime BitDraft v10.
- En GPUs con compute capability inferior a 8.0 el borrado degrada el rendimiento en lugar de mejorarlo.
- Sin `GGML_CUDA_DECODE_CONSISTENT=32`, las salidas largas pueden divergir del objetivo solo tras tokens casi empatados; el autor señala que ninguna de las dos variantes es más correcta.
- El objetivo medido originalmente (build de Unsloth con SHA256 `3874209241…`) ya no está publicado; las cifras con el build actual difieren ligeramente (1,029× frente a 1,035×).
- No se han medido el servicio concurrente ni el comportamiento con caché de prompt activada.
- El nombre interno del GGUF es `Qwen3.5 4B DFlash`, heredado de la conversión, lo que puede confundir en herramientas de inspección.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del objetivo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al verificar el objetivo cada token, la calidad final es la del objetivo, no la del borrador.

## Enlaces

- Hugging Face: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF
- Modelo base: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.5-4B
- Objetivo Q4_K_M (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/main/Qwen3.5-4B-Q4_K_M.gguf
- Runtime BitDraft v10: https://github.com/philippesic/llama.cpp/tree/bitdraft-runtime-v10
- Commit base de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/792fcf4e7501972b595d3aeeb85153f9926f6aef
- Instrucciones del runtime: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF/blob/main/runtime/README.md
- Data card: https://huggingface.co/philippesic/Qwen3.5-4B-BitDraft-GGUF/blob/main/DATA_CARD.md
