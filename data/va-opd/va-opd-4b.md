# VA-OPD/VA-OPD-4B

## Resumen
VA-OPD-4B es un modelo multimodal de tipo image-text-to-text publicado por el grupo VA-OPD bajo licencia Apache 2.0. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, entrenado mediante una técnica denominada visual-advantage on-policy distillation, descrita en el paper "Learning What to Look At: Visual-Advantage On-Policy Distillation for MLLMs" (arXiv:2612.08163).
El modelo resuelve tareas de comprensión visual, como visual question answering (VQA) y conversación multimodal, utilizando la arquitectura Qwen3.5 como base. El checkpoint publicado corresponde al paso 65 (step-65) del proceso de entrenamiento ya fusionado (merged) con los pesos del modelo base, de modo que puede ejecutarse con la ruta de inferencia estándar de Qwen3.5 en Transformers.
Su relevancia actual radica en que aplica destilación on-policy con ventaja visual para que un estudiante de imagen completa preste atención a las regiones relevantes sin requerir un pipeline visual separado. No obstante, el modelo es muy reciente y no cuenta con datos de descargas ni de evaluación pública en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text) |
| Parametros totales | 5.174.964.736 (metadatos del Hub; aprox. 5,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
VA-OPD-4B parte de Qwen/Qwen3.5-4B, un modelo multimodal de la familia Qwen3.5 que procesa simultáneamente entradas de imagen y texto bajo la tubería image-text-to-text. El ajuste se realiza con distintos mecanismos de visual-advantage on-policy distillation, un método en el que un modelo estudiante entrenado sobre la imagen completa es guiado en la política de generación mediante una señal de ventaja visual derivada de un profesor. El checkpoint publicado corresponde al paso 65, fusionado en un único conjunto de pesos compatible con la inferencia estándar de Qwen3.5.
No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones adicionales como decodificación especulativa o atención lineal. Todos esos datos deben consultarse en el paper y en el repositorio GitHub del proyecto.

## Capacidades
- Generación de texto y conversación multimodal (entrada de imagen y texto, salida de texto).
- Visual question answering (VQA) y descripción visual.
- Razonamiento multimodal conversacional (tag visual-question-answering).
- Adecuado para tareas que requieren identificar y atender a regiones visuales relevantes, según el método de entrenamiento de ventaja visual.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas multilingües: no disponibles; no se documenta la cobertura idiomática.
- Modo de pensamiento (thinking mode), audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso
- Atención al cliente con soporte de imágenes: el modelo puede procesar capturas de pantalla o fotos de productos junto con texto para responder consultas, gracias a su entrada multimodal image-text-to-text.
- Visual question answering en documentación técnica: extraer información de diagramas, planos o capturas para responder preguntas de usuarios no técnicos.
- Asistencia a personas con discapacidad visual: describir imágenes y responder preguntas sobre escenas o señalización, usando el entrenamiento con ventaja visual para enfocar regiones relevantes.
- Verificación de calidad en línea de fabricación: analizar imágenes de producto para detectar anomalías o validar especificaciones, integrándolo en pipelines de inspección.
- Accesibilidad y moderación de contenido: clasificar y describir imágenes aportadas por usuarios para moderación o generación de texto alternativo.
- Prototipado de agentes multimodales en investigación: servir como estudiante en experimentos de destilación on-policy y evaluación de métodos de atención visual, dado que es un checkpoint de investigación del paso 65.
- Educación interactiva: plantear preguntas sobre figuras de libros de texto o fotografías de experimentos para acompañar el aprendizaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 5,17 B de parámetros, aproximadamente 10-11 GB en bf16/fp16; en cuantización de 8 bits rondaría 5-6 GB y en 4 bits unos 3-4 GB (estimación orientativa, no hay datos oficiales).
- GPU recomendadas: tarjetas con 16 GB o más para bf16, como RTX 4080/4090, A10G, L4, A100 40/80 GB, H100 80 GB.
- En consumer GPU: sí es viable en bf16 en RTX 4090 (24 GB) y, con cuantización de 8 o 4 bits, en tarjetas de 12 GB o superiores, siempre que haya soporte de la ruta de inferencia de Qwen3.5 en cuantizaciones compatibles.
- Opciones de despliegue: se indica la librería transformers con la ruta estándar de Qwen3.5; el Hub marca endpoints_compatible. vLLM, llama.cpp, Ollama o TGI no están documentados oficialmente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VA-OPD-4B | 5,17 B | no disponible | Apache 2.0 | safetensors | Finetune multimodal de Qwen3.5-4B; checkpoint paso 65 |
| Qwen/Qwen3.5-4B | 4 B (aprox., segun nombre) | no disponible | Apache 2.0 | safetensors | Modelo base; sin ajuste de destilación visual |
| Alternativas VQA comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equiparables en la información |

## Limitaciones y advertencias
- Es un checkpoint de investigación del paso 65; no se documenta una evaluación exhaustiva ni métricas públicas.
- Riesgo de alucinación: no se han publicado datos de evaluación sobre fidelidad; como todo modelo generativo multimodal, puede producir respuestas incorrectas sobre imágenes.
- Sesgos conocidos: no se documentan, pero al heredar del modelo base Qwen3.5 cabe esperar sus sesgos, no analizados aquí.
- Idiomas: no se especifica la cobertura lingüística; no debe asumirse soporte de castellano ni de otros idiomas.
- Longitud de contexto: no documentada; no se recomienda planificar aplicaciones que dependan de ventanas largas sin verificación previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias del pipeline Qwen3.5.
- Restricciones de producción: ausencia de cuantizaciones documentadas y de despliegue con vLLM/llama.cpp; con 0 descargas no hay evidencia comunitaria de estabilidad.
- Compatibilidad: requiere una versión de transformers que soporte Qwen3.5 y su pipeline multimodal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/VA-OPD/VA-OPD-4B
- Paper (arXiv): https://arxiv.org/abs/2612.08163
- Repositorio GitHub VA-OPD: https://github.com/Basicname/VA-OPD
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
