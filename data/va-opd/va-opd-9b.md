# VA-OPD/VA-OPD-9B

## Resumen
VA-OPD-9B es un modelo multimodal de tipo image-text-to-text publicado por el usuario VA-OPD, obtenido mediante fine-tuning del modelo base Qwen/Qwen3.5-9B. Se presenta como el checkpoint fusionado del paso 65 ("step-65") del trabajo *Learning What to Look At: Visual-Advantage On-Policy Distillation for MLLMs* (arXiv:2612.08163), una tecnica de destilacion on-policy con ventaja visual aplicada a modelos de lenguaje y vision (MLLM).

El problema que aborda es el entrenamiento de un estudiante de imagen completa mediante destilacion on-policy, penalizando o ponderando las regiones visuales con mayor ventaja. El modelo resultante conserva la ruta de inferencia estandar de Qwen3.5, por lo que es compatible con `transformers` y con la libreria de Qwen3.5.

Con 9.409.813.744 parametros y un repositorio de 18,8 GB en safetensors, se posiciona en la categoria de modelos multimodales de 9B orientados a respuesta a preguntas visuales (VQA). Su relevancia actual radica en que documenta una metodologia de destilacion on-policy con atencion visual selectiva aplicada a un modelo Qwen3.5 de ultima generacion bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
VA-OPD-9B emplea la arquitectura Qwen3.5 en su variante multimodal, con codificador de vision y LLM integrados para tareas image-text-to-text y visual-question-answering. El modelo se obtiene por fine-tuning del checkpoint Qwen/Qwen3.5-9B con destilacion on-policy con "ventaja visual": se entrena un estudiante de imagen completa guiado por la ventaja observada al atender a regiones especificas de la imagen, de forma que el estudiante aprende que mirar sin requerir recortes o regiones candidatas en inferencia.

El checkpoint publicado corresponde a la fusion del paso 65 del entrenamiento (merged step-65) y usa la ruta de inferencia estandar de Qwen3.5. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion principal es la metodologia de destilacion on-policy con ventaja visual descrita en el articulo arXiv:2612.08163.

## Capacidades
- Generacion de texto y respuestas conversacionales multimodales (pipeline image-text-to-text).
- Respuesta a preguntas visuales (visual-question-answering) sobre imagenes de entrada.
- Razonamiento visual guiado por la destilacion con ventaja visual: el modelo aprende a enfocarse en regiones relevantes sin recortes explicitos.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible (herencia de Qwen3.5 no verificada).
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion publicada.
- Capacidades multilingues: no disponible; los idiomas no estan listados en el Hub.
- Capacidades especiales: no se documentan modos de razonamiento, vision adicional, audio ni etiquetas think en la informacion disponible.

## Casos de uso
- Atencion visual en asistencia al cliente con imagenes: el modelo responde preguntas sobre capturas, fotos de productos o documentos escaneados gracias a la ruta image-text-to-text de Qwen3.5, adecuado para tickets con adjuntos visuales.
- Analisis de documentos escaneados y facturas: el modelo puede extraer y describir contenido a partir de imagenes, integrándose en pipelines de digitalizacion con transformers.
- Moderacion y descripcion de contenido visual en plataformas: su entrenamiento con ventaja visual permite centrar la atencion en regiones relevantes, util para clasificar y describir imagenes de usuario.
- Investigacion en destilacion on-policy: el checkpoint step-65 sirve como referencia para reproducir y comparar la metodologia del articulo arXiv:2612.08163 frente a estudiantes sin ventaja visual.
- Evaluacion de MLLMs en tareas VQA: modelo de 9B con licencia Apache 2.0 usable como baseline en experimentos academicos de question answering visual.
- Despliegue en entornos con GPU consumer: al encajar en un rango de 9B parametros, puede servir como modelo multimodal local para prototipos de asistencia visual, sujeto a la VRAM disponible y la cuantizacion elegida.
- Generacion de descripciones accesibles (alt-text): el modelo puede producir descripciones de imagenes para webs y aplicaciones de accesibilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio del Hub no incluye tablas de MMLU, HumanEval, GSM8K ni metricas VQA; los enlaces a GitHub y al articulo podrian contener resultados, pero no estan incluidos en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentacion; como referencia general, un modelo de 9,4B parametros en BF16 requiere aproximadamente 18-19 GB de VRAM para los pesos (el repositorio ocupa 18,8 GB), y en cuantizacion de 8 bits o 4 bits se reduciria segun el formato elegido, que no esta publicado.
- GPU recomendadas: no especificadas por el autor; por tamano son razonables A100 40/80 GB, H100 80 GB y GPUs con mas de 24 GB para BF16.
- GPU consumer: probablemente compatible con RTX 4090 (24 GB) en BF16 al borde del limite; para GPUs de menos VRAM seria necesario cuantizar, aunque no hay cuantizaciones publicadas por el autor.
- Opciones de despliegue: `transformers` con la libreria/modelo Qwen3.5; el modelo es compatible con inspectors/endpoints compatibles segun los tags (endpoints_compatible). vLLM, llama.cpp, Ollama y TGI no estan confirmados para Qwen3.5 en esta informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VA-OPD-9B | 9.409.813.744 | no disponible | apache-2.0 | Hugging Face (transformers) | Fine-tune VQA de Qwen3.5-9B con destilacion on-policy |
| Qwen/Qwen3.5-9B | aproximadamente 9B (base) | no disponible | no disponible en esta informacion | Hugging Face | Modelo base del fine-tune; contexto y licencia no confirmados aqui |
| Otros MLLM de ~9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion suministrada |

No se dispone de datos de benchmarks para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5, puede heredar sesgos del modelo base y del dataset de destilacion, no verificables con la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como todo MLLM puede generar contenido no fundamentado en la imagen, especialmente en preguntas ambiguas o imagenes de baja calidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan publicados, por lo que no se garantiza cobertura multilingue.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin restricciones copyleft relevantes; no obstante, deben revisarse las condiciones del modelo base Qwen3.5-9B.
- Caveats de produccion: el modelo es un checkpoint intermedio (step-65) de un trabajo de investigacion, con 0 descargas y 0 likes en el momento de la consulta; no hay evaluacion publicada en el Hub ni cuantizaciones listas para despliegue, y la ruta de servicio debe validarse con la version adecuada de la libreria Qwen3.5.

## Enlaces
- Hugging Face: https://huggingface.co/VA-OPD/VA-OPD-9B
- Articulo: https://arxiv.org/abs/2612.08163
- Repositorio GitHub: https://github.com/Basicname/VA-OPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
