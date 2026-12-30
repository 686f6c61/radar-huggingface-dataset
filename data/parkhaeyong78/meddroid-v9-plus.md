# parkhaeyong78/meddroid-v9-plus

## Resumen

MedDroid-v9 Plus es un modelo de lenguaje especializado en razonamiento clínico de casos médicos, publicado por el usuario parkhaeyong78 como entrada para el hackathon MedDroid-v9 (pista de Seguridad: Offline AI for Complex Cases). Se trata de un ajuste fino continuado (continued fine-tune) sobre el adaptador LoRA MedDroid-v9 (rank 8) de CryptoGod97, cuyo modelo base último es google/medgemma-4b-it, un modelo multimodal de 4.000 millones de parámetros de Google.

El modelo se distribuye exclusivamente como un fichero GGUF cuantizado en Q4_K_M (2,49 GB), pensado para ejecutarse de forma completamente offline con llama.cpp u Ollama en hardware modesto. Su propósito declarado es el soporte a la decisión de un facultativo cualificado, no el diagnóstico autónomo ni la atención al paciente, lo que lo sitúa en un contexto explícitamente de investigación.

Es relevante por su enfoque "format-first": en lugar de entrenar un modelo médico desde cero, reutiliza un adaptador existente y entrena únicamente parámetros LoRA adicionales para que la salida siga un formato JSON estructurado de "segunda opinión" (Second Opinion) sobre casos clínicos. No hay datos de benchmarks, licencia explícita en la ficha ni número de descargas (0), lo que indica que es un artefacto experimental muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/medgemma-4b-it) con adaptador LoRA rank 8 superpuesto |
| Parametros totales | No disponible (el modelo base MedGemma-4B tiene 4B; no se confirma el conteo exacto de este artefacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); fusionado a 16 bits antes de cuantizar con llama-quantize, sin overrides --tensor-type ni imatrix |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la ficha; la model card indica que se aplican los términos Health AI Developer Foundations de Google por derivar de MedGemma |
| Formato de pesos | GGUF (fichero medgemma-4b-it.Q4_K_M.gguf, 2,49 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it y sobre él aplica el adaptador LoRA MedDroid-v9 de CryptoGod97 (rank 8), que se reutiliza sin cambios. Sobre esa combinación se entrenan únicamente parámetros LoRA adicionales en un ajuste fino continuado orientado a formato ("format-first"), de modo que la salida del modelo se ajuste a objetivos JSON emparejados de "Second Opinion". No se especifica el rango del LoRA adicional ni el número de pasos o épocas.

Los datos de entrenamiento provienen exclusivamente del split de entrenamiento de MedCaseReasoning (licencia MIT, informes de casos de acceso abierto de PMC), empaquetados como objetivos JSON pareados de Second Opinion; la receta completa y el constructor del dataset están en un notebook público de Kaggle. No se usaron datos externos. El proceso de cuantización emplea la utilidad save_pretrained_gguf de Unsloth con quantization_method='q4_k_m', que fusiona a 16 bits y luego ejecuta llama-quantize Q4_K_M. No se ha documentado el uso de RLHF, DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Razonamiento clínico sobre casos médicos y generación de salidas estructuradas en JSON de "segunda opinión".
- Soporte a la decisión de un facultativo cualificado (uso declarado en la model card).
- Ejecución completamente offline mediante llama.cpp u Ollama, con el fichero GGUF Q4_K_M ya incluido.
- Ajuste fino continuado con LoRA sobre un adaptador existente, reutilizando parámetros preentrenados.
- Capacidades de generación de texto heredadas del modelo base MedGemma-4B (no detalladas para este artefacto).
- Capacidad multimodal (imagen y texto) heredada presumiblemente de MedGemma-4B-it, aunque no se documenta explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento tipo "thinking" (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Segunda opinión estructurada sobre un caso clínico: el modelo genera un JSON de Second Opinion a partir del caso, útil para contrastar la valoración de un facultativo con una salida sistemática y comparable, siempre con supervisión humana.
- Triage y priorización documental offline: al ejecutarse con llama.cpp u Ollama sin conexión, puede desplegarse en entornos aislados (hospitales con red restringida) para clasificar y resumir informes de casos.
- Investigación en razonamiento médico: sirve como base para estudiar el efecto del ajuste "format-first" sobre la consistencia de las salidas estructuradas en tareas de razonamiento clínico.
- Prototipado de asistentes de documentación clínica: integrar el GGUF en una aplicación local que rellene plantillas JSON de valoración a partir de notas de caso, con revisión obligatoria por un profesional.
- Generación de datos sintéticos de entrenamiento: las salidas JSON pareadas pueden emplearse para construir datasets de segunda opinión etiquetados en investigación (con las cautelas de licencia aplicables).
- Evaluación comparativa de cuantizaciones: al ser un Q4_K_M de 2,49 GB sobre un modelo base de 4B, sirve para experimentar con trade-offs de tamaño, latencia y calidad de salida en entornos de bajo consumo.
- Educación y formación clínica asistida: uso en entornos de simulación para que estudiantes confronten su razonamiento con una salida estructurada del modelo, bajo supervisión docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,5 a 3 GB de memoria (el fichero pesa 2,49 GB).
- GPU recomendadas: no disponibles datos específicos; por tamaño y cuantización cabe en cualquier GPU consumer con al menos 4 GB de VRAM, como GTX 1650, RTX 3050, RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU consumer: sí, ampliamente, al tratar de una cuantización de ~2,5 GB sobre un modelo base de 4B.
- Opciones de despliegue: llama.cpp y Ollama (documentados en la model card); vLLM y TGI no están indicados explícitamente pero podrían requerir el modelo en formato no GGUF (no disponible).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Plus (parkhaeyong78/meddroid-v9-plus) | 4B (base MedGemma-4B) + LoRA rank 8 | No disponible | Sin benchmarks publicados | Términos Health AI Developer Foundations de Google (según model card) | GGUF Q4_K_M, 2,49 GB |
| MedDroid-v9 (CryptoGod97/meddroid-v9-lora) | LoRA sobre MedGemma-4B | No disponible | No disponible | Deriva de MedGemma (términos de Google) | Adaptador LoRA en Hugging Face |
| google/medgemma-4b-it | 4B | No disponible | No publicado para esta comparativa | Health AI Developer Foundations de Google | Modelo base en Hugging Face |
| MedCaseReasoning (dataset) | No aplica (dataset) | No disponible | No aplica | MIT | Split de entrenamiento y JSON pareados |

No se ha dispuesto de datos suficientes para comparar rendimiento cuantitativo con modelos alternativos; la comparación se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso declarado exclusivamente de investigación y como soporte a la decisión de un facultativo cualificado; no es un sistema de diagnóstico ni debe usarse para atención al paciente.
- La ficha de Hugging Face no incluye licencia explícita, aunque la model card indica que se aplican los términos Health AI Developer Foundations de Google; es imprescindible revisarlos antes de cualquier uso, especialmente comercial.
- No se han publicado benchmarks, métricas de calidad ni comparativas objetivas; no hay evidencia cuantitativa de rendimiento.
- El modelo es un ajuste "format-first" que prioriza la estructura JSON de salida sobre la calidad del razonamiento clínico, por lo que puede producir salidas bien formadas pero clínicamente incorrectas.
- Riesgo de alucinación inherente a los modelos preentrenados de 4B en dominios médicos; cualquier salida debe ser validada por un profesional.
- El dataset de entrenamiento procede de informes de casos de PMC, lo que puede introducir sesgos de selección y de estilo de publicación.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling o agentes; no debe asumirse su disponibilidad.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: artefacto muy reciente y sin validación comunitaria; riesgo de errores o artefactos de conversión no detectados.
- La cuantización Q4_K_M sin imatrix ni overrides puede degradar sutilmente tareas médicas sensibles al detalle numérico o de dosificación.
- Al derivar de MedGemma, los pesos y sus derivados están sujetos a los términos de Google, que pueden restringir usos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parkhaeyong78/meddroid-v9-plus
- Adaptador LoRA base (MedDroid-v9): https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Modelo base último (MedGemma-4B-IT): https://huggingface.co/google/medgemma-4b-it
- Dataset de entrenamiento (MedCaseReasoning): no disponible el enlace directo en la información proporcionada
- Notebook público de Kaggle (receta y constructor del dataset): no disponible el enlace directo en la información proporcionada
- Términos Health AI Developer Foundations (Google): no disponible el enlace directo en la información proporcionada
- Repositorio llama.cpp: no disponible el enlace en la información proporcionada
- Ollama: no disponible el enlace en la información proporcionada
