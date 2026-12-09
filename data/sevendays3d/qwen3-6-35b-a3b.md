# SevenDays3D/Qwen3.6-35B-A3B

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba) y publicado en abril de 2026. Esta ficha corresponde a la republicación de cuantizaciones GGUF realizada por el usuario SevenDays3D, que empaqueta los pesos del modelo base `Qwen/Qwen3.6-35B-A3B` en formato GGUF para inferencia en CPU y GPU de consumo. El modelo combina un transformer causal con un codificador visual, lo que le permite procesar texto, imágenes y vídeo.

El modelo activa aproximadamente 3.000 millones de parámetros de un total de 35.500 millones, lo que reduce drásticamente el coste computacional por token frente a un modelo denso del mismo tamaño. Su contexto nativo es de 262.144 tokens, ampliable hasta 1.010.000 mediante YaRN. Está orientado a tareas de programación agéntica, razonamiento de nivel repositorio y flujos de trabajo con tool calling, y su licencia Apache 2.0 facilita el uso comercial.

La relevancia de esta publicación concreta radica en que ofrece los pesos cuantizados en GGUF (hasta Q6_K según la model card) para ejecutar el modelo en hardware modesto, incluyendo equipos con 32 GB de RAM y sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder visual (multimodal texto + imagen + video), Mixture-of-Experts |
| Parametros totales | 35.505.251.456 (aprox. 35,5 mil millones) |
| Parametros activos | Aprox. 3 mil millones (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.010.000 con YaRN |
| Tipos de cuantizacion | GGUF (la model card cita Q6_K; el repo ocupa 420 GB por incluir varias variantes) |
| Idiomas soportados | Ruso declarado en la model card y en los tags; el modelo base Qwen3.6 cubre multilingue amplio, aunque no se detalla la lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (republicacion); el modelo base original en safetensors |
| Capas | 40 |
| Dimension oculta | 2048 |
| Expertos MoE | 256 (8 enrutados + 1 compartido activos por token) |
| Multi-Token Prediction | Si (entrenado con MTP) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con mezcla de expertos: 40 capas, dimensión oculta de 2048 y 256 expertos, de los que se activan 8 enrutados más 1 compartido por token. Incorpora un codificador visual que habilita entrada de imagen y vídeo, y está entrenado con Multi-Token Prediction (MTP), técnica que predice varios tokens por paso y suele acelerar la decodificación. El contexto nativo de 262.144 tokens se extiende a 1.010.000 mediante escalado YaRN.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni especifica si hubo RLHF o DPO más allá de mencionar que el modelo se construyó a partir de feedback de la comunidad y hace énfasis en estabilidad y utilidad práctica. Sí se documenta una innovación destacada: la "preservación de razonamiento" (thinking preservation), una opción que retiene el contexto de razonamiento de mensajes previos para acelerar el desarrollo iterativo y reducir el consumo de tokens en escenarios agénticos. El modelo es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.

## Capacidades

- Generación de texto y razonamiento avanzado, con modo de pensamiento activado por defecto y posibilidad de desactivarlo mediante `enable_thinking: False`.
- Programación agéntica: resolución de tareas a nivel de repositorio, edición de frontend y razonamiento multi-paso sobre código.
- Tool calling / function calling, con recomendación de usar Qwen-Agent o Qwen Code para construir aplicaciones.
- Capacidades multimodales: comprensión de imágenes y vídeo (pipeline image-text-to-video, MMMU, VideoMMMU, RefCOCO, OmniDocBench).
- Preservación de razonamiento entre turnos (`preserve_thinking: True`) para flujos iterativos.
- Razonamiento matemático y científico (AIME26, GPQA).
- Soporte multilingüe, con ruso declarado explícitamente en esta republicación.
- Compatibilidad con decodificación especulativa vía Multi-Token Prediction.

## Casos de uso

- Agente de programación en terminal: integrado con Qwen Code o Qwen-Agent, el modelo puede leer un repositorio, planificar cambios y aplicar parches multi-archivo gracias a su contexto de 262K tokens y a SWE-bench Verified de 73,4.
- Generación de frontend en producción: con temperatura 0,6 y top_p 0,95, el modelo produce componentes web; su resultado en QwenWebBench (1397) lo hace adecuado para pipelines de generación de UI.
- Automatización de operaciones en terminal: Terminal-Bench 2.0 de 51,5 respalda su uso en tareas de shell, scripting y diagnóstico de sistemas dentro de agentes.
- Procesamiento de documentación técnica multimodal: OmniDocBench1.5 de 89,9 permite extraer y estructurar información de PDFs, capturas y diagramas en pipelines de ingesta documental.
- Análisis de vídeo e imagen: VideoMMMU de 83,7 y RefCOCO de 92,0 habilitan tareas de descripción, localización de objetos y respuesta a preguntas sobre vídeo.
- Asistente de razonamiento científico: GPQA de 86,0 y AIME26 de 92,7 lo sitúan como opción para tutoría técnica, verificación de cálculos y resolución de problemas de nivel avanzado.
- Despliegue en CPU para entornos sin GPU: la configuración documentada con Q6_K, 32 GB de RAM y llama.cpp permite ejecutar el modelo en servidores modestos o estaciones de trabajo sin acelerador.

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

Los datos proceden de la model card del autor; no se incluyen comparaciones numéricas directas con modelos de la competencia en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 420 GB por contener varias cuantizaciones; una variante Q6_K de un modelo de 35,5B requiere aproximadamente 27-30 GB de memoria, por lo que puede ejecutarse en CPU con 32 GB de RAM (configuración documentada) o en GPU con 24-32 GB.
- GPU recomendadas: para cuantizaciones altas, A100 40/80 GB, H100 o RTX 4090 (24 GB, ajustando cuantización). Para cuantizaciones Q4, una RTX 3090/4090 de 24 GB resulta suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4-Q5; en Q6_K conviene combinar CPU y GPU o usar 32 GB de RAM.
- Despliegue: llama.cpp (configuración CPU documentada), vLLM, SGLang, KTransformers y Hugging Face Transformers. La model card recomienda SGLang, vLLM o KTransformers para producción.
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda mantener un contexto mínimo de 128K tokens para preservar la calidad del razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (esta ficha) | 35,5B | ~3B | 262K (1M con YaRN) | Apache 2.0 | MoE multimodal; SWE-bench Verified 73,4 |
| Modelos densos de ~30-35B | ~30-35B | ~30-35B | variable | variable | Mayor coste por token al activar todos los parámetros |
| MoE de clase similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han proporcionado resultados de benchmarks de modelos alternativos en la información disponible, por lo que la comparación cuantitativa no puede completarse.

## Limitaciones y advertencias

- La model card está redactada en ruso y declara únicamente ese idioma; el rendimiento en castellano no está verificado en esta publicación.
- La etiqueta de pipeline `image-text-to-video` no implica generación de vídeo: el modelo es multimodal de entrada, no un generador de vídeo.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de razonamiento largo y en contextos superiores a 128K tokens.
- El modo de pensamiento está activado por defecto y consume tokens adicionales; en producción conviene desactivarlo o usar `preserve_thinking` según el caso.
- La cuantización a GGUF puede degradar ligeramente la calidad frente a los pesos safetensors originales, especialmente en cuantizaciones bajas.
- El repositorio de 420 GB incluye múltiples variantes; conviene descargar solo el archivo GGUF necesario.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base original y las posibles restricciones de los datos de entrenamiento no documentadas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta publicación: https://huggingface.co/SevenDays3D/Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Qwen-Agent (recomendado para agentes): no disponible en la información proporcionada
- Qwen Code (agente de terminal): no disponible en la información proporcionada
- Paper o blog oficial: no disponible en la información proporcionada
