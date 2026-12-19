# patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-REAP192-GGUF es una cuantización GGUF de un modelo derivado de DeepSeek-V4.1-Flash-1017, publicado por el usuario patrickbdevaney. Se trata de un modelo de arquitectura MoE (mixture of experts) al que se han podado los expertos enrutados de 384 a 192 por capa mediante la técnica REAP (expert pruning), y que se distribuye en un único nivel de cuantización GGUF denominado L3, con un tamaño de 85,6 GiB (91,9 GB en el repositorio, que incluye el proyector de visión mmproj y el drafter especulativo DSpark).

El modelo está diseñado específicamente para ejecutarse en una única máquina con 128 GB de memoria unificada y una unidad NVMe local. La característica más destacable es que las tablas Engram (189 GiB) se leen desde NVMe en lugar de residir en RAM, lo que permite servir un modelo de 280.050.599.024 parámetros en hardware con memoria limitada como una Jetson AGX Thor. Sin embargo, requiere un fork específico de llama.cpp, por lo que no es compatible con llama.cpp estándar, LM Studio ni Ollama.

Es relevante ahora porque demuestra una vía práctica de despliegue local de modelos MoE de gran tamaño mediante poda de expertos, cuantización agresiva (2,46 bpb) y almacenamiento externo de tablas de embeddings. No obstante, el propio autor indica que ha sido superado por DeepSeek-V4.1-Flash-1214 y que, dentro de la familia 1017, el build U312 es más fiel al modelo sin podar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), derivada de DeepSeek-V4.1-Flash-1017, con poda REAP a 192 de 384 expertos enrutados por capa |
| Parametros totales | 280.050.599.024 (metadatos del Hub, modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16K (configuración de servicio en el script de arranque; no se especifica el máximo nativo) |
| Tipos de cuantizacion | GGUF L3 (2,46 bpb, 85,6 GiB); mmproj en bf16; drafter DSpark en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 emplea una arquitectura MoE con 384 expertos enrutados por capa. Esta versión aplica poda de expertos REAP para reducir a 192 expertos enrutados por capa, lo que reduce el tamaño del modelo a costa de cierta pérdida de fidelidad respecto al original. La cuantización L3 resultante tiene 2,46 bits por peso (bpb) y ocupa 85,6 GiB.

Una innovación técnica clave es el uso de tablas Engram de 189 GiB que se leen desde NVMe mediante un fork de llama.cpp (rama `deepseek-v4.1-reap-thor`), de modo que no consumen RAM. El repositorio incluye además un proyector de visión (mmproj) en bf16 de 1,0 GB para entrada de imágenes y un drafter especulativo DSpark en Q8_0 de 8,0 GB que acelera la decodificación. El autor no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante el proyector mmproj incluido.
- Razonamiento y generación de código: el autor reporta un top-1 de acuerdo con el modelo sin podar de 0,97 en el dominio de código.
- Soporte de tool calling / function calling: el autor menciona evaluación de decisiones de tool-call (kl32 de 0,0649 en U312 frente a 0,1469 en esta familia).
- Decodificación especulativa mediante el drafter DSpark, con tasas de aceptación del 73–81 %.
- Capacidades multilingües limitadas: el autor reporta un top-1 de 0,50 en el dominio multilingüe, el más débil de todos.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en Jetson AGX Thor: el modelo está optimizado para una única máquina con 128 GB de memoria unificada y NVMe local, donde alcanza 12,3–12,5 tok/s de decodificación (17,3–20,7 tok/s con el drafter DSpark) y 159 tok/s de prefill con prompts de 1,8K tokens.
- Asistente conversacional con entrada de imágenes: el proyector mmproj permite procesar imágenes junto con texto en un pipeline image-text-to-text, adecuado para tareas de descripción o análisis visual en local.
- Generación de código en entornos con recursos limitados: el dominio de código es el más robusto (top-1 de 0,97 frente al modelo sin podar), aunque el autor advierte de que esta familia presenta más bucles en código largo (truncación de 0,116 frente a 0,163 en U312).
- Evaluación e investigación de técnicas de poda de expertos: el repositorio documenta métricas de fidelidad (top-1 0,7725, kl32 0,508) y comparativas con otros builds, lo que lo convierte en material de estudio para investigar REAP y cuantización extrema.
- Servicio OpenAI-compatible en local: el script de arranque expone un endpoint en el puerto 8080 con contexto de 16K, integrable en aplicaciones que consuman API compatible con OpenAI.
- Prototipado de decodificación especulativa: el drafter DSpark incluido permite medir y validar técnicas de speculative decoding en hardware de borde.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificacion (256 tokens, chat) | 12,3–12,5 tok/s (Jetson AGX Thor) |
| Decodificacion con drafter DSpark | 17,3–20,7 tok/s (aceptacion 73–81 %) |
| Prefill | 159 tok/s (prompt de 1,8K tokens); 147 tok/s (5,9K tokens) |
| Acuerdo top-1 con modelo sin podar (180.224 tokens held-out) | 0,7725 (umbral de release 0,78: fallido) |
| kl32 | 0,508 |
| Dominio mas debil (multilingue) top-1 | 0,50 |
| Dominio mas fuerte (codigo) top-1 | 0,97 |

Comparativa interna de la familia 1017 (medida en Thor): este REAP192 obtiene kl32 de 0,764 y tasa de aprobación agrupada de 0,407, frente a kl32 de 0,490 y 0,460 del build U312. El REAP192 decodifica más rápido (12,3–12,5 frente a 9,0 tok/s) y ocupa menos (91,9 frente a 104,8 GB).

## Requisitos de hardware

- VRAM/memoria estimada: 91,9 GB para los tres shards GGUF; 1,0 GB adicionales para el mmproj; 8,0 GB opcionales para el drafter DSpark. Las tablas Engram (202,8 GB) requieren NVMe local, no RAM.
- Memoria objetivo: una máquina con 128 GB de memoria unificada; en Jetson AGX Thor quedan 25 GiB libres de 122 sirviendo a 16K con el mmproj.
- GPU recomendadas: Jetson AGX Thor (sm_110) es el objetivo medido. El autor ha publicado recetas de portabilidad (no probadas) para DGX Spark, RTX 50/40/30, multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- No cabe en GPU de consumo convencional: 85,6 GiB de pesos superan la VRAM de cualquier tarjeta consumer actual.
- Opciones de despliegue: exclusivamente el fork de llama.cpp `deepseek-v4.1-reap-thor` del autor. No es compatible con llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: 12,3–12,5 tok/s de decodificación y 159 tok/s de prefill en Jetson AGX Thor; con DSpark, 17,3–20,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-REAP192-GGUF (este) | 280.050.599.024 (base) | 16K en servicio | kl32 0,764; aprobacion 0,407; 12,3–12,5 tok/s | MIT | GGUF, fork llama.cpp |
| DeepSeek-V4.1-Flash-1017-U312-GGUF | no disponible | no disponible | kl32 0,490; aprobacion 0,460; 9,0 tok/s | MIT | GGUF, fork llama.cpp |
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF | no disponible | no disponible | recomendado por el autor como sustituto | MIT | GGUF, fork llama.cpp |
| DeepSeek-V4.1-Flash-1017 (base sin podar) | 280.050.599.024 | no disponible | referencia de fidelidad | no disponible | safetensors |

El autor recomienda DeepSeek-V4.1-Flash-1214 para nuevos despliegues y, dentro de la familia 1017, el build U312 por su mayor fidelidad al modelo sin podar.

## Limitaciones y advertencias

- El release L3 falló su puerta de calidad pre-registrada: top-1 de 0,7725 frente a un mínimo de 0,78 (IC 95 %: 0,712–0,829). Se publicó como "near-miss".
- El dominio multilingüe es débil (top-1 de 0,50); el autor desaconseja su uso en idiomas distintos del inglés y el chino.
- Requiere un fork específico de llama.cpp; no funciona con llama.cpp estándar, LM Studio ni Ollama.
- Las tablas Engram (202,8 GB) deben construirse manualmente a partir de los shards 47/48 del modelo base y residen en NVMe, lo que añade complejidad de despliegue.
- El modelo está superado por DeepSeek-V4.1-Flash-1214 y, dentro de 1017, por U312 en fidelidad y tasa de aprobación de tareas.
- La poda de expertos introduce divergencia respecto al modelo original, con mayor riesgo de alucinación y degradación en tareas que dependan de expertos eliminados.
- Las recetas de portabilidad a otras GPU están investigadas pero no probadas.
- Licencia MIT: permite uso comercial, pero el modelo base y sus derivados pueden estar sujetos a las condiciones del modelo original de DeepSeek.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Repositorio de evaluación y portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Documento S10: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/S10_WRITEUP.md
- Puntuaciones de evaluación U312: https://huggingface.co/datasets/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-eval-scores
- Build U312 GGUF: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF
- Build U312 Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Sustituto recomendado 1214: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
