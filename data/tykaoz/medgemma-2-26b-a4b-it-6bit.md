# TyKaoz/medgemma-2-26B-A4B-it-6bit

## Resumen

MedGemma 2 26B-A4B-it-6bit es una cuantización en 6 bits en formato MLX del modelo `google/medgemma-2-26B-A4B-it`, un modelo vision-lenguaje (VLM) médico de arquitectura Sparse-MoE construido sobre Gemma 4 y desarrollado originalmente por Google. La versión publicada por TyKaoz convierte los pesos a MLX y los cuantiza a 6 bits (grupo de 64) manteniendo el router de expertos (`router.proj`) en 8 bits, con el objetivo de ejecutar el modelo en Apple Silicon con un consumo aproximado de 20 GB.

El modelo resuelve tareas de imagen-texto a texto en el ámbito sanitario: interpretación de imágenes médicas, preguntas clínicas y diálogo conversacional. Su relevancia actual radica en que permite desplegar un MoE médico de 26B parámetros totales en hardware de consumo de Apple (Mac con memoria unificada), algo inviable en precisión completa, y en que hereda la licencia Health AI Developer Foundations de Google, específicamente diseñada para aplicaciones de salud.

Es importante señalar que esta ficha describe una cuantización de terceros, no el modelo oficial de Google, y que la información disponible sobre arquitectura, entrenamiento y benchmarks es limitada en la model card proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sparse-MoE vision-lenguaje (VLM) sobre Gemma 4 |
| Parámetros totales | 26B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 4B (sufijo A4B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits, grupo de 64; router en 8 bits |
| Idiomas soportados | inglés, francés |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | safetensors (MLX, librería `mlx`) |
| Tamaño del repo | 21,7 GB |
| Pipeline | image-text-to-text |
| Librería | mlx (inferencia con `mlx-vlm`, no `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es `google/medgemma-2-26B-A4B-it`, un VLM médico con arquitectura Sparse-MoE (Mixture of Experts disperso) construido sobre Gemma 4. El sufijo A4B indica aproximadamente 4B parámetros activos por token sobre un total de 26B, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La cuantización de TyKaoz preserva el router de expertos (`router.proj`) en 8 bits para mantener la calidad de enrutamiento, mientras que el resto de pesos se cuantiza a 6 bits con grupo de 64.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas del modelo base (más allá de la propia arquitectura MoE y su naturaleza vision-lenguaje). La model card solo indica que el modelo está pensado como punto de partida para desarrolladores de aplicaciones sanitarias.

## Capacidades

- Generación de texto y razonamiento clínico en inglés y francés.
- Procesamiento de imagen-texto a texto (pipeline `image-text-to-text`), orientado a interpretación de imágenes médicas.
- Diálogo conversacional multi-turno (etiqueta `conversational`).
- Capacidad de seguir instrucciones (sufijo `-it`, instruct).
- Arquitectura MoE que activa ~4B parámetros por token, con menor coste de inferencia.
- Capacidades de visión integradas por su condición de VLM.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o modo de razonamiento (thinking mode).

## Casos de uso

- Asistente clínico de apoyo a la decisión: el modelo puede responder preguntas médicas en inglés y francés y analizar imágenes clínicas, sirviendo como primera capa de orientación para profesionales que revisan casos.
- Investigación médica en Mac: investigadores con Apple Silicon pueden ejecutar localmente un VLM médico de 26B (MoE) en ~20 GB de memoria unificada, sin depender de la nube, útil para prototipado y privacidad de datos.
- Educación sanitaria y formación: generación de explicaciones sobre signos de alerta (por ejemplo, síntomas de ictus, como en el ejemplo de la model card) para material formativo revisado por profesionales.
- Triage asistido de imágenes: clasificación y descripción inicial de imágenes médicas en entornos de investigación, siempre con supervisión humana.
- Desarrollo de aplicaciones de salud privadas: integración en clientes de escritorio macOS con enfoque de privacidad (el autor mantiene un cliente LLM nativo para macOS), procesando datos sensibles localmente.
- Evaluación comparativa de cuantizaciones: caso de uso técnico para medir la degradación de calidad de 6 bits frente al modelo base en tareas médicas.
- Traducción y resumen de contenido clínico entre inglés y francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~20 GB según la model card (repo de 21,7 GB).
- Hardware objetivo: Apple Silicon (chips M-series con memoria unificada suficiente, orientativamente 32 GB o más para dejar margen al sistema).
- No apto para GPU NVIDIA en este formato: los pesos están en MLX, específico de Apple Silicon.
- Despliegue: `mlx-vlm` (no `mlx-lm`). Instalación con `pip install -U mlx-vlm`.
- Ejemplo de inferencia: `python -m mlx_vlm.generate --model TyKaoz/medgemma-2-26B-A4B-it-6bit --prompt "..." --max-tokens 200`.
- Latencia y throughput: no disponibles.
- No cabe en GPUs de consumo con 24 GB en este formato; requeriría conversión a otro formato (no documentada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TyKaoz/medgemma-2-26B-A4B-it-6bit | 26B totales / ~4B activos (no verificado) | no disponible | health-ai-developer-foundations | MLX (Apple Silicon) | Cuantización 6 bits de terceros |
| google/medgemma-2-26B-A4B-it | 26B totales / ~4B activos (no verificado) | no disponible | health-ai-developer-foundations | Pesos originales (formato no especificado en la info) | Modelo base oficial |
| Otros VLM médicos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (VLM médico MoE). La comparativa se limita al modelo base oficial.

## Limitaciones y advertencias

- Es una cuantización de terceros (TyKaoz), no el modelo oficial; la degradación de calidad por la cuantización a 6 bits no está cuantificada en la información disponible.
- Licencia restrictiva: Health AI Developer Foundations Terms of Use. La Sección 3.2 prohíbe usos recogidos en la Prohibited Use Policy, cualquier uso que pudiera llevar a una autoridad reguladora sanitaria a considerar a Google fabricante de un dispositivo médico, o usos contrarios a la legislación aplicable.
- Las salidas no constituyen consejo clínico y no deben usarse para diagnóstico o tratamiento sin revisión de un profesional cualificado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contexto médico.
- Idiomas limitados a inglés y francés; no se documenta soporte de español.
- Formato MLX exclusivo de Apple Silicon; no portable directamente a CUDA ni a llama.cpp sin conversión.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no especificada, lo que limita planificar casos de uso con documentos largos.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/TyKaoz/medgemma-2-26B-A4B-it-6bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Términos de licencia (Health AI Developer Foundations): https://developers.google.com/health-ai-developer-foundations/terms
- Política de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- MLX: https://github.com/ml-explore/mlx
- Autor: https://www.tykaoz.bzh
