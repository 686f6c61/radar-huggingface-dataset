# This-Is-NPC/Qwen4-35B-A3B-NPU2-16GB-Lite

## Resumen

Qwen4-35B-A3B-NPU2-16GB-Lite es un paquete pre-cuantizado del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, empaquetado por el usuario This-Is-NPC para su ejecucion sobre las NPU AMD XDNA2 (arquitectura AIE2P) mediante el runtime FastFlowLM (FLM). El objetivo del paquete no es entrenar ni modificar el modelo, sino comprimirlo agresivamente para que quepa en un portatil con 16 GB de RAM, reservando el maximo espacio posible al sistema operativo.

La relevancia de esta ficha radica en que demuestra una via de despliegue de un MoE de 35B en hardware de consumo sin GPU dedicada, apoyandose en cuantizacion mixta por capas (Q4_K, Q3_A64 y Q2_A32_256), calibracion con imatrix y decodificacion especulativa multi-token (MTP) integrada en el propio paquete. El autor reporta mediciones concretas sobre un Ryzen AI 5 340: 11,95 GiB de RSS en host, 32,7 s de carga y 14,25 tok/s sostenidos con una tasa de aceptacion MTP del 63,0%.

No se dispone de informacion publica sobre el modelo base Qwen4-35B-A3B (arquitectura exacta, datos de entrenamiento, benchmarks oficiales) mas alla de lo que el autor cita en la model card, por lo que los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas DeltaNet y decodificacion especulativa MTP |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | 3B (3 mil millones) por token |
| Longitud de contexto | 4096 tokens (valor de referencia medido con `--ctx-len 4096`) |
| Tipos de cuantizacion | Mixta por capas: Q4_K / BF16 en capas densas, atencion, DeltaNet, shared, lm_head y MTP-dense; Q3_A64 (3,50 bpw) en capas 0-3 y 36-39 y expertos enrutados de MTP; Q2_A32_256 (2,625 bpw, MSE-ALS grupo 32) en expertos enrutados de capas 4-35 |
| Idiomas soportados | no disponible (el autor menciona exactitud en portugues, matematicas y Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4nx` (model.q4nx: 13,46 GiB; mtp.q4nx: 470,7 MiB; ple_ngram.q4nx: 14 GiB en mmap) |
| Runtime | FastFlowLM (FLM), tag `qwen4-moe:35b-a3b-16gb-lite` |
| Acelerador objetivo | AMD XDNA2 / AIE2P (NPU) |
| Tamano del repositorio | 29,0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de memoria elevada. La model card menciona capas DeltaNet, lo que sugiere una hibridacion entre atencion clasica y mecanismos de estado recurrente lineal, aunque no se detalla la proporcion ni la configuracion exacta. Tambien se cita un modulo MTP (multi-token prediction) que actua como cabecera de decodificacion especulativa, con una tasa de aceptacion medida del 63,0% (2,20 tokens por ciclo).

El paquete no incluye informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, fases de RLHF o DPO, ni innovaciones de entrenamiento. Lo que si documenta el autor es el proceso de post-entrenamiento de la cuantizacion: calibracion con imatrix para ponderar la importancia de los pesos, cuantizacion MSE-ALS con grupos de 32 en los expertos intermedios, y preservacion en Q4_K o BF16 de las capas mas sensibles (dense, atencion, DeltaNet, shared, lm_head y MTP-dense). Las capas de borde (0-3 y 36-39) reciben un tratamiento intermedio en Q3_A64 para limitar la degradacion en los extremos de la red.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y resolucion de problemas matematicos; el autor reporta exactitud en pruebas de Python y matematicas.
- Soporte multilingue parcial: se cita exactitud en portugues, aunque no se detalla la lista completa de idiomas.
- Decodificacion especulativa MTP integrada, que acelera la generacion sin cambiar la distribucion de salida.
- Ejecucion sobre NPU AMD XDNA2 mediante FastFlowLM, sin necesidad de GPU dedicada.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en portatiles de 16 GB: el paquete deja aproximadamente 3-4 GiB de RAM libre al sistema operativo mientras mantiene un modelo de 35B en memoria, lo que permite autocompletado y explicacion de codigo en Python sin GPU dedicada.
- Procesamiento de documentos y resumenes en local: con 4096 tokens de contexto y 14,25 tok/s sostenidos, es viable resumir articulos, correos o informes ofimaticos en un equipo de trabajo sin enviar datos a la nube.
- Traduccion y redaccion multilingue: la exactitud reportada en portugues sugiere uso para traduccion tecnica y revision de textos en entornos donde la privacidad del contenido es critica.
- Razonamiento matematico asistido: resolucion de problemas de algebra y calculo paso a paso en entornos educativos o de ingenieria, con la ventaja de ejecutarse completamente en local.
- Prototipado de agentes y pipelines de IA en hardware AMD: sirve como banco de pruebas para desarrolladores que quieran validar flujos de decodificacion especulativa y cuantizacion mixta sobre NPU antes de escalar a servidores.
- Despliegue en entornos con restricciones de red o cumplimiento normativo: al no requerir conectividad, encaja en escenarios de salud, legal o administracion publica donde los datos no pueden salir del dispositivo.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de Q2_A32_256 frente a Q4_K en tareas de razonamiento, usando el paquete como referencia reproducible.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos de rendimiento disponibles son mediciones de sistema sobre un Ryzen AI 5 340 con XDNA2 y `--ctx-len 4096`:

| Metrica | Valor medido |
|---|---|
| RSS en host | 11,95 GiB |
| Memoria total (incl. BOs NPU fijados) | ~13,2 GiB |
| Tiempo de carga | 32,7 s |
| Aceptacion MTP | 63,0% (2,20 tok/ciclo) |
| Throughput sostenido | 14,25 tok/s |
| Swap utilizado | 0 |
| Tamano de model.q4nx | 13,46 GiB |
| Tamano de mtp.q4nx | 470,7 MiB |
| Tamano de ple_ngram.q4nx | 14 GiB (mmap) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM minima recomendada: 16 GB en el sistema, con ~13,2 GiB ocupados por el modelo y el resto para el sistema operativo.
- Acelerador: NPU AMD XDNA2 (AIE2P). El paquete esta disenado especificamente para esta arquitectura y no se documenta su uso en GPU o CPU.
- Hardware de referencia medido: Ryzen AI 5 340.
- GPU dedicada: no requerida ni documentada; el modelo no se distribuye en formatos GGUF ni safetensors estandar.
- Despliegue: runtime FastFlowLM (FLM) con el comando `flm run qwen4-moe:35b-a3b-16gb-lite --ctx-len 4096`.
- Almacenamiento: 29,0 GB de repositorio, con `ple_ngram.q4nx` de 14 GiB mapeado en memoria (mmap).
- Latencia y throughput: 14,25 tok/s sostenidos y 32,7 s de carga inicial en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de datos publicos de modelos comparables en el mismo formato (paquete pre-cuantizado para NPU AMD XDNA2) ni de benchmarks del modelo base Qwen4-35B-A3B que permitan una comparacion rigurosa. La siguiente tabla recoge solo los datos disponibles del paquete frente a alternativas genericas de la misma categoria, marcando como no disponible lo que no se conoce:

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU2-16GB-Lite | 35B | 3B | 4096 | Apache 2.0 | `.q4nx` / NPU XDNA2 |
| Modelo base Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | no disponible |
| Alternativas MoE de ~30-40B en GGUF | no disponible | no disponible | no disponible | no disponible | GGUF / CPU-GPU |

## Limitaciones y advertencias

- La cuantizacion Q2_A32_256 en los expertos intermedios (2,625 bpw) implica una perdida de precision no cuantificada en benchmarks; el autor solo reporta exactitud en pruebas de portugues, matematicas y Python, sin detallar el conjunto de evaluacion.
- El contexto documentado es de 4096 tokens; no se confirma soporte para ventanas mayores en este paquete.
- El paquete depende del runtime FastFlowLM y de la NPU AMD XDNA2; no es portable a GPU NVIDIA, CPU generica ni a otros formatos de inferencia como vLLM, llama.cpp u Ollama.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones idiomaticas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de las mediciones reportadas.
- El modelo base Qwen4-35B-A3B no esta documentado en la informacion proporcionada; se desconoce su procedencia, autoria original y condiciones de uso mas alla de la licencia declarada en el paquete.

## Enlaces

- Hugging Face: https://huggingface.co/This-Is-NPC/Qwen4-35B-A3B-NPU2-16GB-Lite
- FastFlowLM (runtime FLM): no disponible en la informacion proporcionada
- Documentacion de AMD XDNA2 / AIE2P: no disponible en la informacion proporcionada
- Paper o blog del modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
