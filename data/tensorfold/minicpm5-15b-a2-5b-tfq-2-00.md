# TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00

## Resumen

MiniCPM5-15B-A2.5B-TFQ-2.00 es una cuantización del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por TensorFold bajo su método propietario TFQ (TensorFold Quantization) en su variante TFP6 v6. El objetivo es comprimir un modelo MoE de gran tamaño para que quepa en hardware de consumo: el checkpoint BF16 original ocupa 30,02 GB, mientras que esta versión reducida ocupa 6,19 GB, una reducción del 79,4 %. La estrategia combina cuantización agresiva (2,00 bits por peso) exclusivamente sobre las capas MoE con la preservación intacta en BF16 de todos los pesos no-MoE.

El modelo base es un transformer MoE con 28 capas decodificadoras (una densa y 27 MoE), 160 expertos enrutados con top-16 más un experto compartido, dimensión oculta de 2048 y vocabulario de 130.560 tokens. La cuantización no afecta a embeddings, lm_head, la capa densa, las atenciones GQA ni los routers (mantenidos en FP32), lo que permite que esta variante Micro sea funcional en GPUs de 8 GB y Macs de 16 GB.

Es relevante para desarrolladores que necesitan desplegar un MoE de ~15B parámetros totales en entornos con VRAM limitada, aceptando una degradación medible en calidad (KL de 0,209 frente al modelo BF16 en WikiText-2, con un 80,69 % de coincidencia top-1) a cambio de una reducción drástica de huella de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas: L00 densa + L01–L27 MoE; GQA con puerta; 160 expertos enrutados top-16 + 1 compartido; H=2048, I=512) |
| Parámetros totales | 1.328.077.024 (según safetensors del repo; el nombre del modelo sugiere ~15B en el base, dato no confirmado en la información disponible) |
| Parámetros activos | ~2,5B (según nomenclatura A2.5B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | TFQ TFP6 v6 (zero-LUT, int8 nativo con FLAG_A8_HADAMARD); 1,5–4,5 bpw en expertos enrutados, 6,0 bpw en expertos compartidos, BF16 intacto en pesos no-MoE, FP32 en routers |
| Idiomas soportados | no disponible (la calibración incluye 22 % multilingüe, pero no se listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards .tffp6 para MoE, BF16 para el resto) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer MoE con 28 capas decodificadoras: una capa densa inicial (L00) seguida de 27 capas MoE (L01–L27), cada una con 160 expertos enrutados y selección top-16, más un experto compartido. La atención es GQA con puerta (gated GQA), con dimensión oculta de 2048 y dimensión intermedia de 512, ambas múltiplos exactos de 128. El vocabulario es de 130.560 tokens. Los routers se mantienen en FP32.

La cuantización TFQ 2.00 aplica TFP6 v6 (codec zero-LUT pure-ALU con int8 nativo y FLAG_A8_HADAMARD) solo a los pesos MoE, con una rejilla de medio bit entre 1,5 y 4,5 bpw por experto enrutado y 6,0 bpw para los expertos compartidos. La asignación de tasas usa MCKP temperado por capa con Jacobiano SwiGLU (power=0.75, floor_frac=0.10, refuerzo de +0.35 bpw en L01 y L27, water-filling de SNR inversa). La calibración emplea 1.048.576 tokens diversos (512 × 2.048) en cinco dominios: 22 % multilingüe, 22 % código, 18 % matemáticas/CoT, 18 % chat/tool-calling y 20 % prosa FineWeb-Edu, deduplicados por SHA-256 y sin solapamiento con WikiText-2 ni con evaluación. Se aplica propagación cross-layer A8 secuencial de L01 a L27 con LDLQ-H ponderado por w² en dos etapas. Los 27 shards MoE (483 tensores cada uno) están verificados con XXH64.

## Capacidades

- Generación de texto conversacional y de código (los tags del modelo incluyen coding y conversational).
- Razonamiento multi-paso y chain-of-thought (la calibración incluye un 18 % de matemáticas/CoT).
- Tool calling y function calling (18 % de la calibración dedicado a chat/tool-calling).
- Capacidades multilingües (22 % de la calibración es multilingüe, aunque no se especifican idiomas).
- Soporte para Apple Silicon y CUDA (tags apple-silicon y cuda).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo de 8 GB: esta variante Micro es la única de la lineup TFQ que cabe en 8 GB de VRAM, lo que permite ejecutar un MoE de ~15B parámetros totales en tarjetas como la RTX 3060 Ti o 4060. Adecuado para prototipado local y demos.
- Inferencia en Mac de 16 GB: el checkpoint de 6,19 GB (5,76 GiB) cabe en memoria unificada de un MacBook de 16 GB, permitiendo ejecución local sin GPU dedicada.
- Asistente de código en local: los tags coding y la calibración con 22 % de código lo orientan a autocompletado y generación de código en entornos sin conectividad o con requisitos de privacidad.
- Chat multi-turno con tool calling: la calibración incluye un 18 % de chat/tool-calling, lo que lo hace apto para agentes conversacionales ligeros que invocan funciones, aunque la degradación de calidad debe evaluarse por caso.
- Razonamiento matemático y CoT en entornos con recursos limitados: útil para pipelines educativos o de verificación donde el coste por token es crítico y se tolera cierta pérdida de precisión.
- Experimentación con cuantización extrema: sirve como referencia para investigadores que comparan la lineup TFQ (2.00 a 4.50) y estudian el compromiso entre tamaño y calidad (KL de 0,209 frente a 0,0126 de la variante Ultra).

## Benchmarks y rendimiento

Resultados de la evaluación TFQ 2.00 (normativa tfp6_a8) frente al modelo BF16 de referencia, según la model card:

| Benchmark | Tokens evaluados | KL (gold‖cand) | Top-1 | Top-5 | PPL (gold → cand) | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| WikiText-2 64×4K | 262.080 | 0,209046 | 80,69 % | 97,495 % | 8,8518 → 9,7861 | +10,555 % |
| WT2 64×4K (agregado) | no disponible | 0,209046 | 80,69 % | no disponible | no disponible | no disponible |
| WT2 16×2K | no disponible | 0,219149 | 79,72 % | no disponible | no disponible | no disponible |
| 40×4K 5 dominios | no disponible | 0,109703 | 87,68 % | no disponible | no disponible | no disponible |

Comparativa interna de la lineup TFQ (KL en WT2 64×4K):

| Variante | Tamaño total | MoE | KL WT2 64×4K | Top-1 |
|---|---:|---:|---:|---:|
| TFQ 4.50 (Ultra) | 10,43 GB | 7,78 GB | 0,012565 | 94,92 % |
| TFQ 4.00 (Pro) | 9,58 GB | 6,93 GB | 0,019172 | 93,87 % |
| TFQ 3.00 (Balanced) | 7,89 GB | 5,23 GB | 0,053401 | 90,05 % |
| TFQ 2.50 (Compact) | 7,04 GB | 4,38 GB | 0,099363 | 86,57 % |
| TFQ 2.00 (Micro) | 6,19 GB | 3,53 GB | 0,209046 | 80,69 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,2 GB de checkpoint (5,76 GiB); con overhead de contexto y KV cache, se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: RTX 3060 Ti, RTX 4060, RTX 3070 (8 GB); también cabe en GPUs de 10–12 GB con mayor margen para contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB; es la única variante de la lineup que cumple este requisito.
- Apple Silicon: cabe en Mac de 16 GB de memoria unificada.
- Opciones de despliegue: no se especifican en la información disponible; el formato .tffp6 requiere el runtime TFQ (repositorio github.com/ashhart/TFQ), por lo que no es compatible directamente con vLLM, llama.cpp u Ollama sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-TFQ-2.00 | 1.328.077.024 (safetensors) / ~15B nominal | no disponible | 6,19 GB | Apache-2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B-TFQ-4.00 | mismo base | no disponible | 9,58 GB | Apache-2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B (BF16) | ~15B | no disponible | 30,02 GB | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con modelos de otras familias; la comparación se limita a variantes de la misma lineup TFQ.

## Limitaciones y advertencias

- Degradación de calidad notable: KL de 0,209 y top-1 del 80,69 % en WikiText-2, con un aumento de perplejidad del 10,555 %; es la variante menos fiel de la lineup.
- El recuento de parámetros en safetensors (1.328.077.024) no concuerda con el nombre del modelo (~15B); conviene verificar la integridad del checkpoint antes de usarlo en producción.
- El formato .tffp6 requiere el runtime TFQ; no es directamente compatible con herramientas estándar de inferencia (vLLM, llama.cpp, Ollama) sin conversión.
- No se documentan sesgos conocidos ni limitaciones idiomáticas específicas.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización agresiva a 2,00 bpw en las capas MoE.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el método TFQ deben citarse adecuadamente.
- La cuantización solo afecta a capas MoE; los pesos no-MoE se preservan en BF16, lo que limita la reducción adicional de tamaño.
- No se especifican la longitud de contexto ni los idiomas soportados, lo que dificulta planificar despliegues multi-turno largos o multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante TFQ 4.50: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.50
- Variante TFQ 4.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.00
- Variante TFQ 3.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.50
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00/blob/main/LICENSE
