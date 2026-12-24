# WqYuu/Qwen3.5-2B-MedicalVQA-Merged

## Resumen

Qwen3.5-2B-MedicalVQA-Merged es un modelo multimodal de tipo image-text-to-text publicado por el usuario WqYuu en Hugging Face, resultado de una fusión (model merge) entre el modelo base Qwen/Qwen3.5-2B y el modelo de dominio médico OpenMed/Qwen3.5-2B-MedVL. El objetivo declarado es el问答 visual médico (VQA médica): responder preguntas en texto a partir de imágenes médicas, combinando la base generalista de Qwen3.5 con el conocimiento especializado del modelo médico.

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, propia de la familia Qwen3.5 multimodal, con 2.213.241.664 parámetros en pesos BF16 y un repositorio de 4,4 GB. Se distribuye en formato safetensors y bajo licencia Apache 2.0, lo que facilita su uso tanto en investigación como en entornos comerciales.

Su relevancia radica en que demuestra una vía de bajo coste (2B parámetros) para especializar un modelo multimodal generalista en un dominio sanitario mediante merging de pesos, sin necesidad de un entrenamiento completo desde cero. No obstante, al tratarse de una publicación reciente con 0 descargas y 0 likes, carece de validación comunitaria y de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers, multimodal image-text-to-text) |
| Parametros totales | 2.213.241.664 (2,21B) en BF16 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos entregados en BF16; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible (la model card está en chino y no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 4,4 GB |
| Librería | transformers (PyTorch 2.12.0, Transformers 5.20.2 según la model card) |
| Modelos base | Qwen/Qwen3.5-2B y OpenMed/Qwen3.5-2B-MedVL (relación: merge) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo se construye mediante una técnica de fusión de modelos (model merge) propia del autor, que combina los pesos del modelo generalista Qwen/Qwen3.5-2B con los del modelo médico OpenMed/Qwen3.5-2B-MedVL. La arquitectura subyacente es Qwen3_5ForConditionalGeneration, que integra un codificador visual y un módulo de lenguaje para tareas de imagen-texto. El resultado mantiene el tamaño de 2,21B parámetros, coherente con los dos modelos padre.

No se dispone de información sobre los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre detalles del método de fusión empleado. La model card menciona únicamente que el modelo se ofrece en pesos BF16 y que el template de conversación permite desactivar el modo thinking mediante `enable_thinking=False`, lo que indica soporte de etiquetas think configurables.

## Capacidades

- Generación de texto y respuesta conversacional multimodal (imagen + texto).
- Visual question answering en el dominio médico (interpretación de imágenes médicas acompañadas de preguntas).
- Soporte de modo thinking opcional, desactivable con `enable_thinking=False`.
- Capacidades multilingües: no disponibles/declaradas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión más allá del VQA médico: no disponibles.

## Casos de uso

- Asistencia en triaje de imágenes médicas en entornos de investigación: el modelo recibe una imagen (radiografía, ecografía) y una pregunta de texto, y genera una respuesta descriptiva que un profesional puede revisar, aprovechando su especialización médica derivada del modelo MedVL.
- Educación médica y formación de residentes: generar preguntas y respuestas sobre casos clínicos ilustrados con imágenes, usando el modo thinking para exponer el razonamiento cuando se active.
- Prototipos de sistemas de documentación clínica automatizada: convertir hallazgos visuales en borradores de informes textuales que luego valida un especialista.
- Investigación en fusión de modelos (model merging): el modelo sirve como caso de estudio reproducible de cómo combinar un modelo generalista de 2B y uno de dominio médico sin reentrenar.
- Evaluación de pipelines de VQA médica en laboratorio: al ser un modelo pequeño (2,21B) y en BF16, es viable ejecutarlo en GPUs de consumo para experimentos comparativos frente a modelos mayores.
- Despliegue en edge/entornos con recursos limitados: su tamaño y licencia Apache 2.0 permiten integrarlo en prototipos sobre hardware modesto, aunque requiere validación clínica previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de datasets de VQA médica.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,4 GB solo de pesos, más overhead de activaciones y procesador de visión; en la práctica se recomienda entre 6 y 8 GB de VRAM para BF16 sin cuantizar.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti/4060 en adelante); en centros de datos, A100/H100 sobradas para este tamaño, aunque innecesarias.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; en cuantizaciones menores cabría en 4-6 GB, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: la model card solo documenta carga vía `transformers` (AutoProcessor + Qwen3_5ForConditionalGeneration con `device_map="auto"`). No se documentan vLLM, llama.cpp, Ollama ni TGI; el soporte de GGUF no está disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de sus padres en la información proporcionada, por lo que la comparativa se limita a características declaradas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WqYuu/Qwen3.5-2B-MedicalVQA-Merged | 2,21B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Merge de Qwen3.5-2B + OpenMed MedVL |
| Qwen/Qwen3.5-2B | ~2B | no disponible | no disponible | Hugging Face | Modelo base generalista multimodal |
| OpenMed/Qwen3.5-2B-MedVL | ~2B | no disponible | no disponible | Hugging Face | Modelo de dominio médico |
| Ordenador de benchmarks | — | — | — | no disponible | No hay métricas publicadas |

## Limitaciones y advertencias

- Riesgo de alucinación elevado en contexto clínico: se trata de un merge de pesos sin validación publicada; no debe usarse para diagnóstico real sin supervisión profesional.
- Sesgos desconocidos: no se documenta composición de datos ni evaluación de sesgos.
- Idiomas soportados no declarados: la model card está en chino y no especifica cobertura multilingüe; el rendimiento en castellano u otros idiomas no está verificado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones largas o informes extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda posibles condiciones de los modelos padre (Qwen/Qwen3.5-2B y OpenMed/Qwen3.5-2B-MedVL), cuyo detalle debe consultarse en los repositorios originales (LICENSE y NOTICE).
- Ausencia de cuantizaciones oficiales: si se necesita GGUF o int8, habrá que generarlas externamente y verificar que la arquitectura Qwen3_5ForConditionalGeneration las soporta en el tooling elegido.
- Madurez: 0 descargas y 0 likes; no hay evidencia de uso en producción ni revisión por pares.
- Dependencias de versiones específicas (PyTorch 2.12.0 y Transformers 5.20.2 según la model card), lo que puede complicar la integración en entornos con versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-2B-MedicalVQA-Merged
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo médico OpenMed MedVL: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Otros enlaces (papers, blogs, demos): no disponibles.
