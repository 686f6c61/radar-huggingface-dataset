# Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF

## Resumen

`Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `openbmb/MiniCPM5-2B` generadas con la suite Paretrix, un esquema de cuantizacion empirico y activation-aware que planifica cada nivel de compresion mediante un knapsack exacto sobre mediciones reales de KLD frente a los logits en BF16. El resultado son 13 variantes GGUF (desde Q8_0 hasta IQ2_M-imx) organizadas en una frontera de Pareto, mas dos drafts de decodificacion especulativa DSpark para acelerar la inferencia.

El modelo subyacente es MiniCPM5-2B, un transformer de 2.516.756.480 parametros (2,5 B) orientado a despliegue en dispositivo y edge AI, con soporte de contexto largo, tool calling y capacidades conversacionales en ingles y chino. Esta publicacion es relevante porque demuestra que una planificacion de cuantizacion por clases de tensores permite obtener niveles intermedios (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc) que superan en la relacion tamano/calidad a los niveles uniformes estandar de llama.cpp (Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx).

La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF para llama.cpp, con un tamano total de repositorio de 58,2 GB que incluye todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `llama`, familia MiniCPM5); detalles internos no disponibles |
| Parametros totales | 2.516.756.480 (2,5 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; el draft Lite se entrena con lectura sobre 32.768 tokens y los benchmarks usan ctx 4096×8 |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx (stock) y niveles Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de 2,5 B de parametros de la familia MiniCPM5 de OpenBMB. Los datos de entrenamiento declarados en los metadatos incluyen `openbmb/Ultra-FineWeb`, `openbmb/UltraX-Preview`, `openbmb/Ultra-FineWeb-L3`, `openbmb/UltraData-Math`, `openbmb/UltraData-Code`, `openbmb/UltraData-SFT-2605`, `openbmb/UltraData-SFT-Agent-2609` y `openbmb/UltraData-RL-2609`, lo que sugiere un pipeline mixto de preentrenamiento web, datos matematicos y de codigo, SFT y RL. No se dispone del numero exacto de tokens de entrenamiento ni del detalle de las fases de alineacion.

La innovacion principal de esta publicacion no esta en el modelo sino en la cuantizacion. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure); para cada una mueve cada clase de tensor, de forma aislada, a cada tipo de cuantizacion y mide el impacto contra los logits en BF16. Con esas mediciones, un knapsack exacto planifica cada nivel y un duelo en el regimen de veredicto (ctx 4096×8, KV cache q8_0, `wiki.test.raw`, build 13145) decide si el plan sustituye al campeon. Ademas se incluyen drafts DSpark para decodificacion especulativa: el draft oficial cuantizado y un draft Lite de 140 MiB entrenado a partir del oficial sobre las respuestas del propio modelo a prompts de texto, con un readout sobre los 32.768 tokens mas frecuentes (`d2t`).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo y matematicas, segun los datasets UltraData-Math, UltraData-Code y UltraData-RL declarados en el entrenamiento.
- Tool calling y function calling (etiqueta explicita `tool-calling`).
- Soporte de contexto largo (etiqueta `long-context` y drafts con ventana de 32.768 tokens).
- Orientado a on-device y edge AI: los tamanos de las cuantizaciones permiten ejecucion en GPU de consumo.
- Decodificacion especulativa mediante drafts DSpark integrados en llama.cpp (`--spec-type draft-dspark`).
- Formato conversacional compatible con endpoints y chat template.

## Casos de uso

- Asistente en dispositivo: la variante Compact-33pc ocupa 1448 MiB en GPU y puede ejecutarse en una RTX 4060 8 GB, sirviendo como asistente local con tool calling sin dependencia de la nube.
- Atencion al cliente multilingue: el modelo cubre ingles y chino y soporta conversaciones multi-turno con contexto largo, adecuado para bots de soporte desplegados en servidores pequenos.
- Generacion de codigo asistida en el IDE: el modelo maneja codigo y function calling, por lo que puede integrarse en plugins de autocompletado o agentes de edicion con latencia baja gracias a los drafts especulativos (hasta ×2,46 de aceleracion con KV q5_1).
- Extraccion estructurada de informacion: con tool calling y contexto largo, se puede usar para convertir documentos en JSON o invocar APIs de forma encadenada.
- Agentes multi-paso en entornos edge: la combinacion de tool calling y susceptibilidad a cuantizacion agresiva (Pico-24pc a 1081 MiB) permite desplegar agentes en GPU de 8 GB o incluso en hardware integrado.
- Prototipado rapido de aplicaciones LLM: las variantes de la frontera de Pareto permiten ajustar el presupuesto de memoria y calidad (desde 811 MiB en IQ2_M hasta 2280 MiB en Q8_0) segun las restricciones del entorno.
- Servidores de inferencia con llama.cpp o vLLM en GPU de gama media: la variante Quality-36pc (1570 MiB) equilibra calidad (top-p 94,4%) y memoria.

## Benchmarks y rendimiento

| Variante | GPU MiB | File MiB | PPL | ΔPPL | KLD | RMS Δp | top-p | Pareto |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q8_0 (stock) | 2280 | 2556 | 11.9763 | +0.0185 | 0.0016 | 1,06% | 97,7% | ★ |
| Fidelity-48pc | 2059 | 2335 | 11.9937 | +0.0358 | 0.0028 | 1,32% | 97,0% | ★ |
| Precision-42pc | 1812 | 2088 | 11.9797 | +0.0218 | 0.0046 | 1,73% | 96,4% | ★ |
| Q6_K-imx (stock) | 1760 | 1974 | 12.0107 | +0.0529 | 0.0060 | 1,90% | 95,8% | ★ |
| Quality-36pc | 1570 | 1846 | 12.0490 | +0.0911 | 0.0116 | 2,70% | 94,4% | ★ |
| Q5_K_M-imx (stock) | 1544 | 1724 | 12.1187 | +0.1608 | 0.0172 | 3,42% | 93,3% | ★ |
| Compact-33pc ⭐ | 1448 | 1723 | 12.1691 | +0.2112 | 0.0226 | 3,92% | 92,2% | ★ |
| Mini-30pc | 1325 | 1601 | 12.3416 | +0.3838 | 0.0382 | 4,95% | 89,8% | ★ |
| IQ4_XS-imx (stock) | 1217 | 1358 | 12.4639 | +0.5060 | 0.0716 | 6,73% | 86,8% | < Nano-27pc |
| Nano-27pc | 1203 | 1479 | 12.4292 | +0.4713 | 0.0593 | 6,22% | 87,7% | ★ |
| Pico-24pc | 1081 | 1357 | 12.9015 | +0.9436 | 0.1173 | 8,71% | 83,2% | ★ |
| IQ3_M-imx (stock) | 1055 | 1169 | 13.9430 | +1.9852 | 0.2029 | 11,88% | 78,6% | ★ |
| IQ2_M-imx (stock) | 811 | 926 | 25.6504 | +13.6925 | 0.8777 | 25,20% | 58,5% | ★ |

Rendimiento con decodificacion especulativa (objetivo Compact-33pc, build 13415, prefijo de 16.000 tokens, RTX 4060 8 GB, `--spec-draft-n-max 5`):

| Objetivo | Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| MiniCPM5-2B Compact-33pc | oficial | 217 MiB | 164,3 t/s · ×1,63 | 137,5 t/s · ×2,46 |
| MiniCPM5-2B Compact-33pc | `dspark-lite32K` | 140 MiB | 186,8 t/s · ×1,88 | 138,2 t/s · ×2,44 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son de calidad de cuantizacion y de velocidad de decodificacion.

## Requisitos de hardware

- VRAM para inferencia de pesos (full offload en GPU, llama.cpp deja el embedding de entrada en CPU): de 811 MiB (IQ2_M-imx) a 2280 MiB (Q8_0); la variante recomendada Compact-33pc requiere 1448 MiB.
- GPU de consumo: cabe holgadamente en RTX 4060 8 GB, donde se midieron los drafts; tambien en RTX 3060/3070/4070, RTX 4090 y GPUs integradas con al menos 3-4 GB compartidos.
- GPU de datacenter: A100, H100 y L40S soportan todas las variantes con margen amplio, aunque el modelo esta pensado para edge.
- Drafts especulativos: 140 MiB (Lite) o 217 MiB (oficial) adicionales, con KV cache propia (q8_0 o q5_1).
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type draft-dspark`), Ollama y cualquier runtime compatible con GGUF; el modelo base tambien se puede cargar con transformers.
- Latencia/throughput: 164,3 a 186,8 t/s con KV q8_0 y 137,5 a 138,2 t/s con KV q5_1 sobre RTX 4060 8 GB con prompts de 16.000 tokens; aceleracion de ×1,63 a ×2,46 frente al objetivo solo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-DSpark-Paretrix-GGUF | 2,5 B | no disponible | Apache 2.0 | GGUF + drafts DSpark | Cuantizacion Pareto con metricas KLD/PPL publicadas |
| openbmb/MiniCPM5-2B (base) | 2,5 B | no disponible | Apache 2.0 | safetensors/transformers | Modelo original sin cuantizar |
| openbmb/MiniCPM5-2B-DSpark | 2,5 B | no disponible | Apache 2.0 | safetensors/transformers | Incluye draft DSpark oficial |
| Qwen3-1.7B | 1,7 B | no disponible | Apache 2.0 | safetensors/GGUF | Alternativa edge multilingue |

No se dispone de resultados de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de rendimiento en castellano.
- Las variantes agresivas (IQ2_M-imx, Pico-24pc) degradan severamente la calidad: KLD de 0,8777 y top-p 58,5% en IQ2_M-imx, con PPL de 25,65 frente a 11,98 en Q8_0.
- La variante recomendada Compact-33pc sacrifica algo de fidelidad (KLD 0,0226, top-p 92,2%) a cambio de 1448 MiB; para tareas sensibles conviene Fidelity-48pc o Precision-42pc.
- Riesgo de alucinacion propio de un modelo de 2,5 B; no hay datos de tasas de alucinacion publicados.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el rendimiento en produccion.
- Los drafts DSpark estan medidos con builds especificos de llama.cpp (b13145, b13415 con PRs #31372, #31802, #34380); versiones distintas pueden alterar las cifras.
- La longitud de contexto maxima no esta documentada de forma explicita en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Draft oficial: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
