# rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF

## Resumen

rabitrabi-Bilge-9B-Sohbet-GGUF es un ajuste fino conversacional en turco del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, distribuido en formato GGUF por el usuario de la comunidad rabitrabi. Es un fine-tune **no oficial**: no está aprobado ni respaldado por TÜBİTAK, y se publica bajo la licencia Bilge Community 1.2. El modelo resuelve el problema de disponer de un asistente conversacional en turco ejecutable en hardware de consumo mediante llama.cpp y Ollama sin parches.

El modelo tiene aproximadamente 9.000 millones de parámetros y está entrenado específicamente para responder en turco de forma conversacional, resolver problemas aritméticos paso a paso, escribir código corto y traducir entre turco e inglés. Su rasgo más distintivo es que se ha entrenado para **admitir que no sabe** en lugar de inventar hechos cuando se le pregunta por personas, libros o acontecimientos desconocidos, algo poco habitual en modelos de este tamaño.

La versión 3, publicada el 25 de diciembre de 2026, es una media ponderada 50/50 entre la versión 2 y un descendiente entrenado adicionalmente, con mejoras en la tasa de respuestas completas (de 39 a 5 respuestas truncadas sobre 698 preguntas de prueba) y en GSM8K-TR (de 172 a 182 sobre 250). Es relevante ahora porque ofrece una alternativa práctica, ligera y de código abierto para aplicaciones en turco en equipos con 6-8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base BILGEM-AI/Bilge-9B-base) |
| Parametros totales | ~9.000 millones (según el ID y el modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5.5 GB) y Q8_0 (9.6 GB) en formato GGUF |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Bilge Community 1.2 (licencia "other" en Hugging Face) |
| Formato de pesos | GGUF (pre-tokenizador llama-bpe; plantilla ChatML embebida) |

## Arquitectura y entrenamiento

El modelo parte del backbone transformer BILGEM-AI/Bilge-9B-base. Sobre él se ha aplicado un pipeline de ajuste fino conversacional que incluye rondas de LoRA SFT, rondas de DPO y promediado de pesos (weight averaging). La versión 3 combina al 50/50 la versión 2 con un descendiente entrenado adicionalmente.

Los datos de entrenamiento provienen de un conjunto heterogéneo de datasets en turco, entre los que se encuentran MarulAI/Marul-SFT-TR, merterbak/Gokada-Instruct-TR, egenksban10/tohum-tr-talimat, BILGEM-AI/GSM8K-TR (aritmética), zonay/turkish-code-tasks y AhiskaAI/python-instruct-turkish (código), Quardo/wikipedia-turkish-qa (preguntas y respuestas enciclopédicas), malhajar/mmlu_tr-v0.2 y malhajar/arc-tr (evaluación de conocimiento), mhardalov/exams (exámenes), y zontroy/matematik-ai-qa-tr-lgs y zontroy/matematik-ai-qa-tr-kpss-lisans (matemáticas de nivel escolar y de oposición). El número exacto de tokens de entrenamiento no está disponible.

La innovación técnica destacable no es arquitectónica sino de comportamiento: el entrenamiento DPO y SFT está orientado a reducir la alucinación en preguntas sobre entidades desconocidas, enseñando al modelo a responder "no lo sé" cuando corresponde. La model card advierte además que el parámetro `repetition_penalty` debe mantenerse en 1.0; valores superiores degradan las respuestas y provocan que el modelo invente turnos de conversación.

## Capacidades

- Generación de texto conversacional en turco (chat multi-turno con plantilla ChatML).
- Razonamiento aritmético paso a paso, entrenado con GSM8K-TR y datasets de matemáticas escolares turcos (LGS, KPSS).
- Generación de código corto, con soporte de tareas de código en turco (zonay/turkish-code-tasks, AhiskaAI/python-instruct-turkish).
- Traducción bidireccional turco ↔ inglés.
- Respuestas de conocimiento general en turco e inglés (MMLU-TR, ARC-TR, exámenes).
- Reconocimiento de límites de conocimiento: entrenado para admitir desconocimiento en lugar de fabricar hechos.
- No se indica soporte explícito de tool calling, function calling ni capacidades de agente en la información disponible.
- Sin capacidades multimodales (solo texto); no consta vision ni audio.

## Casos de uso

- **Atención al cliente en turco**: el modelo mantiene conversaciones multi-turno con la plantilla ChatML y está ajustado para responder en turco de forma natural; se desplegaría con Ollama o llama.cpp en un servidor con 8-12 GB de VRAM para atender consultas frecuentes de usuarios turcos.
- **Tutor educativo de matemáticas**: entrenado con GSM8K-TR y datasets de matemáticas de LGS y KPSS, puede explicar problemas aritméticos paso a paso, siendo útil en plataformas de refuerzo escolar.
- **Asistente de código en equipos turcos**: genera fragmentos de código corto y explicaciones a partir de prompts en turco, integrable mediante llama.cpp en herramientas internas de desarrollo.
- **Traducción turco-inglés de documentos cortos**: adecuado para traducción de correos, notas y textos de interfaz donde no se necesite precisión profesional, por su soporte declarado de ambos idiomas.
- **Sistema de Q&A documental con salvaguarda de alucinaciones**: la característica de admitir desconocimiento reduce el riesgo de respuestas inventadas en consultas sobre entidades poco conocidas, útil en asistentes internos de búsqueda.
- **Ejecución local en portátiles**: las cuantizaciones Q4_K_M (5.5 GB) y Q8_0 (9.6 GB) están diseñadas para correr en GPUs de consumo con 6-8 GB de VRAM y en Ollama, permitiendo prototipado sin infraestructura en la nube.

## Benchmarks y rendimiento

| Benchmark | rabitrabi-Bilge-9B-Sohbet (v3) | rabitrabi-Bilge-9B-Sohbet (v2) |
|---|---|---|
| GSM8K-TR | 182 / 250 | 172 / 250 |
| Preguntas sobre entidades desconocidas: rechazo de alucinación ("uydurmayı reddetme") | ~20 / 24 (ligeramente inferior a v2) | 20 / 24 |
| Tasa de respuestas completas (698 preguntas) | 693 / 698 (5 truncadas) | 659 / 698 (39 truncadas) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible. Los datos de GSM8K-TR están dentro del margen de ruido estadístico según el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6-8 GB con Q4_K_M (archivo de 5.5 GB), ~10-12 GB con Q8_0 (archivo de 9.6 GB).
- GPU recomendadas: RTX 3060/4060 Ti (12 GB) o superior para Q8_0; GPUs con 8 GB como RTX 3060 Ti/4060 para Q4_K_M. No se citan A100 ni H100 en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas NVIDIA con 6-8 GB (Q4_K_M) y 12 GB o más (Q8_0).
- Opciones de despliegue: Ollama (`ollama run hf.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF:Q4_K_M -cnv`), y transformers con `repetition_penalty=1.0`.
- Latencia y throughput estimados: no disponibles.
- Nota operativa: `repetition_penalty=1.0` obligatorio; Ollama lo aplica mediante el archivo `params` del repo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| rabitrabi-Bilge-9B-Sohbet (este) | ~9B | no disponible | Bilge Community 1.2 | GGUF en HF; Ollama y llama.cpp |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | Bilge Community (según el autor) | Modelo base en HF; pesos originales |
| Otros chat fine-tunes turco sobre modelos abiertos de ~7-9B (por ejemplo, sobre Llama o Qwen) | 7-9B | no disponible | según base | no disponible en la información proporcionada |

No se han proporcionado datos comparativos cuantitativos frente a modelos alternativos en la información disponible, salvo la comparación interna entre v1, v2 y v3.

## Limitaciones y advertencias

- **No oficial**: es un fine-tune comunitario no aprobado ni probado por TÜBİTAK BİLGEM; no debe presentarse como producto oficial.
- **Restricciones de licencia**: Bilge Community 1.2 puede contener condiciones específicas de uso comercial; deben revisarse antes de despliegues en producción.
- **Riesgo de alucinación**: aunque entrenado para rechazar preguntas sobre entidades desconocidas, no siempre lo logra; el propio autor indica que esta capacidad puede haber disminuido ligeramente en la v3.
- **Idiomas**: soporta solo turco e inglés; el rendimiento en español no está garantizado y probablemente sea inferior.
- **Longitud de contexto**: no disponible; no se debe asumir una ventana extensa para documentos largos.
- **Sensibilidad a hiperparámetros**: `repetition_penalty` distinto de 1.0 provoca respuestas truncadas y alucinación de turnos; `temperature` recomendada de 0.3.
- **Pre-tokenización**: el GGUF usa `llama-bpe`, que difiere de la regla original de Bilge en algunas contracciones con apóstrofo (por ejemplo "Türkiye'de"); puede afectar tokenización fina.
- **Sesgos**: no hay información sobre evaluación de sesgos; datos mayoritariamente turcos y escolares pueden sesgar el conocimiento hacia esa distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF
- Descarga directa Q4_K_M: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF/resolve/main/rabitrabi-Bilge-9B-Sohbet-Q4_K_M.gguf?download=true
- Descarga directa Q8_0: https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF/resolve/main/rabitrabi-Bilge-9B-Sohbet-Q8_0.gguf?download=true
- Modelo base BILGEM-AI/Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.2: https://bilge.gov.tr/license
- Licencia en el repo (LICENSE): https://huggingface.co/rabitrabi/rabitrabi-Bilge-9B-Sohbet-GGUF/blob/main/LICENSE
