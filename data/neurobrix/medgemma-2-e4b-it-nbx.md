# Neurobrix/medgemma-2-E4B-it-nbx

## Resumen

MedGemma-2-E4B-it-nbx es una conversión optimizada para inferencia local del modelo médico multimodal `google/medgemma-2-E4B-it`, publicada por Neurobrix bajo su propio formato y runtime (`nbx`, con backend Triton). Se orienta a tareas de `image-text-to-text` en el ámbito sanitario: interpretación de imágenes médicas acompañadas de texto, resúmenes clínicos y respuesta a preguntas sobre casos. El modelo resuelve el problema de ejecutar un modelo médico de gran tamaño en infraestructura propia, evitando depender de API externas.

La ficha de origen corresponde a la familia MedGemma 2 de Google, con etiqueta de tamaño E4B (variante optimizada tipo MoE con aproximadamente 4.000 millones de parámetros activos, si bien las especificaciones exactas no están publicadas en la información disponible). El repo pesa 17,3 GB y está publicado bajo licencia `health-ai-developer-foundations`, con acceso restringido que exige aceptar condiciones de uso en Hugging Face.

Su relevancia radica en ser una alternativa de despliegue local con aceleración Triton para un modelo de dominio médico, un caso cada vez más demandado por privacidad y cumplimiento normativo. La adopción pública en el momento de redactar esta ficha es muy baja (10 descargas, 0 likes), por lo que debe tratarse como una publicación reciente y poco validada.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (el base model `google/medgemma-2-E4B-it` correspondería a la familia Gemma 2; la conversión nbx no detalla arquitectura, más allá del runtime Triton) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (etiqueta E4B sugiere ~4B activos si es MoE, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo pesa 17,3 GB, compatible con cuantizaciones intermedias de un modelo multimodal; sin detalle oficial) |
| Idiomas soportados | No disponibles (la información de Hugging Face indica "no disponibles") |
| Licencia | `health-ai-developer-foundations` (acceso restringido, requiere aceptación de condiciones) |
| Formato de pesos | Formato propietario `nbx` (runtime Neurobrix con Triton); no se indica GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la conversión `Neurobrix/medgemma-2-E4B-it-nbx`. El modelo base es `google/medgemma-2-E4B-it`, de la familia MedGemma 2 de Google, orientada a aplicaciones médicas multimodales (entrada de imagen y texto). La etiqueta E4B apunta a una variante con aproximadamente 4.000 millones de parámetros activos, habitual en configuraciones de mezcla de expertos, aunque la ficha no lo confirma.

La conversión de Neurobrix añade un runtime propio (`neurobrix`) con backend Triton para inferencia local. No se han publicado datos sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas específicas de la conversión. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y no debe tomarse como dato verificado.

## Capacidades

- Entrada multimodal imagen-texto: la etiqueta `image-text-to-text` indica capacidad de procesar imágenes junto con texto, apto para radiografías, histopatología y otras modalidades si el modelo base lo soporta.
- Razonamiento clínico y respuesta a preguntas médicas: orientado por el base model MedGemma 2.
- Generación de texto en contexto sanitario (resúmenes, informes, explicaciones).
- Inferencia local acelerada con Triton (runtime Neurobrix).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no documentadas.
- Capacidades multilingües: no disponibles (idiomas no listados).
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Triaje asistido de imagen médica: el modelo puede recibir una imagen (por ejemplo, una radiografía) junto con una pregunta en texto y devolver una descripción preliminar o señalar regiones de interés. Útil en entornos con requisitos de privacidad donde no se pueden enviar datos a APIs externas.
- Soporte a radiología y revisión preliminar: integrado en un visor PACS local mediante el runtime Neurobrix, el modelo provee una segunda lectura textual que el profesional valida.
- Educación médica y simulación de casos: generación de explicaciones de hallazgos a partir de imágenes y texto, útil en plataformas de formación clínica con datos anonimizados.
- Asistente clínico documental: resumen de notas clínicas y correlación con estudios de imagen para prellenar informes, siempre con supervisión humana.
- Investigación en visión médica: banco de pruebas para experimentos de prompting multimodal en dominios como dermatología, oftalmología o patología, ejecutables en hardware propio.
- Despliegue en centros con restricciones regulatorias: al ser local y con runtime Triton, permite mantener los datos dentro de la infraestructura hospitalaria, cumpliendo políticas de no salida de información sensible.
- Prototipado de pipelines `image-text-to-text`: utilizable como base para desarrollos internos en un entorno controlado antes de llevar el sistema a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 17,3 GB, lo que sugiere que la ejecución en precisión completa o intermedia requerirá al menos 17-20 GB de VRAM. No hay datos oficiales de cuantización ni de VRAM mínima.
- GPU recomendadas: no disponible. Por el tamaño, se espera compatibilidad con GPUs de 24 GB en adelante (RTX 3090/4090, A10, L4, A100) si la conversión permite cuantización, pero no está confirmado.
- Compatibilidad con GPU de consumo: probable solo en RTX 4090/3090 de 24 GB con cuantización; no confirmada.
- Opciones de despliegue: runtime `neurobrix` con Triton (según la ficha); no hay indicios de soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Neurobrix/medgemma-2-E4B-it-nbx | No disponible (etiqueta E4B) | No disponible | health-ai-developer-foundations | Restringido (gated) | Conversión local con runtime Triton |
| google/medgemma-2-E4B-it (base) | No disponible (E4B) | No disponible | health-ai-developer-foundations | Restringido (gated) | Modelo original de Google |
| Otras variantes MedGemma 2 | No disponible | No disponible | No disponible en la información | No disponible | No comparadas en la ficha |

La información proporcionada no permite una comparación cuantitativa con otros modelos médicos multimodales (por ejemplo, LLava-Med o modelos de dominio similares). Los datos de contexto, benchmarks y parámetros exactos no están disponibles para esta conversión.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia `health-ai-developer-foundations` en Hugging Face; el uso comercial está condicionado a los términos de dicha licencia (no detallados en la ficha).
- Uso médico: se trata de un modelo de apoyo a profesionales. No debe usarse como dispositivo médico ni para diagnóstico autónomo sin validación regulatoria y supervisión clínica.
- Alucinaciones: sin benchmarks publicados, no se puede estimar la tasa de error; los modelos médicos tienden a producir descripciones plausibles pero incorrectas en imágenes atípicas.
- Idiomas: la información de idiomas no está disponible; no se garantiza soporte de castellano.
- Validación insuficiente: 10 descargas y 0 likes indican una publicación muy reciente y sin validación comunitaria; el runtime `neurobrix` es específico y puede limitar la portabilidad.
- Formato propietario: al no distribuir pesos en GGUF o safetensors estándar, la integración con herramientas habituales (llama.cpp, vLLM) no está garantizada.
- Sesgos: no documentados en la información proporcionada; los modelos médicos suelen heredar sesgos de los datasets de entrenamiento (demografía, equipamiento, modalidades).

## Enlaces

- [Hugging Face: Neurobrix/medgemma-2-E4B-it-nbx](https://huggingface.co/Neurobrix/medgemma-2-E4B-it-nbx)
- [Modelo base en Hugging Face: google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it)
