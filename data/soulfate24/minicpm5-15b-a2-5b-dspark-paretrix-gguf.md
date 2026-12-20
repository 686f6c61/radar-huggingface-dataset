# Soulfate24/MiniCPM5-15B-A2.5B-DSpark-Paretrix-GGUF

## Resumen

MiniCPM5-15B-A2.5B-DSpark-Paretrix-GGUF es una cuantizacion GGUF del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por Soulfate24 dentro de su suite Paretrix Quantization Suite. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 15.002.556.640 parametros totales y 2.5B parametros activos por token, orientado a generacion de texto, contexto largo, tool calling y despliegue en dispositivos con recursos limitados (edge AI). Esta ficha describe la variante cuantizada, no el modelo original.

La relevancia de esta publicacion radica en su metodologia de cuantizacion: Paretrix no aplica un unico esquema uniforme, sino que planifica cada nivel (rung) mediante un knapsack exacto sobre mediciones de sensibilidad por clase de tensor, buscando el punto de la frontera de Pareto con mejor relacion tamano-calidad. Se ofrecen niveles desde Fidelity-48pc (13.752 MiB de archivo, KLD 0.0074 respecto a BF16) hasta IQ2_M-imx (4.788 MiB, KLD 0.5934), con un nivel recomendado, Nano-27pc, de 8.164 MiB (KLD 0.0288, top-p 92.2%).

Ademas, el repositorio incluye un draft model (DSpark) cuantizado con Paretrix-Balanced para decodificacion especulativa en llama.cpp, con speedups medidos de hasta x1.18 sobre el modelo objetivo solo en una RTX 4060 de 8 GB compartida con RAM. El modelo base se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; el modelo base es MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 (15.0B) |
| Parametros activos | 2.5B (por token; 16 de 160 expertos enrutados) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan ctx 4096x8 y el ejemplo de draft usa -c 16384) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx (stock) y niveles Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como transformers en la libreria del Hub) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un Mixture of Experts con 15.000 millones de parametros totales y 2.500 millones activos por token. El enrutamiento activa 16 de los 160 expertos por token, lo que explica su idoneidad para despliegue en edge: el coste computacional por token es el de un modelo de 2.5B, mientras que la capacidad representacional corresponde a 15B. El repositorio etiqueta el modelo como hybrid-quantization y pareto, en referencia al esquema de cuantizacion empleado.

Los datos de entrenamiento del modelo base, segun los datasets declarados en la model card, provienen de la coleccion Ultra de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT y RL (incluido un dataset de agente) indica un pipeline de post-entrenamiento con instrucciones y refuerzo, aunque la model card no detalla el numero de tokens, la composicion exacta ni los algoritmos concretos de RLHF/DPO. No se dispone de informacion detallada sobre innovaciones tecnicas del modelo base (atencion linear, decodificacion especulativa nativa, etc.) en la informacion proporcionada; la decodificacion especulativa se aporta mediante el draft DSpark.

La cuantizacion Paretrix funciona midiendo, para cada clase de tensor, el impacto de moverla a cada tipo de cuantizacion respecto a los logits BF16; con esas mediciones, un knapsack exacto planifica cada nivel y un duelo contra el campeon vigente decide si el plan lo sustituye. El draft DSpark se cuantiza con el esquema Paretrix-Balanced.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y resolucion de problemas, con datasets de entrenamiento especificos de matematicas (UltraData-Math).
- Generacion de codigo, con dataset de entrenamiento UltraData-Code.
- Tool calling y function calling (etiqueta tool-calling).
- Soporte de agentes y razonamiento multi-paso, con dataset de SFT de agente (UltraData-SFT-Agent-2609) y RL (UltraData-RL-2609).
- Contexto largo (etiqueta long-context); los benchmarks se miden con ctx 4096x8 y el ejemplo de draft usa -c 16384.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa mediante el draft DSpark, que acelera la generacion en llama.cpp.
- Despliegue on-device y edge-ai con llama.cpp.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo puede ejecutarse en una GPU consumer de 8 GB con el nivel Nano-27pc (8.164 MiB de archivo) compartiendo expertos con la RAM mediante el modo fit de llama.cpp, lo que permite un chatbot local sin conexion con contexto de hasta 16.384 tokens.
- Generacion de codigo asistida en local: con entrenamiento en UltraData-Code y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests y refactorizacion, ejecutandose en una RTX 4060 o similar.
- Agentes autonomos con tool calling: el modelo soporta function calling y fue entrenado con datasets especificos de agente y RL, por lo que es adecuado para orquestar llamadas a APIs y tareas multi-paso en entornos con presupuesto de VRAM reducido.
- Razonamiento matematico y resolucion de problemas: el entrenamiento con UltraData-Math y el modo de 2.5B parametros activos permiten resolver problemas paso a paso en entornos educativos o de analisis, con coste de inferencia bajo.
- Atencion al cliente automatizada en ingles y chino: el soporte bilingue y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso, desplegando el nivel Quality-36pc (10.547 MiB) o Compact-33pc (9.749 MiB) segun la VRAM disponible.
- Servidor de inferencia con decodificacion especulativa: usando llama-server con el draft DSpark y --spec-type draft-dspark --spec-draft-n-max 2, se obtienen speedups de hasta x1.18 en una RTX 4060 de 8 GB, adecuado para servir peticiones de baja latencia en edge.
- Prototipado e investigacion de cuantizacion: los niveles Paretrix con sus metricas de KLD, RMS delta-p y top-p permiten evaluar el compromiso tamano-calidad en un modelo MoE real, util para investigadores que estudian cuantizacion hibrida.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de cuantizacion (KLD contra logits BF16, perplejidad en wiki.test.raw, RMS delta-p y top-p) para cada nivel, no benchmarks de tareas estandar como MMLU o HumanEval.

| Nivel | GPU MiB | Archivo MiB | PPL | Delta PPL | KLD | RMS delta-p | Top-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 14956 | 15232 | 8.3784 | -0.0034 | 0.0068 | 2.40% | 96.2% |
| Fidelity-48pc | 13476 | 13752 | 8.3741 | -0.0077 | 0.0074 | 2.49% | 96.0% |
| Precision-42pc | 11883 | 12159 | 8.3832 | +0.0014 | 0.0080 | 2.56% | 95.9% |
| Q6_K-imx (stock) | 11555 | 11769 | 8.4882 | +0.1064 | 0.0137 | 3.32% | 94.5% |
| Quality-36pc | 10271 | 10547 | 8.3733 | -0.0085 | 0.0113 | 2.99% | 95.0% |
| Q5_K_M-imx (stock) | 10004 | 10185 | 8.5242 | +0.1424 | 0.0277 | 4.54% | 92.3% |
| Compact-33pc | 9473 | 9749 | 8.4219 | +0.0402 | 0.0157 | 3.61% | 94.3% |
| Mini-30pc | 8668 | 8944 | 8.4383 | +0.0565 | 0.0220 | 4.20% | 93.2% |
| Nano-27pc (recomendado) | 7888 | 8164 | 8.4419 | +0.0601 | 0.0288 | 4.76% | 92.2% |
| IQ4_XS-imx (stock) | 7571 | 7711 | 9.2541 | +0.8723 | 0.1058 | 8.40% | 85.6% |
| Pico-24pc | 7085 | 7361 | 8.6596 | +0.2779 | 0.0535 | 6.36% | 89.4% |
| IQ3_M-imx (stock) | 6245 | 6359 | 9.6011 | +1.2194 | 0.1861 | 11.89% | 81.0% |
| IQ2_M-imx (stock) | 4674 | 4788 | 13.2554 | +4.8737 | 0.5934 | 22.86% | 67.0% |

Notas de medicion: KLD contra logits BF16 con KV cache q8_0, ctx 4096x8 sobre wiki.test.raw, build 13145 (b13145 con PR #31372 y PR #31802). El nivel recomendado Nano-27pc es 3.5 veces mas pequeno que BF16 (30.0 GB). Fidelity-48pc queda a 0.0006 KLD de Q8_0 con 1.480 MiB menos. Pico-24pc supera el umbral de 0.045 KLD, por lo que no tiene nivel recomendado.

Rendimiento de decodificacion especulativa (draft DSpark, Paretrix-Balanced, KV del draft q8_0, build 13145, prefijo de 16.000 tokens con -c 16384, RTX 4060 8 GB):

| Objetivo | Draft | Modulo | n_max | KV q8_0 | KV q5_1 |
|---|---|---|---:|---|---|
| Nano-27pc compartido con RAM | draft oficial | 286 MiB | 5 | 53.6 t/s, x1.12 | 49.2 t/s, x1.46 |
| Nano-27pc compartido con RAM | draft oficial | 286 MiB | 2 | 57.4 t/s, x1.18 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4.674 MiB (IQ2_M-imx) y 14.956 MiB (Q8_0) segun el nivel, medido como lo que un offload completo coloca en la GPU (llama.cpp mantiene el embedding de entrada en CPU).
- Nivel recomendado Nano-27pc: 7.888 MiB en GPU y 8.164 MiB de archivo; cabe en una GPU de 8 GB con el modo fit de llama.cpp, que comparte expertos con la RAM (los expertos van primero a RAM).
- GPU recomendadas: RTX 4060 de 8 GB para Nano-27pc con el draft DSpark (medido); niveles superiores como Quality-36pc (10.271 MiB) o Precision-42pc (11.883 MiB) requieren GPU de 12 GB o mas; Fidelity-48pc (13.476 MiB) y Q8_0 (14.956 MiB) requieren GPU de 16 GB o mas. No se especifican recomendaciones para A100 o H100 en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de decodificacion especulativa mediante --spec-type draft-dspark --spec-draft-n-max 2. El repositorio tambien etiqueta transformers y gguf, pero el flujo documentado es llama.cpp.
- Latencia y throughput estimados: 57.4 t/s con x1.18 de speedup (n_max 2, KV q8_0) y 53.6 t/s con x1.12 (n_max 5, KV q8_0) sobre Nano-27pc compartido con RAM en RTX 4060 de 8 GB; 49.2 t/s con x1.46 (n_max 5, KV q5_1). La cache q5_1 ralentiza mas al objetivo solo que al par.
- Nota de rendimiento: cada token lee 16 de sus 160 expertos enrutados, por lo que verificar un bloque redactado lee los expertos propios de cada token desde la RAM; los bloques cortos rinden mejor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-DSpark-Paretrix-GGUF (esta ficha) | 15.0B totales, 2.5B activos (MoE) | No disponible | KLD 0.0288 en Nano-27pc (8.164 MiB) | Apache 2.0 | GGUF en Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15.0B totales, 2.5B activos (MoE) | No disponible | Referencia BF16 (30.0 GB) | Apache 2.0 | Pesos originales en Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B-DSpark (draft oficial) | No disponible | No disponible | Draft de 286 MiB cuantizado | No disponible | Hugging Face |
| Q8_0 stock del mismo modelo | 15.0B totales, 2.5B activos | No disponible | KLD 0.0068, 15.232 MiB | Apache 2.0 | GGUF en este repositorio |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada. La comparativa relevante es interna: los niveles Paretrix dominan estrictamente a los niveles stock equivalentes en la frontera tamano-calidad (por ejemplo, Quality-36pc con KLD 0.0113 frente a Q6_K-imx con 0.0137 y 1.222 MiB menos; Compact-33pc con KLD 0.0157 frente a Q5_K_M-imx con 0.0277 y 436 MiB menos).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo de lenguaje, existe riesgo, y los niveles de cuantizacion agresiva (IQ3_M-imx, IQ2_M-imx) degradan notablemente la fidelidad (KLD 0.1861 y 0.5934 respectivamente), lo que puede aumentar errores.
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado de castellano.
- Limitaciones de contexto: la longitud maxima de contexto del modelo base no se especifica en la informacion disponible; los benchmarks usan 4096x8 y el ejemplo de draft 16.384 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el draft DSpark no tiene licencia declarada en la informacion proporcionada.
- Caveats para produccion: los niveles por debajo de 0.045 KLD son los recomendados; Pico-24pc (KLD 0.0535) y los stock IQ3_M-imx e IQ2_M-imx quedan fuera de ese umbral. En GPUs de 8 GB, dejar -ngl sin fijar para que el modo fit de llama.cpp comparta expertos con la RAM. La cache KV q5_1 ralentiza al objetivo solo mas que al par con draft. El rendimiento del draft se midio con una sola pasada por celda y en una unica GPU (RTX 4060 8 GB), por lo que los speedups pueden variar en otro hardware.
- El modelo es una cuantizacion de terceros (Soulfate24), no una publicacion oficial de OpenBMB; la calidad depende de las mediciones del autor de la cuantizacion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Soulfate24/MiniCPM5-15B-A2.5B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Draft DSpark oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Motor llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de entrenamiento: https://huggingface.co/datasets/openbmb/Ultra-FineWeb, https://huggingface.co/datasets/openbmb/UltraX-Preview, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3, https://huggingface.co/datasets/openbmb/UltraData-Math, https://huggingface.co/datasets/openbmb/UltraData-Code, https://huggingface.co/datasets/openbmb/UltraData-SFT-2605, https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609, https://huggingface.co/datasets/openbmb/UltraData-RL-2609
