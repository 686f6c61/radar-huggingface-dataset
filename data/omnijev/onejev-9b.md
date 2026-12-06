# OmniJev/OneJev-9B

## Resumen

OneJev-9B es un modelo multimodal de decisión de tipo "System One" desarrollado por el equipo OmniJev. Se trata de un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3.5-9B, entrenado sobre 99.193 preguntas extraídas de ejecuciones reales de agentes, vídeos e imágenes. Su particularidad es que no genera texto libre: recibe un estado (una captura de pantalla, una foto, un vídeo o texto plano) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta.

El modelo resuelve un problema concreto en el ámbito de los agentes autónomos: la evaluación rápida y calibrada de decisiones intermedias (si una tarea está completada, qué acción tomar a continuación, cuánto se ha avanzado). En lugar de razonar paso a paso mediante generación autoregresiva, OneJev-9B produce directamente distribuciones de probabilidad sobre opciones predefinidas, lo que reduce la latencia y evita el sesgo de las cadenas de razonamiento largas.

Con 9.409.813.744 parámetros y un tamaño de repositorio de 18,8 GB en safetensors, se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en la creciente demanda de modelos de decisión ligeros y calibrados para pipelines de agentes GUI, robótica y evaluación automatizada, donde la latencia y la fiabilidad de la señal importan más que la fluidez del texto generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-9B (image-text-to-text); no se detalla la variante exacta |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 disponible (build de mradermacher); FP8 solo para la variante 27B; no se detallan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (build externo) |

## Arquitectura y entrenamiento

OneJev-9B parte de Qwen/Qwen3.5-9B, un transformer multimodal capaz de procesar imagen y texto, y se somete a un ajuste fino completo sobre un dataset propio denominado OmniJev/OneJev-Data. El entrenamiento utiliza 99.193 preguntas extraídas de ejecuciones reales de agentes, vídeos e imágenes, lo que orienta el modelo hacia la evaluación de estados y la selección de acciones en lugar de la generación de lenguaje natural.

La innovación principal no reside en la arquitectura del transformer subyacente, sino en el paradigma de salida: el modelo está diseñado para emitir probabilidades calibradas sobre preguntas tipadas (por ejemplo, tipo "noul" para sí/no, tipo "choice" para selección entre opciones con criterios, o tipo "score" para un nivel esperado dentro de una escala). El modelo card no detalla el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Evaluación de estados multimodal: acepta capturas de pantalla, fotos, vídeos y texto plano como entrada.
- Respuesta a preguntas tipadas con probabilidades calibradas: sí/no (noul), elección entre opciones (choice) y puntuación en escala (score).
- Procesamiento de múltiples preguntas en una sola petición: hasta 10 preguntas en 131 ms según el modelo card.
- Soporte para agentes GUI: evalúa si una tarea está completada, qué acción tomar a continuación (clic, escritura, scroll, parada) y el grado de avance.
- Capacidades de vídeo: procesamiento de vídeo en el servidor PyTorch (no en llama.cpp).
- Integración con la API System One de TypeSafe mediante el servidor Flide, con campo `media` para imágenes y vídeo.
- Ejecución sin PyTorch mediante llama.cpp con el build GGUF (solo imágenes en ese modo).
- No se documentan capacidades de tool calling, function calling, generación de código, matemáticas ni modo de razonamiento explícito (thinking mode); el modelo está orientado a decisión, no a generación.

## Casos de uso

- Evaluación de agentes GUI en producción: dado un screenshot de una aplicación de escritorio o web, el modelo devuelve la probabilidad de que una tarea esté completada y la distribución sobre la siguiente acción (clic, escritura, scroll, parada), integrándose en el bucle de control de un agente.
- Verificación automatizada de flujos de trabajo: en pipelines de RPA o testing de interfaces, OneJev-9B puede comprobar si un formulario se ha rellenado correctamente o si un proceso ha finalizado, usando preguntas de tipo noul y score.
- Moderación y clasificación de contenido visual: con una imagen y una pregunta de elección entre categorías, el modelo proporciona una distribución de probabilidad calibrada que puede umbralizarse para decisiones de moderación.
- Análisis de vídeo para seguimiento de tareas: en el servidor PyTorch, el modelo procesa vídeo para estimar el progreso de una tarea física o digital, útil en robótica o en monitorización de procesos.
- Señal de recompensa para RL de agentes: las probabilidades calibradas pueden emplearse como función de recompensa o de filtrado en el entrenamiento de agentes, al evaluar estados intermedios de forma rápida (13,1 ms por pregunta en lote de 10).
- Enrutamiento de decisiones de bajo coste: en arquitecturas de agentes con múltiples modelos, OneJev-9B puede actuar como modelo rápido de decisión que deriva los casos ambiguos a un modelo mayor, reduciendo coste y latencia.
- Evaluación de calidad en datasets de agentes: clasificar trayectorias de agente como exitosas o fallidas y estimar su grado de avance para curar datos de entrenamiento.

## Benchmarks y rendimiento

El modelo card menciona una tabla de resultados comparativa (OneJev-9B frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking) sobre un test set de OneJev con preguntas de los mismos tipos que el entrenamiento pero no vistas. Sin embargo, los valores numéricos no están disponibles en la información proporcionada, ya que la tabla se presenta como imagen SVG. Los datos de latencia sí están disponibles:

| Metrica | Valor |
|---|---|
| Latencia, 1 pregunta con screenshot 1280x720 (H200) | 81 ms |
| Latencia, 10 preguntas en una petición (H200) | 131 ms (13,1 ms por pregunta) |

No se han publicado en la información disponible resultados numéricos de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB.
- Cuantización GGUF Q8_0: build disponible de mradermacher, ejecutable con llama.cpp sin PyTorch; requiere aproximadamente 10 GB de VRAM o puede correr en CPU.
- GPU recomendadas: el modelo card reporta latencias medidas en una NVIDIA H200. Para uso en producción se recomiendan H100/H200 o A100. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado, y una RTX 3090/4080 (16 GB) requeriría cuantización.
- Despliegue: servidor Flide (`flide serve`) con API compatible con System One; llama.cpp vía `qev serve --gguf` para el build GGUF; no se documentan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: 81 ms por pregunta individual y 13,1 ms por pregunta en lotes de 10, medidos en H200 con screenshot 1280x720.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev-9B | 9,4B | no disponible | Decisión multimodal calibrada (System One) | Apache 2.0 | HF, GGUF, demo |
| Jev 1.13 | no disponible | no disponible | Decisión solo texto | no disponible | publicado |
| Jev-Omni 12B | 12B | no disponible | Decisión multimodal | no disponible | no disponible |
| Qwen3.8-27B (thinking) | 27B | no disponible | Generación con razonamiento | no disponible | no disponible |

La comparativa se limita a los modelos citados en el modelo card; no se dispone de datos numéricos de rendimiento ni de especificaciones completas de los competidores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para responder preguntas tipadas con probabilidades; no es un modelo de generación de texto libre ni de razonamiento conversacional.
- No se documentan los idiomas soportados; se desconoce si el rendimiento es homogéneo entre lenguas.
- No se especifica la longitud de contexto, lo que dificulta planificar entradas con muchas imágenes o vídeos largos.
- Las probabilidades calibradas pueden degradarse fuera de la distribución de entrenamiento (tipos de pregunta o dominios visuales no vistos); el propio modelo card advierte que el test set contiene tipos de pregunta no vistos en entrenamiento.
- Riesgo de alucinación en la estimación de estados: una probabilidad alta de "tarea completada" no garantiza que la tarea se haya realizado realmente; se recomienda validación externa en producción.
- El soporte de vídeo requiere el servidor PyTorch; el build GGUF solo procesa imágenes.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento (OmniJev/OneJev-Data) ni sobre el modelo base Qwen3.5-9B más allá de su propia licencia.
- No se han publicado datos de sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev-9B
- Dataset: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Repositorio Flide: https://github.com/OmniJev/Flide
- Paper Flide: https://arxiv.org/abs/2610.42148
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/BradNLP/OneJev
- Web oficial: https://omnijev.github.io/OneJev/
- Colección OneJev: https://huggingface.co/collections/OmniJev/onejev
- Build GGUF (mradermacher): https://huggingface.co/mradermacher/OneJev-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
