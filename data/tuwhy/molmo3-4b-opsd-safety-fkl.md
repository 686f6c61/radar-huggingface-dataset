# Tuwhy/Molmo3-4B-OPSD-Safety-FKL

## Resumen

Molmo3-4B-OPSD-Safety-FKL es un ajuste fino del modelo multimodal allenai/Molmo3-4B, publicado por el usuario Tuwhy en Hugging Face. El modelo parte de la arquitectura Molmo3 de AllenAI, orientada a tareas de imagen-texto-a-texto, y ha sido especializado mediante destilación propia sobre política (on-policy self-distillation, OPSD) para evaluación de seguridad multimodal. El repositorio contiene los pesos completos en formato Safetensors (4.876.182.016 parámetros, 19,5 GB) junto con la implementación original de Molmo3.

El objetivo declarado es la evaluación de seguridad en entornos multimodales: el modelo recibe pares de imagen y pregunta y genera respuestas destinadas a valorar riesgos de seguridad. El entrenamiento emplea OPSD con divergencia KL forward sobre el vocabulario completo: el estudiante genera respuestas al prompt original y una copia congelada del modelo inicial puntúa esas respuestas con acceso a una respuesta de referencia. Este enfoque busca alinear el comportamiento del estudiante con el del profesor sin necesidad de anotaciones humanas adicionales por paso.

Su relevancia radica en ser un ejemplo de especialización de un modelo de visión-lenguaje de ~4,9 B de parámetros para una tarea concreta de seguridad, con un pipeline declarado de image-text-to-text y compatibilidad con endpoints. No obstante, la información pública del repositorio es escasa: no se documentan licencia, idiomas, benchmarks ni detalles del conjunto de datos más allá de su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Molmo3 (modelo multimodal imagen-texto-a-texto; detalles internos no disponibles) |
| Parametros totales | 4.876.182.016 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en Safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors |
| Modelo base | allenai/Molmo3-4B |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere custom_code / trust_remote_code) |
| Tamano del repositorio | 19,5 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Molmo3 de AllenAI, un modelo multimodal de tipo imagen-texto-a-texto con aproximadamente 4,9 B de parámetros totales. El repositorio incluye la implementación original de Molmo3 y requiere `trust_remote_code=True` para cargar el código personalizado, lo que implica que la arquitectura exacta (backbone de lenguaje, codificador visual, mecanismo de fusión multimodal) no está documentada en la model card y debe revisarse en el código incluido.

El ajuste fino se realizó sobre pares de imagen y pregunta del conjunto de datos MIS (Tuwhy/MIS_Train), orientado a evaluación de seguridad multimodal. El método es OPSD (on-policy self-distillation) con divergencia KL forward sobre el vocabulario completo: el estudiante genera respuestas al prompt original y una copia congelada del modelo de partida puntúa esas respuestas con acceso a una respuesta de referencia. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO adicionales. Tampoco se especifican innovaciones técnicas propias más allá del esquema de destilación.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Evaluación de seguridad multimodal: respuestas orientadas a valorar riesgos en pares imagen-pregunta.
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Uso mediante plantilla de chat incluida en el repositorio.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio o modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso

- Moderación de contenido multimodal: el modelo puede evaluar pares de imagen y pregunta para detectar contenido inseguro, aprovechando su ajuste específico sobre el dataset MIS de seguridad.
- Auditoría de datasets de visión-lenguaje: sirve para puntuar muestras de imagen-texto y filtrar ejemplos potencialmente dañinos antes de usarlos en entrenamiento.
- Evaluación de riesgos en asistentes visuales: integrado como componente de verificación que revisa respuestas de otro modelo multimodal ante entradas con imagen.
- Investigación en alineación con OPSD: el repositorio documenta un esquema de destilación on-policy con KL forward que puede reproducirse o compararse en experimentos de seguridad.
- Filtrado previo en pipelines de moderación: al ser un modelo de ~4,9 B, puede desplegarse en infraestructura moderada para preclasificar pares imagen-pregunta antes de escalar a revisión humana.
- Prototipado de sistemas de seguridad conversacionales: la etiqueta conversational y la plantilla de chat permiten construir diálogos multi-turno de evaluación de riesgo.
- Base para ajustes posteriores: al publicarse los pesos completos en Safetensors, puede servir como punto de partida para especializaciones adicionales en seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 10-12 GB solo para pesos, más overhead de activaciones y del codificador visual; el repositorio ocupa 19,5 GB, lo que sugiere pesos en varios formatos o precisión superior.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con margen; RTX 4090 (24 GB) es viable en BF16 para inferencia básica.
- GPU de consumo: cabe en RTX 4090 y, con cuantización a 8 bits, potencialmente en GPUs de 16 GB; no se publican variantes GGUF para llama.cpp.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado de Molmo3); vLLM, TGI, Ollama o llama.cpp no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tuwhy/Molmo3-4B-OPSD-Safety-FKL | 4,88 B | no disponible | Seguridad multimodal (OPSD) | no disponible | Hugging Face, 0 descargas |
| allenai/Molmo3-4B | no disponible | no disponible | Modelo base multimodal | no disponible | Hugging Face |
| Otros modelos de seguridad multimodal de ~4-5 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo base declarado; no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base allenai/Molmo3-4B y del repositorio.
- Idiomas no declarados: el comportamiento multilingüe es desconocido.
- Requiere `trust_remote_code=True` por el código personalizado de Molmo3; debe revisarse el código antes de ejecutarlo en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas de seguridad ni en tareas generales.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de moderación, los falsos negativos y positivos pueden tener consecuencias.
- Sesgos conocidos: no documentados; el ajuste sobre un dataset específico (MIS) puede introducir sesgos de dominio.
- Longitud de contexto desconocida: limita el diseño de aplicaciones con entradas largas.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso en producción.
- El método OPSD con KL forward sobre vocabulario completo puede producir respuestas muy cercanas al profesor congelado, con menor diversidad; no se documenta el impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tuwhy/Molmo3-4B-OPSD-Safety-FKL
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tuwhy/MIS_Train
