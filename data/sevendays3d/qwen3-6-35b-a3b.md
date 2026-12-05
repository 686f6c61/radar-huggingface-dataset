# SevenDays3D/Qwen3.6-35B-A3B

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba), publicado en abril de 2026. Esta ficha corresponde a la republicación de cuantizaciones GGUF realizada por el usuario SevenDays3D bajo el identificador SevenDays3D/Qwen3.6-35B-A3B, que empaqueta los pesos del modelo base Qwen/Qwen3.6-35B-A3B en formato GGUF para su ejecución en CPU y GPU de consumo.

El modelo combina un transformer causal con un codificador visual, lo que le permite procesar texto, imágenes y vídeo. Con 35.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token, emplea 256 expertos (8 enrutados más 1 compartido) en 40 capas con dimensión oculta de 2048. Su contexto nativo es de 262.144 tokens, ampliable hasta 1.010.000 mediante YaRN.

Su relevancia actual radica en el enfoque en programación agéntica: obtiene 73,4 en SWE-bench Verified y 51,5 en Terminal-Bench 2.0, con soporte explícito de tool calling, preservación de razonamiento entre turnos y Multi-Token Prediction (MTP). La licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF lo hacen desplegable en hardware modesto, incluido un equipo con 32 GB de RAM y sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal (MoE) con codificador visual |
| Parámetros totales | 35.505.251.456 (35,5 B) |
| Parámetros activos | ~3 B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.010.000 con YaRN |
| Tipos de cuantización | GGUF (Q6_K citado en la model card); otras variantes no especificadas |
| Idiomas soportados | Ruso (declarado en la model card); capacidades multilingües del base no detalladas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 159,8 GB); base en safetensors |
| Capas | 40 |
| Dimensión oculta | 2048 |
| Expertos | 256 (8 enrutados + 1 compartido) |
| Entrenamiento especial | Multi-Token Prediction (MTP) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con arquitectura Mixture-of-Experts y un codificador visual acoplado, lo que lo convierte en un modelo multimodal de entrada imagen-texto (la pipeline declarada es image-text-to-video, aunque la model card describe capacidades de texto, imagen y vídeo). La capa MoE distribuye 256 expertos con 8 activos más uno compartido por token, lo que permite mantener un coste de inferencia cercano al de un modelo de 3 B activos pese a los 35,5 B totales. La dimensión oculta es de 2048 y el modelo tiene 40 capas.

El entrenamiento incorpora Multi-Token Prediction (MTP), una técnica que predice varios tokens por paso y que habilita decodificación especulativa nativa. La model card menciona que el modelo se construyó a partir de feedback de la comunidad y hace énfasis en estabilidad y utilidad práctica. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta una innovación destacable: la "preservación de razonamiento" (thinking preservation), que retiene el contexto de razonamiento de mensajes previos para acelerar el desarrollo iterativo y reducir el consumo de tokens.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable o desactivable mediante etiquetas think y el parámetro enable_thinking.
- Programación agéntica: resolución de tareas a nivel de repositorio, frontend y razonamiento de código (SWE-bench Verified 73,4; SWE-bench Multilingual 67,2).
- Uso de terminal y herramientas de línea de comandos (Terminal-Bench 2.0: 51,5).
- Tool calling / function calling, con integración recomendada con Qwen-Agent y Qwen Code.
- Capacidades de visión: comprensión de documentos (OmniDocBench1.5: 89,9), grounding visual (RefCOCO: 92,0) y vídeo (VideoMMMU: 83,7).
- Razonamiento matemático y científico (AIME26: 92,7; GPQA: 86,0; MMLU-Pro: 85,2).
- Preservación de razonamiento entre turnos (preserve_thinking: True) para escenarios agénticos iterativos.
- Capacidades multilingües parcialmente documentadas (el tag de idioma solo declara ruso).
- Decodificación especulativa mediante Multi-Token Prediction (MTP).
- Compatibilidad con Transformers, vLLM, SGLang y KTransformers.

## Casos de uso

- Programación agéntica en repositorios: el modelo puede resolver issues y generar parches multi-archivo gracias a su contexto de 262K tokens nativo y a SWE-bench Verified de 73,4, integrándose en flujos tipo Qwen Code o Qwen-Agent.
- Automatización de tareas de terminal y CI/CD: con Terminal-Bench 2.0 de 51,5 y soporte de tool calling, puede ejecutar comandos, interpretar salidas y encadenar pasos en pipelines de integración continua.
- Desarrollo frontend asistido: QwenWebBench de 1397 y las temperaturas recomendadas para WebDev (0,6) lo orientan a generación de interfaces y componentes con alta fidelidad.
- Extracción de información de documentos: OmniDocBench1.5 de 89,9 y el codificador visual permiten procesar PDFs, formularios e imágenes escaneadas en pipelines de digitalización.
- Análisis de vídeo e imagen: VideoMMMU de 83,7 y RefCOCO de 92,0 habilitan tareas de descripción, grounding y respuesta a preguntas sobre contenido audiovisual.
- Asistente de razonamiento científico y matemático: AIME26 de 92,7 y GPQA de 86,0 lo hacen adecuado para tutoría técnica, verificación de demostraciones y resolución de problemas cuantitativos.
- Despliegue en CPU sin GPU: la configuración documentada con llama.cpp, Q6_K y 32 GB de RAM permite ejecutar el modelo en estaciones de trabajo sin acelerador, útil para entornos aislados o de bajo presupuesto.
- Agentes conversacionales de largo aliento: la preservación de razonamiento y el contexto extensible a 1M tokens reducen el coste de tokens en sesiones iterativas prolongadas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 73,4 |
| SWE-bench Multilingual | 67,2 |
| Terminal-Bench 2.0 | 51,5 |
| QwenWebBench | 1397 |
| MCPMark | 37,0 |
| NL2Repo | 29,4 |
| GPQA | 86,0 |
| AIME26 | 92,7 |
| MMLU-Pro | 85,2 |
| MMMU | 81,7 |
| OmniDocBench1.5 | 89,9 |
| RefCOCO | 92,0 |
| VideoMMMU | 83,7 |

No se dispone de resultados comparativos con otros modelos en la información proporcionada; los datos anteriores son los publicados en la model card del modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo GGUF ocupa 159,8 GB, por lo que las cuantizaciones de menor tamaño reducen sustancialmente el requisito. La model card cita Q6_K ejecutable en 32 GB de RAM sin GPU.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, un modelo de 35,5 B en cuantizaciones de 4-8 bits requiere GPUs de 24-48 GB o superiores (RTX 4090, A100, H100) para inferencia completa en GPU.
- GPU de consumo: cabe en GPUs de 24 GB (RTX 4090) solo con cuantizaciones agresivas y posible offload; en configuraciones de mayor precisión requiere múltiples GPU o offload a RAM.
- Despliegue: llama.cpp (configuración documentada con llama.exe, --n-gpu-layers 0, --ctx-size 8192, --threads 12), vLLM, SGLang y KTransformers para producción.
- Latencia y throughput: no disponibles. La model card recomienda un contexto mínimo de 128K tokens para preservar la calidad del razonamiento y una longitud de salida de 32.768 tokens (hasta 81.920 en tareas complejas).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE multimodal de ~35 B con contexto largo), por lo que no es posible establecer una comparativa rigurosa con parámetros, contexto, rendimiento, licencia y disponibilidad verificables.

## Limitaciones y advertencias

- El tag de idioma solo declara ruso; el soporte real de otros idiomas (incluido el castellano) no está documentado y debe validarse empíricamente.
- La pipeline declarada (image-text-to-video) no coincide con la descripción de la model card (modelo de lenguaje multimodal texto-imagen-vídeo); conviene verificar el comportamiento real de generación de vídeo.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks de agente (NL2Repo 29,4, MCPMark 37,0) indican margen de mejora en tareas de repositorio y protocolos MCP.
- La model card no detalla sesgos conocidos, composición del dataset ni proceso de alineación (RLHF/DPO), lo que limita la evaluación de riesgos.
- Las cuantizaciones GGUF pueden degradar la calidad respecto a los pesos originales en safetensors; la configuración de CPU documentada usa contexto de 8192 tokens, muy por debajo del nativo.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B y de los pesos originales.
- El repositorio es una republicación de un tercero (SevenDays3D), no oficial de Qwen; la integridad y actualización de los pesos GGUF dependen del autor.
- Para producción se recomienda SGLang, vLLM o KTransformers y un contexto mínimo de 128K tokens para no degradar el razonamiento.

## Enlaces

- Hugging Face (esta republicación GGUF): https://huggingface.co/SevenDays3D/Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de llama.cpp (referenciado en la configuración de CPU): no disponible en la información proporcionada
- Qwen-Agent y Qwen Code: no disponibles como enlaces directos en la información proporcionada
- Paper, blog o demo oficiales: no disponibles en la información proporcionada
