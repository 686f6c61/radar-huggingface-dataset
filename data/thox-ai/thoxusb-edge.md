# Thox-ai/ThoxUSB-Edge

## Resumen

ThoxUSB-Edge es un ajuste fino (SFT) del modelo Qwen3.5-0.8B desarrollado por Thox-ai, orientado a su programa de dispositivos de borde (edge) de la familia THOX. El modelo está pensado para ejecutarse en hardware de muy baja capacidad —placas Allwinner A733 con 4 o 12 GB de RAM, o incluso hosts modestos— y se distribuye tanto en safetensors como en formato GGUF cuantizado Q4_K_M de 529 MB, compatible con llama.cpp y Ollama. La información de la model card disponible es escasa y en parte contradictoria: el repositorio se identifica como ThoxUSB-Edge, pero el contenido del README corresponde en gran medida a una ficha de ThoxAssist-0.8B, con la que comparte base y artefactos.

El modelo parte de una arquitectura Qwen3.5 (tag `qwen3_5_text`) con aproximadamente 752 millones de parámetros según los metadatos del Hub (la model card cita 873M en su texto descriptivo). Su propuesta de valor es el despliegue local-first en dispositivos con recursos limitados, con licencia Apache-2.0 y soporte declarado para contextos de hasta 32.768 tokens en las configuraciones de mayor memoria. Es relevante para quienes necesitan un asistente conversacional pequeño, ejecutable sin GPU y sin conexión, aunque su estado es explícitamente experimental.

La model card advierte que no se publican registros de entrenamiento, validación en dispositivo ni benchmarks medidos para esta build concreta en su sección original, si bien la página incluye una evaluación estándar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama. Los resultados son modestos (GSM8K 22,7 %, MATH L1–4 26,0 %, ARC-Challenge 64,0 %) y el soporte de tool calling nativo no está disponible en el artefacto Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag `qwen3_5_text`), ajuste fino SFT |
| Parámetros totales | 752.393.024 (metadatos Hub); la model card cita 873M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir, 4 GB) / 32.768 tokens (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantización | Q4_K_M (GGUF); safetensors en precisión original |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,50 GB) y GGUF Q4_K_M (529 MB); Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5. Según la model card, el ajuste se realizó sobre corpus de chat y de uso de herramientas/agentes propios de THOX ("THOX chat and agent/tool-use corpora"), orientados al programa de dispositivos de la compañía. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO; tampoco se publica registro de entrenamiento para esta build.

La innovación principal no reside en la arquitectura, sino en el empaquetado y la optimización para el borde: cuantización Q4_K_M que reduce el modelo a 529 MB, contextos configurables según la memoria del dispositivo (8.192 tokens con 1.313 MB de pico en ThoxAir; 32.768 tokens con 3.048 MB de pico en ThoxMini/ThoxClip/ThoxKey) y compatibilidad verificada con Ollama 0.40.17. La model card menciona el ecosistema "meshstack" y "thoxos" en las etiquetas, aunque no se detalla su función técnica.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat multi-turno.
- Razonamiento aritmético y matemático básico (GSM8K 22,7 %, MATH niveles 1–4 26,0 %).
- Razonamiento de sentido común y científico a nivel de ARC-Challenge (64,0 %).
- Ejecución en dispositivo sin conexión (local-first), con pesos cuantizados de 529 MB.
- Soporte de contexto largo relativo a su tamaño: hasta 32.768 tokens en dispositivos con 12 GB de RAM.
- Compatibilidad con llama.cpp y Ollama (incluido `ollama run`).
- Tool calling / function calling: la model card indica explícitamente "tool calls not supported" en el artefacto Ollama evaluado.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: la evaluación se ejecutó sin modo thinking; no se documenta soporte de etiquetas think.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Asistente conversacional en dispositivos THOX: el modelo está diseñado para ejecutarse en placas Allwinner A733 con 4–12 GB de RAM, gestionando diálogos multi-turno con un pico de 1,3–3,0 GB de memoria; encaja en asistentes de voz o chat integrados en hardware propio.
- Automatización de hogar y domótica local: al ejecutarse sin conexión y con contexto de hasta 32.768 tokens, puede mantener el estado de una sesión larga de comandos e interpretar instrucciones en lenguaje natural en un hub doméstico.
- Procesamiento de texto en el borde para privacidad: clasificación, resumen o extracción de entidades sobre documentos locales sin enviar datos a la nube, aprovechando la licencia Apache-2.0 y el tamaño reducido.
- Prototipado rápido de asistentes embebidos: con `ollama run` y un GGUF de 529 MB, sirve para validar flujos conversacionales en prototipos antes de escalar a modelos mayores.
- Educación y demostraciones de IA en dispositivo: su bajo requisito de memoria permite desplegarlo en aulas o talleres con hardware modesto para ilustrar inferencia local.
- Filtrado y enrutamiento de consultas en pipelines edge: puede actuar como primera etapa que clasifica o reformula peticiones antes de reenviarlas a un modelo mayor en la nube, reduciendo coste y latencia.
- Sustituto ligero en entornos con GPU limitada: para tareas de generación de texto corto donde no se requiere tool calling ni razonamiento complejo, cabe en CPU y en GPUs de consumo muy básicas.

## Benchmarks y rendimiento

Evaluación estándar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama (150 ítems por conjunto, Ollama 0.40.17, sin modo thinking, semilla por ítem, prompt de sistema plano). La columna base figura como "not measured" en la model card.

| Test | Base | ThoxAssist-0.8B (Q4_K_M) |
|---|---|---|
| GSM8K accuracy | no medido | 22,7 % |
| MATH L1–4 accuracy | no medido | 26,0 % |
| ARC-Challenge accuracy | no medido | 64,0 % |
| GSM8K mediana de tokens de respuesta | no medido | 808 |
| MATH mediana de tokens de respuesta | no medido | 1.169 |
| ARC mediana de tokens de respuesta | no medido | 423 |
| Tool calls (nativo / exacto) | no disponible | no soportado |

La propia model card advierte que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates. No se han publicado resultados comparativos adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1.313 MB de pico con contexto de 8.192 tokens (ThoxAir, 4 GB); 3.048 MB de pico con contexto de 32.768 tokens (ThoxMini, ThoxClip, ThoxKey, 12 GB).
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y SoC de borde (Allwinner A733). Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque no es su objetivo.
- Cabe en GPU de consumo: sí, en todas las actuales; también en CPU y en placas SBC con 4 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxassist-0.8b`), llama.cpp (`llama-cli` con el GGUF Q4_K_M), y descarga directa vía `hf download`. Requiere builds de llama.cpp/Ollama con soporte para la arquitectura Qwen3.5.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxUSB-Edge (ThoxAssist-0.8B) | ~752M (873M según card) | 8.192–32.768 | Apache-2.0 | safetensors, GGUF Q4_K_M | Ajuste SFT para dispositivos THOX; tool calling no soportado en Ollama |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 | safetensors | Modelo base del que deriva; sin evaluación publicada en la card |
| Alternativas de ~1B para edge | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se han publicado comparativas con otros modelos en la información disponible; la única referencia directa es el modelo base Qwen3.5-0.8B, cuyos resultados no se midieron en la evaluación estándar THOX.

## Limitaciones y advertencias

- Estado experimental: la model card declara explícitamente "EXPERIMENTAL" y advierte que no se publican registros de entrenamiento ni validación en dispositivo para esta build.
- Tool calling no soportado: el artefacto Ollama no declara la capacidad de herramientas y la evaluación indica "tool calls not supported", lo que limita su uso como agente.
- Rendimiento modesto en razonamiento: GSM8K 22,7 % y MATH L1–4 26,0 % son cifras bajas; no es adecuado para tareas matemáticas o de razonamiento complejo.
- Riesgo de alucinación: inherente a modelos de este tamaño; la model card no documenta mitigaciones específicas.
- Idioma: solo inglés declarado; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto limitado en el dispositivo más pequeño: 8.192 tokens en ThoxAir frente a 32.768 en el resto.
- Respuestas largas: medianas de 808–1.169 tokens en GSM8K y MATH, lo que puede penalizar la latencia en hardware de borde.
- Inconsistencias en la documentación: el repositorio se llama ThoxUSB-Edge pero el README corresponde a ThoxAssist-0.8B; el recuento de parámetros difiere entre metadatos (752M) y card (873M).
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar el texto de licencia y el NOTICE heredado del modelo base.
- Evaluación limitada: conjuntos de 150 ítems medidos en un solo PC, con márgenes de ±4 a ±7 puntos; los resultados deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxUSB-Edge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ficha relacionada (ThoxAssist-0.8B): https://huggingface.co/Thox-ai/ThoxAssist-0.8B
- Descarga del GGUF: https://huggingface.co/Thox-ai/ThoxAssist-0.8B/resolve/main/ThoxAssist-0.8B.Q4_K_M.gguf
- Ollama: https://ollama.com/Thox-ai/thoxassist-0.8b
- llama.cpp: https://github.com/ggml-org/llama.cpp
