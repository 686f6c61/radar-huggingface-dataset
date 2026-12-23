# Xylolabs/Qwen2.5-7B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen2.5-7B-Instruct, desarrollado por Xylolabs. Su proposito es ofrecer versiones comprimidas del modelo base de 7.615.616.512 parametros para su ejecucion en llama.cpp y otros motores compatibles con GGUF, cubriendo un rango amplio de cuantizaciones desde IQ1_S (1.904 GB) hasta Q8_0 (8.082 GB).

El modelo base Qwen2.5-7B-Instruct es un transformer denso de la familia Qwen2.5, orientado a generacion de texto conversacional e instrucciones. Esta version cuantizada mantiene la licencia Apache 2.0 del original y anade metadatos y calibracion imatrix para preservar la fidelidad respecto al modelo en BF16/F16.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 7B con contexto de hasta 32K en GPUs consumer de 8 GB o en Apple Silicon, con datos de divergencia KL y acuerdo top-1 publicados para cada nivel de cuantizacion, lo que facilita elegir el compromiso entre tamano y precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | hasta 32K segun la model card |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen2.5 con 7.615.616.512 parametros. La model card de esta publicacion no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original Qwen/Qwen2.5-7B-Instruct y no se reproducen en la informacion disponible.

La innovacion tecnica de esta publicacion es la calibracion con imatrix de las cuantizaciones GGUF, que permite generar niveles agresivos (IQ1_S a IQ2_XXS) con divergencia KL y acuerdo top-1 medidos frente a la referencia BF16/F16. La model card reporta evaluaciones sobre WikiText-2 (80 chunks) y un conjunto held-out de 40 chunks, con `-ngl 99 -c 512`.

## Capacidades

- Generacion de texto conversacional e instrucciones en el modelo base Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas heredados del modelo base (no se detallan en esta model card).
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta publicacion).
- Capacidades multilingues limitadas en metadatos a en y ko.
- Ejecucion en llama.cpp mediante `llama-cli -m Qwen2.5-7B-Instruct-Q4_K_M.gguf --jinja -ngl 99`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se mencionan modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue local en GPU consumer de 8 GB: usar Q4_K_M (4.683 GB) permite cargar el modelo completo con contexto extendido en tarjetas como RTX 3060 Ti, RTX 4060 o superiores, manteniendo un 93,04% de acuerdo top-1 en WikiText-2.
- Ejecucion en Apple Silicon: la model card indica compatibilidad con Macs de Apple Silicon hasta 32K de contexto usando Q4_K_M, adecuado para asistentes locales en portatiles con memoria unificada.
- Servidores con VRAM muy limitada: las cuantizaciones IQ2_M (2.777 GB) o IQ3_M (3.572 GB) permiten ejecutar el modelo en equipos de gama baja, asumiendo una caida de precision documentada (76,75% y 85,94% de top-1 en WikiText-2 respectivamente).
- Integracion en pipelines de llama.cpp: el formato GGUF y los comandos de la model card permiten incorporar el modelo en aplicaciones CLI o servidores locales sin dependencias de Python pesadas.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 por tamano permiten seleccionar el nivel de cuantizacion optimo para un presupuesto de memoria concreto.
- Prototipado de asistentes conversacionales en ingles y coreano: los metadatos del Hub declaran soporte para en y ko, adecuado para pruebas de chat multilingue en esos idiomas.
- Inferencia en entornos con restricciones de disco: el repo ocupa 68,6 GB en total, pero cada archivo GGUF individual se puede descargar por separado (desde 1.904 GB en IQ1_S), facilitando el despliegue en contenedores o dispositivos con almacenamiento reducido.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto a BF16/F16 (divergencia KL y acuerdo top-1) sobre WikiText-2 y un conjunto held-out:

| Quant | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8.082 GB | 0.0018 | 97.62% | 0.0016 | 98.01% |
| Q6_K | 6.245 GB | 0.0044 | 96.50% | 0.0038 | 96.72% |
| Q5_K_M | 5.436 GB | 0.0091 | 95.16% | 0.0070 | 95.86% |
| Q4_K_M | 4.683 GB | 0.0218 | 93.04% | 0.0148 | 93.97% |
| Q4_K_S | 4.449 GB | 0.0293 | 92.03% | 0.0232 | 92.96% |
| IQ4_NL | 4.438 GB | 0.0333 | 91.61% | 0.0274 | 92.38% |
| IQ4_XS | 4.212 GB | 0.0346 | 91.69% | 0.0283 | 92.49% |
| Q3_K_M | 3.800 GB | 0.0832 | 87.35% | 0.0656 | 88.86% |
| IQ3_M | 3.572 GB | 0.1037 | 85.94% | 0.0827 | 87.65% |
| IQ3_S | 3.499 GB | 0.1068 | 85.75% | 0.0831 | 87.89% |
| IQ3_XXS | 3.115 GB | 0.1675 | 81.77% | 0.1386 | 83.40% |
| Q2_K | 3.013 GB | 0.2576 | 77.00% | 0.2320 | 78.42% |
| IQ2_M | 2.777 GB | 0.2916 | 76.75% | 0.2671 | 77.33% |
| IQ2_S | 2.596 GB | 0.3856 | 73.42% | 0.3560 | 74.67% |
| IQ2_XS | 2.469 GB | 0.4345 | 72.45% | 0.4222 | 72.04% |
| IQ2_XXS | 2.273 GB | 0.7028 | 65.43% | 0.7106 | 64.78% |
| IQ1_M | 2.042 GB | 1.0481 | 56.58% | 1.1805 | 53.89% |
| IQ1_S | 1.904 GB | 1.5850 | 48.30% | 1.7358 | 43.77% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: entre 1.9 GB (IQ1_S) y 8.1 GB (Q8_0) solo para pesos; hay que anadir el overhead de contexto KV cache, que crece con la longitud de contexto (hasta 32K).
- GPU recomendadas: la model card indica que Q4_K_M (4.7 GB) cabe en GPUs de 8 GB o superiores y en Apple Silicon. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en consumer GPU: si, al menos desde GPUs de 8 GB con Q4_K_M; cuantizaciones IQ2/IQ3 permiten bajar a equipos con menos VRAM.
- Opciones de despliegue: llama.cpp (comando documentado con `--jinja -ngl 99`), y por el formato GGUF, otros motores compatibles como Ollama o servidores GGUF; la model card solo documenta llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-GGUF | 7.615.616.512 | hasta 32K | GGUF | Apache 2.0 | Hugging Face (15.453 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7.615.616.512 | no disponible en esta ficha | safetensors (modelo base) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct | 7.615.616.512 | no disponible | GGUF | Apache 2.0 | no disponible en la informacion |

La comparativa se limita al modelo base y a la propia publicacion; no se dispone de datos de otros repositorios GGUF rivales en la informacion proporcionada, aunque la model card menciona un archivo BENCHMARKS.md con "full rival comparisons" no incluido en los datos.

## Limitaciones y advertencias

- Las cuantizaciones agresivas (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la fidelidad: IQ1_S cae a 48,30% de acuerdo top-1 en WikiText-2 y 43,77% en held-out.
- La model card solo declara idiomas en y ko en los metadatos; no se garantiza un rendimiento multilingue amplio mas alla de lo que herede el modelo base.
- El modelo base puede presentar sesgos y alucinaciones propios de los LLM; esta publicacion no documenta mitigaciones adicionales.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de la licencia del modelo base Qwen/Qwen2.5-7B-Instruct.
- El repositorio completo ocupa 68,6 GB; descargar todos los archivos puede ser costoso en almacenamiento.
- No se proporcionan datos de latencia, throughput ni benchmarks de tareas en esta publicacion; las metricas publicadas son solo de fidelidad frente a BF16/F16.
- La fecha de creacion (2026-11-14) y actualizacion (2026-12-22) son posteriores a la fecha actual conocida; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/accuracy-by-size.csv
