# scottlowry/Ornith-1.5-9B-oQ8e-mtp

## Resumen

Ornith-1.5-9B-oQ8e-mtp es una cuantización mixta de 8 bits del modelo Ornith-1.5-9B, desarrollado originalmente por ornith-ai y publicado en Hugging Face por el usuario scottlowry. El checkpoint emplea la herramienta oQ de oMLX (v0.7.4.dev1) para aplicar precisión mixta: la mayor parte de los pesos se almacena en affine 8-bit con grupos de 64, mientras que una fracción reducida se mantiene en BF16. El resultado es un peso medio efectivo de 8,881 bits por parámetro.

El modelo base pertenece a la familia Qwen3.5 (etiqueta `qwen3_5` en el repositorio) y cuenta con 9.653 millones de parámetros totales, de los cuales 8.954 millones corresponden al modelo de lenguaje, 456 millones a un codificador de visión y 243 millones a una cabeza MTP (multi-token prediction). Esta última permite decodificación especulativa nativa, lo que acelera la generación en entornos compatibles.

La relevancia de esta ficha radica en que ofrece un formato optimizado para MLX, el framework de Apple, lo que permite ejecutar un modelo multimodal de casi 10.000 millones de parámetros en hardware Apple Silicon con un consumo de almacenamiento de aproximadamente 10,7 GB. Es una opción práctica para desarrolladores que trabajan en Mac y necesitan un modelo local con capacidades de visión y tool calling, aunque la información pública sobre el modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con cabeza MTP y codificador de visión |
| Parametros totales | 9.653.104.368 (9,653B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit grupo 64 (94,917% de los pesos) + BF16 (5,083%); media efectiva 8,881 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Tamano del repo | 10,7 GB (9,980 GiB) |
| Modelo base | ornith-ai/Ornith-1.5-9B |
| Desglose de almacenamiento | LM: 8,954B / 8,861 GiB; visión: 0,456B / 0,849 GiB; MTP: 0,243B / 0,270 GiB |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo Ornith-1.5-9B, que según la etiqueta `qwen3_5` sigue la arquitectura de la familia Qwen3.5: un transformer denso con atención estándar y un codificador de visión integrado para tareas multimodales. La presencia de una cabeza MTP de 243 millones de parámetros indica que el modelo base fue entrenado con objetivos de predicción multi-token, lo que habilita decodificación especulativa y puede mejorar el throughput en inferencia.

La cuantización se realizó con oQ (oMLX v0.7.4.dev1), que aplica precisión mixta: los tensores del modelo de lenguaje y del codificador de visión se almacenan en affine 8-bit con grupos de 64, mientras que una fracción del 5,083% de los pesos (0,491B parámetros) se conserva en BF16, presumiblemente para capas sensibles a la precisión como embeddings o normas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.5.
- Procesamiento de imágenes gracias al codificador de visión de 456 millones de parámetros.
- Decodificación especulativa mediante la cabeza MTP, que permite generar varios tokens por paso en implementaciones compatibles.
- Soporte de tool calling y function calling, asumiendo que el modelo base lo incluye (no confirmado en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no confirmado en la información disponible.
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac: el checkpoint de 10,7 GB cabe en la memoria unificada de un Mac con 16 GB o más, permitiendo ejecutar un modelo de 9,6B parámetros con visión sin GPU dedicada.
- Asistente de análisis de imágenes en escritorio: el codificador de visión permite describir capturas, diagramas o documentos escaneados directamente en aplicaciones nativas de macOS.
- Prototipado rápido de agentes: la cabeza MTP y el soporte potencial de tool calling facilitan la construcción de pipelines multi-paso en entornos de desarrollo con MLX.
- Generación de código en local: un modelo de casi 10B en 8 bits ofrece un equilibrio entre calidad y requisitos de memoria para autocompletado y revisión de código en el editor.
- Transcripción y resumen de documentación técnica con imágenes: combinación de visión y contexto de texto para procesar manuales o informes con figuras.
- Investigación en cuantización: el checkpoint sirve como referencia para estudiar el impacto de la precisión mixta (8,881 bits/peso) en la calidad de un modelo multimodal de ~10B.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse totalmente en local, evita el envío de datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~10,7 GB para los pesos en disco; en ejecución se necesita espacio adicional para caché KV y activaciones, por lo que se recomiendan al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1 Pro o superior, M2/M3/M4 con 16 GB o más). No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 16 GB o más; no aplica a GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: MLX (librería `mlx`), oMLX; no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP puede mejorar el throughput en implementaciones que la aprovechen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith-1.5-9B-oQ8e-mtp | 9,653B | no disponible | Sí | no disponible | MLX safetensors 8-bit |
| Ornith-1.5-9B (base) | 9,653B | no disponible | Sí | no disponible | safetensors BF16 |
| Qwen3.5-9B (referencia de familia) | ~9B | no disponible | no confirmado | no disponible | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio; es imprescindible consultar la licencia del modelo base (ornith-ai/Ornith-1.5-9B) antes de cualquier uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA o AMD sin conversión.
- La cuantización a 8 bits puede introducir degradación en tareas sensibles a la precisión, aunque la mezcla con BF16 en el 5% de los pesos mitiga parcialmente este efecto.
- No hay información pública sobre sesgos, datos de entrenamiento ni evaluación de alucinaciones del modelo base.
- El contexto máximo no está documentado, lo que dificulta planificar aplicaciones con ventanas largas.
- El número de descargas (82) y la ausencia de likes sugieren una validación comunitaria muy limitada; conviene evaluar el modelo en el caso de uso concreto antes de producción.
- La model card indica que el checkpoint se re-cuantizó el 2026-11-11; versiones anteriores pueden diferir en calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scottlowry/Ornith-1.5-9B-oQ8e-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
