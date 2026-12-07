# OmniJev/OneJev-27B-FP8

## Resumen

OneJev-27B-FP8 es la versión cuantizada a 8 bits del modelo multimodal OneJev-27B, desarrollado por el equipo OmniJev. No es un modelo generativo al uso: es un "modelo de decisión" de tipo System One, es decir, un modelo entrenado para responder preguntas estructuradas y tipadas (sí/no, elección entre opciones, puntuaciones graduadas) sobre un estado dado, que puede incluir una captura de pantalla o un fotograma de vídeo. Está pensado como el componente de decisión rápida dentro de agentes que operan interfaces gráficas (GUI agents), donde cada paso requiere evaluar el estado de la pantalla y elegir la siguiente acción.

El modelo parte de OneJev-27B, a su vez construido sobre Qwen3.8-27B, y conserva los pesos del decodificador en coma flotante de 8 bits con una escala por fila de pesos y por token. Esto reduce el peso de 54,7 GB a 30,4 GB, lo que permite servirlo en una única GPU de 48 GB. Según la model card, en una prueba de 229 filas reproduce la respuesta del modelo de 16 bits en 226 (98,7 %), con una precisión de 66,4 frente a 65,5 del original.

Su relevancia práctica está en la latencia y en el contrato de salida: en una H200, con una captura de 1280x720, responde una pregunta en 168 ms y diez preguntas en una sola petición en 298 ms (frente a 189 ms y 324 ms del modelo de 16 bits). La licencia Apache 2.0 y la API TypeSafe System One que expone a través de la librería Flide lo hacen directamente integrable en pipelines de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), adaptado como modelo de decisión System One |
| Parámetros totales | 27.356.728.560 (27,36 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (8 bits, una escala por fila de pesos y por token); el modelo base sin cuantizar está en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamaño del repositorio | 30,4 GB |
| Modalidades de entrada | Texto e imagen (image-text-to-text); la API de Flide admite también vídeo |
| Librería de despliegue | flide (con soporte de transformers) |
| Precisión de hardware requerida | GPU con soporte FP8: L40S, H100, H200 y posteriores |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen3.8-27B como base y se ajusta para una tarea distinta a la generación de texto libre: emitir respuestas tipadas a preguntas declaradas por el cliente. La API System One de TypeSafe define tres tipos de pregunta: `noul` (probabilidad de sí), `choice` (distribución de probabilidad sobre un conjunto de opciones con criterios) y `score` (nivel esperado sobre una escala ordinal de criterios). El modelo recibe un estado (tarea y pantalla) más medios (imágenes o vídeo) y devuelve probabilidades calibradas para cada pregunta, lo que lo convierte en un evaluador de estado y de progreso más que en un generador.

La cuantización FP8 se aplica solo a los pesos del decodificador, con escalas por fila y por token, empaquetada con compressed-tensors. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset (más allá del identificador OmniJev/OneJev-Data) ni si hubo RLHF o DPO. La model card sí menciona explícitamente un componente de calibración ("calibration") entre las etiquetas del modelo, coherente con la salida probabilística que produce.

## Capacidades

- Evaluación de estado de interfaz gráfica: dada una captura de pantalla y una descripción de la tarea, estima si la tarea está completada (`noul`).
- Selección de siguiente acción: devuelve una distribución de probabilidad sobre opciones definidas por el usuario (por ejemplo, hacer clic, escribir, desplazar, parar).
- Estimación de progreso: puntúa en una escala ordinal cuánto se ha avanzado en una tarea.
- Procesamiento de imagen y vídeo como entrada, además de texto.
- Respuesta a múltiples preguntas en una sola petición, con latencia sublineal respecto al número de preguntas (10 preguntas en 298 ms frente a 1 en 168 ms en H200).
- Salidas probabilísticas calibradas en lugar de texto libre, lo que facilita umbrales y políticas de decisión en agentes.
- Soporte de tool calling y de razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Agentes de automatización de escritorio y navegador: el modelo actúa como el "cerebro de decisión" que, en cada paso, recibe la captura de pantalla y la tarea y elige la siguiente acción entre un conjunto cerrado de opciones. Su latencia de 168 ms por pregunta en H200 permite bucles de agente con decenas de pasos por minuto.
- Verificación de finalización de tareas en RPA: tras ejecutar un flujo (por ejemplo, pagar una factura), se consulta la pregunta `noul` con la pantalla resultante para confirmar que la tarea se completó antes de cerrar el proceso.
- Monitorización de progreso en asistentes guiados: con la pregunta `score` se obtiene un nivel esperado de avance, útil para decidir si el agente debe continuar, pedir ayuda al usuario o abortar.
- Enrutamiento y triaje multimodal: clasificar capturas o fotogramas de vídeo según criterios definidos por el operador (tipo de incidencia, categoría de documento) usando la pregunta `choice` con criterios personalizados.
- Control de calidad de interfaces: comparar el estado de una pantalla con el esperado y detectar desviaciones (elementos ausentes, mensajes de error) mediante preguntas tipadas sobre la imagen.
- Evaluación automática de trayectorias de agentes: dada una secuencia de estados, puntuar el progreso y la finalización para construir métricas de éxito sin revisión humana.
- Despliegue en una sola GPU de 48 GB: al ocupar 30,4 GB, cabe en una L40S o H100 de 48 GB junto con margen para el resto del stack, lo que simplifica el aprovisionamiento en entornos de producción.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de fidelidad de la cuantización y de latencia, no de benchmarks estándar (MMLU, HumanEval, GSM8K).

| Métrica | OneJev-27B (16 bits) | OneJev-27B-FP8 |
|---|---|---|
| Coincidencia de respuesta (229 filas de prueba) | referencia | 226/229 (98,7 %) |
| Precisión | 65,5 | 66,4 |
| Latencia, 1 pregunta, captura 1280x720, H200 | 189 ms | 168 ms |
| Latencia, 10 preguntas en una petición, H200 | 324 ms | 298 ms |
| Peso de los pesos | 54,7 GB | 30,4 GB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 30,4 GB solo para pesos; con overhead de activaciones y caché KV, se recomienda una GPU de 48 GB para dejar margen.
- GPU recomendadas: L40S, H100, H200 y posteriores, por el requisito de soporte FP8. El modelo no funciona en GPUs sin FP8 nativo.
- Cabe en GPU de consumo: no disponible; las GPUs de consumo habituales (RTX 4090, 24 GB) no tienen capacidad suficiente para los 30,4 GB de pesos en FP8, y la model card no menciona una variante GGUF o de menor precisión.
- Opciones de despliegue: `flide serve --model OmniJev/OneJev-27B-FP8 --quantize fp8`, con instalación vía `uv pip install flide torchvision`. La librería se apoya en transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 168 ms para una pregunta y 298 ms para diez preguntas en una sola petición sobre H200 con captura de 1280x720. El throughput agregado no se detalla.

## Comparativa con modelos similares

| Modelo | Parámetros | Pesos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| OneJev-27B-FP8 | 27,36 B | 30,4 GB (FP8) | no disponible | Apache 2.0 | Decisión multimodal tipada (System One) |
| OneJev-27B | 27,36 B | 54,7 GB (16 bits) | no disponible | Apache 2.0 | Igual, sin cuantizar; referencia de fidelidad |
| OneJev-9B | no disponible | 18,8 GB | no disponible | Apache 2.0 | Misma familia, base Qwen3.5-9B, menor coste |
| OneJev-4B | no disponible | 10,4 GB | no disponible | Apache 2.0 | Misma familia, base Qwen3.5-4B |
| OneJev-0.8B | no disponible | 2,2 GB | no disponible | Apache 2.0 | Misma familia, base Qwen3.5-0.8B, para entornos limitados |

La comparación con modelos de propósito general (Qwen, Llama, Mistral) no es directa: OneJev no genera texto libre sino probabilidades sobre preguntas tipadas, por lo que las métricas de benchmarks generativos no serían comparables. No se dispone de datos de benchmarks de terceros para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Requiere hardware con FP8 (L40S, H100, H200 o posterior); no es desplegable en GPUs sin esa capacidad.
- El modelo está especializado en responder preguntas tipadas; no debe esperarse generación de texto libre ni conversación abierta.
- La fidelidad de la cuantización se midió en 229 filas de prueba, un conjunto pequeño; el 98,7 % de coincidencia no garantiza el mismo comportamiento en dominios distintos.
- No se documentan sesgos conocidos, cobertura idiomática ni riesgos de alucinación específicos; al emitir probabilidades, el riesgo se traslada a la calibración de las mismas, que no se ha validado de forma independiente.
- Longitud de contexto no disponible: no se puede planificar el uso con secuencias largas o con muchas imágenes acumuladas sin verificación previa.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del dataset OmniJev/OneJev-Data antes de un despliegue en producción.
- El ecosistema de despliegue se limita a la librería flide; no hay soporte documentado para vLLM, TGI ni llama.cpp, lo que reduce las opciones de escalado estándar.
- El modelo tiene 74 descargas y 2 likes en el momento de la ficha: es un proyecto reciente con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev-27B-FP8
- Modelo base: https://huggingface.co/OmniJev/OneJev-27B
- Colección OneJev: https://huggingface.co/collections/OmniJev/onejev
- Dataset: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Demo: https://huggingface.co/spaces/BradNLP/OneJev
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
