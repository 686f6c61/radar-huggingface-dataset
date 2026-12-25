# Soulfate24/MiniCPM5-2B-DSpark-Paretrix

## Resumen

MiniCPM5-2B-DSpark-Paretrix es un paquete de cuantizaciones GGUF del modelo base openbmb/MiniCPM5-2B (2.516.756.480 parámetros), publicado por el usuario Soulfate24 bajo el paraguas de su suite Paretrix Quantization Suite. No es un modelo entrenado desde cero, sino una familia de pesos cuantizados con planificación tipo mochila (knapsack) por clase de tensor, acompañada de borradores de decodificación especulativa DSpark (draft models) para acelerar la inferencia con llama.cpp.

El problema que resuelve es el compromiso entre tamaño en disco/VRAM y pérdida de calidad en modelos pequeños orientados a dispositivo. En lugar de aplicar una única familia de cuantización a toda la red, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización frente a los logits BF16 y planifica escalones (rungs) concretos: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc y Pico-24pc. El escalón recomendado (Compact-33pc, marcado con estrella) ocupa 1448 MiB en GPU y 1723 MiB de archivo, con KLD 0.0226 y top-p del 92.2%.

Es relevante ahora porque combina tres piezas poco habituales en un repositorio de cuantizaciones: evaluación empírica por tensor con métricas de divergencia (KLD, RMS Δp, top-p) frente a BF16, un borrador especulativo recortado y reentrenado (dspark-lite32K, 140 MiB) que rinde a 186.8 t/s con factor ×1.88 sobre Compact-33pc en una RTX 4060 de 8 GB, y una licencia Apache-2.0 heredada del modelo base que permite uso comercial. El contexto soportado se describe como long-context con readout sobre 32.768 tokens en el draft, y el modelo declara soporte de tool calling y despliegue on-device/edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5, compatible con llama.cpp; detalles internos no disponibles) |
| Parametros totales | 2.516.756.480 (≈2.5B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; los benchmarks se miden a ctx 4096×8 y el draft Lite usa readout sobre 32.768 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx (stock) y escalones Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc; drafts en Paretrix-Balanced y BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y safetensors para el modelo base original); libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo subyacente es openbmb/MiniCPM5-2B, un transformer de 2.516.756.480 parámetros. El repositorio no documenta la arquitectura interna (número de capas, dimensiones, mecanismo de atención), por lo que esos datos quedan como no disponibles. La model card sí enumera los conjuntos de datos asociados al modelo base y a sus fases de ajuste: openbmb/Ultra-FineWeb, UltraX-Preview y Ultra-FineWeb-L3 para preentrenamiento web; UltraData-Math y UltraData-Code para matemáticas y código; y UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609 para las fases de supervisión, agentes y refuerzo. No se especifica el número de tokens, la composición exacta del dataset ni los métodos de alineamiento (RLHF/DPO) más allá de la referencia al conjunto de RL.

La innovación técnica del repositorio está en la cuantización y en la decodificación especulativa. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure); para cada una mueve cada clase de tensor individualmente a cada tipo y mide la divergencia frente a los logits BF16. Con esas celdas, un algoritmo exacto de mochila planifica cada escalón, y un duelo en el régimen de veredicto (ctx 4096×8 sobre wiki.test.raw, KV cache q8_0, build b13145 con PR #31372 y PR #31802) decide si el plan sustituye al campeón. Las métricas publicadas incluyen KLD, RMS Δp y top-p. En paralelo, se distribuyen dos borradores DSpark: el oficial cuantizado en Paretrix-Balanced (217 MiB en módulo) y un Lite (140 MiB) generado con el script 16_dspark-generator.py a partir del oficial, entrenado sobre las propias respuestas del modelo a prompts de texto y con readout d2t sobre los 32.768 tokens más frecuentes.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-turno y soporte de contexto largo (el draft Lite usa readout de 32.768 tokens; el regimen de benchmark es ctx 4096×8).
- Tool calling y function calling, segun las etiquetas del repositorio.
- Capacidades de agente y razonamiento multi-paso implícitas en el conjunto UltraData-SFT-Agent-2609 y UltraData-RL-2609 del modelo base.
- Generacion de codigo y matematicas, respaldada por los conjuntos UltraData-Code y UltraData-Math del entrenamiento base.
- Despliegue on-device y edge-ai mediante llama.cpp con KV cache cuantizada (q8_0, q5_1).
- Decodificacion especulativa integrada mediante borradores DSpark (--spec-type draft-dspark), con factores de aceleracion de hasta ×2.46.
- Cuantizacion hibrida por clases de tensor con escalones calibrados para distintos presupuestos de VRAM.

## Casos de uso

- Asistente local en portatil o mini-PC: con Compact-33pc (1448 MiB en GPU, 1723 MiB de archivo) el modelo cabe en GPUs de 4-8 GB y mantiene un top-p del 92.2%, suficiente para chats en ingles y chino sin conexion.
- Despliegue en movil o dispositivo embebido: el escalon Mini-30pc (1325 MiB GPU) o Nano-27pc (1203 MiB GPU, KLD 0.0593) reduce el footprint para hardware con memoria compartida y poca VRAM.
- Aceleracion de servidores de bajo coste con decodificacion especulativa: emparejando Compact-33pc con dspark-lite32K y KV q8_0 se obtienen 186.8 t/s (×1.88) en una RTX 4060 de 8 GB, lo que permite atender varias sesiones concurrentes con contexto de 16.000 tokens.
- Agentes con tool calling en pipelines internos: las etiquetas tool-calling y las fases de SFT-Agent/RL del modelo base lo hacen adecuado para orquestar llamadas a APIs y flujos de varios pasos donde la latencia importa.
- Generacion de codigo asistida en editores: el modelo soporta conversacion con contexto largo y puede integrarse via llama-server como backend local compatible con la API de chat.
- Evaluacion comparativa de cuantizaciones: el repositorio expone la tabla completa de KLD, RMS Δp y top-p por escalon, lo que permite auditar el coste de calidad de cada reduccion de bits en un modelo pequeño.
- Prototipado de investigacion en IA on-device: el codigo del draft Lite (16_dspark-generator.py) y los datos de duelos permiten reproducir y extender la metodologia Paretrix sobre otros modelos de la familia MiniCPM.

## Benchmarks y rendimiento

Tabla de cuantizaciones del repositorio (KLD frente a logits BF16, KV cache q8_0, ctx 4096×8 sobre wiki.test.raw, build b13145):

| Modelo | GPU MiB | Archivo MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2280 | 2556 | 11.9763 | +0.0185 | 0.0016 | 1.06% | 97.7% |
| Fidelity-48pc | 2059 | 2335 | 11.9937 | +0.0358 | 0.0028 | 1.32% | 97.0% |
| Precision-42pc | 1812 | 2088 | 11.9797 | +0.0218 | 0.0046 | 1.73% | 96.4% |
| Q6_K-imx (stock) | 1760 | 1974 | 12.0107 | +0.0529 | 0.0060 | 1.90% | 95.8% |
| Quality-36pc | 1570 | 1846 | 12.0490 | +0.0911 | 0.0116 | 2.70% | 94.4% |
| Q5_K_M-imx (stock) | 1544 | 1724 | 12.1187 | +0.1608 | 0.0172 | 3.42% | 93.3% |
| Compact-33pc | 1448 | 1723 | 12.1691 | +0.2112 | 0.0226 | 3.92% | 92.2% |
| Mini-30pc | 1325 | 1601 | 12.3416 | +0.3838 | 0.0382 | 4.95% | 89.8% |
| IQ4_XS-imx (stock) | 1217 | 1358 | 12.4639 | +0.5060 | 0.0716 | 6.73% | 86.8% |
| Nano-27pc | 1203 | 1479 | 12.4292 | +0.4713 | 0.0593 | 6.22% | 87.7% |
| Pico-24pc | 1081 | 1357 | 12.9015 | +0.9436 | 0.1173 | 8.71% | 83.2% |
| IQ3_M-imx (stock) | 1055 | 1169 | 13.9430 | +1.9852 | 0.2029 | 11.88% | 78.6% |
| IQ2_M-imx (stock) | 811 | 926 | 25.6504 | +13.6925 | 0.8777 | 25.20% | 58.5% |

Tabla de rendimiento de decodificacion especulativa sobre Compact-33pc (build b13415, prefijo de 16.000 tokens, plantilla de chat, --spec-draft-n-max 5, RTX 4060 8 GB):

| Objetivo | Borrador | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Compact-33pc | draft oficial | 217 MiB | 164.3 t/s · ×1.63 | 137.5 t/s · ×2.46 |
| Compact-33pc | dspark-lite32K | 140 MiB | 186.8 t/s · ×1.88 | 138.2 t/s · ×2.44 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (offload completo, llama.cpp deja el embedding de entrada en CPU): de 811 MiB (IQ2_M-imx, calidad muy degradada con KLD 0.8777) a 2280 MiB (Q8_0). El escalon recomendado Compact-33pc requiere 1448 MiB.
- GPU recomendadas: cualquier GPU con 4 GB o mas para escalones Compact-33pc o inferiores; RTX 4060 8 GB validada en las mediciones del repositorio. Para Q8_0 y Fidelity-48pc conviene disponer de 3-4 GB libres de VRAM. No hay datos para A100/H100.
- Cabe en GPU de consumo: si, incluido hardware de gama de entrada con 4 GB (Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc) y tarjetas de 2-3 GB solo con los escalones mas agresivos y perdida de calidad notable.
- Opciones de despliegue: llama.cpp / llama-server (builds b13145 y b13415 con parches de PR #31372, #31802 y #34380 para inferencia y decodificacion especulativa). La libreria transformers se declara en metadatos, aunque los pesos publicados son GGUF. No se documentan recetas para vLLM, Ollama o TGI.
- Latencia y throughput: 186.8 t/s con dspark-lite32K y KV q8_0 (×1.88 sobre el objetivo solo), 138.2 t/s con KV q5_1 (×2.44), a 16.000 tokens de prefijo en RTX 4060 8 GB. Sin decodificacion especulativa no se publica el throughput base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-DSpark-Paretrix | 2.516.756.480 | No disponible (readout de 32.768 tokens en el draft Lite) | GGUF (cuantizacion hibrida por tensor + borradores DSpark) | Apache-2.0 | Escalones medidos con KLD y top-p; aceleracion especulativa publicada |
| openbmb/MiniCPM5-2B | No disponible | No disponible | Safetensors/GGUF stock | Apache-2.0 (heredada) | Modelo base original; cuantizaciones uniformes Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx |
| openbmb/MiniCPM5-2B-DSpark | No disponible | No disponible | Borrador DSpark | Apache-2.0 (heredada) | Borrador especulativo oficial (217 MiB en modulo cuantizado) |
| Otros modelos de ~2B en GGUF | No disponible | No disponible | GGUF | Variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Los escalones por debajo de Quality-36pc acumulan divergencia apreciable: Nano-27pc queda en KLD 0.0593, Pico-24pc en 0.1173 y los stock IQ3_M-imx e IQ2_M-imx superan 0.20 y 0.87 respectivamente, con top-p por debajo del 80%, lo que implica degradacion visible en generacion y riesgo elevado de alucinacion.
- Solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y no debe asumirse.
- El tamaño de contexto maximo real no se especifica en la informacion disponible; los benchmarks se hacen a 4096 tokens y el draft Lite usa un readout de 32.768, pero no consta el limite del modelo objetivo.
- Las mediciones de throughput y KLD se han realizado con builds especificos de llama.cpp (b13145 y b13415 con PR #31372, #31802 y #34380); otros builds pueden arrojar cifras distintas o no soportar --spec-type draft-dspark.
- La decodificacion especulativa con borradores DSpark requiere el soporte concreto de llama-server y no es compatible con despliegues genericos tipo transformers sin adaptacion.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio es una cuantizacion de terceros (usuario Soulfate24) no oficial de OpenBMB; las responsabilidades de calidad y soporte recaen sobre esa publicacion.
- Las métricas de la model card estan orientadas a divergencia de logits y velocidad; no hay evaluaciones de seguridad, sesgos ni calidad por tarea, por lo que en produccion conviene validar el escalon elegido sobre el dominio concreto.
- El repositorio ocupa 58.2 GB por la cantidad de archivos de cuantizacion; no es necesario descargar el repo completo para usar un escalon.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Borrador DSpark oficial: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets del modelo base: https://huggingface.co/datasets/openbmb/Ultra-FineWeb , https://huggingface.co/datasets/openbmb/UltraX-Preview , https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3 , https://huggingface.co/datasets/openbmb/UltraData-Math , https://huggingface.co/datasets/openbmb/UltraData-Code , https://huggingface.co/datasets/openbmb/UltraData-SFT-2605 , https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609 , https://huggingface.co/datasets/openbmb/UltraData-RL-2609
