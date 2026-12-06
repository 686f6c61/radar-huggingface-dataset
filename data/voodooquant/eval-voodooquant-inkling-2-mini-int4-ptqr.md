# voodooquant/Eval-voodooquant-Inkling-2-Mini-INT4-PTQR

## Resumen

Inkling-2-Mini-INT4-PTQR es una copia de evaluación del modelo multimodal Inkling-2-Mini, publicado originalmente por Thinking Machines Lab y cuantizado por el usuario voodooquant bajo la técnica PTQR (Post-Training Quantization with Reconstruction). Se trata de un modelo de tipo image-text-to-text (visión-lenguaje) orientado a conversación, distribuido en formato safetensors de 4 bits con pesos de texto en W4A8 (pesos de 4 bits, activaciones de 8 bits) y visión en INT8.

El modelo cuenta con aproximadamente 26.779 millones de parámetros totales (unos 26,8 mil millones), lo que lo sitúa en la gama media-alta de modelos multimodales. El repositorio ocupa 15 GB y está empaquetado para su uso con la librería vLLM, lo que facilita el despliegue en entornos de inferencia de alto rendimiento.

Esta ficha corresponde a una copia de evaluación que fija los pesos del publicador original para comparativas de la técnica PTQR; no es una nueva versión del modelo, sino una réplica con fines de reproducibilidad. La licencia es Apache 2.0, aunque se remite también a la política de uso aceptable del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles internos no especificados) |
| Parámetros totales | 26.779.413.632 (~26,8 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (W4A8 para texto, INT8 para visión); técnica PTQR |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (4 shards), empaquetado para vLLM |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Por la etiqueta de pipeline (image-text-to-text) y la mención de pesos de texto y visión separados, se deduce una arquitectura multimodal con un codificador de visión y un decodificador de lenguaje, pero no se especifican el tipo de transformer, el número de capas, la dimensionalidad ni el mecanismo de atención.

Respecto al entrenamiento, la model card no aporta datos sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación técnica destacable en esta copia es la cuantización PTQR (Post-Training Quantization with Reconstruction), que reconstruye los pesos tras la cuantización para reducir la pérdida de precisión, combinando W4A8 en el texto e INT8 en la visión.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes y texto conjuntamente (image-text-to-text).
- Razonamiento y respuesta a partir de entradas visuales.
- Capacidades multilingües: no confirmadas en la documentación disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripción y análisis de imágenes: el modelo puede recibir una imagen junto a una instrucción textual y generar descripciones detalladas, útil en sistemas de accesibilidad o catalogación automática de contenido visual.
- Asistentes conversacionales multimodales: integración en interfaces de chat donde el usuario adjunta capturas o fotografías y espera respuestas contextualizadas, aprovechando su naturaleza conversacional.
- Extracción de información de documentos escaneados: lectura de facturas, formularios o tickets combinando visión y lenguaje para devolver datos estructurados.
- Moderación de contenido visual: clasificación y descripción de imágenes para pipelines de revisión, con el modelo como primer filtro semántico.
- Evaluación de técnicas de cuantización: al ser una copia de evaluación PTQR, sirve para comparar la degradación de calidad frente al modelo original en tareas de visión-lenguaje.
- Despliegue en producción con vLLM: su empaquetado para vLLM permite servir el modelo con batching continuo y gestión eficiente de memoria en entornos con GPU de gama alta.
- Prototipado de aplicaciones RAG multimodales: combinación de recuperación de imágenes y texto con generación para responder consultas sobre bases de conocimiento visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos de 4 bits, el modelo ocupa aproximadamente 15 GB en disco; en memoria se requiere espacio adicional para activaciones y caché KV, por lo que se estiman en torno a 18-24 GB de VRAM para contexto moderado (estimación orientativa, no confirmada).
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) podría ser suficiente para contextos cortos con la cuantización de 4 bits.
- Cabe en GPU consumer: probablemente en RTX 4090 y RTX 3090 (24 GB), con margen limitado; no confirmado.
- Opciones de despliegue: vLLM (soporte nativo según la librería declarada); otros motores como llama.cpp u Ollama no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-INT4-PTQR (esta copia) | ~26,8 mil millones | no disponible | Apache 2.0 | Hugging Face (vLLM) |
| Inkling-2-Mini (original) | no disponible | no disponible | Apache 2.0 | Hugging Face (Thinking Machines Lab) |
| Alternativas multimodales de gama similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 4 bits (W4A8) puede introducir degradación de calidad respecto al modelo original en tareas sensibles a la precisión, como el razonamiento matemático o la lectura fina de texto en imágenes.
- No se han publicado evaluaciones que cuantifiquen la pérdida de rendimiento de esta copia frente al modelo original.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas visuales puede describir elementos inexistentes en la imagen.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados no confirmados; el rendimiento fuera del inglés (u otros idiomas no especificados) es incierto.
- Aunque la licencia es Apache 2.0, el uso está sujeto a la política de uso aceptable de Thinking Machines Lab, que puede restringir ciertos casos de uso comercial o malintencionado.
- Al ser una copia de evaluación con 0 descargas y 0 likes, carece de validación comunitaria; conviene verificar la integridad de los pesos antes de usarla en producción.
- El soporte se limita a vLLM según la librería declarada; la compatibilidad con otros motores de inferencia no está garantizada.

## Enlaces

- [Hugging Face: voodooquant/Eval-voodooquant-Inkling-2-Mini-INT4-PTQR](https://huggingface.co/voodooquant/Eval-voodooquant-Inkling-2-Mini-INT4-PTQR)
- [Model card del publicador original](https://huggingface.co/voodooquant/Inkling-2-Mini-INT4-PTQR/blob/3f17a357341a5fa74c4abe2acae4b490d1ba52f3/README.md)
- [Ficheros originales en el commit 3f17a35734](https://huggingface.co/voodooquant/Inkling-2-Mini-INT4-PTQR/tree/3f17a357341a5fa74c4abe2acae4b490d1ba52f3)
- [Registro de experimentos PTQR](https://github.com/curvedinf/ptqr/tree/main/experiments)
- [Modelo original: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Política de uso aceptable del modelo](https://thinkingmachines.ai/model-acceptable-use-policy/)
