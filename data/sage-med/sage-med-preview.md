# Sage-Med/Sage-Med-Preview

## Resumen

Sage-Med-Preview es un modelo multimodal especializado en dominio médico desarrollado por el Shanghai Artificial Intelligence Laboratory (Sage-Med Team). Se construye sobre el modelo base Intern-S2-Preview mediante un pipeline de preentrenamiento continuado, mid-training orientado a tareas, tres etapas de SFT y aprendizaje por refuerzo adaptado a la dificultad con recompensas específicas por tarea. El resultado es un modelo que unifica conocimiento médico, comprensión de imagen, generación de informes y visual grounding en una sola arquitectura.

La arquitectura es de tipo mixture-of-experts (MoE) con 35.253.613.888 parámetros totales y aproximadamente 3B parámetros activos por token, lo que le permite ofrecer un rendimiento agregado de 58,26 sobre 31 benchmarks médicos multimodales públicos superando, según la model card, a modelos como Hulu-Med-235B-A22B, Intern-S2-Preview, GPT-5.4 y Claude-Opus-4.6. El entrenamiento se realizó a escala de cientos de millones de registros, con pools curados de aproximadamente 164M registros y 226B tokens.

Es relevante ahora porque demuestra que un modelo con solo 3B parámetros activos puede competir con alternativas de mayor tamaño en tareas clínicas multimodales, incluyendo benchmarks privados de 14 hospitales e instituciones. La ventana de contexto de inferencia documentada es de 32.768 tokens y el despliegue recomendado es vLLM sobre una única NVIDIA H200 en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre Intern-S2-Preview, multimodal image-text-to-text |
| Parametros totales | 35.253.613.888 |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | 32.768 tokens (configuración de inferencia documentada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 141,0 GB; descarga de unos 131 GiB de ficheros del modelo) |

## Arquitectura y entrenamiento

Sage-Med-Preview es un transformer multimodal de tipo mixture-of-experts construido sobre Intern-S2-Preview. El modelo combina un codificador visual con un decodificador MoE de 35B parámetros totales y aproximadamente 3B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La pipeline de entrenamiento consta de cuatro fases: preentrenamiento continuado, mid-training orientado a tareas médicas, tres etapas de supervised fine-tuning (SFT) y aprendizaje por refuerzo adaptado a la dificultad con recompensas específicas por tarea y reference replay. Los datos de entrenamiento provienen de pools curados de aproximadamente 164M registros y 226B tokens, orientados a comprensión médica multimodal, generación de informes y visual grounding.

La model card documenta además un modo de razonamiento controlable mediante un parámetro `enable_thinking` en el chat template, que puede activarse o desactivarse en tiempo de inferencia. La configuración de servicio recomendada usa dtype bfloat16, tensor-parallel-size 1, `gpu-memory-utilization` 0,85, `max-model-len` 32768, `max-num-seqs` 8, `max-num-batched-tokens` 4096, `enforce-eager` y desactivación de prefix caching, con un límite de una imagen y cero vídeos por prompt. No se detalla en la información disponible la composición exacta del dataset ni innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de imagen médica y respuesta a preguntas visuales (medical-VQA) sobre modalidades como radiografía de tórax, entre otras.
- Generación de informes radiológicos, con resultados reportados en MIMIC-CXR (ROUGE-L 33,37).
- Visual grounding: localización de hallazgos visibles en la imagen.
- Razonamiento clínico multimodal, con un modo de pensamiento controlable mediante el parámetro `enable_thinking` del chat template.
- Procesamiento de múltiples modalidades médicas: la evaluación cubre más de 40 modalidades según la model card.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Entrada de vídeo: no soportada en la configuración de inferencia documentada (límite de 0 vídeos por prompt).

## Casos de uso

- Generación asistida de informes radiológicos: el modelo recibe una imagen (por ejemplo, una radiografía de tórax) y un prompt de descripción, y produce un informe estructurado; su rendimiento en MIMIC-CXR (ROUGE-L 33,37) lo hace adecuado como borrador para revisión por radiólogos.
- Triaje y segunda lectura en imagen diagnóstica: con visual grounding puede señalar regiones de interés en la imagen, lo que facilita la priorización de estudios y la verificación por parte del clínico.
- Respuesta a preguntas clínicas sobre imágenes (medical-VQA): integrable en herramientas de formación médica o de apoyo a la decisión donde el profesional consulta hallazgos concretos sobre un estudio.
- Evaluación de calidad de informes existentes: el modelo puede comparar un informe generado o histórico con la imagen y detectar omisiones o discrepancias de hallazgos.
- Investigación clínica retrospectiva: con 32.768 tokens de contexto y soporte de imágenes de más de 40 modalidades, puede procesar series de casos para extraer hallazgos estructurados y alimentar cohortes de estudio.
- Despliegue en infraestructura hospitalaria con una sola GPU: al requerir una única NVIDIA H200 en BF16 y ofrecer servicio compatible con la API de OpenAI mediante vLLM, encaja en entornos con recursos acotados frente a alternativas de 235B.
- Anotación asistida de datasets médicos: generación de descripciones y etiquetas de hallazgos para construir corpus de entrenamiento o validación en dominios con escasez de anotaciones.

## Benchmarks y rendimiento

La model card reporta una media de 58,26 sobre 31 benchmarks médicos multimodales públicos, con comparaciones frente a modelos propietarios y Hulu-Med-235B-A22B. Los datos concretos disponibles en la información proporcionada son los siguientes (escala 0-100):

| Benchmark | Sage-Med-Preview | Referencia comparada |
|---|---|---|
| Media en 31 benchmarks públicos | 58,26 | Hulu-Med-235B-A22B: 50,99; Intern-S2-Preview: 52,24; GPT-5.4: 52,78; Claude-Opus-4.6: 49,18 |
| Comprensión multimodal integral | 80,05 | GPT-6.2-Sol: 76,81 |
| MIMIC-CXR report generation (ROUGE-L) | 33,37 | GPT-6.2-Sol: 30,31 |
| MedFrameQA (accuracy) | 65,52 | GPT-6.2-Sol: 62,78 |
| Media en 9 tareas privadas de comprensión (11 puntuaciones) | 57,72 | GPT-6.2-Sol (segundo): 51,24 |

La evaluación global abarca 238 tareas clínicas, 74 benchmarks, más de 40 modalidades y 77 modelos de comparación, incluyendo benchmarks privados de 14 hospitales e instituciones. No se han publicado en la información disponible resultados desagregados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el modelo ocupa aproximadamente 131 GiB de ficheros; con 35B parámetros en bfloat16 la inferencia requiere del orden de 70 GB solo para pesos, más KV cache y activaciones, por lo que no cabe en GPUs de consumo.
- GPU recomendada: una única NVIDIA H200 (configuración probada por el autor con BF16 y contexto de 32.768 tokens). También es viable en A100 80GB o H100 80GB con tensor-parallel-size 1 si la memoria lo permite, o con tensor-parallel-size 2 en configuraciones de menor VRAM por GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en BF16; requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: vLLM es el backend documentado (CUDA 12.9, PyTorch y vLLM con kernels descargados vía `vllm download-kernels`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La configuración recomendada limita a 8 secuencias concurrentes y 4096 tokens por lote, lo que sugiere un despliegue orientado a baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en 31 benchmarks médicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Med-Preview | 35B totales / ~3B activos | 32.768 tokens (inferencia) | 58,26 | No disponible | Pesos en Hugging Face (internlm/Sage-Med-Preview) |
| Hulu-Med-235B-A22B | 235B totales / 22B activos | No disponible | 50,99 | No disponible | No disponible en la información |
| Intern-S2-Preview | No disponible | No disponible | 52,24 | No disponible | Hugging Face (modelo base) |
| GPT-5.4 | No disponible (propietario) | No disponible | 52,78 | Propietaria | API |
| Claude-Opus-4.6 | No disponible (propietario) | No disponible | 49,18 | Propietaria | API |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos clínicos de instituciones concretas, puede heredar sesgos de población y de práctica clínica de esos centros.
- Riesgo de alucinación: relevante en generación de informes y VQA médica; los resultados deben tratarse como borradores sujetos a validación por profesionales sanitarios.
- Limitaciones de contexto e idioma: la ventana documentada es de 32.768 tokens en la configuración de inferencia; no se especifican los idiomas soportados, por lo que el uso fuera del inglés no está garantizado.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio.
- Limitaciones de despliegue: la configuración de vLLM documentada limita a una imagen y cero vídeos por prompt, desactiva prefix caching y usa `enforce-eager`, lo que reduce el throughput; no se documentan cuantizaciones para hardware de consumo.
- Estado del modelo: es una versión "Preview"; los pesos se han movido al repositorio internlm/Sage-Med-Preview, y el repositorio Sage-Med/Sage-Med-Preview puede no contener los pesos definitivos.
- Uso clínico: no se documenta certificación regulatoria ni validación prospectiva; no debe usarse como dispositivo médico sin evaluación adicional.

## Enlaces

- Hugging Face (repo original): https://huggingface.co/Sage-Med/Sage-Med-Preview
- Hugging Face (pesos): https://huggingface.co/internlm/Sage-Med-Preview
- Paper: https://arxiv.org/abs/2611.34575
- GitHub: https://github.com/Sage-Med/Sage-Med-Preview
- Web oficial: https://sage-med-preview.github.io/
- Leaderboard: https://sage-med-preview.github.io/leaderboard.html
- Fichero de entorno para H200: https://huggingface.co/internlm/Sage-Med-Preview/blob/main/requirements-h200.txt
- Modelo base: https://huggingface.co/internlm/Intern-S2-Preview
