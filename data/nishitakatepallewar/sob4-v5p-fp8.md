# nishitaKatepallewar/sob4-v5p-fp8

## Resumen

sob4-v5p-fp8 es una cuantización en FP8 del modelo ajustado sob4-v5p, que a su vez deriva del modelo base Qwen/Qwen3.5-4B. Lo publica el usuario nishitaKatepallewar en Hugging Face bajo licencia Apache 2.0. El modelo está orientado a tareas de tipo image-text-to-text (entrada multimodal con salida de texto) y a generación de texto conversacional, con un enfoque práctico en la producción de objetos JSON estructurados precedidos, en ocasiones, de una breve línea de razonamiento etiquetada como "Working:".

La relevancia de esta ficha radica en que combina tres elementos: un modelo base compacto de la familia Qwen3.5 (4B parámetros), un ajuste fino específico del autor y una cuantización FP8 W8A8 realizada con compressed-tensors que permite cargar el modelo directamente en vLLM. El resultado es un artefacto de 6,8 GB con 4.659.865.088 parámetros reales en safetensors, pensado para despliegues de inferencia eficientes en GPU con soporte de FP8.

Al tratarse de un modelo derivado con muy poca documentación pública (0 descargas y 0 likes en el momento de la consulta), la información disponible es limitada: la model card se centra en las notas de inferencia y no detalla el dataset de ajuste fino, el proceso de entrenamiento ni resultados de benchmarks. Esta ficha refleja esa escasez de datos de forma explícita y marca como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), cuantización FP8 W8A8 con compressed-tensors |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (W8A8 dynamic, compressed-tensors) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizado FP8) |

## Arquitectura y entrenamiento

El modelo es una cuantización FP8 del ajuste fino sob4-v5p, que parte de Qwen/Qwen3.5-4B. La arquitectura subyacente es la del modelo base Qwen3.5 de 4B parámetros, un transformer de la familia Qwen, aunque la model card no detalla capas, atención ni configuración interna. La cuantización se realiza en formato FP8 con esquema W8A8 dinámico mediante la librería compressed-tensors, lo que reduce el peso del repositorio a 6,8 GB y permite cargar el modelo directamente en vLLM.

No se dispone de información sobre el proceso de ajuste fino: no consta el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o supervisión humana, ni qué innovaciones técnicas (decodificación especulativa, atención lineal, etc.) incorpora el modelo base. La model card únicamente documenta el comportamiento de inferencia esperado: el modelo puede escribir una línea breve "Working:" antes del objeto JSON de salida, por lo que el autor recomienda generar sin `response_format` ni decodificación restringida por esquema JSON y parsear la salida con la función `extract_json` estándar de SOB (regex `\{.*\}`), que ignora esa línea previa.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de diálogo multi-turno según la etiqueta "conversational".
- Entrada multimodal image-text-to-text: el pipeline declarado admite imágenes junto con texto como entrada.
- Producción de salida estructurada en JSON, precedida opcionalmente de una línea de razonamiento "Working:".
- Compatible con text-generation-inference (TGI) y con vLLM para despliegue en producción.
- Cuantización FP8 lista para cargarse directamente en vLLM sin conversión adicional.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible salvo la entrada de imagen implícita en el pipeline image-text-to-text.

## Casos de uso

- Extracción de datos estructurados: el modelo puede recibir texto o una imagen con texto y devolver un objeto JSON parseable con `extract_json`, adecuado para pipelines de extracción de entidades o campos en documentos.
- Procesamiento de documentos escaneados: gracias a su pipeline image-text-to-text, puede tomar una imagen de un documento y generar una representación JSON de su contenido, integrándose en flujos de digitalización.
- Asistentes conversacionales en inglés: su etiqueta conversacional y su tamaño de 4B permiten desplegar un chatbot ligero con contexto de diálogo en entornos con recursos limitados.
- Backend de inferencia en vLLM: al cargarse directamente en vLLM en FP8, es adecuado para servir peticiones concurrentes con menor huella de memoria que la versión sin cuantizar.
- Prototipado de agentes con salida JSON: la línea "Working:" permite separar el razonamiento del resultado estructurado, útil en pipelines que necesitan trazabilidad del paso intermedio.
- Pruebas de integración con TGI: la etiqueta text-generation-inference indica compatibilidad con ese servidor, útil para validar despliegues estandarizados.
- Evaluación comparativa de cuantizaciones FP8: sirve como artefacto de referencia para medir la degradación de calidad frente al modelo base Qwen3.5-4B en tareas de generación estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,8 GB en FP8, por lo que se necesita al menos ese espacio en VRAM más el overhead de activaciones y caché KV; una estimación práctica parte de unos 8-10 GB en GPU para contextos moderados, aunque el valor exacto depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, GPUs con 16 GB o más (por ejemplo, RTX 4090, A100, H100) son candidatas razonables, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Con 6,8 GB de pesos en FP8, es plausible en GPUs de consumo con 12-16 GB de VRAM, aunque la compatibilidad FP8 en GPUs consumer depende del soporte del runtime y no está verificada.
- Opciones de despliegue: vLLM (carga directa según la model card), text-generation-inference (etiqueta tgi) y transformers. No se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sob4-v5p-fp8 | 4,66B | no disponible | FP8 W8A8 | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no cuantizado | no disponible | Hugging Face |
| sob4-v5p (ajuste original) | no disponible | no disponible | no cuantizado | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría; la comparativa se limita a parámetros, licencia y formato de pesos.

## Limitaciones y advertencias

- Documentación muy escasa: la model card no detalla dataset de ajuste, proceso de entrenamiento ni evaluación, lo que dificulta validar su calidad.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 4B ajustado sin benchmarks públicos, la fiabilidad en tareas factuales es incierta.
- Salida no estrictamente JSON: el modelo puede anteponer una línea "Working:", por lo que no debe usarse con decodificación restringida por esquema JSON y requiere parseo con regex.
- Idiomas: solo inglés declarado; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar las condiciones del modelo base.
- Compatibilidad FP8: depende del soporte de compressed-tensors y del runtime (vLLM); en GPUs sin soporte FP8 puede requerir fallback o no funcionar.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nishitaKatepallewar/sob4-v5p-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo ajustado de origen: https://huggingface.co/nishitaKatepallewar/sob4-v5p (referenciado en la model card)
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors (referenciada por la etiqueta del modelo)
- vLLM: https://github.com/vllm-project/vllm (runtime de carga directa mencionado en la model card)
- Text-generation-inference: https://github.com/huggingface/text-generation-inference (etiqueta del modelo)
