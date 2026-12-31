# smoothovalrock/NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF es una cuantizacion GGUF post-entrenada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario smoothovalrock. Se trata de un modelo MoE multimodal (pipeline image-text-to-text) de 95.000 millones de parametros totales con 7.000 millones activos por token, disenado para ejecutarse en GPUs de consumo mediante cuantizacion agresiva de los expertos enrutados y promocion selectiva a Q8_0 del tronco quirurgico.

El modelo incorpora un proceso de post-entrenamiento denominado Plato's Key v1, que combina extraccion de una base de rechazo ortogonal (Rank-2) antes del RL, alineacion de manifold con destilacion dual-teacher mediante CKA lineal HSIC_1, RL verificable Dr. GRPO con bonus de eficiencia de longitud, y una proyeccion no conmutativa (I - alpha * R * R^T) sobre las matrices ffn_down_shexp y ffn_latent_up. Ademas, incluye un cabezal MTP (Multi-Token Prediction) co-alineado como drafter especulativo y un proyector de vision (mmproj).

Es relevante porque propone una via para desplegar un MoE de 95B en GPUs de 24 GB (RTX 3090/4090, RX 7900 XTX) mediante offload de expertos a CPU (--n-cpu-moe 20), con tasas reportadas de 31-53 tok/s, y porque el proceso de post-entrenamiento busca eliminar rechazos manteniendo capacidad de codigo, matematicas y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 bloques (32 bloques recurrentes Gated Delta Product con 3-Householder, 8 bloques DeepSeek Sparse Attention 16:1 NoPE MQA, 4 bloques densos Squared-ReLU, 28 bloques Latent MoE con 512 expertos top-10), highway residual de 3 streams |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 7B por token (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4.25 bpw), GSQ-RCO-IQ2_XS (expertos) + Q8_0 (tronco quirurgico), MXFP4 para el drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) hibrida de 40 bloques con 95B parametros totales y 7B activos por token. Incluye 32 bloques recurrentes Gated Delta Product con 3-Householder, 8 bloques de atencion dispersa tipo DeepSeek Sparse Attention (16:1, NoPE, MQA), 4 bloques densos con activacion Squared-ReLU, 28 bloques Latent MoE con 512 expertos y top-10 por token, y un highway residual de 3 streams. El vocabulario es de 262.144 tokens (Tekken).

El post-entrenamiento Plato's Key v1 se organiza en tres etapas. La Stage 1 extrae una base de rechazo ortonormal de rango 2 (R_l en R^{3072x2}) a partir de activaciones residuales pre-RL en 28 bloques MoE, en tres fronteras de control (inicio de etiquetas think, rollout intermedio de +24 tokens y frontera de respuesta), apareada con un escudo benigno Top-16 SVD. La Stage 2A aplica alineacion de manifold con CKA lineal HSIC_1 sin sesgo contra representaciones de profesores frontier (1.1T PCA-256 y 552B PCA-512) en los bloques 12, 27 y 36, sobre 75 matrices de rango 32 (14.540.800 parametros entrenables), con cross-entropy ponderada por salida (0.45x en tokens internos de think, 2.50x en el token de cierre de think, 1.00x en tokens finales). La Stage 2B ejecuta Dr. GRPO on-policy con G=4 rollouts sobre 36 tareas verificables, con bonus de eficiencia de longitud (+0.32) y penalizacion por cadenas no terminantes (-0.55). La Stage 3 aplica la proyeccion (I - alpha * R_l * R_l^T) con alpha=1.06 y promueve 75 matrices del tronco de IQ3_S a Q8_0 en el tier GSQ-RCO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Generacion de codigo y matematicas, con entrenamiento especifico en programacion competitiva, ingenieria de software, Verilog RTL y derivaciones STEM.
- Capacidad multimodal image-text-to-text mediante proyector de vision (mmproj) incluido.
- Tool calling y function calling (el escudo benigno incluye JSON tool dispatch).
- Razonamiento agente multi-paso con cadenas de derivacion verificables.
- Decodificacion especulativa mediante cabezal MTP co-alineado.
- Modelo "uncensored" (etiqueta heretic) con proyeccion de rechazo reversible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en produccion: el modelo puede generar y revisar codigo en pipelines de CI/CD gracias a su entrenamiento en programacion competitiva, ingenieria de software y Verilog RTL, con soporte de tool calling para integrarse en herramientas de build y test.
- Razonamiento matematico y STEM: adecuado para derivaciones paso a paso con modo de pensamiento y verificacion de cadenas, gracias al entrenamiento con cross-entropy ponderada por salida que preserva la profundidad de derivacion.
- Analisis de imagenes con texto: el pipeline image-text-to-text y el proyector mmproj permiten tareas de descripcion, extraccion de informacion y respuesta a preguntas sobre imagenes.
- Despliegue en estacion de trabajo con GPU de 24 GB: mediante la cuantizacion GSQ-RCO-Q8Trunk (29.33 GiB) y offload de expertos a CPU (--n-cpu-moe 20), puede ejecutarse en RTX 3090/4090 o RX 7900 XTX a 31-53 tok/s.
- Agentes autonomos con tool calling: el modelo soporta dispatch de herramientas JSON y razonamiento multi-paso, util para automatizacion de tareas que requieren llamadas a APIs y verificacion de resultados.
- Generacion asistida con decodificacion especulativa: el drafter MTP co-alineado (3.28 GiB, MXFP4) permite acelerar la inferencia en despliegues con llama.cpp.
- Escenarios que requieren contenido sin filtros de rechazo: la proyeccion heretic reversible permite ajustar el comportamiento de rechazo sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para MXFP4 (50.0 GiB): requiere 64 GB+ de VRAM o memoria unificada (RTX PRO 6000 96GB, Apple M2/M3/M4 Max/Ultra 64GB+, A100/H100 80GB) o uso hibrido con --n-cpu-moe.
- VRAM para GSQ-RCO-Q8Trunk (29.33 GiB): encaje en dispositivo unico de 36-48 GB, o en GPU de 24 GB (RX 7900 XTX, RTX 3090/4090) con --n-cpu-moe 20, reportando 31-53 tok/s.
- Drafter MTP: 3.28 GiB adicionales en MXFP4.
- Opciones de despliegue: llama.cpp (formato GGUF, tag llama.cpp); vLLM, TGI y Ollama no disponibles en la informacion.
- Latencia y throughput: 31-53 tok/s en GPU de 24 GB con offload de expertos (--n-cpu-moe 20); resto no disponible.
- No cabe integramente en GPU de consumo sin offload de expertos a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF, 2526 descargas |
| NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF | 51B totales / 7B activos | no disponible | no disponible | GGUF, variante 24 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | modelo base |

La comparativa se limita a las variantes de la misma familia Plato y al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para contrastar con alternativas externas.

## Limitaciones y advertencias

- El recuento de parametros (95B totales, 7B activos) procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en produccion.
- El modelo esta etiquetado como "uncensored" (heretic) con proyeccion de rechazo reversible; esto puede aumentar el riesgo de generar contenido inapropiado y requiere evaluacion de seguridad propia.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Longitud de contexto no disponible.
- La cuantizacion IQ2_XS de los expertos enrutados introduce perdida de precision frente a MXFP4; el tronco quirurgico se promociona a Q8_0 para mitigarla, pero el impacto global no esta medido.
- El despliegue en GPU de 24 GB requiere offload de expertos a CPU, lo que puede incrementar la latencia y depende del ancho de banda de memoria del sistema.
- El proceso de post-entrenamiento (Plato's Key v1) no cuenta con evaluacion independiente publicada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 24 GB: https://huggingface.co/smoothovalrock/NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF
- Gemma-4-13B-Plato-v2-8GB-IQ2_XXS: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v2-8GB-UD-IQ2_XXS-GGUF
- Muse-Glimmer-1.5-Plato-v2.5-ShortThink-Ora: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF
- Qwen4-35B-A3B-Plato-v5.6-16GB-IQ2_XXS: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF
- Gemma-4-13B-Plato-v2-Heretic-Uncensored: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Qwen4-35B-A3B-Plato-v5.6-Heretic-F16: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Qwen4-35B-A3B-Plato-v5.6-Coding: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Gemma-4-26B-Plato-v2: https://huggingface.co/smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF
