# qwegnai/Edge0-145B-hq8g32-hq4g64

## Resumen

Edge0-145B-hq8g32-hq4g64 es un paquete de pesos cuantizados de forma nativa para el motor de inferencia Qwegn, derivado del modelo base Edge0/Edge0-145B-NVFP4. Lo publica el usuario qwegnai y no es un checkpoint convencional: emplea los contenedores propios QWP1 y QNGRAM v3, por lo que solo carga en Qwegn (v0.20.0 como minimo, v0.52.0 recomendado) y no es compatible con safetensors, GGUF ni MLX.

El modelo subyacente es un MoE hibrido de 48 capas que combina 12 capas de Query-Aware Sparse Attention (QSA) con 36 capas Gated-DeltaNet (GDN), 512 expertos (10 enrutados y 1 compartido activo), Hyper-Connections de 4 ramas, Per-Layer Embeddings de 4-gramas y una cabeza MTP, ademas de una torre de vision. El pack ocupa 83,13 GiB en disco (56,00 GiB de backbone y 27,13 GiB de tabla PLE) y esta pensado para ejecutarse integramente en memoria unificada de un Mac de 128 GB, con opcion de streaming desde NVMe.

Su relevancia radica en que demuestra una via de cuantizacion mixta (HQ8_G32 en el tronco denso, HQ4_G64 en los expertos MoE enrutados y VQ2_G32 en las tablas PLE) que permite sostener contextos de hasta 1M de tokens en hardware de consumo Apple Silicon, con prefill de miles de tokens por segundo y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 48 capas (12 QSA + 36 Gated-DeltaNet), 512 expertos (10 enrutados + 1 compartido), Hyper-Connections de 4 ramas, PLE de 4-gramas, cabeza MTP, torre de vision |
| Parametros totales | 145B (segun el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | 10 expertos enrutados + 1 compartido por token (no se indica el numero exacto de parametros activos) |
| Longitud de contexto | 262.144 tokens nativos en la model card; cualificado hasta 358.7K (3/3 needles) y 1.048.576 tokens (1M) en modo q4 con streaming y q8 con PLE en GPU |
| Tipos de cuantizacion | HQ8_G32 (tronco denso), HQ4_G64 (expertos MoE enrutados), VQ2_G32 (tablas PLE), BF16 (norms, routers, embeddings); KV cache en q4 o q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QWP1 + QNGRAM v3 (contenedores propios de Qwegn; no compatible con safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido de 48 capas que alterna mecanismos de atencion dispersa y de estado recurrente: 12 capas de Query-Aware Sparse Attention (QSA) y 36 capas Gated-DeltaNet (GDN). Cada capa MoE dispone de 512 expertos, de los cuales 10 se enrutan por token y 1 es compartido. Se anaden Hyper-Connections de 4 ramas, Per-Layer Embeddings basados en 4-gramas (PLE) y una cabeza de prediccion multi-token (MTP) que habilita la decodificacion especulativa. El modelo base incluye ademas una torre de vision.

El pack se obtiene a partir de Edge0/Edge0-145B-NVFP4 mediante una dequantizacion de bloques NVFP4 en dos niveles (f8_e4m3 + f32) y una cuantizacion Hadamard mixta: HQ8_G32 para el tronco denso, HQ4_G64 para los expertos enrutados y QNGRAM v3 VQ2_G32 para las tablas PLE (90 bytes por fila, 320.001.536 x 160 filas). No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional y de formato largo con contextos de hasta 1M de tokens.
- Razonamiento: 10/10 (100%) en Core-10 con 16.000 tokens de presupuesto.
- Generacion de codigo: 83/100 en Code-100, con 96% en HumanEval (48/50) y 70% en MBPP (35/50).
- Recuperacion en contexto largo: 3/3 needles al 100% en 23.7K, 187.6K y 358.7K tokens.
- Capacidades agénticas: 65/88 (73.9%) en la suite agentic de llmprobe; no se detalla soporte explicito de tool calling o function calling.
- Vision: el modelo base incluye torre de vision; el pack permite cargarla o dejarla sin mapear con `--[no-]load-vision`.
- Decodificacion especulativa mediante la cabeza MTP, con hasta 6,86 tokens por paso y 2,28x de aceleracion en casos predecibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentos extensos: con 1M de tokens de contexto cualificado y 3/3 needles de recuperacion, el modelo puede ingerir bases de codigo o expedientes completos sin troceado, manteniendo coherencia entre secciones distantes.
- Asistente de programacion local en Mac: los 83/100 en Code-100 y el 96% en HumanEval permiten usarlo como copiloto en un Mac de 128 GB sin depender de la nube, con prefill de 2.413 tok/s a 5.2K.
- Servidor de inferencia con batching concurrente: con B=4 alcanza 102,8 tok/s agregados y con B=8 100,7 tok/s agregados (233,3 tok/s de decodeSum), adecuado para equipos pequenos que comparten un unico Mac.
- Procesamiento de imagenes y documentos mixtos: la torre de vision del modelo base permite tareas multimodales; en modo de bajo consumo se puede desactivar con `--no-load-vision` para liberar memoria.
- Flujos agénticos de varios pasos: el 73,9% en la suite agentic y la decodificacion especulativa lo hacen util para automatizaciones con bucles de razonamiento, aunque conviene validar los fallos restantes.
- Evaluacion de cuantizacion y reproducibilidad: el pack garantiza salida greedy con SHA-256 identico entre las cuatro combinaciones de toggles de residencia, lo que lo hace apto para estudios comparativos de cuantizacion en Apple Silicon.
- Despliegue con memoria limitada: el modo `--stream-ngrams` reduce el consumo planificado a 58,20 GiB a 4K y 69,68 GiB a 1M, permitiendo ejecutar el modelo en Macs de 64-96 GB con NVMe rapido.

## Benchmarks y rendimiento

Medidos en Apple M5 Max (128 GB de memoria unificada, GPU de 40 nucleos, 585 GB/s) con Qwegn v0.52.0+, KV en q4 y temperatura 0.

| Metrica | Resultado |
|---|---|
| Prefill CLI (5.2K / 23.7K / 187.6K / 358.7K) | 2.413,0 / 2.295,0 / 1.732,4 / 1.611,8 tok/s |
| TTFT en frio / con cache de prefijo | 151 ms / 8 ms (620,1x, 10.570/10.570 cacheados) |
| Decodificacion estandar | 48,29 tok/s |
| Decodificacion especulativa (d=1 / d=3 / servidor) | 68,53 / 73,22 / 73,1 tok/s (142,3 tok/s en casos predecibles) |
| Batching concurrente (B=4 / B=8) | 102,8 / 100,7 tok/s agregados |
| Conformidad / Capacidad / Fidelidad / Agentic | 291/291 (100%) / 94,6% (35/37) / 100% (36/36) / 65/88 (73,9%) |
| Code-100 / Core-10 | 83/100 (HumanEval 96%, MBPP 70%) / 10/10 (100%) |
| Recuperacion 3-needle (23.7K / 187.6K / 358.7K) | 3/3 en los tres niveles |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible; las cifras anteriores son mediciones del propio motor Qwegn sobre tareas internas.

## Requisitos de hardware

- Memoria: 85,26 GiB planificados en modo residente con PLE en GPU y contexto de 4K; 58,20 GiB en modo streaming de PLE a 4K; 69,68 GiB a 1M con streaming; 102,95 GiB a 1M con PLE en GPU (q8).
- Hardware objetivo: Mac de 128 GB de memoria unificada (probado en Apple M5 Max, Mac17,6). El pack esta etiquetado como apple-silicon y metal; no se indica soporte para CUDA.
- GPU de consumo: no aplica en el sentido habitual; requiere Apple Silicon con memoria unificada suficiente. No hay datos de ejecucion en RTX 4090, A100 o H100.
- Despliegue: exclusivamente mediante el motor Qwegn (`qwg pull`, `qwg serve`), version minima v0.20.0 y recomendada v0.52.0. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.611,8 a 2.413,0 tok/s segun contexto; decodificacion de 48,29 tok/s estandar y hasta 142,3 tok/s con especulacion; TTFT en caliente de 8 ms con cache de prefijo.
- Almacenamiento: 83,13 GiB en disco (56,00 GiB de `model.qwp` y 27,13 GiB de `assets/ngram.bin`); se recomienda NVMe rapido para el modo streaming.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE de ~145B con cuantizacion nativa para Apple Silicon), y las metricas publicadas corresponden a suites internas de Qwegn que no son directamente comparables con benchmarks estandar de otros modelos.

## Limitaciones y advertencias

- Compatibilidad restringida: solo carga en Qwegn v0.20.0 o superior; no es un checkpoint safetensors, GGUF ni MLX, lo que impide usarlo con el ecosistema habitual de inferencia.
- Hardware restringido: disenado y probado para Apple Silicon con Metal; no hay evidencia de funcionamiento en GPU NVIDIA o AMD.
- Idiomas: no se especifica la cobertura linguistica, por lo que no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el 73,9% en tareas agenticas sugiere que aproximadamente uno de cada cuatro casos falla y requiere validacion en produccion.
- Sesgos: no hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.
- Contexto: los 1M de tokens estan cualificados en modo q4 con streaming y q8 con PLE en GPU, pero la model card nativa declara 262.144 tokens; el rendimiento cae de 2.413 a 1.611,8 tok/s de prefill entre 5.2K y 358.7K.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Edge0/Edge0-145B-NVFP4 no incluye informacion sobre sus propios terminos en la documentacion disponible; conviene verificar la cadena de licencias antes de un despliegue comercial.
- Memoria: el modo residente exige 85,26 GiB planificados a 4K y 102,95 GiB a 1M, lo que deja poco margen en un Mac de 128 GB si se ejecutan otras cargas.
- Madurez: el repositorio tiene 82 descargas y 0 likes, y la version del motor recomendada es reciente; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Edge0-145B-hq8g32-hq4g64
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Motor Qwegn: https://github.com/qwegnai/qwegn
