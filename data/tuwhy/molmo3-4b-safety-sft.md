# Tuwhy/Molmo3-4B-Safety-SFT

## Resumen

Molmo3-4B-Safety-SFT es un ajuste fino supervisado (SFT) del modelo multimodal allenai/Molmo3-4B, publicado por el usuario Tuwhy en Hugging Face. El modelo se ha entrenado sobre pares de imagen y pregunta del dataset MIS (Tuwhy/MIS_Train) con el objetivo declarado de evaluar seguridad multimodal, usando la respuesta de referencia completa como objetivo de entrenamiento. La tarea declarada en el Hub es image-text-to-text, es decir, entrada de imagen y texto con salida de texto.

El modelo conserva la arquitectura y el tamaño del base: 4.876.182.016 parámetros en pesos Safetensors, lo que lo sitúa en la categoría de 4B (etiqueta del autor) con un repositorio de 19,5 GB. Al ser un fine-tune de seguridad sobre un modelo de visión-lenguaje, su relevancia práctica está en pipelines de moderación y evaluación de contenido multimodal, no en generación generalista. La información pública disponible es muy escasa: no hay licencia, idiomas, benchmarks ni detalles de hiperparámetros en la model card.

Conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que requiere `trust_remote_code=True` porque incluye código propio de Molmo3. Es un artefacto de investigación incipiente, no un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de allenai/Molmo3-4B; transformer multimodal de visión-lenguaje, detalles no especificados en la model card) |
| Parametros totales | 4.876.182.016 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos Safetensors en precisión completa; no hay GGUF ni AWQ/GPTQ en el repo) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tamaño del repo: 19,5 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune supervisado de allenai/Molmo3-4B, un modelo de la familia Molmo de AI2 orientado a tareas image-text-to-text. La model card no describe la arquitectura interna (número de capas, mecanismo de atención, encoder visual, resolución de imagen) ni la longitud de contexto; solo indica que se incluye la implementación original de Molmo3 en el repositorio y que se debe revisar antes de activar `trust_remote_code=True`.

El entrenamiento consistió en SFT sobre pares de imagen y pregunta del dataset MIS (Tuwhy/MIS_Train), con la respuesta de referencia completa como target. No se documentan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros (learning rate, épocas, batch size). Tampoco se especifica si se congelaron componentes del encoder visual o del LLM. La única innovación declarada es el propio propósito: especialización en evaluación de seguridad multimodal.

## Capacidades

- Generación de texto condicionada a imagen (pipeline image-text-to-text): descripción, respuesta a preguntas sobre imágenes y diálogo multimodal.
- Evaluación de seguridad multimodal: el ajuste se orienta a responder preguntas de seguridad sobre pares imagen-pregunta del dataset MIS.
- Conversación multi-turno: el Hub indica el tag `conversational` y la model card recomienda usar la plantilla de chat incluida.
- Capacidades heredadas de Molmo3-4B (razonamiento visual, OCR, grounding) no están verificadas en esta ficha por falta de documentación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Moderación de contenido multimodal en plataformas: el modelo puede recibir una imagen y una pregunta de seguridad y devolver una respuesta textual, integrándose en un pipeline de revisión previa a publicación; su tamaño de 4B permite desplegarlo en una GPU de gama alta.
- Evaluación automática de datasets de seguridad: sirve para puntuar o clasificar pares imagen-pregunta de conjuntos como MIS, reduciendo el coste de anotación humana en tareas de auditoría.
- Filtrado de datos de entrenamiento multimodal: se puede usar para descartar muestras potencialmente inseguras antes de entrenar otros modelos de visión-lenguaje.
- Investigación en alineación multimodal: como punto de partida para experimentos de SFT sobre seguridad, comparando el comportamiento del base frente al fine-tune.
- Sistemas de asistencia con salvaguardas: en un chatbot que recibe imágenes de usuario, el modelo puede actuar como capa de comprobación de seguridad antes de pasar la consulta al modelo principal.
- Red teaming y generación de casos de prueba: para construir conjuntos de evaluación de seguridad multimodal a partir de respuestas de referencia del dataset MIS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 10-12 GB solo para pesos (4,88B parámetros × 2 bytes), más overhead de activaciones y del encoder visual; en la práctica se recomienda una GPU de 24 GB o superior.
- En cuantización de 8 bits: alrededor de 6-8 GB de pesos; en 4 bits, alrededor de 3-4 GB, aunque el repositorio no publica pesos cuantizados y habría que generarlos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en FP16 con batch reducido; en GPUs de 16 GB solo con cuantización de 8 bits o inferior.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requisito del repo); vLLM, TGI, llama.cpp y Ollama no están confirmados para esta arquitectura Molmo3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tuwhy/Molmo3-4B-Safety-SFT | 4,88B | No disponible | Seguridad multimodal (SFT) | No disponible | Hugging Face, 0 descargas |
| allenai/Molmo3-4B (base) | 4B (etiqueta del autor) | No disponible | Visión-lenguaje general | No disponible en esta ficha | Hugging Face |
| Modelos de seguridad multimodal de 3-7B (p. ej. Llava-Guard, ShieldGemma) | 3-7B | Variable | Moderación multimodal | Variable | Hugging Face |

La comparativa con alternativas concretas no está disponible con datos verificados en la información proporcionada; la única referencia segura es el modelo base allenai/Molmo3-4B, del que este fine-tune hereda tamaño y arquitectura.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un SFT sobre un dataset concreto (MIS), puede sobrerrepresentar los sesgos y la distribución de ese conjunto.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas de robustez publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados, lo que impide garantizar su comportamiento fuera del inglés o de ventanas largas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base allenai/Molmo3-4B antes de cualquier despliegue.
- Requiere `trust_remote_code=True` para cargar la implementación incluida de Molmo3; hay que auditar ese código antes de ejecutarlo en producción.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de calidad.
- El ajuste está orientado a evaluación de seguridad; su rendimiento en tareas generales de visión-lenguaje puede degradarse respecto al base.
- No se publican pesos cuantizados ni recetas de despliegue optimizado (vLLM, llama.cpp), lo que complica la inferencia en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Tuwhy/Molmo3-4B-Safety-SFT
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Dataset MIS: https://huggingface.co/datasets/Tuwhy/MIS_Train
