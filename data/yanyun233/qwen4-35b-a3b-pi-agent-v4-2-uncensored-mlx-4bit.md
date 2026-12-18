# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit es una exportación cuantizada en formato MLX de 4 bits mixta del modelo Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos. El modelo ha sido ajustado mediante una LoRA de tipo Pi-Agent (orientada a razonamiento agéntico y uso de herramientas) y posteriormente modificado con ediciones "uncensored" (técnicas de abliteración) para eliminar restricciones de rechazo en las respuestas. Lo publica el usuario Yanyun233 en Hugging Face bajo licencia Apache 2.0.

La relevancia de esta variante radica en su formato nativo para Apple Silicon (MLX), con una mezcla de precisión que mantiene las capas densas y los puntos de edición en 8 bits mientras cuantiza los expertos enrutados a 4 bits, lo que permite ejecutar un modelo MoE de 35B en Macs con 48 GB o 64 GB de memoria unificada. Además, conserva la torre de visión sin cuantizar (BF16), cabecera MTP de decodificación especulativa y shards PLE, lo que habilita capacidades multimodales y aceleración de inferencia en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención GDN/QSA, hyper-connections, MTP y torre de visión |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según nombre A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit mixta: 8-bit affine (densas), 6-bit affine (lm_head), 4-bit affine (expertos enrutados, PLE), BF16 (visión, routers, norms) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 8 shards, 3.259 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de expertos enrutados (`switch_mlp`), atención de tipo GDN y QSA, hyper-connections y una cabecera MTP (Multi-Token Prediction) para decodificación especulativa. Incluye además una torre de visión para entrada multimodal y un mecanismo PLE (n-gram embedding) con 128 shards. Sobre este base se aplicó la LoRA `jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA` (revisión `08c9142`), que afecta a 310 objetivos en capas densas, orientada a comportamiento agéntico. Posteriormente se aplicaron ediciones híbridas "uncensored" (44 sitios de edición en capas densas y expertos enrutados) derivadas de los modelos Heretic de `yanauto` y `OS-Software`.

La cuantización MLX 4-bit mixta sigue el esquema de referencia `oQ4e-mtp` de OXIL: las proyecciones densas (GDN, QSA, experto compartido, hyper-connections, `embed_tokens`, PLE key/val, MTP dense) se mantienen en 8-bit affine (grupo 64, 128 para experto compartido); la cabeza de salida `lm_head` en 6-bit affine; los expertos enrutados en 4-bit affine (grupo 64); los embeddings PLE en 4-bit affine (grupo 32); y la torre de visión, routers, norms y conv1d en BF16 sin cuantizar. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado a flujos agénticos mediante el ajuste Pi-Agent.
- Soporte de tool calling / function calling (heredado del ajuste Pi-Agent y del modelo base).
- Capacidades multimodales de visión (torre de visión conservada en BF16, entrada de imágenes).
- Decodificación especulativa mediante cabecera MTP integrada.
- Multilingüe limitado a inglés (en) y chino (zh).
- Modo "uncensored": el modelo ha sido abliterado para reducir rechazos, lo que amplía la generación en dominios restringidos a costa de posibles sesgos y menor alineación.
- Compatible con el runtime OXIL y `mlx-lm` para Apple Silicon.

## Casos de uso

- Agentes autónomos en macOS: el modelo puede ejecutar bucles de razonamiento multi-paso y tool calling en local sobre Apple Silicon, integrándose en pipelines de agentes que requieren privacidad de datos sin enviar información a la nube.
- Asistencia de código en local: con soporte de function calling y 35B de capacidad MoE, puede integrarse en editores o CLI para autocompletado y refactorización en máquinas con 48-64 GB de memoria unificada.
- Procesamiento multimodal de documentos: la torre de visión en BF16 permite extraer información de capturas, diagramas o imágenes junto con texto, útil en pipelines de análisis documental en local.
- Investigación en alineación y seguridad: al ser una variante abliterada, sirve como caso de estudio para evaluar el impacto de eliminar restricciones de rechazo en modelos MoE.
- Prototipado de asistentes conversacionales multilingües (en/zh) con contexto largo, aprovechando la ventana del modelo base (longitud exacta no disponible).
- Evaluación de cuantización mixta MLX: útil para comparar rendimiento entre precisiones 4/6/8-bit y BF16 en tareas de razonamiento y visión sobre hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 35,2 GB en disco; se recomienda Mac con 48 GB o 64 GB de memoria unificada para inferencia cómoda con overhead de KV cache y visión.
- GPU recomendadas: Apple Silicon (M-series Pro/Max/Ultra) con memoria unificada ≥48 GB. No es ejecutable en GPUs NVIDIA/AMD en este formato MLX.
- Cabe en GPU de consumo: no en GPUs de consumo estándar (RTX 4090 24 GB insuficiente para 35 GB de pesos); sí en Mac Studio/MacBook Pro de gama alta.
- Opciones de despliegue: OXIL (`oxil serve`), `mlx-lm`. Existen variantes GGUF para llama.cpp/Ollama/LM Studio y una variante NVFP4 para NVIDIA Blackwell publicadas por el mismo autor.
- Latencia y throughput: no disponibles; la cabecera MTP y los shards PLE están diseñados para acelerar la decodificación en OXIL.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 4-bit / Apple Silicon | Abliterado, visión, MTP |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors completo | Sin ajuste agéntico ni abliteración |
| Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 4-bit / Apple Silicon | Variante estándar sin ediciones uncensored |
| Qwen4-35B-A3B-Pi-Agent-v4-Basalt | 35B totales / ~3B activos | no disponible | Apache 2.0 | NVFP4 / NVIDIA Blackwell | Variante con DFlash2 + MTP + visión |

## Limitaciones y advertencias

- El proceso de abliteración reduce la alineación de seguridad: el modelo puede generar contenido restringido, sesgado o inapropiado, lo que requiere filtros adicionales en producción.
- Riesgo de alucinación estándar en modelos de lenguaje; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Soporte idiomático limitado a inglés y chino; el rendimiento en castellano no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado.
- El formato MLX 4-bit es específico de Apple Silicon; no es portable directamente a CUDA sin reconvertir.
- El recuento de parámetros no está verificado y la longitud de contexto no está documentada en la información disponible.
- Al ser una cuantización mixta, puede haber degradación de calidad respecto al modelo base en tareas sensibles a precisión (matemáticas, código complejo).

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Variante estándar MLX: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- Variante GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Variante Basalt (NVIDIA Blackwell): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt
- Repositorio GitHub con benchmarks y scripts: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Fuente Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Fuente Heretic v3 GGUF: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Runtime OXIL: https://github.com/oxil-ai/oxil
