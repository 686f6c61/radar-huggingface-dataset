# Yizou/STAR-27B

## Resumen

STAR-27B (publicado en Hugging Face como STAR-Qwen3.5-27B) es un modelo de lenguaje y visión (image-text-to-text) obtenido por ajuste fino supervisado del modelo Qwen3.5-27B de Alibaba Qwen. Lo desarrolla el usuario Yizou y su propósito declarado es mejorar la capacidad de razonamiento visual fino: responder preguntas sobre detalles concretos de una imagen (texto pequeño, regiones específicas, elementos en alta resolución) donde el modelo base tiende a fallar. La relevancia actual reside en que aborda uno de los puntos débiles documentados de los VLM de tamaño medio: la percepción de detalle en imágenes densas.

El modelo conserva la arquitectura del base (familia Qwen3.5, transformer multimodal con torre de visión, 27.356.728.560 parámetros en BF16) y se distribuye con pesos completos, tokenizer, procesador de imagen y plantilla de chat. El ajuste se realizó sobre 6.176 pares de imágenes originales y editadas localmente, cada par con la misma pregunta pero distinta respuesta correcta, usando destilación desde un profesor congelado con recortes de evidencia y controles de color medio.

Con 27B de parámetros y licencia Apache 2.0, se posiciona como una alternativa de pesos abiertos para tareas de VQA de alta precisión, con mejoras reportadas de entre 2 y 7 puntos en seis benchmarks de percepción visual respecto al Qwen3.5-27B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, image-text-to-text) |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-27B, un transformer multimodal con codificador de visión y proyección al espacio del modelo de lenguaje; STAR-27B no modifica la arquitectura, solo los pesos mediante ajuste fino. El entrenamiento consistió en destilación token a token desde un profesor congelado: para cada par de imágenes (original y versión editada localmente) que comparten pregunta pero difieren en la respuesta correcta, el profesor genera objetivos de destilación usando un recorte de evidencia y su control de color medio. El estudiante aprende así a fijarse en la región relevante y a no responder por sesgo de color o contexto global.

El conjunto de datos de ajuste consta de 6.176 pares de imágenes. No se especifican el número total de tokens de entrenamiento, la composición del corpus previo del modelo base ni si hubo etapas de RLHF o DPO adicionales. Los pesos liberados corresponden al paso de entrenamiento 80. En inferencia, el estudiante responde directamente a partir de la imagen y la pregunta, sin necesidad de recortes ni del profesor. La model card menciona la posibilidad de desactivar el modo de razonamiento (etiquetas think) mediante el parámetro correspondiente del procesador.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y preguntas.
- Respuesta a preguntas visuales (VQA) con énfasis en detalle fino y regiones pequeñas.
- Percepción en imágenes de alta resolución (evaluado en HR-Bench 4K y 8K).
- Razonamiento sobre imágenes densas en información (V* y Zoom).
- Comprensión de escenas del mundo real en inglés y chino (MME-RealWorld EN/CN).
- Soporte de conversación multi-turno mediante plantilla de chat.
- Capacidad de desactivar el modo de razonamiento (non-thinking) para respuestas directas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inspección de documentos y capturas: responder preguntas sobre texto pequeño en facturas, tickets o pantallas, donde el modelo base falla por resolución; el ajuste con recortes de evidencia mejora la lectura de regiones concretas.
- Control de calidad visual en fabricación: comparar imágenes de producto originales y editadas para detectar cambios locales (color, etiqueta, componente) usando el mismo esquema de pares con que se entrenó.
- Asistencia en radiología o imagen médica de apoyo: formular preguntas sobre regiones específicas de una imagen y obtener respuestas centradas en el detalle, siempre como herramienta de apoyo y no de diagnóstico.
- Análisis de imágenes satelitales o de dron: localizar y describir elementos pequeños en tomas de alta resolución (4K/8K), aprovechando el rendimiento reportado en HR-Bench.
- Moderación de contenido visual: verificar si una imagen editada contiene un elemento concreto, gracias a la sensibilidad al detalle local entrenada con pares original/editado.
- Accesibilidad: describir con precisión el contenido de imágenes para usuarios con discapacidad visual, incluyendo texto y detalles que otros VLM omiten.
- Automatización de inventario o logística: identificar etiquetas, códigos y estados de embalaje en fotografías de almacén con preguntas dirigidas por región.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluación greedy sin modo de razonamiento y límite de salida de 8.192 tokens. Precisión en porcentaje.

| Modelo | V* | Zoom | HR-Bench 4K | HR-Bench 8K | MME-RealWorld EN | MME-RealWorld CN | Avg6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-27B | 86,39 | 58,46 | 86,75 | 84,38 | 73,52 | 68,19 | 76,28 |
| STAR-Qwen3.5-27B | 93,19 | 66,75 | 89,00 | 86,63 | 77,76 | 73,30 | 81,10 |

La mejora media es de 4,82 puntos, con el mayor salto en V* (+6,80) y Zoom (+8,29), y el menor en HR-Bench 4K (+2,25). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros de texto) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 55 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para inferencia cómoda.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; múltiples GPU con `device_map="auto"` para configuraciones menores.
- Cuantización: no se publican versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); sería necesario cuantizar a 4-8 bits, con pérdida de calidad no evaluada.
- Despliegue: transformers con soporte Qwen3.5 (verificado con 5.20.1), Accelerate y Pillow según la model card; vLLM, TGI u Ollama no se mencionan explícitamente y requerirían verificar compatibilidad con la arquitectura multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks (Avg6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STAR-Qwen3.5-27B | 27,36 B | no disponible | 81,10 | Apache 2.0 | Hugging Face (27 descargas) |
| Qwen3.5-27B (base) | 27 B (aprox.) | no disponible | 76,28 | Apache 2.0 (según upstream) | Hugging Face (oficial) |
| Otros VLM de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su modelo base, sobre el que mejora en los seis benchmarks reportados. No se dispone de datos de otros VLM de tamaño comparable (por ejemplo, variantes de la familia Qwen2.5-VL o Llama Vision) en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se hizo sobre 6.176 pares de imágenes originales y editadas localmente; el modelo puede sobreajustarse a ese tipo de edición y generalizar peor a otros dominios visuales.
- No se documentan sesgos demográficos, culturales o de género; al heredar el base Qwen3.5, arrastra los sesgos de su corpus de entrenamiento, no evaluados aquí.
- Riesgo de alucinación inherente a los VLM, especialmente en preguntas sobre regiones ambiguas o imágenes de baja calidad.
- Idiomas soportados no declarados; los benchmarks incluyen EN y CN, pero no hay evaluación en castellano.
- Longitud de contexto no especificada; no se puede garantizar el manejo de conversaciones o imágenes múltiples largas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-27B y sus términos adicionales.
- Modelo con muy poca tracción (27 descargas, 0 likes) y sin validación independiente de los resultados reportados.
- No se ofrecen versiones cuantizadas ni GGUF, lo que limita el despliegue en hardware de consumo.
- El checkpoint corresponde al paso 80; no se documenta la curva de entrenamiento ni la selección del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yizou/STAR-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de Transformers (soporte Qwen3.5): https://github.com/huggingface/transformers
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
