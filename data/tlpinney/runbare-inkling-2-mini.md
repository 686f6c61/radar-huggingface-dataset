# tlpinney/runbare-inkling-2-mini

## Resumen

runbare-inkling-2-mini es un empaquetado del modelo base thinkingmachines/Inkling-2-Mini (26.4B parámetros totales, 3.4B activos únicos, arquitectura MoE con 128 expertos y top-8) en formato de imagen binaria "bare-metal" para el motor de inferencia runbare (herramientas `bare` y `bared`), desarrollado por el usuario tlpinney. No se trata de un modelo nuevo, sino de una distribución optimizada del modelo de Thinking Machines Lab con pesos cuantizados en un único fichero alineado a páginas de 16 KB, sin formato GGUF, diseñado específicamente para ejecutarse en Macs con Apple Silicon de 16 GB de RAM sin caídas por falta de memoria.

La propuesta de valor es el rendimiento en hardware de consumo y en GPUs de gama baja: según la model card, alcanza 30.41 tok/s de decodificación en un Apple M4 de 16 GiB y 60.80 tok/s en una NVIDIA L4 de 24 GiB, con tiempos de arranque de 2.6 s (HTTP listo) y 6 s respectivamente, superando a llama.cpp en varias métricas del suite comparativo publicado. El empaquetado incluye cuantizaciones mixtas (Q4M3 para atención, embeddings y LM-head; Q2M3/Q3M3 para los expertos MoE; FP16 sin pérdida para los controladores de bucle) y pesos de un drafter MTP (DSpark) para decodificación especulativa.

Es relevante ahora porque demuestra que un MoE de 26.4B puede servirse en 8.94 GiB de disco y menos de 10 GiB de VRAM con latencia aceptable, abriendo la puerta a despliegues locales en portátiles y estaciones de trabajo modestas. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el ecosistema runbare es joven y con muy poca tracción (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con bucle iterativo: 26.4B totales, 3.4B activos únicos, 48 pasadas de bucle, 128 expertos con top-8 |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B únicos (top-8 de 128 expertos) |
| Longitud de contexto | no disponible (los benchmarks cubren prefill de 512 y 2048 tokens, pero no se especifica la ventana máxima) |
| Tipos de cuantizacion | Q4M3 (atención, embeddings, LM-head), Q2M3/Q3M3 (expertos MoE), FP16 sin pérdida (controladores de bucle), Q4M3 para el drafter DSpark MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario zero-copy `MAP_SHARED` de 8.944 GiB (arena alineada a 16 KB), sin GGUF; cache `INK2M3V1` para CUDA |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 128 expertos y enrutamiento top-8, combinada con un mecanismo de bucle ("looped passes") de 48 iteraciones que reutiliza los mismos parámetros en pasadas sucesivas, lo que explica la diferencia entre 26.4B parámetros totales y 3.4B activos únicos. El empaquetado de runbare conserva los controladores de bucle en FP16 para no degradar la dinámica iterativa, mientras que el resto de pesos se cuantiza de forma agresiva (Q4M3 en las partes densas y Q2M3/Q3M3 en los expertos), logrando un fichero de 8.944 GiB que cabe en Macs de 16 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF, DPO u otras etapas de alineamiento; la model card del empaquetado no los detalla. La innovación técnica destacable está en el runtime: prefill con `simdgroup_matrix<half, 8, 8>` y tiles de stride 72 sin conflictos de banco en Metal, binning CSR paralelo de 128 hilos para los top-8 expertos, FlashSDPA por tiles con BQ=8 y BKV=32, y en CUDA un grafo de decodificación de 48 capas, prefill denso con FP8 e4m3 vía cublasLt (242 TFLOPS), MoE agrupado por expertos con WMMA 16×16×16, caché KV por cabeza en Q8_0 y FlashDecoding con GQA-3 y Split-K4. También incluye decodificación especulativa mediante el drafter DSpark MTP (K=1 y K=2).

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Inkling-2-Mini.
- Capacidad de bucle iterativo (48 pasadas) que el runtime explota para razonamiento multi-paso.
- Decodificación especulativa con drafter MTP DSpark (K=1 y K=2) para acelerar la generación.
- Servicio compatible con OpenAI (`/v1/chat/completions`) a través del daemon `bared`, con auto-arranque scale-to-zero.
- Ejecución en Apple Silicon (Metal) y en GPUs NVIDIA (CUDA, probado en L4 sm_89).
- Soporte de prefill largo (hasta 2048 tokens en los benchmarks) y decodificación por lotes B≤128 en prefill.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente local en portátil de 16 GB: el modelo cabe en 8.94 GiB de disco y menos de 10 GiB de RAM/VRAM, por lo que un MacBook o Mac mini M4 de 16 GB puede servir un chat compatible con OpenAI sin OOM, con 30 tok/s de decodificación.
- Prototipado de agentes con razonamiento multi-paso: las 48 pasadas de bucle del MoE permiten cadenas de razonamiento internas; se usaría a través del endpoint `/v1/chat/completions` con temperature=0.0 para reproducibilidad.
- Backend de bajo coste en GPU de gama baja: en una NVIDIA L4 de 24 GiB ofrece 60.80 tok/s de decodificación y 1,099.5 tok/s de prefill a 512 tokens con solo 9.68 GiB de VRAM, adecuado para servir a varios usuarios en una sola tarjeta.
- Generación de código asistida en CLI: la model card reporta 62.13 tok/s en un escenario "Code CLI" de 256 tokens, lo que lo hace viable para autocompletado y generación de fragmentos en herramientas de terminal.
- Evaluación comparativa de runtimes de inferencia: sirve como banco de pruebas reproducible para medir runbare frente a llama.cpp y oMLX en el mismo hardware, gracias a su suite de benchmarks publicada.
- Despliegue en entornos con restricciones de memoria: al no usar GGUF y emplear una arena `MAP_SHARED` zero-copy, encaja en contenedores o máquinas con poca RAM donde otras pilas (MTPLX, oMLX) superan el límite de 16 GB.
- Investigación sobre decodificación especulativa: el drafter DSpark MTP incluido permite experimentar con K=1 y K=2 y medir el trade-off entre velocidad y tasa de aceptación (tau=2.52, 77.2% en la prueba de código).

## Benchmarks y rendimiento

Resultados publicados en la model card (suite OpenAI HTTP, temperature=0.0):

| Motor (Inkling-2-Mini) | Disco/RAM | Arranque | TTFT corto | c1_decode (tok/s) | prefill_512 (tok/s) | prefill_2048 (tok/s) | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| runbare Q2M3 + MMA/FlashSDPA (M4 16 GB) | 8.94 GiB | 2.6 s (~30 ms boot) | 289.4 ms | 30.41 | 199.6 | 172.6 | 0 OOM |
| runbare Q2M3 + DSpark K=1 (M4 16 GB) | 8.94 GiB | 2.6 s | 281.2 ms | 26.83 | 141.4 | 134.0 | 0 OOM |
| oMLX 0.8.4 oQ2.5e-mtp (M4 16 GB) | 10.77 GiB | 2.7 s | 624.2 ms | 25.02 | OOM | OOM | OOM en prefill 512 |
| llama.cpp 1.1.0 UD-Q2_K_XL (M4 16 GB) | 8.51 GiB | 13.8 s | 341.3 ms | 20.81 | 121.9 | 105.4 | OK |
| llama.cpp 1.1.0 + dspark-Q8_0 (M4 16 GB) | 8.99 GiB | 3.6 s | 570.2 ms | 6.45 | 60.2 | 52.9 | 3.2× más lento |
| MTPLX 2.13.3 (M4 16 GB) | ≥16.0 GiB | — | — | — | — | — | Excede 16 GB |

| Motor (NVIDIA L4 24 GiB) | Arranque | VRAM pico | TTFT corto | c1_decode (512 tok) | Code CLI (256 tok) | prefill_512 (tok/s) | prefill_2048 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| runbare CUDA v4 K=0 | ~6 s (2.8 s carga) | 9.68 GiB | 101.8 ms | 60.80 | 62.13 | 1,099.5 | 898.4 |
| runbare CUDA v4 DSpark K=2 | ~6 s | 9.90 GiB | 111.7 ms | 47.76 | 64.73 (tau=2.52, 77.2%) | 776.1 | 676.8 |
| llama.cpp b12931 CUDA 12.8 UD-Q2_K_XL | 32 s | 9.09 GiB | 186.4 ms | 51.73 | — | 880.1 | 1,000.1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8.94 GiB en disco; 9.68 GiB de VRAM pico en CUDA (L4) y menos de 16 GiB de RAM unificada en Apple Silicon, con 0 OOM a 512 y 2048 tokens de prefill en un M4 de 16 GB.
- GPU recomendadas: NVIDIA L4 (24 GiB, sm_89) validada; Apple Silicon M4 (16 GB) validada. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Macs de 16 GB y en GPUs con al menos ~10 GiB de VRAM; no se especifican modelos concretos de RTX.
- Opciones de despliegue: runbare (`bare` / `bared`) con proxy compatible con OpenAI en `http://127.0.0.1:8080`; también se compara con llama.cpp y oMLX, aunque este empaquetado no es GGUF y no se carga directamente en esos motores.
- Latencia y throughput: TTFT de 289.4 ms (M4) y 101.8 ms (L4); decodificación de 30.41 tok/s (M4) y 60.80 tok/s (L4); prefill de 199.6/172.6 tok/s (M4, 512/2048) y 1,099.5/898.4 tok/s (L4, 512/2048).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| runbare-inkling-2-mini | 26.4B totales / 3.4B activos | no disponible | 30.41 tok/s (M4 16 GB), 60.80 tok/s (L4) | Apache 2.0 | Hugging Face (repo de 9.6 GB) |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B totales / 3.4B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| llama.cpp 1.1.0 con UD-Q2_K_XL | 26.4B (mismo base) | no disponible | 20.81 tok/s (M4), 51.73 tok/s (L4) | Apache 2.0 (del base) | llama.cpp |
| oMLX 0.8.4 oQ2.5e-mtp | 26.4B (mismo base) | no disponible | 25.02 tok/s (M4), OOM en prefill 512 | Apache 2.0 (del base) | oMLX |

La comparativa se limita a distintos runtimes sobre el mismo modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- Proyecto con muy poca adopción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Ecosistema propietario: el formato no es GGUF y requiere el runtime runbare; no se puede cargar en llama.cpp, Ollama, vLLM o TGI directamente.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Longitud máxima de contexto no especificada; los benchmarks solo cubren hasta 2048 tokens de prefill.
- Riesgo de alucinación inherente al modelo base, no evaluado en la model card.
- Sesgos del modelo base no documentados.
- Cuantización agresiva (Q2M3 en expertos) que puede degradar la calidad frente a los pesos originales en FP16/BF16; no se publican evaluaciones de calidad tras la cuantización.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar la licencia del runtime runbare por separado.
- Los benchmarks están autopublicados por el autor y no han sido replicados de forma independiente.
- El tamaño del repo (9.6 GB) incluye el binario empaquetado; no hay garantía de compatibilidad futura con versiones del runtime.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tlpinney/runbare-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del runtime runbare: https://github.com/tlpinney/runbare
- Script de instalación: https://raw.githubusercontent.com/tlpinney/runbare/main/site/install.sh
