# nikolaus714/molmo3

## Resumen

Repositorio no oficial de cuantizaciones NF4 de los modelos multimodales Molmo3-4B y Molmo3-8B de Ai2 (Allen Institute for AI), publicado por el usuario nikolaus714. El modelo original es un modelo de imagen-a-texto (image-text-to-text) pensado para razonamiento visual, grounding (localización de objetos mediante puntos) y segmentación, con un decodificador de lenguaje que en esta versión se cuantiza a 4 bits usando bitsandbytes NF4 con cómputo en BF16. El codificador visual, el conector y las cabezas de pointing y segmentación permanecen sin cuantizar.

La relevancia de esta publicación es práctica: reduce el peso de los checkpoints a 4,53 GB (variante 4B) y 7,41 GB (variante 8B), lo que permite ejecutar modelos multimodales de Molmo3 en GPUs de consumo con 4-8 GiB de VRAM, algo inviable con los pesos completos en BF16. Se ofrecen dos rutas de carga: exportaciones nativas para Transformers 5.26 (sin código remoto) y variantes heredadas con el código personalizado de Ai2.

No se dispone de información sobre el número de parámetros exactos, la longitud de contexto ni los idiomas soportados en la documentación proporcionada; todos esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + conector + decodificador de lenguaje); detalles internos no disponibles |
| Parametros totales | No disponible (variantes denominadas 4B y 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (bitsandbytes) en capas lineales de atención y MLP del decodificador, con cómputo BF16; componentes visuales y de grounding sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoints de Transformers); no es GGUF |

## Arquitectura y entrenamiento

Molmo3 es un modelo multimodal de tipo image-text-to-text que combina un codificador visual con un decodificador de lenguaje Transformer. En esta publicación, el decodificador se cuantiza a NF4 en las proyecciones lineales de atención y MLP, mientras que el codificador visual, el conector y las cabezas de pointing y segmentación se mantienen en BF16. No se ha realizado fine-tuning: se trata de cuantizaciones directas de los checkpoints originales de allenai/Molmo3-4B y allenai/Molmo3-8B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en los modelos base. La publicación incluye dos formatos de exportación: checkpoints nativos para Transformers 5.26 (sin necesidad de código remoto, con las proyecciones NF4 en el layout nativo) y variantes heredadas que requieren el código personalizado de Ai2 con `trust_remote_code=True`. Los tests de validación se ejecutaron en Linux con PyTorch 2.11.0, CUDA 13.0, Transformers 5.26.0, Accelerate 1.16.0 y bitsandbytes 0.50.2 sobre una NVIDIA L4.

## Capacidades

- Generación de texto a partir de imágenes (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y OCR.
- Razonamiento visual y respuesta a preguntas sobre múltiples imágenes (se validó con dos imágenes en un mismo prompt).
- Grounding mediante pointing: localización de objetos señalando coordenadas (se probó con una cuchara).
- Segmentación: generación de máscaras de segmentación (se validó la forma y no vacuidad de las máscaras).
- Procesamiento de vídeo: mencionado en la documentación, aunque no fue probado en los jobs de validación.
- Salidas 3D: mencionadas en la documentación, aunque no probadas en los jobs de validación.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos enviadas por el usuario y responder preguntas sobre ellas en un único turno multimodal, integrándose en un chatbot que gestione incidencias con imágenes adjuntas.
- OCR y extracción de datos de documentos: la validación incluyó pruebas de OCR; el modelo puede leer texto en imágenes (facturas, tickets, formularios) y devolver la información estructurada, ejecutándose en una GPU de consumo gracias a la cuantización NF4.
- Grounding y localización de objetos en imágenes: las cabezas de pointing permiten señalar objetos concretos, útil en aplicaciones de robótica, inspección visual o interfaces de accesibilidad que necesiten indicar elementos dentro de una imagen.
- Segmentación de imágenes: la generación de máscaras de segmentación habilita casos como recorte automático de objetos, análisis médico preliminar o edición de imágenes asistida, con las cabezas de segmentación sin cuantizar para preservar precisión.
- Búsqueda visual y comparación de imágenes: la capacidad de responder preguntas sobre dos imágenes en un mismo prompt permite comparar productos, detectar diferencias entre capturas o verificar cambios entre versiones de una imagen.
- Despliegue en portátiles y equipos de consumo: con 4,53 GB (4B) o 7,41 GB (8B) de pesos en NF4, el modelo cabe en GPUs de 8 GiB o incluso en una RTX 3050 Laptop de 4 GiB con offload, lo que permite prototipado local de aplicaciones multimodales sin infraestructura cloud.
- Análisis de vídeo (experimental): aunque no validado en los tests publicados, el modelo declara soporte de vídeo, lo que abriría casos de resumen de clips o detección de eventos, sujeto a verificación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los datos de validación publicados son pruebas de humo (smoke tests), no benchmarks de calidad:

| Variante | Safetensors | GPU de prueba | Casos superados | Memoria pico asignada |
|---|---:|---|---:|---:|
| 4b-nf4-transformers-5.26 | 4,53 GB | NVIDIA L4 | 6/6 | 4,71 GiB |
| 8b-nf4-transformers-5.26 | 7,41 GB | NVIDIA L4 | 6/6 | 7,39 GiB |
| 4b-nf4 (heredada) | 4,53 GB | NVIDIA L4 | no disponible | 5,25 GiB |
| 8b-nf4 (heredada) | 7,41 GB | NVIDIA L4 | no disponible | 8,36 GiB |

Pruebas adicionales en Windows 11 con RTX 3050 Laptop (4 GiB de VRAM dedicada):

| Variante | Resultado | Memoria pico CUDA | Carga del modelo | Tiempo hasta primer token |
|---|---|---:|---:|---:|
| 4b-nf4-transformers-5.26 | Respondió "Red" a un PNG rojo | 4,40 GiB | no disponible | no disponible |
| 8b-nf4-transformers-5.26 | Respondió correctamente a PNG rojo y azul | 7,16 GiB | 12,4 s | 30,5-33,6 s |

Los casos de humo verificaron dos colores de imagen, OCR, pregunta sobre dos imágenes, pointing de una cuchara y forma y no vacuidad de máscaras de segmentación. El autor advierte explícitamente que no constituyen un benchmark ni una afirmación de paridad de calidad con los modelos originales.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,71 GiB de asignación pico para la variante 4B y 7,39 GiB para la 8B en los prompts de prueba (medición de PyTorch, no requisito mínimo de VRAM). Las variantes heredadas registraron 5,25 GiB y 8,36 GiB respectivamente.
- GPU recomendadas: NVIDIA L4 (validada en Linux); NVIDIA GeForce RTX 3050 Laptop de 4 GiB (validada en Windows 11 con asignación pico superior a la VRAM dedicada, es decir, con offload a memoria del sistema).
- Cabe en GPU de consumo: sí, ambas variantes; la 4B en tarjetas de 4-6 GiB con offload y la 8B en tarjetas de 8 GiB o superiores.
- Opciones de despliegue: Transformers 5.26 con `AutoModelForImageTextToText` y `AutoProcessor` (ruta nativa, sin código remoto); Transformers con `trust_remote_code=True` para las variantes heredadas. No es compatible con llama.cpp, Ollama ni runtimes GGUF/Vulkan.
- Latencia y throughput: en RTX 3050 Laptop, la variante 8B registró 12,4 s de carga y 30,5-33,6 s hasta el primer token. No hay datos de throughput.
- Requisitos de entorno: PyTorch con CUDA (2.11.0 con CUDA 13.0 en las pruebas Linux), bitsandbytes 0.50.2, Accelerate 1.16.0. ROCm en Windows (Radeon 860M) es un objetivo de validación futuro, no una compatibilidad confirmada. Vídeo, salidas 3D, Windows CUDA y ROCm no se probaron en los jobs de validación Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nikolaus714/molmo3 (esta ficha) | 4B y 8B (variantes) | no disponible | NF4 (bitsandbytes) | Apache 2.0 | Hugging Face, no oficial |
| allenai/Molmo3-4B | 4B | no disponible | pesos completos (BF16) | Apache 2.0 | Hugging Face, oficial |
| allenai/Molmo3-8B | 8B | no disponible | pesos completos (BF16) | Apache 2.0 | Hugging Face, oficial |

La comparativa se limita a los modelos base oficiales, ya que no se dispone de información sobre otros modelos multimodales comparables en la documentación proporcionada. Frente a los originales de Ai2, esta publicación reduce el peso a 4,53 GB y 7,41 GB, a cambio de una posible pérdida de calidad no cuantificada (el autor no publica benchmarks comparativos).

## Limitaciones y advertencias

- Cuantizacion no oficial: el repositorio no está mantenido por Ai2; la calidad puede degradarse respecto a los modelos originales y no se ha medido con benchmarks.
- Pruebas de humo, no benchmarks: los resultados 6/6 y las pruebas en RTX 3050 son validaciones funcionales mínimas, no evidencia de paridad de calidad.
- Componentes sin cuantizar: el codificador visual, el conector y las cabezas de pointing y segmentación permanecen en BF16, por lo que el ahorro de memoria es menor que en una cuantización total.
- Sin soporte GGUF: los archivos no cargan en runtimes GGUF/Vulkan (llama.cpp, Ollama).
- Cobertura de validación limitada: vídeo, salidas 3D, Windows CUDA y ROCm no se probaron en los jobs Linux; ROCm en Windows es solo un objetivo futuro.
- Memoria pico superior a la VRAM en la RTX 3050: las asignaciones pico (4,40 y 7,16 GiB) exceden los 4 GiB dedicados de la tarjeta, lo que implica offload y latencias altas (30-33 s hasta el primer token en la 8B).
- Idiomas y sesgos: no disponibles en la información proporcionada; no se puede evaluar el soporte multilingüe ni los sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantización no oficial conviene verificar las condiciones de los modelos base de Ai2 antes de producción.
- Riesgo de alucinación: no cuantificado en la documentación; aplican las advertencias habituales de los modelos de visión-lenguaje.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/nikolaus714/molmo3
- Variante 4B NF4 nativa: https://huggingface.co/nikolaus714/Molmo3-4B-NF4
- Variante 8B NF4 nativa: https://huggingface.co/nikolaus714/Molmo3-8B-NF4
- Modelo base 4B: https://huggingface.co/allenai/Molmo3-4B
- Modelo base 8B: https://huggingface.co/allenai/Molmo3-8B
- Herramienta Infernik: https://github.com/nikspence/infernik
- Revisión de exportación probada: https://huggingface.co/nikolaus714/molmo3/tree/8a000e14ed8a3c954d7fbd9d0b80f083aee4fffc
