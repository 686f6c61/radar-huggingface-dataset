# ssfdre38/gemma4.5-turbo-gguf

## Resumen

Gemma 4.5 Turbo es una familia de modelos cuantizados en formato GGUF derivada de los Gemma 4 de Google (referencias `gemma-4-E2B-it`, `gemma-4-E4B-it`, `gemma-4-26B-A4B-it` y `gemma-4-31B-it`), publicada por el usuario `ssfdre38` bajo licencia Apache 2.0. No es un modelo entrenado desde cero: es una reempaquetado y optimización algebraica de los pesos originales en BF16 antes de aplicar la cuantización `IQ4_XS`, mediante la herramienta propia `haven-bake` (C++20, AVX2). El objetivo es reducir el peso en disco, eliminar tensores muertos y mitigar los "acantilados" de cuantización a 4 bits que afectan a Gemma 4 cuando se cuantiza de forma ingenua.

La familia cubre cuatro escalas: dos modelos pequeños densos (E2B y E4B), un modelo MoE de 26B con 4B activos (26B-A4B) y un denso de 31B. Todos preservan el codificador de visión multimodal (`mmproj`) y el modo "thinking". El modelo base más grande listado tiene 25.233.142.046 parámetros reales en safetensors (25,2B), coherente con el 26B-A4B MoE.

La relevancia actual radica en que ofrece inferencia multimodal en CPU y GPU de gama media con pesos que caben desde 3,99 GiB (E2B) hasta 16,82 GiB (31B), con mejoras de perplejidad verificadas frente a la cuantización estándar (hasta -0,882 PPL en el 26B-A4B) y compatibilidad directa con Ollama, llama.cpp y haven-cpp. Es una opción práctica para desplegar modelos tipo Gemma 4 en hardware limitado sin renunciar a visión ni a razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), variantes densas y MoE; atención con SWA y capas shared-KV en E2B/E4B |
| Parametros totales | 25.233.142.046 (modelo base 26B-A4B); familia: E2B, E4B, 26B-A4B, 31B |
| Parametros activos | 4B en la variante 26B-A4B (MoE); no disponible para el resto |
| Longitud de contexto | no disponible (los benchmarks usan `n_ctx=512` y `num_ctx=2048`) |
| Tipos de cuantizacion | IQ4_XS (4 bits); pesos fuente en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + `mmproj` multimodal); safetensors en el modelo base |

## Arquitectura y entrenamiento

La familia sigue la arquitectura Gemma 4 de Google, con variantes densas (E2B, E4B, 31B) y una variante Mixture-of-Experts (26B-A4B con 4B activos). Gemma 4 introduce particularidades que complican la cuantización: tensores placeholder shared-KV muertos en E2B (20 capas, 60 tensores) y E4B (18 capas, 54 tensores), escalas separadas de router y expertos en el MoE (`ffn_gate_inp.scale`, `ffn_down_exps.scale`), y gammas de RMSNorm aprendidas que alcanzan valores de 450x a 900x, generando outliers que degradan la cuantización a 4 bits.

El autor no entrena el modelo: aplica una optimización algebraica exacta sobre los pesos BF16 originales con `haven-bake` antes de cuantizar a `IQ4_XS`. Las transformaciones incluyen eliminación de tensores muertos, plegado de escalas MoE en los pesos, y una rotación de Hadamard QuaRot R2 sobre la dimensión de cabeza (`V → O`) en las capas SWA (24/24 en E4B, 25/30 en 26B-A4B, 50/60 en 31B, saltando capas `k_eq_v`). Como la V-RMSNorm de Gemma 4 no tiene parámetros y la matriz de Hadamard es ortogonal, la rotación se cancela en tiempo de ejecución con coste cero. La edición "Turbo" nativa añade además una transformada rápida de Walsh-Hadamard (FWHT) por bloques de 256/64 sobre proyecciones Q/K/V, FFN y MoE, que aplana los crest factors y reduce la divergencia KL frente a BF16 entre un 19% y un 44%. No se documentan datos de entrenamiento (tokens, composición, RLHF/DPO) porque el modelo hereda los del Gemma 4 original, no disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento con modo "thinking" preservado.
- Comprensión de imágenes (visión multimodal) mediante el codificador `mmproj` incluido en todos los tags de Ollama.
- Inferencia en CPU pura (verificada en Intel Xeon E-2236 sin GPU) y en GPU NVIDIA (L4 24 GB, 100% residente en VRAM para las cuatro tallas).
- Aceleración en TPU Google Cloud v6e Trillium (hasta 18.512 tok/s reportados).
- Compatibilidad con tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.
- Despliegue out-of-the-box en Ollama, llama.cpp y haven-cpp con el modo `--mode stock`.

## Casos de uso

- Asistente multimodal en local: usar `ollama run ssfdre38/gemma4.5-turbo "describe this image" /ruta/imagen.jpg` para describir o analizar imágenes en un portátil o servidor sin GPU, gracias a los 3,99-5,63 GiB de los modelos E2B/E4B.
- Procesamiento de documentos con OCR semántico: el codificador de visión permite extraer información de capturas, facturas o diagramas en pipelines por lotes ejecutados en CPU, donde el 26B-A4B ofrece mayor calidad con 14,21 GiB.
- Chat de atención al cliente en entornos con recursos limitados: los modelos E4B (9,93 tok/s de decode en CPU) permiten servir conversaciones multi-turno en servidores modestos sin GPU dedicada.
- Prototipado rápido en estaciones de trabajo: el tag `:latest` (E4B) arranca en Ollama con un solo comando, ideal para validar ideas de producto antes de escalar a modelos mayores.
- Inferencia en GPU de gama media: el 31B denso (16,82 GiB) cabe en una NVIDIA L4 de 24 GB y permite ejecutar el modelo insignia con visión y thinking en una sola tarjeta.
- Despliegue en TPU para serving de alto throughput: la edición Turbo nativa con FWHT se alinea con la cuantización W8A8 INT8 de TPU v6e, alcanzando hasta 18.512 tok/s en escenarios de alto volumen.
- Investigación en cuantización: los scripts `haven-bake` y `merge_g45_mmproj.py` permiten reproducir y auditar las transformaciones algebraicas sobre los pesos BF16 de Gemma 4.

## Benchmarks y rendimiento

Perplejidad en CPU (llama-perplexity, `n_ctx=512`, Intel Xeon E-2236, 6C/12T, AVX2):

| Modelo | PPL original gemma4-turbo | PPL Gemma 4.5 Stock | Mejora | GGUF texto | GGUF multimodal |
|---|---|---|---|---|---|
| E2B | 8,6825 | 8,6825 | 0,0000 (60 KV muertos eliminados) | 3,07 GiB | 3,99 GiB |
| E4B | 6,2341 | 5,9685 | -0,266 | 4,71 GiB | 5,63 GiB |
| 26B-A4B MoE | 33,9742 | 33,0918 | -0,882 | 13,10 GiB | 14,21 GiB |
| 31B Dense | 11,7080 | 10,9936 | -0,714 | 15,70 GiB | 16,82 GiB |

Throughput en Ollama CPU (`POST /api/chat`, `think: false`, `num_ctx: 2048`):

| Tag Ollama | Tamano | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|
| `:e2b` | 4,3 GB | 116,91 | 18,89 |
| `:e4b` (`:latest`) | 6,0 GB | 61,65 | 9,93 |
| `:26b` | 15 GB | 55,29 | 11,63 |
| `:31b` | 18 GB | 8,81 | 1,80 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: E2B 3,99 GiB (8 GB+ RAM), E4B 5,63 GiB (10 GB+ RAM), 26B-A4B 14,21 GiB, 31B 16,82 GiB.
- GPU recomendadas: NVIDIA L4 24 GB verificada con las cuatro tallas al 100% en VRAM; GPUs consumer de 8-16 GB pueden alojar E2B, E4B y potencialmente el 26B-A4B con offload parcial.
- Cabe en GPU consumer: sí para E2B y E4B en tarjetas de 8 GB o más; el 31B requiere 24 GB para residencia completa.
- Opciones de despliegue: Ollama, llama.cpp, haven-cpp (AVX2 CPU y OpenXLA PJRT TPU) y endpoints compatibles.
- Latencia/throughput: verificado en CPU con 116,91 tok/s de prefill y 18,89 tok/s de decode en E2B; en TPU v6e Trillium hasta 18.512 tok/s (condiciones no detalladas).
- Aceleración TPU: Google Cloud TPU v6e Trillium soportada por la edición Turbo nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4.5 Turbo (este) | 25,2B (26B-A4B MoE) | no disponible | Apache 2.0 | GGUF IQ4_XS | Optimización algebraica, multimodal, CPU/GPU/TPU |
| Gemma 4 original (Google) | E2B, E4B, 26B-A4B, 31B | no disponible | Apache 2.0 | BF16 safetensors | Pesos sin optimizar; mayor huella y PPL superior en 4 bits |
| gemma4-turbo (cuantización estándar) | mismas tallas | no disponible | Apache 2.0 | GGUF IQ4_XS | Referencia de PPL; peor rendimiento en E4B/26B/31B |

No se dispone de datos de benchmarks estándar para comparar con alternativas de otros fabricantes (Llama, Qwen, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del Gemma 4 original de Google, no documentados aquí.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo "thinking" no elimina este riesgo.
- La ventana de contexto real no está documentada; los benchmarks usan 512 y 2048 tokens, por lo que no se garantiza un contexto largo.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe más allá de la del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del Gemma 4 original de Google para el modelo base.
- La edición Turbo nativa requiere `haven-cpp` para aprovechar las transformaciones FWHT; en Ollama/llama.cpp solo funciona la edición Stock.
- El tag `:31b` muestra un decode de solo 1,80 tok/s en CPU, lo que lo hace poco práctico para uso interactivo sin GPU.
- El repositorio tiene 122,2 GB y 0 likes, con 5.110 descargas; la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ssfdre38/gemma4.5-turbo-gguf
- Repositorio haven-cpp: https://github.com/ssfdre38/haven-cpp
- Modelo base (26B-A4B): https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base (E2B): https://huggingface.co/google/gemma-4-E2B-it
- Modelo base (E4B): https://huggingface.co/google/gemma-4-E4B-it
- Modelo base (31B): https://huggingface.co/google/gemma-4-31B-it
