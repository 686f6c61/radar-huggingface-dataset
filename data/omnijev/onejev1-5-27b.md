# OmniJev/OneJev1.5-27B

## Resumen

OneJev1.5-27B es un modelo multimodal de decisión de "Sistema 1" desarrollado por OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe una captura de pantalla, una foto, un vídeo o texto plano junto con una serie de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción planteada. Se trata de un fine-tune completo de Qwen/Qwen3.8-27B sobre aproximadamente 320.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión.

El modelo está pensado para integrarse como componente de decisión dentro de pipelines de agentes, especialmente agentes de interfaz gráfica (GUI agents) y sistemas que necesitan estimar el estado de una tarea, la siguiente acción a ejecutar o el grado de avance. Su relevancia actual radica en que ofrece una alternativa determinista y calibrada a la generación autoregresiva para tareas de clasificación y puntuación sobre estados multimodales, con una ventana de contexto heredada del modelo base.

Con 27.356.728.560 parámetros y un repositorio de 54,7 GB, se distribuye bajo licencia Apache 2.0 y se sirve mediante la librería Flide, que implementa la API System One de TypeSafe con un campo adicional `media` para imágenes y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune completo de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria de despliegue | flide |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 54,7 GB |
| Descargas / likes | 229 / 3 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal, y se somete a un fine-tune completo (no se especifica si hubo LoRA u otras técnicas de adaptación; la model card indica "full fine-tune"). La innovación principal no reside en la arquitectura sino en la formulación de la tarea: el modelo no genera tokens de forma autoregresiva, sino que emite directamente probabilidades calibradas para un conjunto de preguntas tipadas (tipo `noul` para probabilidad de sí, `choice` para distribución sobre opciones y `score` para nivel esperado). Esta formulación de "Sistema 1" busca una decisión rápida y calibrada en un solo paso.

El entrenamiento se realizó sobre aproximadamente 320.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos públicos de decisión. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona la existencia de un conjunto de test propio ("OneJev test set") con preguntas de tipos vistos en entrenamiento pero no idénticas, lo que sugiere una evaluación de generalización dentro de la misma distribución de tareas.

## Capacidades

- Decisión multimodal: acepta capturas de pantalla, fotos, vídeo y texto plano como estado de entrada.
- Salida de probabilidades calibradas por opción en un único forward pass.
- Preguntas tipadas: `noul` (probabilidad de sí), `choice` (distribución sobre opciones con criterios definidos) y `score` (nivel esperado sobre una escala ordinal).
- Soporte de múltiples preguntas simultáneas en una misma petición (por ejemplo, `done`, `next` y `progress` a la vez).
- Orientado a agentes GUI: evaluación de estado de pantalla y selección de siguiente acción (click, type, scroll, stop).
- Capacidades de comprensión del lenguaje y de gusto artístico/humano según la model card (puntuaciones destacadas en el Decision Index).
- Procesamiento de vídeo como entrada multimodal.
- No se menciona soporte explícito de tool calling ni de razonamiento multi-paso generativo; la naturaleza del modelo es de decisión puntual, no de generación de texto libre.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes GUI autónomos: el modelo recibe la captura de pantalla actual y devuelve la probabilidad de cada acción posible (click, type, scroll, stop), lo que permite seleccionar la acción más probable o muestrear entre las mejores. Es adecuado porque está entrenado sobre ejecuciones reales de agentes y formulaciones tipadas de decisión.
- Verificación de finalización de tareas: mediante la pregunta `noul` ("¿se ha completado la tarea?"), el modelo estima la probabilidad de que un objetivo se haya cumplido, útil como comprobador en bucles de agente.
- Estimación de progreso: con la pregunta `score` sobre una escala ordinal, permite monitorizar el avance de una tarea multi-paso y decidir si continuar, reintentar o abortar.
- Moderación y clasificación de contenido visual: al devolver probabilidades calibradas por opción, puede usarse para clasificar imágenes o vídeos según criterios definidos, con umbrales ajustables.
- Evaluación de calidad estética o de gusto: la model card destaca su puntuación en "Arts & Human Taste", lo que lo hace apto para tareas de ranking o puntuación de contenido visual.
- Automatización de atención al cliente con estado visual: dado un estado de pantalla o un vídeo de una sesión, el modelo puede decidir la siguiente acción del agente (responder, escalar, cerrar) con probabilidades interpretables.
- Investigación en calibración de modelos: su salida probabilística directa facilita estudios de calibración y comparación con modelos generativos en tareas de decisión.

## Benchmarks y rendimiento

La model card reporta resultados en el Decision Index 0.3 (parte pública: 37 benchmarks, 140.178 peticiones). OneJev1.5-27B obtiene 63,64, quinto de 148 modelos. Se compara con los cuatro modelos de 25B a 36B parámetros con mayor puntuación del tablero, con datos del 12 de octubre de 2026:

| Modelo | Puntuacion global |
|---|---|
| RSI-Jev v6.1 VL | 65,6 |
| vLLM-SR d3 | 65,5 |
| Torchcast Decision | 65,1 |
| Decider 31B | 64,3 |
| OneJev1.5-27B | 63,64 |

Además, la model card indica que su puntuación en Arts & Human Taste es la más alta del tablero y que su puntuación en Language Understanding es la segunda entre los cinco modelos citados. No se proporcionan en la información disponible los valores numéricos desglosados por área ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27.356 millones de parámetros, en FP16 requeriría aproximadamente 55 GB de VRAM solo para pesos, más overhead de activaciones y del procesador multimodal.
- GPU recomendadas: no disponibles en la información; por tamaño, serían necesarias GPU de clase A100 80 GB o H100 para FP16, o configuraciones multi-GPU.
- GPU de consumo: no se confirma compatibilidad; en cuantizaciones de 8 o 4 bits podría caber en RTX 4090 (24 GB) o RTX 3090, pero no se documentan dichas cuantizaciones.
- Opciones de despliegue: el método oficial es `flide serve --model OmniJev/OneJev1.5-27B`, que expone la API System One en el puerto 8000. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion Decision Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.5-27B | 27,36B | no disponible | 63,64 | Apache 2.0 | Hugging Face |
| RSI-Jev v6.1 VL | 25B-36B (rango) | no disponible | 65,6 | no disponible | no disponible |
| vLLM-SR d3 | 25B-36B (rango) | no disponible | 65,5 | no disponible | no disponible |
| Torchcast Decision | 25B-36B (rango) | no disponible | 65,1 | no disponible | no disponible |
| Decider 31B | 31B | no disponible | 64,3 | no disponible | no disponible |

Los datos de los modelos comparables provienen de la model card y corresponden a la parte pública del Decision Index 0.3 a 12 de octubre de 2026. No se dispone de información sobre sus licencias, contextos o disponibilidad.

## Limitaciones y advertencias

- El modelo no genera texto libre: está diseñado exclusivamente para devolver probabilidades sobre preguntas tipadas, por lo que no sirve como chatbot ni como generador de código.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento: las probabilidades pueden no ser fiables en dominios o tipos de tarea no representados en los 320.000 ejemplos de entrenamiento.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen3.8-27B, podría heredar sesgos del modelo base.
- Idiomas soportados: no especificados, lo que dificulta evaluar su comportamiento multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar su uso con estados muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- Dependencia de la librería Flide: el despliegue oficial requiere esta herramienta, lo que puede limitar la integración con stacks existentes.
- Escasa adopción actual (229 descargas, 3 likes) y documentación limitada en la model card, lo que aumenta el riesgo en producción.
- No se documentan cuantizaciones oficiales, lo que complica el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.5-27B
- Organización OmniJev en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
