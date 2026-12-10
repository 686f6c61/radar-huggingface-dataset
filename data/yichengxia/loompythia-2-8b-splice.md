# YichengXia/LoomPythia-2.8B-Splice

## Resumen

LoomPythia-2.8B-Splice es un modelo de lenguaje de 2.800 millones de parámetros publicado por YichengXia como primera entrega de la serie Splice, una línea de investigación centrada en recomponer mecanismos de atención de alto apalancamiento sobre arquitecturas existentes mediante cirugía arquitectónica y kernels fusionados. Se deriva del modelo base Caiyun-AI/LoomPythia-2.8B, sobre el que aplica un proceso de preentrenamiento continuado de 30 millones de tokens con predicción pura del siguiente token.

El problema que aborda es el coste cuadrático de la caché KV en atención global: en lugar de mantener una caché KV completa, el modelo sustituye la atención global por una compresión unificada de KV basada en Tensor Product Attention (TPA) con recurrencia por bloques de tamaño 128, logrando un factor de compresión de 16,65x (11.072 floats por token frente a 184.320 de una MHA completa). La atención local se mantiene como ventana deslizante estrictamente causal de 128 tokens, lo que da una caché O(1) de 127 tokens.

Es relevante ahora porque demuestra empíricamente que es posible recuperar casi por completo el rendimiento de la atención global completa (98,8% del gap en media de cuatro dominios a T=2048) con una fracción mínima del coste de memoria, e incluso mejora el modelo base en extrapolación de contexto largo (100% de passkey a 4096 tokens y 93,8% a 8192 con RoPE crudo). La arquitectura, el código de cirugía y los kernels Triton están publicados abiertamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: tronco recurrente por bloques (28 capas) + coda de 4 capas, con SWA-128 local y atención global comprimida por TPA (rank-16) |
| Parámetros totales | 2.800.107.908 (2.775,3M base + 24,92M del escritor TPA) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado a T=2048; extrapolación demostrada hasta T=8192 con YaRN |
| Tipos de cuantización | BF16 (pesos publicados); FP16 para GPU T4; no se listan GGUF ni otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo mantiene las 32 capas del LoomPythia original (D=2560, n=32 cabezas, d=80, r_dim=20, d_k=64), divididas en 28 capas de tronco recurrente y 4 de coda. La atención local es SWA-128 estrictamente causal con MHA de 32 cabezas y caché deslizante de 127 tokens. La atención global (para posiciones s ≤ t-128) usa GQA 4:1 con softmax conjunta (H_kv=8) y una permutación de cabezas por similitud agrupada en 2-opt por capa. La innovación clave es el `LoomTPAGlobalKVWriter`: un módulo de rango 16 (R_K = R_V = 16) colocado tras la capa 28 del tronco que lee factores KV globales compactos directamente de la memoria matricial por token `M_trunk [64, 80]`, sin rotación adicional, aprovechando que el 96,5% de la varianza de valores entre capas se concentra en esa matriz.

El entrenamiento se estructuró en cuatro fases: (1) calentamiento por destilación de KV de 200 pasos; (2) calentamiento recurrente con backbone congelado de 164K tokens; (3) alineación de atención con LoRA de 655K tokens; y (4) preentrenamiento continuado puro con NTP de 20M tokens más un cooldown WSD de 10M tokens, a T=2048, sobre ClimbMix, FineMath-3+, CodeParrot-clean y Cosmopedia-v2. Se usó learning rate diferencial (1,5e-4 para atención/Loom/TPA frente a 3,0e-5 para FFN/embedding/LM) y el entrenamiento completo consumió 86,9 minutos en una H100 80GB spot.

## Capacidades

- Generación de texto autoregresiva en inglés con predicción del siguiente token.
- Razonamiento de rango largo gracias a la atención global comprimida (recuperación de passkey al 100% a 4096 tokens).
- Procesamiento de documentos largos con ventana efectiva extensible a 8192 tokens mediante YaRN.
- Comprensión de matemáticas (entrenado sobre FineMath-3+) y generación de código (CodeParrot-clean).
- Conocimiento enciclopédico y de dominio general (Cosmopedia-v2, ClimbMix).
- Capacidades multilingües: limitadas al inglés.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Procesamiento de documentos largos con memoria acotada: la compresión KV de 16,65x permite servir contextos de varios miles de tokens con una huella de caché muy reducida, adecuado para resumen y extracción sobre informes extensos.
- Recuperación de información en contexto (passkey y needle-in-a-haystack): el modelo mantiene 100% de acierto a 4096 tokens y 93,8% a 8192, útil para sistemas de pregunta-respuesta sobre documentos largos.
- Generación de código asistida: entrenado sobre CodeParrot-clean y con buen rendimiento relativo en ese dominio (PPL 2,55), apropiado para autocompletado y generación de fragmentos en pipelines de desarrollo.
- Razonamiento matemático básico: el ajuste sobre FineMath-3+ lo hace adecuado para resolución de problemas aritméticos y algebraicos de complejidad media en entornos educativos.
- Investigación en eficiencia de atención: sirve como banco de pruebas reproducible para estudiar compresión KV, recurrencia por bloques y extrapolación de contexto, con kernels Triton y código de cirugía publicados.
- Despliegue en hardware modesto: con 2,8B parámetros en BF16/FP16 cabe en GPUs de consumo y en CPU mediante la variante preexpandida 4:1 GQA para decodificación rápida en CPU.
- Evaluación comparativa de arquitecturas híbridas: útil como referencia para medir el coste real (98,8% de retención) de sustituir atención cuadrática por mecanismos comprimidos.

## Benchmarks y rendimiento

| Benchmark (t ≥ 128) | LoomPythia-2.8B completo (1x KV) | SWA-128 (0 KV global) | Splice (16,65x KV) | Gap recuperado |
|---|---:|---:|---:|---:|
| ClimbMix (T=2048, n=40) | 2,0929 | 2,3594 | 2,1226 (PPL 8,35) | 88,9% |
| FineMath-3+ (T=2048, n=40) | 1,7449 | 2,1345 | 1,7898 (PPL 5,99) | 88,5% |
| CodeParrot-clean (T=2048, n=40) | 0,8746 | 1,1797 | 0,9344 (PPL 2,55) | 80,4% |
| Cosmopedia-v2 (T=2048, n=40) | 1,4464 | 1,7444 | 1,3267 (PPL 3,77) | 140,2% |
| Media 4 dominios (T=2048) | 1,5397 | 1,8545 | 1,5434 (PPL 4,68) | 98,8% |
| ClimbMix (T=1024, n=64) | 2,2665 | 2,4476 | 2,3195 (PPL 10,17) | 70,5% |
| Passkey (T=1024, n=32) | 100,0% (NLL 0,123) | 0,0% (8,791) | 100,0% (NLL 0,101) | — |
| Passkey (T=2048, n=32) | 100,0% (NLL 0,135) | 0,0% (9,171) | 93,8% (NLL 0,267) | — |

En benchmarks estándar 0-shot (39.160 ejemplos, BF16, lm-evaluation-harness), Splice obtiene un 58,34% de media frente al 59,18% del LoomPythia completo (98,6% retenido, -0,85%). Variaciones por tarea: WinoGrande +1,66%, MMLU +0,60%, BoolQ -0,40%, PIQA -0,54%, LAMBADA -0,95%, HellaSwag -2,05%, ARC-Challenge -2,30%, ARC-Easy -2,78%.

En extrapolación con RoPE crudo (s=1), Splice mantiene 100% de passkey a T=4096 (loss 1,3681) y 93,8% a T=8192 (loss 1,4319), mientras el base cae al 68,8% y 0,0% respectivamente. Con YaRN (beta_fast=32, beta_slow=1, mscale en full_attn), a T=4096 s=2 Splice obtiene loss 1,3547 frente a 1,4208 del base, ambos con 100% de passkey.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB en BF16 (tamaño del repo); alrededor de 3 GB en FP16 para GPU T4.
- GPU recomendadas: H100 80GB (usada en el entrenamiento), L4 y H100 en BF16; T4 en FP16 para la demo GPU.
- Cabe en GPU de consumo: sí, con 2,8B parámetros en BF16/FP16 en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code` y kernels Triton (GPU); variante CPU preexpandida 4:1 GQA para decodificación rápida en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo (30M tokens) tardó 86,9 minutos en una H100 80GB spot, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomPythia-2.8B-Splice | 2,80B | 2048 (hasta 8192 con YaRN) | Compresión TPA rank-16, 16,65x | Apache 2.0 | Hugging Face + GitHub |
| LoomPythia-2.8B (base) | 2,78B | 2048 | KV completo cuadrático | Apache 2.0 | Hugging Face (Caiyun-AI) |
| SWA-128 (ablación) | 2,78B | 2048 | Solo ventana local, 0 KV global | Apache 2.0 | Referencia interna del paper |

No se dispone de comparación directa con otros modelos de 2,8B de propósito general (Pythia, Phi, Gemma) en la información proporcionada; los benchmarks publicados comparan exclusivamente contra el modelo base y la ablación SWA-128.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de alucinación: es un modelo base preentrenado, sin ajuste por instrucciones ni RLHF/DPO, por lo que no está alineado para uso conversacional directo.
- Contexto de entrenamiento limitado a 2048 tokens; la extrapolación a 4096 y 8192 requiere configuración YaRN y degrada el passkey a 93,8% en 8192.
- Pérdida de rendimiento frente al base: -0,85% de media en benchmarks 0-shot, con caídas notables en ARC-Challenge (-2,30%) y ARC-Easy (-2,78%).
- Requiere `trust_remote_code` y kernels Triton personalizados; la integración con runtimes estándar (vLLM, llama.cpp, TGI) no está documentada y puede requerir trabajo adicional.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento explícito.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de investigación sin alineación conviene evaluar su comportamiento en producción.
- El modelo base es Caiyun-AI/LoomPythia-2.8B; hereda sus sesgos de datos de entrenamiento (ClimbMix, Cosmopedia-v2, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/YichengXia/LoomPythia-2.8B-Splice
- Modelo base: https://huggingface.co/Caiyun-AI/LoomPythia-2.8B
- Repositorio de código, cirugía y kernels: https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice
- Informe técnico: TECHNICAL_REPORT.md (en el repositorio)
- Notebook GPU (Colab): https://colab.research.google.com/github/xiayicheng3-code/LoomPythia-2.8B-Splice/blob/main/notebooks/quickstart_demo.ipynb
- Notebook GPU (Kaggle): https://kaggle.com/kernels/welcome?src=https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice/blob/main/notebooks/quickstart_demo.ipynb
- Notebook CPU (Colab): https://colab.research.google.com/github/xiayicheng3-code/LoomPythia-2.8B-Splice/blob/main/notebooks/quickstart_cpu_demo.ipynb
- Notebook CPU (Kaggle): https://kaggle.com/kernels/welcome?src=https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice/blob/main/notebooks/quickstart_cpu_demo.ipynb
- Papers referenciados en los tags: arXiv 2611.30634, 2501.06425, 2604.21215, 2405.05254, 2602.03560, 2609.26368 (títulos no disponibles en la información proporcionada).
