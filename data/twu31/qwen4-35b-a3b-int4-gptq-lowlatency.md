# Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-GPTQ-LowLatency es una cuantización INT4 del modelo Qwen4-35B-A3B, desarrollada por el usuario Twu31 sobre los pesos oficiales de Qwen. El modelo base es una arquitectura MoE (Mixture of Experts) con atención dispersa Qwen Sparse Attention y capas Gated DeltaNet, orientada a generación de texto en inglés y chino. Esta versión cuantizada está optimizada específicamente para servir el modelo con baja latencia en vLLM y SGLang sobre GPUs de una sola tarjeta.

El checkpoint resultante ocupa 44,66 GB y combina varias técnicas de cuantización: GPTQ INT4 con grupos de 128 para expertos compartidos y proyecciones de atención, RTN INT4 con grupos de 32 para los expertos enrutados del MoE, INT8 para la cabeza de salida, BF16 para las 30 proyecciones de salida de Gated DeltaNet y pesos FP8 oficiales de Qwen para la tabla n-gram. El repositorio safetensors declara 57.331.821.203 parámetros totales.

Su relevancia actual radica en que permite desplegar un modelo MoE de gran tamaño en una única GPU de 48 GB (RTX 6000 Ada) con latencias de decodificación de 5,92–6,09 ms por token en vLLM, y ofrece variantes opcionales (tabla n-gram en NVFP4, decodificación especulativa MTP-3) que reducen aún más el tiempo por turno y el uso de memoria. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Qwen Sparse Attention (QSA) y capas Gated DeltaNet; cuantización híbrida GPTQ/RTN |
| Parametros totales | 57.331.821.203 (según safetensors); el nombre comercial indica 35B-A3B (35B totales, 3B activos, dato del nombre del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | 4.608 tokens en el perfil de servidor de referencia; perfil A800 probado con 32K (KV cache QSA) |
| Tipos de cuantizacion | GPTQ INT4 grupo-128 (expertos compartidos, Q/K/V/O de QSA, QKV/Z de Gated DeltaNet); RTN INT4 grupo-32 (expertos MoE enrutados); INT8 grupo-128 (cabeza de salida); BF16 (30 proyecciones de salida de Gated DeltaNet); FP8 (tabla n-gram oficial de Qwen); variante NVFP4 para tabla n-gram |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, compatible con GPTQ/Marlin) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención dispersa (Qwen Sparse Attention, QSA) con capas Gated DeltaNet, un mecanismo de estado recurrente que sustituye parte de la atención clásica. La componente MoE enruta tokens hacia expertos especializados, de los cuales solo una fracción (3B parámetros activos según la nomenclatura) se activa por token. Esta ficha describe la cuantización, no el entrenamiento original: no se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta versión cuantizada reside en la estrategia de cuantización heterogénea: los expertos enrutados usan RTN INT4 con grupos de 32 (mayor granularidad para preservar precisión en las rutas activas), mientras que los expertos compartidos y las proyecciones de atención usan GPTQ INT4 grupo-128. La cabeza de salida se mantiene en INT8 y las proyecciones de salida de Gated DeltaNet en BF16 para evitar degradación. Adicionalmente, el autor proporciona una revisión con tabla n-gram en NVFP4 (11,52 GB) que reduce la huella en GPU a 30,96 GiB en A800, y pesos opcionales de decodificación especulativa MTP-3 (drafter de Qwen del 7 de diciembre) que acortan los turnos de 256 tokens un 33,6–35,7 % en vLLM. El despliegue recomendado usa el backend Marlin para el MoE y compilación con CUDA graphs en modo FULL_DECODE_ONLY.

## Capacidades

- Generación de texto en inglés y chino con plantilla de chat de Qwen y modo de razonamiento opcional (etiquetas think, desactivable con `enable_thinking: false`).
- Razonamiento multi-turno y conversación con contexto de hasta 4.608 tokens en el perfil de referencia; hasta 32K con la configuración de KV cache QSA en A800.
- Soporte de tool calling y function calling a través del endpoint OpenAI-compatible de vLLM y SGLang (heredado del modelo base; no se detalla en la model card).
- Capacidades de agente y razonamiento multi-paso (atribuibles al modelo base; la model card no las detalla explícitamente).
- Decodificación especulativa opcional mediante drafter MTP-3 para reducir latencia en salidas largas.
- Servido de baja latencia con una sola secuencia concurrente (`--max-num-seqs 1`) y streaming token a token.
- Soporte de backend Intel XPU en vLLM (mencionado en la model card, sin detalles completos en la información disponible).

## Casos de uso

- Asistente conversacional de baja latencia: con 5,92–6,09 ms por token en vLLM sobre RTX 6000 Ada, el modelo es adecuado para chat interactivo donde el tiempo hasta el primer token (P95 de 59,8 ms) y la fluidez de decodificación son críticos.
- Servicio de texto en una sola GPU de 48 GB: permite desplegar un MoE de 35B en una RTX 6000 Ada sin multi-GPU, reduciendo coste de infraestructura frente a servir el modelo en BF16.
- Generación de respuestas largas con MTP-3: para tareas que producen 256 tokens o más (resúmenes, redacción), el drafter opcional reduce el tiempo de turno un 33,6–35,7 %, adecuado para pipelines batch interactivos.
- Despliegue en A800 con contexto de 32K: el perfil con KV cache QSA y tabla n-gram NVFP4 permite mantener 904.681 tokens en caché con 8 GiB de presupuesto, útil para documentos largos o recuperación aumentada.
- Backend de agentes con tool calling: integrado en vLLM/SGLang con API OpenAI-compatible, puede conectarse a orquestadores de agentes que requieran function calling y streaming.
- Evaluación y prototipado de modelos cuantizados: útil para investigadores que comparan fidelidad de cuantización (88,56 % de acuerdo en siguiente token frente a la variante INT4 por defecto) antes de adoptar una build en producción.
- Atención al cliente bilingüe inglés-chino: el soporte nativo de ambos idiomas cubre mercados asiáticos y anglosajones con un único checkpoint.
- Servicio de inferencia en entornos con restricciones de memoria: la revisión NVFP4 reduce la huella a 30,96 GiB en A800, permitiendo convivir con otras cargas en la misma GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificación (ms/token, mediana) | 5,92–6,09 | vLLM, RTX 6000 Ada 48 GB, batch 1, MTP desactivado |
| Mejora de tiempo por turno vs. build INT4 solo-expertos (vLLM) | 21,4–28,0 % menos tiempo | vLLM, RTX 6000 Ada |
| Mejora de tiempo por turno vs. build INT4 solo-expertos (SGLang) | 19,2–26,1 % menos tiempo | SGLang, RTX 6000 Ada |
| Reducción de turno de 256 tokens con MTP-3 | 33,6–35,7 % | vLLM, dos ejecuciones HTTP |
| P95 de turno completo (chat corto, 96 tokens) | 610,1 ms → 494,3 ms con MTP-3 | vLLM |
| P95 de primer token (chat corto) | 59,8 ms → 65,2 ms con MTP-3 | vLLM |
| Acuerdo de siguiente token con Qwen FP8 oficial | 3,30 puntos porcentuales por debajo de la build de Tech2wild | Fixture de fidelidad |
| Acuerdo de siguiente token (variante NVFP4 vs. INT4 por defecto) | 88,56 % | 236 prefijos fijos, A800 |
| Decodificación A800 (ms/token, mediana) | 6,37 (NVFP4) vs. 6,39 (FP8) | A800, batch 1, chat corto |
| P95 de primer token A800 | 133,98 ms (NVFP4) vs. 129,04 ms (FP8) | A800 |
| Tokens en KV cache con 8 GiB | 904.681 (NVFP4) vs. 339.512 (BF16), 2,66× | Perfil A800 32K QSA |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 44,66 GB de pesos en el checkpoint por defecto; huella en GPU de 39,30 GiB con tabla n-gram FP8 y 30,96 GiB con tabla NVFP4 en A800.
- GPU recomendadas: RTX 6000 Ada 48 GB (perfil de referencia), A800 (perfil 32K con NVFP4), GPUs Ampere en general para la variante NVFP4.
- Cabe en GPU de consumo: no se confirma en la información disponible; 44,66 GB de pesos exceden los 24 GB de una RTX 4090, por lo que no cabe en GPUs consumer de gama alta sin offload.
- Opciones de despliegue: vLLM (build específica 0.35.0rc1.dev354+g8a2b2f0de con CUDA 13.2, torch 2.14.0, transformers 5.25.1, compressed-tensors 0.20.1), SGLang (build Qwen4 Cookbook b69214f35e86050e9e7663fefb0836c2b630b323; el wheel 1.0.0 de PyPI rechazó qwen4_moe), backend Intel XPU en vLLM.
- Latencia y throughput: 5,92–6,09 ms/token en vLLM sobre RTX 6000 Ada con una sola secuencia; 6,37 ms/token en A800 con NVFP4. El perfil de referencia limita a `--max-num-seqs 1` y 4.608 tokens de contexto.
- Requisitos de software: Python 3.12, Linux x86-64, driver NVIDIA compatible con CUDA 13.2, `--trust-remote-code` para el tokenizer original de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency | 57,3B totales (3B activos, según nombre) | 4.608 (hasta 32K en perfil A800) | INT4/INT8/BF16/FP8 híbrida | Apache 2.0 | Hugging Face, 820 descargas |
| Tech2wild (build INT4 solo-expertos, citada en la model card) | no disponible | no disponible | INT4 (solo expertos) | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (modelo base, FP8 oficial) | 35B-A3B (según nombre) | no disponible | FP8 | Apache 2.0 | Hugging Face (oficial) |

La comparativa con alternativas de la misma categoría (otros MoE cuantizados INT4 para una sola GPU) no está disponible en la información proporcionada más allá de la build de Tech2wild citada como referencia de latencia y fidelidad.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Fidelidad reducida frente al modelo oficial: el acuerdo de siguiente token es 3,30 puntos porcentuales inferior al de la build de Tech2wild en el fixture de fidelidad, lo que implica mayor riesgo de degradación en tareas sensibles a la precisión.
- Contexto efectivo de 4.608 tokens en el perfil de referencia; contextos mayores requieren configuraciones específicas (KV cache QSA, 32K en A800) no probadas en todas las GPU.
- Concurrencia limitada: el perfil de referencia sirve una sola secuencia (`--max-num-seqs 1`), por lo que el throughput agregado es bajo para cargas multiusuario.
- Requiere builds muy específicas de vLLM y SGLang (revisiones fijadas) y CUDA 13.2; el wheel estándar de SGLang 1.0.0 falla con `qwen4_moe`.
- La cuantización INT4 puede introducir sesgos y alucinaciones adicionales respecto al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B; conviene revisar la licencia oficial enlazada.
- El repositorio tiene solo 1 like y 820 descargas, con fecha de creación en diciembre de 2026; es una build de terceros no oficial, sin el respaldo del equipo de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
- README con comandos y perfiles A800: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/527bacef9da5f80b8623c5295c7c51cdf10bd3ea/README.md
- Perfil A800 32K QSA: inference/a800-32k-qsa.md (en el repositorio)
- Quickstart Python y SGLang: inference/quickstart.md (en el repositorio)
- Benchmarks en proceso: evaluation/ada-int4-benchmarks.json (en el repositorio)
- Revisión g128-original: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g128-original
- Pesos MTP-3: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/fb4ebc73fb4572d1a1791405dd50d29c43596c05
- Instalación de vLLM por revisión: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/#install-specific-revisions
