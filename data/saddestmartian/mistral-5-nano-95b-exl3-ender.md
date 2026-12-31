# saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER

## Resumen

Mistral-5-Nano-95B-EXL3-ENDER es un paquete de runtime `.jane` para Phylotic, un motor de inferencia desarrollado por saddestmartian, que empaqueta los pesos cuantizados en EXL3 a 2,12 bpw del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (una variante sin censura de un MoE latente de 95B parámetros totales y 7B activos). El repositorio no contiene pesos en formatos convencionales como safetensors o GGUF, sino ficheros `.jane` propietarios junto con un drafter especulativo Tree-DFlash2 y el tokenizador.

El objetivo del paquete es ofrecer una pila completa llave en mano para ejecutar el modelo en una única GPU Blackwell `sm_120a` (RTX 5090 de 32 GB), con los pesos 100 % residentes en VRAM (25,26 GiB), decodificación especulativa exacta, checkpoints de prefijo en VRAM con coste O(1) y soporte de contexto de hasta 1M tokens mediante cuantización K4V4. Es relevante para desarrolladores que necesitan desplegar un MoE de ~95B en hardware de consumo con latencias y throughput medidos sobre esa configuración concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent-MoE (512E, 32 GDP / 8 Sparse MQA) |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1M tokens (K4V4); 512K en K8V8 |
| Tipos de cuantizacion | EXL3 mul1 2,12 bpw (pesos objetivo); NVFP4 (drafter) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | `.jane` (JANEv001, alineación de 256 bytes); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de tipo Latent-MoE con 512 expertos, 32 GDP y 8 cabezas Sparse MQA, con 95B parámetros totales y 7B activos por token. Los pesos se han cuantizado a EXL3 `mul1` en 2,12 bpw (25,26 GiB), una cuantización de bajo bit diseñada para que el modelo completo quepa en la VRAM de una RTX 5090. La derivación pasa por `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` y `Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw`, de modo que el modelo está ajustado para eliminar rechazos (uncensored).

La innovación técnica principal no está en el entrenamiento del modelo base, sobre el que la ficha no aporta datos de tokens ni composición del dataset, sino en el stack de inferencia que lo acompaña: un drafter especulativo Tree-DFlash2 B=8 de 5 capas en NVFP4 afinado on-policy con TVD=0, aceleración SAM K=63 para edición de código, checkpoints de prefijo en VRAM con coste O(1) para contextos de 256K–1M, y batching continuo con estado recurrente FP16 aislado por lote (24/64 slots residentes por defecto).

## Capacidades

- Generación de texto con contexto largo, verificado con pruebas de aguja en 512K (K8V8) y 1M (K4V4), incluyendo needles batched de 1K a 1M.
- Razonamiento y conocimiento general: MMLU-Pro 76,2 % y GPQA 85,0 % en el ledger de 154 ítems.
- Generación y edición de código: LiveCodeBench v6 91,7 % y aceleración específica de edición de código con SAM K=63.
- Seguimiento de instrucciones: IFEval 96,7 %.
- Modo sin censura (uncensored): el ajuste elimina rechazos, orientado a casos de uso sin filtros de contenido.
- Decodificación especulativa exacta (TVD=0) mediante el drafter Tree-DFlash2 incluido.
- Soporte de contexto de 1M tokens con cuantización K4V4 y checkpoints de prefijo reutilizables.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente con contexto largo: el modelo mantiene conversaciones multi-turno de hasta 1M tokens con checkpoints de prefijo O(1), lo que permite reanudar hilos largos sin recalcular el prompt (TTFT en caliente de 13,76–23,53 ms en 4K–64K y 228,5 ms en 1M).
- Asistente de edición de código en IDE: la aceleración SAM K=63 (hasta 2.565 t/s en ediciones de 2 cambios) y el rendimiento de LiveCodeBench v6 (91,7 %) lo hacen adecuado para aplicar parches y refactors en bucles interactivos.
- Generación de código en pipelines de CI/CD: con 2.846,6 t/s en régimen estable a concurrencia 16 y batching continuo, puede servir revisiones de código y generación de tests en lote sobre una sola GPU.
- Búsqueda y resumen sobre documentos extensos: la ventana de 1M tokens con K4V4 y las pruebas de aguja 8/8 permiten indexar y consultar corpus grandes sin recuperación externa.
- Servidor de inferencia multi-cliente en hardware de consumo: 24/64 slots residentes y 2.530,7 t/s end-to-end a concurrencia 32 con 146,2 ms de TTFT encajan en un despliegue self-hosted sobre una RTX 5090.
- Investigación en seguridad y alineamiento: al ser una variante sin censura, sirve para estudiar comportamientos sin rechazos y comparar contra la versión alineada del modelo base.
- Evaluación de cuantización de bajo bit: el paquete permite medir el impacto de EXL3 a 2,12 bpw frente a otras cuantizaciones del mismo MoE con el ledger de calidad incluido (87,7 % global).

## Benchmarks y rendimiento

Rendimiento medido en 1× RTX 5090 32 GB (`sm_120a`, Phylotic v3.3):

| Metrica | Valor |
|---|---|
| Decodificación especulativa exacta (c=1, TVD=0) | 667,0 t/s medio / 745,1 t/s pico |
| Decodificación plana (T=1) | 444,6–450,0 t/s |
| Agentic 1K–1M | 640,9 / 840,7 t/s (64K K8V8); 495,5 t/s (256K); 474,1 / 540,5 t/s (512K); 390,8 / 417,8 t/s (1M) |
| SAM K=63 (2 ediciones) | 1.532,3 t/s, hasta 2.565 t/s |
| Prefill en frío (16K / 64K / 256K / 512K / 1M) | 20,1K / 19,7K / 14,8K / 10,5K / 5,43K pp/s |
| TTFT en caliente O(1) (4K–64K, 2 turnos) | 13,76–23,53 ms |
| TTFT en caliente multi-turno | 55,4–79,4 ms (1K–256K); 163,7 ms (512K); 228,5 ms (1M) |
| Concurrencia c=16 | 2.620,7 E2E / 2.846,6 t/s estable (29,00 GiB) |
| Concurrencia c=32 | 2.530,7 E2E, 146,2 ms TTFT |
| Arranque en frío | 5,03 s |

Calidad (ledger de 154 ítems, EXL3 2,12 bpw, K8V8, 68K, T=0,6):

| Benchmark | Resultado |
|---|---|
| Global | 135/154 (87,7 %, 0 capped) |
| MMLU-Pro | 32/42 (76,2 %) |
| GPQA | 34/40 (85,0 %) |
| IFEval | 58/60 (96,7 %) |
| LiveCodeBench v6 | 11/12 (91,7 %) |
| Otro conjunto (101/114) | 88,6 % |

No se han publicado resultados comparativos frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 25,26 GiB de pesos EXL3 2,12 bpw más 0,81 GiB del drafter; el modo 1M K4V4 requiere 30,96 GiB en total.
- GPU recomendada: RTX 5090 de 32 GB (Blackwell, `sm_120a`), configuración sobre la que se han verificado todos los resultados.
- Cabe en GPU de consumo: sí, específicamente en RTX 5090; no hay datos para otras GPU de consumo ni para arquitecturas no Blackwell.
- Despliegue: exclusivamente mediante Phylotic v3.3 (`phylotic pull`, `phylotic run`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato `.jane`.
- Latencia y throughput: 667 t/s medio en decodificación especulativa c=1, 2.846,6 t/s estables a c=16, TTFT de 146,2 ms a c=32 y arranque en frío de 5,03 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-EXL3-ENDER | 95B totales / 7B activos | Hasta 1M (K4V4) | Mistral 5 Ecosystem Open-Weight | `.jane` (EXL3 2,12 bpw) | Repo HF, runtime Phylotic |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | No disponible | HF (modelo base) |
| Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw | 95B / 7B activos | No disponible | No disponible | EXL3 2,12 bpw | HF (derivación intermedia) |

No hay datos de rendimiento de los modelos comparables en la información disponible.

## Limitaciones y advertencias

- Alucinación: no hay evaluación específica de tasas de alucinación; el ledger de 154 ítems es reducido y no cubre todos los dominios.
- Sesgos: el ajuste uncensored elimina rechazos, lo que aumenta el riesgo de generar contenido dañino o inapropiado sin filtros; requiere controles externos en producción.
- Idiomas: no se documenta la lista de idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Licencia: Mistral 5 Ecosystem Open-Weight License incluye cláusulas sobre Model-as-a-Service e ingresos comerciales; es obligatorio revisar `LICENSE.md` antes de un uso comercial.
- Dependencia de hardware y runtime: los pesos `.jane` solo funcionan con Phylotic y están optimizados para Blackwell `sm_120a`; no son portables a otros motores ni a GPU no Blackwell.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado en diciembre de 2026, sin pipeline declarado ni idiomas declarados; es un artefacto de nicho sin validación comunitaria.
- Precisión de la cuantización: EXL3 a 2,12 bpw implica pérdida de calidad frente a pesos de mayor precisión; los benchmarks reportados corresponden a esa configuración concreta (K8V8, 68K, T=0,6) y no son extrapolables a otros ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Derivación intermedia: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Derivación EXL3: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
- Licencia: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER/blob/main/LICENSE.md
