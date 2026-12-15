# unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax

## Resumen

DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax es un empaquetado cuantizado en precisión mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario unigilby. Utiliza el formato propietario SiOQ (Silicon-Optimized Quantization) en su versión v0.9.3, un formato de pesos con mmap de copia cero y una pila de empaquetado y kernels diseñada para maximizar la eficiencia de ancho de banda de memoria en Apple Silicon. El pack ocupa aproximadamente 195 GiB (209,1 GB en el repositorio) y está optimizado específicamente para un Apple M5 Ultra con 256 GB de memoria unificada y Metal 4.1 (NAX).

El modelo base es un transformer MoE (Mixture of Experts) con capacidades de visión (pipeline image-text-to-text), 40 capas enrutadas de MoE, atención MLA, torre de visión y capas MTP DSpark integradas. La cuantización reduce el tronco a 17,48 GiB sin pérdida y los 40 expertos enrutados a 177,25 GiB con 3,00 bpw en las capas externas y 2,75 bpw en las internas. Es relevante porque demuestra que un modelo MoE de gran escala con visión puede ejecutarse íntegramente en memoria unificada de un solo equipo de escritorio Apple, sin streaming desde NVMe, con decodificación especulativa y un contexto de 262.144 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, torre de visión y capas MTP DSpark integradas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en el servicio) |
| Tipos de cuantización | SiOQ v0.9.3 (CPT-I8 CurveTQ ROT_NONE), precisión mixta: 3,00 bpw capas externas, 2,75 bpw capas internas, tronco sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SiOQ0001 (mmap de copia cero, alineación de 16 KiB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura transformer con Mixture of Experts de 40 capas enrutadas, atención MLA (Multi-head Latent Attention) y una torre de visión para entrada image-text-to-text. Incluye tres capas MTP (Multi-Token Prediction) DSpark integradas y ocho tensores de proyección Engram. El pack cuantizado separa el tronco sin pérdida (embeddings, lm_head, atención MLA, 40 expertos compartidos, torre de visión, capas DSpark y proyecciones Engram, 17,48 GiB) de los 40 expertos enrutados (177,25 GiB), aplicando 3,00 bpw a las capas externas L0-L3 y L36-L39 y 2,75 bpw a las capas internas L4-L35. La cuantización usa state_bits=12, escalas SIOQ_SCALE_TILE128_FP16 y verifica paridad 0,0e+00 frente a libsioq.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable del pack es el formato SiOQ con mmap de copia cero y kernels optimizados para Metal 4.1 NAX, junto con la decodificación especulativa DSpark (β=0,8) que duplica el throughput de decodificación respecto al modo sin borradores.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento, matemáticas (GSM8K) y conocimiento general (MMLU) verificados en la suite de calidad de TensorFold.
- Comprensión de imágenes y texto (image-text-to-text) mediante torre de visión integrada, con soporte de hasta 16 imágenes por prompt.
- Soporte de tool calling y llamadas a herramientas en paralelo (verificado 2/2 en pruebas).
- Decodificación especulativa DSpark integrada para acelerar la generación.
- Capacidad de recuperación en contexto largo (NIAH verificado con passkey de 8 dígitos a 114.062 tokens).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede gestionar conversaciones multi-turno con contexto de 262.144 tokens ejecutándose íntegramente en la memoria unificada de un M5 Ultra de 256 GB, sin necesidad de GPU dedicada ni conexión a la nube.
- Análisis de documentos e imágenes: gracias a la torre de visión y al pipeline image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados junto con texto, con hasta 16 imágenes por prompt.
- Razonamiento matemático y resolución de problemas: la suite de calidad reporta 95/100 en GSM8K, lo que lo hace adecuado para asistencia en cálculo y problemas de varios pasos en entornos locales.
- Agentes con tool calling: soporta llamadas a herramientas en paralelo, lo que permite integrarlo en flujos de agente que consultan APIs o ejecutan acciones encadenadas.
- Recuperación en contexto largo: el test NIAH a 114.062 tokens con passkey de 8 dígitos pasa correctamente, útil para búsqueda y síntesis sobre corpus extensos en una sola pasada.
- Generación de código asistida: el benchmark DSpark MTP reporta 70,2 tok/s en tareas de código, adecuado para autocompletado y generación en un entorno de desarrollo local.
- Evaluación e investigación de cuantización: el pack sirve como referencia para estudiar el impacto de la cuantización de precisión mixta en modelos MoE, con métricas de SQNR (15,68-17,18 dB) y paridad frente al modelo sin pérdida (223/228 de acuerdo).

## Benchmarks y rendimiento

Suite de calidad oficial de TensorFold (228 ítems):

| Pack | Overall (228) | GSM8K | MMLU | Instrucciones | Contexto largo | Acuerdo vs L0 |
|---|---:|---:|---:|---:|---:|---:|
| L0-nax / L0-msimd (512 GB sin pérdida) | 212/228 (93,0%) | 95/100 | 89/100 | 20/20 | 8/8 | Referencia |
| Static 2.9bpw-nax (256 GB) | 209/228 (91,7%) | 95/100 | 86/100 | 20/20 | 8/8 | 223/228 (97,8%) |
| DynaMoE-2.1bpw-nax + 48 GiB hot (256 GB) | 209/228 (91,7%) | 94/100 | 87/100 | 20/20 | 8/8 | 225/228 (98,7%) |

Rendimiento medido en Apple M5 Ultra 256 GB con tensorfold-dsv41:

| Métrica | Resultado | Notas |
|---|---:|---|
| Carga en frío | 27,0 s | mmap SIOQ0001 de 192,8 GiB |
| Decodificación sin borradores c=1 | 32,1 tok/s | quicksort greedy de 192 tokens |
| Decodificación DSpark MTP c=1 | 70,2 / 56,4 / 43,6 / 73,2 tok/s | código / matemáticas / chat / warmup |
| Agregado concurrente c=4 | 131,1 tok/s | paridad exacta c=1 == c=4 |
| Prefill (pp2163 / pp8661) | 369,7 / 507,6 tok/s | MMA prefill con simdgroup_matrix |
| NIAH a 131K (114.062 tokens) | PASS (465,8 tok/s, 244,9 s) | passkey de 8 dígitos |
| Visión + tool calling en paralelo | PASS | ttft de visión 1,40 s; 2/2 tool calls |
| Calidad 24 prompts vs L0 sin pérdida | 24/24 Top-1, 23/24 exacto, 0,00000 KLD | KLD teacher-forced step-0 top-20 |

## Requisitos de hardware

- VRAM/memoria unificada: 192,8 GiB de pesos cableados, más 6,7 GiB de scratch/KV y 8,0 GiB de DSpark; total aproximado de 208 GiB.
- Hardware objetivo: Apple M5 Ultra con 256 GB de memoria unificada y Metal 4.1 (NAX), con límite cableado configurado a 249.036 MB (iogpu.wired_limit_mb).
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamaño del pack; está diseñado para memoria unificada de Apple Silicon de 256 GB.
- Despliegue: servidor tensorfold-dsv41 (repositorio gilby/TensorFold, rama sioq), con flags --parallel 4 --context 262144 --vision.
- Requiere las tablas Engram complementarias (unigilby/DeepSeek-V4.1-Flash-1214-engram, 188,834 GiB) en disco, sin ocupar VRAM.
- Throughput verificado: 32,1 tok/s en modo plano c=1; hasta 73,2 tok/s con DSpark MTP; 131,1 tok/s agregados con c=4; prefill de 369,7-507,6 tok/s.
- No se soportan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada; el único runtime documentado es tensorfold-dsv41.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax (este) | no disponible | 262.144 | 91,7% suite 228; 70,2 tok/s código (M5 Ultra) | MIT | HF, 0 descargas |
| DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax | no disponible | no disponible | 91,7% suite 228; 98,7% acuerdo vs L0 | MIT (según pack) | HF, pack alternativo 256 GB con 420 GiB disco |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia sin cuantizar (L0 93,0%) | no disponible | HF |
| DeepSeek-V4.1-Flash-1214-engram | no disponible | no disponible | tablas complementarias (188,834 GiB) | no disponible | HF |

## Limitaciones y advertencias

- El pack está diseñado exclusivamente para Apple M5 Ultra de 256 GB con Metal 4.1 NAX; no es portable a otras GPUs ni a Apple Silicon de menor memoria.
- La cuantización introduce pérdida frente al modelo sin pérdida: 86/100 en MMLU frente a 89/100, con SQNR de 15,68-17,18 dB en las capas MoE.
- Requiere el runtime propietario tensorfold-dsv41 y las tablas Engram complementarias (188,834 GiB adicionales en disco), lo que añade dependencias no estándar.
- Riesgo de alucinación no evaluado en la información proporcionada; los benchmarks cubren GSM8K, MMLU, instrucciones y contexto largo, pero no tareas abiertas.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Sesgos conocidos no documentados en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- La licencia MIT del pack no garantiza que el modelo base tenga la misma licencia; conviene verificar la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El límite de memoria cableada debe ajustarse manualmente (sudo sysctl iogpu.wired_limit_mb=249036); sin ello la carga puede fallar.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-nax
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime TensorFold: https://github.com/gilby/TensorFold/tree/sioq
- Tablas Engram complementarias: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram
- Alternativa DynaMoE: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-nax
