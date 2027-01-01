# rpxlabs/NemoChonk-Flash-422B-A24B-Lossless-MXFP8-4x-DGX-Sparks

## Resumen

NemoChonk-Flash-422B-A24B-Lossless-MXFP8-4x-DGX-Sparks es un checkpoint cuantizado y pre-fragmentado del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por rpxlabs. Se distribuye como cuatro shards `.pqw` (tensor parallel de grado 4) empaquetados con la herramienta PhaetonQ para su despliegue en un clúster de 4 nodos NVIDIA DGX Spark (SoC GB10, arquitectura sm_121a) interconectados mediante RoCEv2.

El modelo conserva la precisión original de los expertos MoE enrutados (MXFP4) y aplica cuantización MXFP8-1x32 al tronco denso y a la cabeza de salida, lo que permite ejecutar una ventana de 262.144 tokens con 16 slots concurrentes usando KV cache en FP8. El repositorio ocupa 243,8 GB, con 226,98 GiB de pesos efectivos repartidos en 56,74 GiB por rango.

Su relevancia estriba en que ofrece una configuración reproducible y verificada por el autor para servir un modelo MoE de gran tamaño en hardware de escritorio o de borde, algo poco habitual en este rango de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral_large5`: híbrida de 56 bloques (3-stream FP32 Wide Residual, 40× Gated Delta Product, 12× Sparse MQA/DSA con Top-2048, 36× Latent Shortcut MoE con E=512 y top_k=10) más capa MTP Layer 0 nativa como drafter |
| Parametros totales | 422B (según el identificador del modelo); no disponible el desglose exacto en la información proporcionada |
| Parametros activos | 24B (A24B en el identificador) |
| Longitud de contexto | 262.144 tokens (configuración verificada con 16 slots concurrentes y `--kv-fp8`) |
| Tipos de cuantizacion | Expertos MoE enrutados en MXFP4 (E2M1 + UE8M0, 36.864 matrices preservadas bit-exactas); tronco denso y `lm_head` en MXFP8-1x32 (E4M3 + UE8M0, 268 matrices); normas, routers, embeddings y capa MTP en precisión original sin pérdida |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Mistral 5 Ecosystem Open-Weight License (atribución: 2026 - Mistral); el campo `license` de la tarjeta es `other` |
| Formato de pesos | Cuatro shards `.pqw` (`rank0.pqw` a `rank3.pqw`) con `params.json`, `tekken.json`, `tokenizer.json`, `tokenizer_config.json` y `pqw_manifest.json` incluidos en el repositorio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `mistral_large5` del modelo base: 56 bloques que combinan 40 capas Gated Delta Product, 12 capas de atención dispersa Sparse MQA/DSA con Top-2048 y 36 capas de MoE con Latent Shortcut (E=512 expertos, top_k=10). El tronco emplea FP32 Wide Residual con tres flujos. Incluye además una capa MTP Layer 0 nativa que actúa como drafter para decodificación especulativa, explotada en la configuración de servicio con `--mtp-k 3`.

La cuantización realizada por rpxlabs no reentrena el modelo: preserva bit-exactos los expertos MoE enrutados en su formato MXFP4 original y aplica MXFP8-1x32 a las 268 matrices densas del tronco y a la cabeza de salida. El autor reporta una divergencia KL de 0.00554 frente a una referencia con tronco BF16 sobre el vocabulario completo de 262K, con un 97,0% de coincidencia en Top-1. No se detallan en la información disponible los datos de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en matemáticas, JSON y prosa, medida en las pruebas del autor.
- Generación de código verificada dentro de la batería de 4 tareas de decodificación (`math`/`json`/`prose`/`code`).
- Razonamiento multi-paso mediante la decodificación especulativa con capa MTP nativa.
- Tool calling y salida JSON estricta (5/5 en las pruebas reportadas por el autor, incluyendo comprobación de estilo Anthropic).
- Manejo de contexto largo: 4/4 en la prueba de recuperación de agujas en 259K tokens.
- Multi-slot concurrente: 16 slots atenidos simultáneamente en la configuración verificada.
- Soporte de prefijos con caché de prefijo (99,9% de hit rate medido en 16K).
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 16 slots concurrentes y 262.144 tokens de contexto el modelo sostiene conversaciones multi-turno extensas sin truncar historial; la decodificación agregada medida es de 292–305 tok/s con 16 clientes simultáneos, suficiente para una cola de agentes.
- Análisis de documentación técnica extensa: 4/4 en agujas a 259K permite cargar manuales, contratos o repositorios completos y responder preguntas localizadas sobre ellos.
- Generación de código asistida y agentes de desarrollo: la salida JSON estricta y tool calling 5/5 permiten integrarlo en pipelines de CI/CD o asistentes de repositorio sin postprocesado frágil.
- Orquestación de agentes con decodificación especulativa: la capa MTP Layer 0 con `--mtp-k 3` y la temperatura controlada proporcionan hasta 321 tok/s agregados, adecuado para razonamiento multi-paso en producción.
- Despliegue en borde o laboratorios con presupuesto eléctrico reducido: al ejecutarse en 4 DGX Spark (GB10) con 14–18 GiB de RAM unificada disponibles por nodo, encaja en entornos sin centros de datos dedicados.
- Procesado de lotes de texto o JSON estructurado en lotes grandes: los 4.237–4.626 tok/s de prefill medidos entre 4K y 250K permiten ingerir volúmenes altos antes de la fase de generación.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Cold Prefill — 4K / 16K / 64K / 250K | 4.271,7 / 4.325,3 / 4.626,7 / 4.237,5 tok/s |
| 16K Prefix Cache Hit | 99,9% |
| Decode c=1 (media de 4 tareas) | 65,59 tok/s (math 77,5 / json 73,2) |
| Decode agregado c=16 (temp=0) | 305,0 e2e / 321,1 gen tok/s |
| Decode agregado c=16 (temp=1,0, top_p=0,95, k=3) | 292,2 e2e / 295,9 gen tok/s |
| Calidad: QA / JSON estricto y tool calling / Anthropic / agujas a 259K | 10/10 · 5/5 · 5/5 · 4/4 |
| Divergencia KL A16 con vocabulario completo de 262K (vs. referencia BF16) | asst_only 0,00554 (97,0% Top-1) |

No se han publicado resultados de benchmarks de calidad (por ejemplo MMLU, HumanEval o GSM8K) en la información proporcionada; las cifras anteriores son del autor y miden throughput y consistencia frente a la referencia BF16, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM/RAM estimada: 226,98 GiB en total (56,74 GiB por nodo). El autor indica 14–18 GiB de RAM unificada disponibles por Spark para el runtime una vez cargados los pesos.
- GPU recomendadas: 4× NVIDIA DGX Spark (SoC GB10, sm_121a) con doble ConnectX-7 RoCEv2 sin switch y MTU 9000 / IBV_MTU_4096.
- Caben en GPU de consumidor: no. El checkpoint requiere un clúster de 4 nodos; no se documenta ejecución en una única RTX 4090 o similar.
- Opciones de despliegue: Phaeton v3.11 con el script `start-nemochonk.sh`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Configuración de servicio verificada: `--max-ctx 262144 --max-slots 16 --mtp-k 3 --kv-fp8` y `DSGB10_PAGE_KINDS=1`.
- Throughput esperado: 4,2–4,6K tok/s de prefill; 65,59 tok/s de decodificación con un cliente; 292–321 tok/s agregados con 16 clientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Lossless-MXFP8-4x-DGX-Sparks | 422B (24B activos, MoE) | 262.144 | Prefill 4,2–4,6K tok/s; decode 65,6 tok/s c=1 y 292–321 tok/s c=16 (4× DGX Spark) | Mistral 5 Ecosystem Open-Weight License | Pública en Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B (24B activos, MoE) | No disponible | No disponible en la información proporcionada | Mistral 5 Ecosystem Open-Weight License | Pública en Hugging Face |
| Otras alternativas de 400B+ MoE con contexto largo | No disponible | No disponible | No disponible | No disponible | No disponibles en la información proporcionada |

Solo se dispone de datos verificables del modelo cuantizado y de su base; no se han recopilado cifras de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no se ha publicado una evaluación de veracidad; el autor solo reporta consistencia KL frente a la referencia BF16, no fiabilidad factual.
- Idiomas: la tarjeta no enumera idiomas soportados; no asumir cobertura multilingüe sin probarla.
- Requisito de hardware muy específico: el checkpoint está pre-fragmentado en TP=4 `.pqw` para 4 DGX Spark con GB10; no es portable a otras topologías sin regenerar el sharding con PhaetonQ.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con atribución obligatoria a "2026 - Mistral". Las condiciones detalladas deben consultarse en `LICENSE.md`; el campo `license` es `other`, no `apache-2.0` ni `mit`.
- Repositorio recién publicado: 0 descargas y 0 likes en la información disponible, sin historial de terceros validando las cifras del autor.
- Dependencia del stack Phaeton/PhaetonQ: no se documenta compatibilidad con otros motores de inferencia, lo que limita portabilidad y reproducción.
- La configuración verificada emplea KV cache en FP8 (`--kv-fp8`) y decodificación especulativa (`--mtp-k 3`), que pueden introducir diferencias menores frente a la referencia BF16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rpxlabs/NemoChonk-Flash-422B-A24B-Lossless-MXFP8-4x-DGX-Sparks
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md dentro del repositorio
- Script de arranque referido en la tarjeta: `~/ai/phaeton/scripts/start-nemochonk.sh`
- Papers, blogs, demos y repositorios adicionales: no disponibles en la información proporcionada.
