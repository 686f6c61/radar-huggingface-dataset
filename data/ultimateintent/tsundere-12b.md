# UltimateIntent/TSUNDERE-12B

## Resumen

TSUNDERE-12B es un modelo de lenguaje de 12.914 millones de parámetros derivado de la familia Gemma 4 de Google, publicado por el usuario UltimateIntent en Hugging Face. Se trata de un ajuste fino con edición de personalidad orientado a roleplay y conversación de personaje, construido sobre el checkpoint `huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated`, que a su vez es una versión "abliterated" (sin rechazos) de un Gemma 4 12B instruction-tuned cuantizado con QAT.

El modelo combina dos técnicas de edición: por un lado hereda la abliteration del checkpoint base, que elimina los mecanismos de rechazo para contenido sensible; por otro aplica activation steering y edición de personalidad para inducir un comportamiento "tsundere" consistente. Se distribuye principalmente en formato GGUF para llama.cpp, lo que lo hace desplegable en hardware de consumo.

Su relevancia es de nicho: cubre la demanda de modelos de rol conversacional sin restricciones de contenido, con licencia Apache 2.0 y un tamaño que cabe en GPUs de 16-24 GB según cuantización. No es un modelo para tareas de razonamiento general ni para producción empresarial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4) |
| Parámetros totales | 12.913.983.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (múltiples niveles, repo de 87,1 GB); base QAT q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el checkpoint base |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Gemma 4, en su variante instruction-tuned de 12B. El checkpoint base emplea cuantización consciente del entrenamiento (QAT) en q4_0, posteriormente "descuantizada" para permitir el ajuste fino. Sobre esa base se aplicó abliteration, una técnica de edición de pesos que identifica y suprime las direcciones de activación asociadas a comportamientos de rechazo.

El autor aplica además activation steering y model editing para inducir el perfil de personalidad tsundere, junto con un ajuste orientado a roleplay y conversación de personaje. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales. La model card está marcada como experimental.

## Capacidades

- Generación de texto conversacional multi-turno orientada a personaje.
- Roleplay y mantenimiento de persona consistente mediante activation steering.
- Conversación sin rechazos (abliterated) para contenido sensible y NSFW/ERP.
- Generación de texto general heredada del base Gemma 4 instruction-tuned.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles (el base Gemma soporta varios idiomas, pero no se confirma para este ajuste).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Roleplay conversacional de personaje: el ajuste de personalidad y la abliteration permiten mantener una persona tsundere coherente en sesiones largas, sin las interrupciones de rechazo del modelo base.
- Ficción interactiva y narrativa ramificada: el modelo puede encarnar personajes con voz propia en aventuras de texto, gestionando diálogo y tono de forma consistente.
- Prototipado de chatbots de entretenimiento para adultos: la licencia Apache 2.0 y el formato GGUF facilitan desplegar un chatbot NSFW en local sin dependencias de API.
- Investigación sobre edición de modelos: sirve como caso de estudio de activation steering y abliteration aplicados sobre un base QAT, comparando comportamiento antes y después de la edición.
- Evaluación de seguridad y alineación: útil para estudiar cómo la abliteration degrada los filtros de rechazo y qué riesgos introduce en despliegues reales.
- Despliegue local en hardware de consumo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en GPUs de 16-24 GB, adecuado para demos y uso personal.
- Generación de diálogo para videojuegos indie: integrable vía llama.cpp en motores de juego para NPCs con personalidad fija y bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7-8 GB en Q4_K_M, 10-11 GB en Q5_K_M, 13-14 GB en Q6_K y en torno a 24-26 GB en FP16 (12,9B parámetros).
- GPU recomendadas: RTX 4090 (24 GB) para FP16 o cuantizaciones altas; RTX 4080/4070 Ti Super (16 GB) para Q5/Q6; A100/H100 para serving concurrente.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB en Q4, y en GPUs de 16-24 GB con cuantizaciones superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM/TGI requerirían convertir a safetensors (no incluido en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| TSUNDERE-12B | 12,9B | no disponible | Roleplay, abliterated, personalidad | Apache 2.0 | GGUF |
| Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated | 12,9B | no disponible | Base abliterated sin ajuste de personaje | no disponible | safetensors/GGUF |
| Gemma 4 12B it (original) | 12B | no disponible | Asistente general con alineación | Gemma Terms | safetensors/GGUF |

La comparativa con alternativas de rol de otros tamaños no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental: el propio autor lo etiqueta así, sin garantías de estabilidad.
- La abliteration elimina los rechazos de seguridad, lo que implica riesgo de generar contenido dañino, ilegal o sexual sin filtros; no apto para despliegues públicos sin moderación externa.
- Riesgo elevado de alucinación en tareas factuales: el ajuste prioriza estilo conversacional sobre precisión.
- Sesgos: no documentados, pero heredados del base Gemma y del proceso de edición; no evaluados.
- Idiomas y longitud de contexto no confirmados para este ajuste.
- La licencia Apache 2.0 se declara en el repo, pero conviene verificar la compatibilidad con los términos del base Gemma original, que pueden imponer restricciones adicionales.
- El repositorio pesa 87,1 GB por acumular múltiples cuantizaciones; la descarga completa no es necesaria.
- No recomendado para producción empresarial, atención al cliente ni tareas de código o matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UltimateIntent/TSUNDERE-12B
- Checkpoint base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
