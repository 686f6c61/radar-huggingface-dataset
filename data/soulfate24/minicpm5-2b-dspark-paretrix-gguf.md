# Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF

## Resumen

MiniCPM5-2B-DSpark-Paretrix-GGUF es un paquete de cuantizaciones GGUF del modelo base openbmb/MiniCPM5-2B, publicado por el usuario Soulfate24 bajo el marco Paretrix Quantization Suite. No es un modelo nuevo, sino una distribucion optimizada de pesos en formato GGUF para llama.cpp, disenada para inferencia en dispositivos con VRAM limitada (edge AI, on-device) y para su uso combinado con el modulo de decodificacion especulativa DSpark del mismo autor.

El modelo base MiniCPM5-2B tiene 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y esta orientado a generacion de texto, contexto largo y tool calling en ingles y chino. La aportacion principal de esta ficha es la escalera de cuantizaciones Paretrix, que ofrece 13 niveles desde Q8_0 hasta IQ2_M, cada uno con metricas de perplejidad, divergencia KL y top-p medidos frente a los logits BF16, lo que permite elegir un punto de operacion concreto segun el presupuesto de memoria disponible.

La relevancia actual radica en que permite ejecutar un modelo de 2,5B con ventana de contexto larga en GPUs de consumo (la rung recomendada Compact-33pc ocupa 1448 MiB en GPU) y acelerar la generacion mediante decodificacion especulativa con un draft de 217 MiB, alcanzando ratios de hasta x2,58 en un RTX 4060 de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5, formato llama; detalles internos no disponibles) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el benchmark se ejecuta con ctx 4096x8; el draft se prueba con prefijo de 16.000 tokens) |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, IQ2_M-imx; draft en Paretrix-Balanced |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como transformers en el Hub) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia MiniCPM5 con 2,5 mil millones de parametros, etiquetado con el tag "llama" en el Hub. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, tipo de atencion (full, sliding window o hibrida) ni sobre el numero exacto de tokens de entrenamiento en la informacion proporcionada.

Los datasets listados en la model card del autor son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605, openbmb/UltraData-SFT-Agent-2609 y openbmb/UltraData-RL-2609. La presencia de datasets de SFT y RL sugiere un pipeline de ajuste supervisado seguido de aprendizaje por refuerzo, aunque no se detallan los algoritmos concretos (RLHF, DPO, GRPO u otros).

La innovacion tecnica destacable de esta publicacion es el metodo de cuantizacion Paretrix: en lugar de aplicar un unico ancho de bits a toda la red, se mueve cada clase de tensor individualmente a cada tipo de cuantizacion y se mide su efecto frente a los logits BF16; despues, un problema de mochila (knapsack) exacto planifica cada nivel ("rung") y un duelo en el regimen de veredicto decide si el plan sustituye al campeon. Ademas, se incluye el modulo DSpark, un draft para decodificacion especulativa que se cuantiza tambien con Paretrix-Balanced.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento de contexto largo (etiqueta long-context; el benchmark usa ctx 4096x8 y el draft se prueba con 16.000 tokens de prefijo).
- Tool calling / function calling (etiqueta explicita tool-calling).
- Uso en agentes y razonamiento multi-paso (los datasets de entrenamiento incluyen SFT-Agent y RL).
- Decodificacion especulativa mediante el draft DSpark, con velocidad medida de hasta 142,4 t/s y aceleraciones de x1,63 (KV q8_0) y x2,58 (KV q5_1) frente al modelo objetivo solo.
- Inferencia en dispositivo (on-device, edge-ai) con llama.cpp.
- Conversacional (tag conversational; la prueba de velocidad aplica el chat template en cada sonda).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes en dispositivo movil o embebido: con la rung Compact-33pc (1448 MiB en GPU, 1723 MiB de fichero) el modelo cabe en GPUs integradas o en equipos con poca VRAM, permitiendo un asistente conversacional local sin conexion.
- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno y tool calling, por lo que puede gestionar dialogos con integracion de funciones externas (consultas a bases de datos, gestion de pedidos) en ingles y chino.
- Generacion de codigo asistida en IDE: el modelo base se entrena con UltraData-Code y admite tool calling, lo que permite integrarlo en extensiones de editor para autocompletado y refactorizacion local con baja latencia.
- Agentes autonomos de multiples pasos: los datasets SFT-Agent y RL-2609 indican entrenamiento orientado a agentes; con decodificacion especulativa DSpark se reduce la latencia en cadenas largas de razonamiento.
- Procesamiento de documentos largos: la etiqueta long-context y la ventana de contexto amplia permiten resumir, extraer informacion y responder preguntas sobre documentos extensos en local.
- Servidores de inferencia de bajo coste: con llama-server y el draft DSpark se obtienen hasta 142,4 t/s en un RTX 4060 de 8 GB, adecuado para despliegues con presupuesto de hardware reducido y muchos usuarios concurrentes.
- Prototipado e investigacion de cuantizacion: la escalera de 13 rungs con metricas PPL, KLD, RMS Δp y top-p permite estudiar el compromiso precision-memoria de forma empirica y reproducible.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de cuantizacion frente a los logits BF16 (KLD con KV cache q8_0, ctx 4096x8 sobre wiki.test.raw, build 13145):

| Rung | GPU MiB | Fichero MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2280 | 2556 | 11.9763 | +0.0185 | 0.0016 | 1.06% | 97.7% |
| Fidelity-48pc | 2059 | 2335 | 11.9937 | +0.0358 | 0.0028 | 1.32% | 97.0% |
| Precision-42pc | 1812 | 2088 | 11.9797 | +0.0218 | 0.0046 | 1.73% | 96.4% |
| Q6_K-imx (stock) | 1760 | 1974 | 12.0107 | +0.0529 | 0.0060 | 1.90% | 95.8% |
| Quality-36pc | 1570 | 1846 | 12.0490 | +0.0911 | 0.0116 | 2.70% | 94.4% |
| Q5_K_M-imx (stock) | 1544 | 1724 | 12.1187 | +0.1608 | 0.0172 | 3.42% | 93.3% |
| Compact-33pc (recomendada) | 1448 | 1723 | 12.1691 | +0.2112 | 0.0226 | 3.92% | 92.2% |
| Mini-30pc | 1325 | 1601 | 12.3416 | +0.3838 | 0.0382 | 4.95% | 89.8% |
| Nano-27pc | 1203 | 1479 | 12.4292 | +0.4713 | 0.0593 | 6.22% | 87.7% |
| IQ4_XS-imx (stock) | 1217 | 1358 | 12.4639 | +0.5060 | 0.0716 | 6.73% | 86.8% |
| Pico-24pc | 1081 | 1357 | 12.9015 | +0.9436 | 0.1173 | 8.71% | 83.2% |
| IQ3_M-imx (stock) | 1055 | 1169 | 13.9430 | +1.9852 | 0.2029 | 11.88% | 78.6% |
| IQ2_M-imx (stock) | 811 | 926 | 25.6504 | +13.6925 | 0.8777 | 25.20% | 58.5% |

Rendimiento del draft DSpark (objetivo Compact-33pc, draft Paretrix-Balanced, draft KV q8_0, build 13145, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB):

| Objetivo | Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---|---|
| MiniCPM5-2B Compact-33pc | oficial | 217 MiB | 142,4 t/s · x1,63 | 131,9 t/s · x2,58 |

El modelo objetivo solo alcanza 87,6 t/s en el build 13145 (frente a 73,1 t/s en el build 13024 con Mini-30pc y x2,05), por lo que el ratio de aceleracion leido es menor aunque la velocidad absoluta sea superior.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 811 MiB (IQ2_M-imx) y 2280 MiB (Q8_0) solo para el objetivo; la rung recomendada Compact-33pc requiere 1448 MiB en GPU (1723 MiB de fichero). El draft DSpark anade 217 MiB.
- GPU recomendadas: RTX 4060 de 8 GB (medido en la model card), GPUs integradas o de gama de entrada para las rungs Mini, Nano y Pico; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente todas las rungs desde Compact-33pc hacia abajo caben en GPUs de 4 GB o menos; incluso Q8_0 (2280 MiB) cabe en una GPU de 4 GB.
- Opciones de despliegue: llama.cpp / llama-server (build 13145 con PR #31372 y PR #31802), gguf-py; el Hub tambien lo etiqueta como transformers y endpoints_compatible.
- Latencia y throughput estimados: 87,6 t/s con Compact-33pc en RTX 4060 8 GB; 142,4 t/s con draft KV q8_0 (x1,63) y 131,9 t/s con KV q5_1 (x2,58) en el mismo hardware.
- Comando de despliegue con draft: `llama-server -m model-Paretrix-Compact-33pc.gguf -md dspark-Paretrix-Balanced.gguf --spec-type draft-dspark --spec-draft-n-max 5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| MiniCPM5-2B-DSpark-Paretrix-GGUF | 2,52B | No disponible | Apache 2.0 | GGUF | Escalera de 13 cuantizaciones con metricas KLD/PPL; draft DSpark incluido |
| openbmb/MiniCPM5-2B (base) | 2,52B | No disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar; referencia BF16 |
| openbmb/MiniCPM5-2B-DSpark | 2,52B | No disponible | Apache 2.0 | safetensors | Draft oficial para decodificacion especulativa; aqui se distribuye cuantizado |

No se dispone en la informacion proporcionada de comparativas con otros modelos de tamano similar (por ejemplo, Qwen2.5-3B o Llama-3.2-3B) en cuanto a benchmarks de MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo se entrena con datasets web (Ultra-FineWeb) que pueden introducir sesgos.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo de 2,5B es esperable un riesgo apreciable en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no se especifica la longitud maxima de contexto del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (openbmb/Ultra-*) por si imponen restricciones adicionales.
- Caveat importante: las cuantizaciones por debajo de IQ4_XS-imx degradan notablemente la calidad (Pico-24pc tiene KLD 0.1173; IQ2_M-imx alcanza KLD 0.8777 y PPL 25,65, lo que lo hace inutilizable en produccion). La regla del autor recomienda no bajar de Pico salvo que se acepte una perdida sustancial.
- El draft DSpark solo se ha medido con la rung Compact-33pc; su comportamiento con otras rungs no esta documentado.
- Las metricas de velocidad se midieron en un unico barrido por celda en un RTX 4060 de 8 GB; no hay datos de latencia en otros hardwares.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Draft DSpark oficial: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
