# Prometheus-Project/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2, un fine-tune de Gemma 3 de 27.000 millones de parámetros desarrollado por DavidAU y cuantizado por mradermacher bajo el espacio de Prometheus-Project. El modelo parte de la familia Gemma 3 de Google (arquitectura transformer densa, licencia Apache 2.0) y ha sido modificado mediante técnicas de "abliteration" o "heretic" para eliminar los mecanismos de rechazo del modelo original, además de un ajuste fino orientado a razonamiento profundo entrenado con un dataset derivado de Gemini 3 Pro.

El interés de esta ficha radica en que combina tres modificaciones sobre el modelo base: eliminación de alineamiento de seguridad (uncensored/abliterated), un fine-tune de razonamiento con etiquetas think, y la distribución en múltiples cuantizaciones GGUF (desde Q2_K de 10,6 GB hasta Q8_0 de 28,8 GB) que permiten ejecutar el modelo en hardware de consumo. El repositorio fue creado en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Gemma 3, no disponible el detalle exacto de capas y cabezas en la informacion proporcionada) |
| Parametros totales | 27.009.346.304 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Gemma 3 base soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16; mmproj-Q8_0 y mmproj-f16 para multimodal |
| Idiomas soportados | Ingles (en) segun metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Gemma 3 27B instruct, un transformer denso de Google. Sobre esa base, DavidAU aplicó un proceso de abliteration ("heretic", "uncensored") que elimina o atenúa las direcciones de activación asociadas al rechazo de peticiones, y posteriormente un ajuste fino de razonamiento ("Deeper Reasoning Series2") utilizando el dataset TeichAI/gemini-3-pro-preview-high-reasoning-1000x, compuesto por 1.000 ejemplos de razonamiento de alta calidad generados con Gemini 3 Pro Preview. El modelo emplea etiquetas think para separar el razonamiento interno de la respuesta final.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO en el fine-tune. Las cuantizaciones GGUF fueron generadas por mradermacher con cuantización estática (quantize_version 2) y se ofrece también una versión con cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento profundo mediante etiquetas think.
- Razonamiento multi-paso y resolución de problemas complejos, reforzado por el fine-tune sobre ejemplos de Gemini 3 Pro.
- Capacidad multimodal (visión) heredada de Gemma 3, soportada mediante los ficheros mmproj-Q8_0 y mmproj-f16 incluidos en el repositorio.
- Respuestas sin filtros de seguridad del modelo original (comportamiento "uncensored"), lo que permite tratar temas que el Gemma 3 estándar rechazaría.
- Generación de código y matemáticas (capacidad heredada de Gemma 3, no verificada específicamente en esta ficha).
- Soporte de conversaciones multi-turno mediante plantilla de chat (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Investigación sobre alineamiento y seguridad en IA: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Gemma 3 original en tareas sensibles, útil para evaluar robustez de mecanismos de rechazo.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas que los modelos alineados suelen declinar, ejecutándose localmente con cuantizaciones Q4_K_M o Q5_K_M.
- Razonamiento local en estaciones de trabajo: con la cuantización Q4_K_M (16,6 GB) puede ejecutarse en una GPU de 24 GB como la RTX 4090, ofreciendo razonamiento multi-paso sin depender de APIs externas.
- Análisis de documentos e imágenes en entornos aislados: los ficheros mmproj permiten procesar imágenes junto con texto en despliegues air-gapped donde no se permite enviar datos a servicios en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 cuantizaciones distintas, lo que permite medir el impacto de la compresión (Q2_K a Q8_0) en la calidad del razonamiento para elegir el equilibrio tamaño/calidad óptimo.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat y el soporte de endpoints facilitan integrar el modelo en aplicaciones conversacionales mediante llama.cpp, Ollama o servidores compatibles con GGUF.
- Fine-tuning posterior o destilación: al estar bajo Apache 2.0, el modelo puede servir como base para experimentos de ajuste adicional en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~10,6 GB; Q3_K_S ~12,3 GB; IQ4_XS ~15,0 GB; Q4_K_S ~15,8 GB; Q4_K_M ~16,6 GB; Q5_K_M ~19,4 GB; Q6_K ~22,3 GB; Q8_0 ~28,8 GB. Añadir ~0,7-1,0 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40/80 GB o H100 para Q8_0 y f16; RTX 3090 (24 GB) equivalente a la 4090 para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: sí, desde Q2_K (10,6 GB, cabe en GPUs de 12 GB) hasta Q5_K_M (19,4 GB) en GPUs de 24 GB. Q8_0 (28,8 GB) requiere GPU de 32 GB o reparto entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (koboldcpp, text-generation-webui); el modelo base en safetensors es compatible con transformers, vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2 (GGUF) | 27B | No disponible | Apache 2.0 | Fine-tune uncensored con razonamiento; cuantizaciones GGUF estáticas |
| Gemma-3-27b-it (Google, original) | 27B | 128K (según documentación de Google) | Gemma Terms of Use | Modelo oficial alineado; sin modo uncensored ni fine-tune de razonamiento |
| DavidAU/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2 | 27B | No disponible | Apache 2.0 | Modelo base en safetensors del que derivan estas cuantizaciones |
| mradermacher/...-i1-GGUF | 27B | No disponible | Apache 2.0 | Variante con cuantizaciones ponderadas/imatrix del mismo modelo |

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo del modelo, por lo que puede generar contenido dañino, ilegal o sesgado sin advertencia; no es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación en temas donde el modelo carece de conocimiento, agravado por la ausencia de benchmarks publicados que validen su calidad.
- Idiomas soportados limitados al inglés según los metadatos; el rendimiento en castellano no está garantizado.
- El fine-tune de razonamiento se entrenó con solo 1.000 ejemplos, lo que puede limitar la generalización del modo de razonamiento a dominios no representados en ese dataset.
- La licencia Apache 2.0 se declara en los metadatos, pero el modelo base Gemma 3 de Google está sujeto a los Gemma Terms of Use; existe ambigüedad sobre si las restricciones de uso comercial de Google aplican a este derivado.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: no hay evidencia comunitaria de calidad ni mantenimiento.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad del razonamiento; se recomienda Q4_K_M o superior para tareas de razonamiento.
- No se dispone de información sobre la longitud de contexto efectiva tras el fine-tune ni sobre posibles regresiones en capacidades multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Prometheus-Project/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-GGUF
- Modelo base (safetensors): https://huggingface.co/DavidAU/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-i1-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#Gemma-3-27b-it-Gemini-Heretic-Uncensored-Deeper-Reasoning-Series2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/TeichAI/gemini-3-pro-preview-high-reasoning-1000x
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
