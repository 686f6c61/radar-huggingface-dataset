# Soulfate24/MiniCPM5-2B-DSpark-Paretrix

## Resumen

MiniCPM5-2B-DSpark-Paretrix es una familia de cuantizaciones GGUF híbridas del modelo base openbmb/MiniCPM5-2B, publicada por el usuario Soulfate24 bajo la licencia Apache 2.0. No es un modelo entrenado desde cero: es un trabajo de cuantización empírica que aplica la metodología Paretrix, un enfoque que combina análisis de Pareto y programación de mochila (knapsack) para asignar bits de forma no uniforme por clase de tensor, midiendo el impacto real de cada movimiento contra los logits en BF16.

El modelo base tiene 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) y está orientado a generación de texto en inglés y chino, con soporte declarado de contexto largo, tool calling y despliegue en dispositivos de borde (edge AI) mediante llama.cpp. La familia incluye además un módulo draft (DSpark) cuantizado en modo Paretrix-Balanced para decodificación especulativa, lo que permite acelerar la inferencia entre 1,63x y 2,58x según el tipo de caché KV.

La relevancia actual del proyecto reside en su propuesta de cuantización "por rung": en lugar de ofrecer un único punto de compresión, publica una escalera de variantes (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc) con métricas explícitas de perplejidad, KLD, RMS Δp y top-p, permitiendo al desarrollador elegir el punto de la curva de Pareto que mejor se ajuste a su presupuesto de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5, formato llama/GGUF); detalles internos no disponibles |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base está etiquetado como long-context y los benchmarks se ejecutan con ctx 4096×8 |
| Tipos de cuantizacion | GGUF híbridos Paretrix (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc) más referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original está en safetensors bajo transformers |
| Tamano del repo | 57,6 GB (incluye todas las variantes publicadas) |
| Modelo base | openbmb/MiniCPM5-2B y openbmb/MiniCPM5-2B-DSpark |
| Libreria | transformers (metadatos); inferencia vía llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a MiniCPM5-2B, un transformer de aproximadamente 2,5 mil millones de parámetros desarrollado por OpenBMB. La model card de esta variante no documenta la arquitectura interna (número de capas, dimensiones, mecanismo de atención), por lo que esos datos deben consultarse en la ficha del modelo base. Los datos de entrenamiento declarados en los metadatos son los del modelo original: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. No se especifica el número total de tokens ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación es la metodología Paretrix: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve individualmente a cada tipo de cuantización y se mide contra los logits en BF16. Después, un algoritmo exacto de mochila planifica cada rung a partir de esas celdas, y un duelo en el régimen de veredicto (ctx 4096×8 sobre wiki.test.raw, caché KV q8_0, build 13145 de llama.cpp) decide si el plan sustituye al campeón anterior. El resultado es una asignación de bits no uniforme que, según el autor, domina estrictamente en 33 ocasiones a las cuantizaciones uniformes de referencia. Adicionalmente, se publica un módulo draft DSpark cuantizado para decodificación especulativa con `--spec-type draft-dspark --spec-draft-n-max 5`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Soporte declarado de tool calling / function calling (etiqueta `tool-calling`).
- Capacidad de contexto largo (etiqueta `long-context`), aunque la longitud exacta no está documentada en esta ficha.
- Orientado a despliegue on-device y edge AI mediante llama.cpp.
- Decodificación especulativa mediante el módulo draft DSpark, con aceleraciones medidas de 1,63x (KV q8_0) y 2,58x (KV q5_1) frente al modelo objetivo solo.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el pipeline de transformers.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo cabe en GPUs de consumo (desde 811 MiB en IQ2_M hasta 2280 MiB en Q8_0), lo que permite ejecutar un chatbot local en un portátil con RTX 4060 8 GB usando la variante Compact-33pc (1448 MiB en GPU) con calidad cercana a Q8_0 (top-p 92,2% frente a 97,7%).
- Generación de código asistida en IDE local: el soporte de tool calling y el entrenamiento sobre UltraData-Code lo hacen adecuado para autocompletado y llamadas a herramientas en entornos sin conexión, donde la latencia importa más que la calidad máxima.
- Automatización de agentes multi-paso: las etiquetas de tool calling y los datasets UltraData-SFT-Agent-2609 y UltraData-RL-2609 indican ajuste para flujos de agente; el módulo draft DSpark reduce la latencia en bucles de razonamiento iterativo.
- Servicio de atención al cliente multilingüe inglés-chino: el modelo cubre ambos idiomas y puede desplegarse con llama-server para gestionar conversaciones multi-turno con contexto moderado.
- Inferencia en Raspberry Pi o mini-PC con GPU integrada: las variantes Nano-27pc (1203 MiB) y Pico-24pc (1081 MiB) permiten ejecutar el modelo en hardware de bajo consumo, aceptando una degradación controlada (top-p 87,7% y 83,2% respectivamente).
- Evaluación comparativa de cuantizaciones: el repositorio sirve como banco de pruebas reproducible para investigadores que quieran validar la metodología Paretrix frente a cuantizaciones uniformes en un modelo de 2,5B.
- Despliegue en pipelines de CI/CD para tareas de clasificación o resumen de texto corto: la variante Quality-36pc (1570 MiB, KLD 0,0116) ofrece un equilibrio razonable para cargas por lotes en GPUs modestas.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a los logits en BF16, medidas sobre wiki.test.raw con ctx 4096×8, caché KV q8_0 y build 13145 de llama.cpp:

| Variante | GPU MiB | File MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2280 | 2556 | 11,9763 | +0,0185 | 0,0016 | 1,06% | 97,7% |
| Fidelity-48pc | 2059 | 2335 | 11,9937 | +0,0358 | 0,0028 | 1,32% | 97,0% |
| Precision-42pc | 1812 | 2088 | 11,9797 | +0,0218 | 0,0046 | 1,73% | 96,4% |
| Q6_K-imx (stock) | 1760 | 1974 | 12,0107 | +0,0529 | 0,0060 | 1,90% | 95,8% |
| Quality-36pc | 1570 | 1846 | 12,0490 | +0,0911 | 0,0116 | 2,70% | 94,4% |
| Q5_K_M-imx (stock) | 1544 | 1724 | 12,1187 | +0,1608 | 0,0172 | 3,42% | 93,3% |
| Compact-33pc (recomendada) | 1448 | 1723 | 12,1691 | +0,2112 | 0,0226 | 3,92% | 92,2% |
| Mini-30pc | 1325 | 1601 | 12,3416 | +0,3838 | 0,0382 | 4,95% | 89,8% |
| IQ4_XS-imx (stock) | 1217 | 1358 | 12,4639 | +0,5060 | 0,0716 | 6,73% | 86,8% |
| Nano-27pc | 1203 | 1479 | 12,4292 | +0,4713 | 0,0593 | 6,22% | 87,7% |
| Pico-24pc | 1081 | 1357 | 12,9015 | +0,9436 | 0,1173 | 8,71% | 83,2% |
| IQ3_M-imx (stock) | 1055 | 1169 | 13,9430 | +1,9852 | 0,2029 | 11,88% | 78,6% |
| IQ2_M-imx (stock) | 811 | 926 | 25,6504 | +13,6925 | 0,8777 | 25,20% | 58,5% |

Rendimiento de decodificación especulativa con el módulo DSpark (objetivo Compact-33pc, draft Paretrix-Balanced, RTX 4060 8 GB, prefijo de 16.000 tokens, `--spec-draft-n-max 5`):

| Objetivo | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| Compact-33pc | oficial | 217 MiB | 142,4 t/s · ×1,63 | 131,9 t/s · ×2,58 |

El modelo objetivo solo alcanza 87,6 t/s en build 13145, frente a 73,1 t/s en build 13024.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 811 MiB (IQ2_M-imx, calidad muy degradada) y 2280 MiB (Q8_0). La variante recomendada Compact-33pc requiere 1448 MiB en GPU (1723 MiB en archivo).
- GPU recomendadas: RTX 4060 8 GB es la plataforma de referencia usada por el autor. Cualquier GPU con al menos 2 GB de VRAM puede ejecutar las variantes más comprimidas; para Q8_0 se recomienda 3 GB o más.
- Cabe en GPU de consumo: sí, desde GTX 1050 Ti / RTX 3050 4 GB en adelante para las variantes medias; en iGPU y hardware integrado para las variantes Nano-27pc y Pico-24pc.
- Opciones de despliegue: llama.cpp (build 13145 recomendado, con PR #31372 y PR #31802), llama-server con soporte de decodificación especulativa DSpark. La librería transformers figura en los metadatos para el modelo base, no necesariamente para los GGUF.
- Latencia y throughput: 87,6 t/s en solitario con Compact-33pc en RTX 4060 8 GB; 142,4 t/s con draft KV q8_0 y 131,9 t/s con draft KV q5_1.
- Tamaño del repositorio completo: 57,6 GB, por lo que conviene descargar solo la variante deseada.

## Comparativa con modelos similares

La model card no incluye comparativas con otros modelos de la misma categoría. Como referencia estructural, se puede comparar con el propio modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B (base) | ~2,5B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| MiniCPM5-2B-DSpark | ~2,5B + draft | no disponible | safetensors | Apache 2.0 | Hugging Face |
| MiniCPM5-2B-DSpark-Paretrix | ~2,5B cuantizado | no disponible | GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de otros desarrolladores (por ejemplo, Qwen2.5-3B o Llama-3.2-3B); no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben consultarse las limitaciones de openbmb/MiniCPM5-2B.
- Riesgo de alucinación no cuantificado en esta ficha; el modelo es de 2,5B parámetros y no se han publicado evaluaciones de veracidad.
- Idiomas limitados a inglés y chino; no se declara soporte de español ni de otros idiomas.
- La longitud de contexto exacta no está documentada en esta ficha, aunque el modelo está etiquetado como long-context y los benchmarks usan 4096 tokens por secuencia.
- Las variantes por debajo de Compact-33pc (Mini-30pc, Nano-27pc, Pico-24pc) muestran degradaciones notables: top-p por debajo del 90% y KLD superior a 0,038. No se recomiendan para producción sensible a calidad.
- IQ2_M-imx presenta una perplejidad de 25,65 frente a 11,98 de Q8_0: es prácticamente inutilizable para tareas que requieran coherencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento deben verificarse por separado.
- El repositorio ocupa 57,6 GB; descargar el repo completo es innecesario y costoso en ancho de banda.
- La decodificación especulativa requiere llama.cpp build 13145 o superior con los PR #31372 y #31802 fusionados; versiones anteriores no soportan `--spec-type draft-dspark`.
- El autor es un usuario individual (Soulfate24), no OpenBMB; la reproducibilidad de las métricas Paretrix depende de la documentación de su suite, no de una revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Módulo draft DSpark: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Regla del ladder mod 3: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Dominaciones de Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
