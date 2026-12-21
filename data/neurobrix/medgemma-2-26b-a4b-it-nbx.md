# Neurobrix/medgemma-2-26B-A4B-it-nbx

## Resumen

MedGemma 2 26B-A4B-it-nbx es una conversión y empaquetado del modelo médico multimodal google/medgemma-2-26B-A4B-it publicado por el usuario Neurobrix, orientado a inferencia local mediante su propia librería neurobrix con kernels Triton. El modelo base pertenece a la familia MedGemma de Google, diseñada específicamente para tareas clínicas y biomédicas con entrada de imagen y texto (image-text-to-text), lo que permite procesar radiografías, histopatología, dermatología y documentación clínica junto con instrucciones en lenguaje natural.

La nomenclatura 26B-A4B indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. El sufijo -it señala un ajuste por instrucciones, y el sufijo -nbx identifica el formato específico de Neurobrix. El repositorio ocupa 53,1 GB y su acceso está restringido (gated), requiriendo aceptar las condiciones en Hugging Face.

Su relevancia actual radica en que ofrece una alternativa de despliegue local para modelos médicos de gran tamaño con licencia de uso restringido (health-ai-developer-foundations), algo crítico en entornos sanitarios donde los datos no pueden salir del perímetro hospitalario. La información pública disponible sobre esta conversión concreta es muy limitada: no se han publicado datos de benchmarks, idiomas soportados ni detalles de cuantización en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal image-text-to-text (según nomenclatura 26B-A4B del modelo base) |
| Parametros totales | ~26.000 millones (según nomenclatura del modelo base) |
| Parametros activos | ~4.000 millones (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (acceso restringido / gated) |
| Formato de pesos | no disponible (librería neurobrix; tamaño del repo 53,1 GB) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-26B-A4B-it es un transformer multimodal de tipo mezcla de expertos con capacidad de entrada imagen-texto y salida de texto. La nomenclatura 26B-A4B indica 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, lo que implica un enrutamiento disperso de expertos que reduce el coste de cómputo por token respecto a un modelo denso equivalente. Al tratarse de un modelo de la familia MedGemma, el entrenamiento del modelo base está orientado a dominios médicos y biomédicos, pero no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante -nbx de Neurobrix es un empaquetado para su librería neurobrix con kernels Triton orientados a inferencia local. No se han publicado en la información disponible detalles sobre el proceso de conversión, el formato exacto de los pesos ni posibles optimizaciones adicionales (decodificación especulativa, atención lineal u otras). El tamaño del repositorio (53,1 GB) es consistente con pesos en precisión reducida de un modelo de 26.000 millones de parámetros, aunque no se especifica la precisión exacta.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (pipeline image-text-to-text).
- Procesamiento de imágenes médicas junto con instrucciones en lenguaje natural, orientado a tareas clínicas y biomédicas.
- Ajuste por instrucciones (sufijo -it), lo que permite seguir instrucciones complejas en formato conversacional.
- Razonamiento clínico y respuesta a preguntas médicas a partir de imagen y texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Triage radiológico asistido: el modelo puede recibir una radiografía junto con una consulta en texto y generar un informe preliminar estructurado, aprovechando su naturaleza image-text-to-text para reducir el tiempo de revisión en servicios de urgencias.
- Apoyo a la documentación clínica: a partir de imágenes de informes, recetas o notas manuscritas, el modelo puede transcribir y estructurar la información en un formato consumible por sistemas de historia clínica electrónica.
- Análisis de histopatología en investigación: investigadores pueden emplear el modelo para describir hallazgos en imágenes de tejidos y generar hipótesis descriptivas que aceleren la anotación de datasets.
- Dermatología asistida: con imágenes de lesiones cutáneas y una descripción textual del caso, el modelo puede generar una lista de diagnósticos diferenciales y recomendaciones de derivación, siempre bajo supervisión facultativa.
- Formación médica y simulación: el modelo puede actuar como tutor conversacional que responde preguntas sobre casos clínicos ilustrados con imágenes, útil en plataformas de e-learning para estudiantes de medicina.
- Despliegue en entornos con requisitos de privacidad: al ser una conversión para inferencia local con la librería neurobrix, permite ejecutar el modelo dentro del perímetro hospitalario sin enviar datos de pacientes a servicios en la nube.
- Procesamiento por lotes de estudios de imagen: en investigación retrospectiva, el modelo puede generar descripciones automáticas de grandes volúmenes de imágenes para su posterior filtrado o clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de 26.000 millones de parámetros totales con 4.000 millones activos requiere cargar todos los pesos en memoria; con pesos en bf16 (≈52 GB) o en cuantización de 8 bits (≈26 GB) o 4 bits (≈13-15 GB), aunque la conversión -nbx no especifica precisiones soportadas.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio (53,1 GB) y la arquitectura MoE, son razonables GPUs con 80 GB de VRAM (A100, H100) para precisión completa; GPUs consumer de 24 GB (RTX 4090) solo serían viables con cuantización agresiva, no confirmada.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: la librería neurobrix con kernels Triton es la vía documentada por el autor; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de esta conversión que permitan una comparativa cuantitativa fiable. Como referencia cualitativa de la categoría (modelos médicos multimodales de gran tamaño):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it-nbx (este) | ~26B totales / ~4B activos | no disponible | health-ai-developer-foundations (gated) | Hugging Face, acceso restringido |
| google/medgemma-2-26B-A4B-it (base) | ~26B totales / ~4B activos | no disponible | health-ai-developer-foundations (gated) | Hugging Face, acceso restringido |
| Alternativas médicas multimodales de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de uso en Hugging Face antes de la descarga.
- Licencia health-ai-developer-foundations: impone restricciones específicas para uso clínico y comercial; es obligatorio revisar los términos antes de cualquier despliegue en producción sanitaria.
- Riesgo de alucinación: como todo modelo generativo, puede producir descripciones clínicas plausibles pero incorrectas; no debe usarse como dispositivo médico ni como sustituto del criterio facultativo.
- Sesgos conocidos: no disponible en la información proporcionada; los modelos médicos entrenados con datos mayoritariamente de determinadas poblaciones pueden presentar sesgos demográficos y de sesgo de selección.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada; no se especifican idiomas soportados ni longitud de contexto.
- Madurez de la conversión: la ficha tiene 0 descargas y 0 likes en el momento de la consulta, y la librería neurobrix es específica del autor, lo que implica un ecosistema de soporte reducido y menor validación comunitaria.
- Compatibilidad: no se confirma compatibilidad con frameworks estándar de despliegue (vLLM, TGI, llama.cpp), lo que puede dificultar la integración en infraestructuras existentes.
- Uso clínico: cualquier aplicación en entornos sanitarios debe someterse a validación regulatoria (MDR en la UE, FDA en EE. UU.) y a supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/medgemma-2-26B-A4B-it-nbx
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
