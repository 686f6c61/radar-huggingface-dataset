# Neurobrix/medgemma-2-26B-A4B-it-nbx

## Resumen

`Neurobrix/medgemma-2-26B-A4B-it-nbx` es un paquete de pesos y runtime publicado por Neurobrix el 21 de diciembre de 2026 para ejecutar localmente el modelo multimodal médico `google/medgemma-2-26B-A4B-it` de Google. El identificador indica una arquitectura de mezcla de expertos (MoE) con 26 000 millones de parámetros totales y aproximadamente 4 000 millones activos por token, orientada a tareas de imagen-texto-a-texto en el ámbito sanitario.

No es un ajuste fino nuevo ni un cambio de arquitectura: se declara explícitamente como `base_model:finetune` de `google/medgemma-2-26B-A4B-it`, de modo que el interés práctico está en el formato de distribución y en la pila de inferencia (etiquetas `nbx` y `triton`), no en una mejora de capacidades del modelo base. El repositorio ocupa 53,1 GB y está sujeto a acceso restringido con aceptación de condiciones.

Su relevancia ahora es acotada pero específica: permite evaluar MedGemma 2 26B-A4B con un runtime alternativo basado en Triton, con 10 descargas y 0 likes en el momento de la consulta, lo que lo convierte en un artefacto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), segun el identificador del modelo base; detalles internos no disponibles |
| Parametros totales | 26B (segun el identificador `medgemma-2-26B-A4B-it`) |
| Parametros activos | 4B (segun el sufijo `A4B` del identificador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `health-ai-developer-foundations` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Propietario del runtime Neurobrix (`nbx`), con backend Triton; no disponible informacion sobre safetensors o GGUF |
| Pipeline | image-text-to-text |
| Libreria | neurobrix |
| Tamano del repositorio | 53,1 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Fecha de creacion / actualizacion | 2026-12-21 / 2026-12-27 |

## Arquitectura y entrenamiento

El modelo base es `google/medgemma-2-26B-A4B-it`, de la familia MedGemma de Google orientada a IA médica abierta. El nombre compacta la información arquitectónica disponible: 26B de parámetros totales en configuración MoE con 4B activos por token, y el sufijo `-it` indica ajuste para seguimiento de instrucciones. No se dispone de información detallada sobre el número de expertos, el mecanismo de enrutamiento, la dimensión de las capas ni la naturaleza híbrida o puramente transformer del bloque base.

El paquete de Neurobrix añade una capa de distribución propia: los pesos se publican en formato `nbx`, asociado a la librería `neurobrix` y con implementaciones en Triton según las etiquetas del repositorio. No figura información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del corpus médico, ni sobre fases de RLHF o DPO. Tampoco hay datos publicados por Neurobrix sobre innovaciones técnicas como decodificación especulativa o atención lineal. Todo lo relativo a entrenamiento debe consultarse en la model card del modelo base de Google.

## Capacidades

- Entrada conjunta de imagen y texto con salida de texto (pipeline `image-text-to-text`).
- Tareas médicas multimodales: interpretación de imágenes clínicas acompañadas de instrucciones en lenguaje natural, a tenor de la familia MedGemma.
- Seguimiento de instrucciones en una o varias interacciones (`-it`), con turnos múltiples de texto e imagen.
- Generación de texto libre, resúmenes y explicaciones a partir de contenido clínico, segun el proposito declarado del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la ficha de Hugging Face no lista idiomas; no debe asumirse cobertura multilingue).
- Capacidades especiales (modo de razonamiento, audio, vídeo): no disponible.

## Casos de uso

- Soporte a la lectura de estudios de imagen: el modelo recibe una radiografía o una imagen dermatológica junto con una pregunta estructurada y devuelve una descripción textual. Es el uso natural de un pipeline image-text-to-text médico, siempre con supervisión de un profesional.
- Triaje documental en entornos de investigación: clasificación y resumen de informes clínicos con campos de texto e imágenes adjuntas, para construir conjuntos anotados en estudios retrospectivos aprobados por un comité ético.
- Asistente de segunda opinión para profesionales: generación de borradores de impresión diagnóstica que el clínico revisa y corrige, aprovechando el ajuste de instrucciones del modelo base.
- Educación y formación médica: explicación guiada de hallazgos en imágenes docentes, con preguntas de seguimiento en varios turnos.
- Evaluación de software sanitario: banco de pruebas local para comparar el comportamiento del formato `nbx` frente a los pesos originales de Google en el mismo conjunto de preguntas clínicas.
- Investigación sobre eficiencia en despliegue: al ser un MoE con 4B activos sobre 26B totales, permite medir coste de prefill y decodificación, así como el efecto del backend Triton, en máquinas con memoria limitada.
- Prototipado de pipelines de inferencia local en entornos con requisitos de residencia de datos, donde no se puede enviar información clínica a una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha de Hugging Face de este repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni de evaluaciones médicas como MedQA o VQA-RAD, y no debe atribuirse a este paquete ningún resultado publicado para el modelo base sin verificación directa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, 26B de parámetros en bf16 suponen unos 52 GB de pesos, coherentes con los 53,1 GB del repositorio; en cuantización de 8 bits se rondarían 26 GB y en 4 bits unos 13-15 GB, mas el estado de la cache KV y el procesador de vision, sin datos confirmados para este runtime.
- GPU recomendadas: no disponible. Por volumen de pesos, el modelo en precision nativa requiere aceleradores de 80 GB (A100, H100) o reparto entre varias GPU; el uso de cuantizacion permitiria tarjetas de 24 GB, aunque no hay soporte documentado.
- Cabe en GPU de consumo: no disponible. No se documenta soporte para RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: el repositorio esta asociado a la libreria `neurobrix` y a etiquetas `nbx` y `triton`, lo que apunta a un runtime propio sobre GPU NVIDIA. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix medgemma-2-26B-A4B-it-nbx | 26B totales / 4B activos | No disponible | `health-ai-developer-foundations` | Gated, 10 descargas | Paquete `nbx` con runtime Triton sobre el modelo base |
| google/medgemma-2-26B-A4B-it | 26B totales / 4B activos | No disponible | `health-ai-developer-foundations` | Repositorio oficial de Google | Pesos de referencia; contexto exacto y benchmarks deben consultarse en su model card |
| Modelos de la familia MedGemma de menor tamano (segun la denominacion MedGemma de Google) | No disponible en la informacion proporcionada | No disponible | `health-ai-developer-foundations` | Repositorios oficiales de Google | Alternativa de menor coste de despliegue; datos no verificados aqui |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Naturaleza no oficial: el publicador es Neurobrix, no Google. El paquete es una redistribucion de pesos del modelo base y no cuenta con validación de calidad publicada.
- Madurez: 10 descargas, 0 likes y una actualización un día posterior a la creación; no existe evidencia comunitaria de que el runtime funcione de forma estable.
- Formato propietario: los pesos en formato `nbx` dependen de la libreria `neurobrix`; migrar a vLLM, llama.cpp, Ollama o TGI puede requerir conversión no documentada.
- Licencia `health-ai-developer-foundations`: es una licencia con condiciones específicas para IA sanitaria, con restricciones de uso clínico, obligaciones de supervisión humana y requisitos adicionales frente a una licencia permisiva. Hay que leerla antes de cualquier uso comercial o clínico.
- Acceso restringido: la descarga exige aceptar condiciones en Hugging Face, lo que afecta a la automatización de pipelines y a la reproducibilidad.
- Riesgo de alucinación: cualquier modelo de lenguaje médico puede generar afirmaciones clínicamente incorrectas con apariencia de autoridad; no debe usarse como dispositivo médico sin validación regulatoria.
- Sesgos: no hay informacion disponible sobre sesgos demográficos, raciales o de sexo en el modelo base ni en este empaquetado.
- Idiomas: la ficha no declara idiomas soportados; no debe asumirse un funcionamiento correcto en castellano sin evaluarlo.
- Contexto: se desconoce la ventana máxima, por lo que no debe planificarse el procesamiento de informes largos o series de imágenes sin medir antes el límite real.
- Uso clínico: el modelo no está validado como dispositivo médico y toda salida debe pasar por revisión de un profesional sanitario cualificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurobrix/medgemma-2-26B-A4B-it-nbx
- Modelo base (Google): https://huggingface.co/google/medgemma-2-26B-A4B-it

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
