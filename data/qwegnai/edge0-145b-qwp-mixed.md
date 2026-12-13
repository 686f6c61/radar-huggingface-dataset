# qwegnai/Edge0-145B-QWP-Mixed

## Resumen

Edge0-145B-QWP-Mixed es un pack de pesos cuantizados del modelo Edge0-145B-NVFP4, publicado por el usuario qwegnai para su uso exclusivo con el motor de inferencia Qwegn (v0.20.0 o superior, recomendado v0.52.0+). No se trata de un checkpoint en safetensors, GGUF ni MLX: emplea los contenedores propietarios QWP1 y QNGRAM v3 del motor Qwegn, por lo que solo carga en dicho runtime. El pack esta pensado para ejecucion en Apple Silicon (Metal), con un enfoque claro en memoria unificada y contextos largos.

El modelo base es un transformer hibrido MoE de 48 capas que combina 12 capas de Query-Aware Sparse Attention (QSA) con 36 capas Gated-DeltaNet (GDN), 512 expertos (10 enrutados + 1 compartido activos), Hyper-Connections de 4 ramas, embeddings por capa (PLE) de 4-gramas, una cabeza MTP y una torre de vision. El pack mezcla cuantizacion Hadamard (HQ8_G32 en el tronco denso y HQ4_G64 en los expertos MoE enrutados) con tablas PLE VQ2_G32, sumando 83,13 GiB en disco.

Su relevancia radica en la ingenieria de despliegue: consigue mantener residente un modelo de gran tamano en un Mac de 128 GB de memoria unificada, con modos de streaming desde NVMe que reducen el footprint a 58,20 GiB a 4K, y con cualificacion de contexto que supera la tarjeta nativa de 262.144 tokens hasta 1.048.576 tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 48 capas (12 QSA + 36 GDN), 512 expertos (10 enrutados + 1 compartido activos), Hyper-Connections de 4 ramas, PLE de 4-gramas, cabeza MTP, torre de vision |
| Parametros totales | no disponible (el modelo base se denomina 145B; no se confirma el recuento exacto) |
| Parametros activos | no disponible (10 expertos enrutados + 1 compartido de 512; no se indica el numero exacto de parametros activos) |
| Longitud de contexto | 262.144 tokens nativos; cualificado hasta 358.7K (3/3 needles) y 1.048.576 tokens (1M) en modos q4 stream y q8 GPU PLE |
| Tipos de cuantizacion | HQ8_G32 (tronco denso), HQ4_G64 (expertos MoE enrutados), BF16 (norms, routers, embeddings), VQ2_G32 (tablas PLE); KV cache q4 y q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (model.qwp) + QNGRAM v3 (assets/ngram.bin); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un hibrido MoE de 48 capas: 12 capas de Query-Aware Sparse Attention (QSA) y 36 capas Gated-DeltaNet (GDN), con 512 expertos de los cuales 10 enrutados mas 1 compartido estan activos por token. Incorpora Hyper-Connections de 4 ramas, embeddings por capa (PLE) basados en 4-gramas, una cabeza MTP (multi-token prediction) y una torre de vision. El pack cuantiza el tronco denso en HQ8_G32 y los expertos MoE enrutados en HQ4_G64, manteniendo normas, routers y embeddings en BF16, y anade tablas PLE QNGRAM v3 VQ2_G32 de 320.001.536 filas x 160 (90 bytes por fila, 27,13 GiB).

El proceso de empaquetado parte de Edge0/Edge0-145B-NVFP4 mediante una desquantizacion de bloques NVFP4 en dos niveles (f8_e4m3 + f32) y posterior cuantizacion Hadamard mixta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es el propio formato de empaquetado y el motor Qwegn: decodificacion especulativa (hasta 73,22 tok/s con d=3 y 142,3 tok/s en modo predecible), atencion dispersa QSA, PLE de 4-gramas con gather de 64 bits para tablas de mas de 16 GiB, y ejecucion con cero asignaciones de heap y de buffers Metal en estado estacionario.

## Capacidades

- Generacion de texto conversacional y de largo contexto (hasta 1M de tokens cualificados).
- Razonamiento: 10/10 en Core-10 a 16.000 tokens segun la model card.
- Codigo: 83/100 en Code-100 (96% HumanEval, 70% MBPP).
- Vision: incluye torre de vision; el pack permite cargarla o no con `--load-vision` / `--no-load-vision`, con salida identica en modo greedy en ambos casos.
- Recuperacion de informacion en contexto largo: passkey de 3 needles al 100% a 23.7K, 187.6K y 358.7K.
- Decodificacion especulativa y modo predecible (6,86 tok/step, 2,28x).
- Batching concurrente (B=4 y B=8) con agregacion de hasta 233,3 tok/s decodeSum.
- Agentica: 65/88 (73,9%) en pruebas agenticas de llmprobe.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Procesamiento de documentos extensos en local: con contexto cualificado de hasta 1M de tokens y 3/3 needles a 358.7K, el modelo puede resumir o extraer informacion de contratos, expedientes o codebases completos en un unico Mac de 128 GB, sin enviar datos a la nube.
- Asistente de codigo en estacion de trabajo Apple Silicon: los 83/100 en Code-100 y el 96% en HumanEval permiten autocompletado y generacion de funciones integradas en el flujo de desarrollo, con decodificacion especulativa a 73 tok/s.
- Analisis de imagenes y documentos escaneados: la torre de vision permite procesar capturas, diagramas o PDFs renderizados junto con texto, manteniendo el modelo residente en memoria unificada.
- Agente multi-paso con recuperacion: el 73,9% en pruebas agenticas y el soporte de contexto largo lo hacen adecuado para pipelines que encadenan busqueda, lectura y sintesis sobre corpus grandes.
- Servicio de inferencia por lotes en un solo equipo: el batching concurrente (B=8, 233,3 tok/s decodeSum) permite atender varias sesiones simultaneas en un Mac de gama alta para equipos pequenos.
- Prototipado e investigacion de cuantizacion: el pack y el motor Qwegn sirven para estudiar el impacto de HQ8/HQ4/VQ2 en fidelidad (100% en 36/36 pruebas de fidelidad) y determinismo (SHA-256 exacto) sobre hardware consumer.
- Evaluacion de contextos ultra-largos: con `--stream-ngrams` y 69,68 GiB planificados a 1M, se pueden ejecutar pruebas de recuperacion a escala millon de tokens en un unico nodo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Apple M5 Max (128 GB, GPU Apple10 NAX de 40 nucleos, 585 GB/s), con `--kv-mode q4 --temperature 0`:

| Metrica | Resultado |
|---|---|
| Prefill CLI 5.2K / 23.7K / 187.6K / 358.7K | 2.413,0 / 2.295,0 / 1.732,4 / 1.611,8 tok/s |
| TTFT frio / caliente (prefix cache) | 151 ms / 8 ms (620,1x) |
| Decodificacion estandar (d=0) | 48,29 tok/s |
| Decodificacion especulativa d=1 / d=3 | 68,53 / 73,22 tok/s (142,3 tok/s en modo predecible) |
| Batching B=4 / B=8 | 102,8 agg / 118,6 decodeSum; 100,7 agg / 233,3 decodeSum |
| Conformidad / Capacidad / Fidelidad / Agentica | 291/291 (100%) / 94,6% (35/37) / 100% (36/36) / 65/88 (73,9%) |
| Code-100 / Core-10 | 83/100 (96% HumanEval, 70% MBPP) / 10/10 (100%) |
| Passkey 3 needles a 23.7K / 187.6K / 358.7K | 3/3 en las tres profundidades |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 85,26 GiB planificados a 4K con PLE en GPU (residente completo); 58,20 GiB a 4K con `--stream-ngrams`; 69,68 GiB a 1M con streaming; 102,95 GiB a 1M con PLE en GPU q8.
- Hardware validado: Apple M5 Max (Mac17,6) con 128 GB de memoria unificada y GPU Apple10 NAX de 40 nucleos; el pack esta etiquetado para apple-silicon y metal.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el pack solo carga en el motor Qwegn y esta orientado a Metal.
- Cabe en GPU consumer: si, en Mac con 128 GB de memoria unificada; no se documenta soporte para GPUs consumer discretas.
- Opciones de despliegue: exclusivamente Qwegn (`qwg pull`, `qwg serve`), version minima v0.20.0, recomendada v0.52.0+. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.611,8 a 2.413,0 tok/s segun contexto; decodificacion de 48,29 tok/s estandar y hasta 73,22 tok/s especulativa; TTFT caliente de 8 ms con prefix cache.
- Almacenamiento: 83,13 GiB en disco (56,00 GiB model.qwp + 27,13 GiB assets/ngram.bin).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La comparacion solo puede establecerse a nivel de formato y despliegue:

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Edge0-145B-QWP-Mixed | no disponible (base 145B) | 262.144 nativo; 1M cualificado | Apache 2.0 | QWP1 + QNGRAM v3, solo Qwegn |
| Edge0-145B-NVFP4 (base) | no disponible | no disponible | no disponible | NVFP4 |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia total del motor Qwegn: el pack no es safetensors, GGUF ni MLX y no carga en otros runtimes, lo que limita la portabilidad y la integracion con ecosistemas estandar.
- Requiere hardware Apple Silicon con Metal; no hay soporte documentado para GPUs NVIDIA o AMD.
- El footprint de memoria es elevado: 85,26 GiB residentes a 4K y 102,95 GiB a 1M con PLE en GPU, lo que exige un Mac de 128 GB.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Soporte de tool calling no confirmado en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion; el 73,9% en pruebas agenticas indica margen de error en tareas multi-paso.
- La cualificacion a 1M de tokens supera la tarjeta nativa de 262.144; el rendimiento a esa longitud depende del modo de streaming y del hardware.
- El modelo base es NVFP4 y este pack aplica una recuantizacion adicional (HQ8/HQ4/VQ2), por lo que puede haber perdida de fidelidad respecto al original, aunque la model card reporta 36/36 en pruebas de fidelidad.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor Qwegn debe verificarse para despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Edge0-145B-QWP-Mixed
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Motor Qwegn: https://github.com/qwegnai/qwegn
