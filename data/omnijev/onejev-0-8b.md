# OmniJev/OneJev-0.8B

## Resumen

OneJev-0.8B es un modelo multimodal de decisión de tipo "System One" desarrollado por OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe un estado (una captura de pantalla, una foto, un vídeo o texto plano) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está afinado a partir de Qwen/Qwen3.5-0.8B mediante un fine-tune completo sobre 99.193 preguntas extraídas de ejecuciones reales de agentes, vídeos e imágenes.

El modelo resuelve un problema concreto en pipelines de agentes: sustituir la decodificación autoregresiva de un LLM por una evaluación directa y calibrada del estado, lo que reduce la latencia y facilita la integración en bucles de control. Con 1.107.265.600 parámetros reales (2,2 GB en safetensors), está pensado para tareas de GUI-agent, vídeo y razonamiento de un solo paso.

Es relevante ahora porque propone una API distinta a la de los LLM generativos (preguntas tipadas con tipos `noul`, `choice` y `score`) y porque su tamaño reducido permite desplegarlo en hardware modesto con latencias muy bajas: en una H200 con captura de 1280x720 responde una pregunta en 31 ms y diez preguntas en una sola petición en 51 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen3.5-0.8B), fine-tune completo; librería flide |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 disponible (build de mradermacher); otros no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

OneJev-0.8B es un fine-tune completo del modelo base Qwen3.5-0.8B, con arquitectura transformer multimodal capaz de procesar imagen, vídeo y texto. La innovación principal no está en el backbone sino en la cabeza de decisión: el modelo recibe un "estado" (tarea más pantalla o medio) y un diccionario de preguntas tipadas, y emite directamente distribuciones de probabilidad por pregunta en un solo paso hacia delante. Los tipos de pregunta documentados son `noul` (probabilidad de sí), `choice` (una probabilidad por opción, con criterios definidos) y `score` (nivel esperado sobre una escala de criterios).

El entrenamiento se realizó sobre 99.193 preguntas procedentes de ejecuciones reales de agentes, vídeos e imágenes, recogidas en el dataset OmniJev/OneJev-Data. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El conjunto de test de OneJev contiene tipos de pregunta vistos en entrenamiento pero instancias que ningún modelo vio durante el entrenamiento, según indica el autor.

## Capacidades

- Evaluación multimodal de estado: acepta capturas de pantalla, fotos, vídeo y texto plano como entrada.
- Decisión calibrada: devuelve probabilidades por opción en lugar de texto generado, con tipos de pregunta `noul`, `choice` y `score`.
- Razonamiento de un solo paso (System One): responde múltiples preguntas en un único forward pass, con latencia de milisegundos.
- Soporte para agentes GUI: evaluación de progreso de tarea, siguiente acción (click, type, scroll, stop) y condición de finalización.
- Procesamiento de vídeo: soportado en el servidor PyTorch; en llama.cpp solo funciona con imágenes.
- Servido mediante la API System One de TypeSafe con campo `media`, a través de la librería flide.
- No dispone de tool calling ni de razonamiento multi-paso generativo: su función es la evaluación, no la generación de texto.

## Casos de uso

- Agentes de automatización de interfaz (GUI-agent): el modelo evalúa en cada paso la captura de pantalla y devuelve la probabilidad de cada acción posible (click, escribir, hacer scroll, detener), lo que permite construir un bucle de control de baja latencia sin decodificación autoregresiva.
- Verificación de finalización de tareas: con una pregunta de tipo `noul` ("la factura ha sido pagada"), el modelo comprueba si se ha alcanzado un objetivo a partir del estado visual, útil como guardarraíl en flujos RPA.
- Medición de progreso en flujos multi-paso: la pregunta de tipo `score` devuelve el nivel esperado de avance ("no iniciado", "a medias", "casi terminado", "terminado"), lo que permite monitorizar agentes de larga duración.
- Moderación y clasificación visual: al devolver probabilidades calibradas por opción, se puede usar para clasificar imágenes o fotogramas de vídeo en categorías definidas con umbrales de confianza ajustables.
- Enrutamiento de decisiones en pipelines de agentes: dado un estado y un conjunto de opciones, el modelo actúa como clasificador rápido que decide qué rama del pipeline ejecutar, con latencias de 5,1 ms por pregunta en una H200.
- Análisis de vídeo para agentes: evaluación de fotogramas o secuencias de vídeo para determinar el estado de una tarea, con soporte en el servidor PyTorch (no en la ruta GGUF).
- Despliegue en local o en el borde: con 2,2 GB de pesos y una build GGUF Q8_0, puede ejecutarse con llama.cpp sin PyTorch para casos basados en imagen.

## Benchmarks y rendimiento

La model card referencia una tabla de resultados (comparativa frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking) presentada como imagen SVG, sin cifras numéricas en el texto extraído. Los únicos datos de rendimiento disponibles son de latencia: en una H200 con captura de 1280x720, 31 ms para una pregunta y 51 ms para diez preguntas en una sola petición (5,1 ms por pregunta). No se han publicado cifras de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 2,2 GB; con overhead de inferencia y procesamiento de imagen, se estima un uso de VRAM en el rango de 4-6 GB en FP16, aunque no se dispone de cifra oficial.
- GPU recomendadas: H200 (mediciones oficiales de latencia); cualquier GPU con al menos 6-8 GB de VRAM debería ser suficiente para inferencia, aunque no se confirma en la información disponible.
- GPU de consumo: cabe previsiblemente en tarjetas consumer de gama media-alta (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090), si bien no se ha verificado oficialmente.
- Opciones de despliegue: servidor flide (`flide serve --model OmniJev/OneJev-0.8B`), llama.cpp mediante la build GGUF Q8_0 de mradermacher (`qev serve --gguf mradermacher/OneJev-0.8B-GGUF:Q8_0`), y la API System One de TypeSafe.
- Latencia y throughput: 31 ms por pregunta única y 51 ms para diez preguntas en una petición sobre H200 con imagen 1280x720.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev-0.8B | 1.107 M | no disponible | Qwen3.5-0.8B | Apache 2.0 | Hugging Face, GGUF |
| OneJev-4B | no disponible | no disponible | Qwen3.5-4B | no disponible en la información | Hugging Face |
| OneJev-9B | no disponible | no disponible | Qwen3.5-9B | no disponible en la información | Hugging Face |
| OneJev-27B | no disponible | no disponible | Qwen3.8-27B | no disponible en la información | Hugging Face |
| Jev 1.13 | no disponible | no disponible | no disponible | no disponible | solo texto, según la model card |
| Jev-Omni 12B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de propósito general de tamaño similar (por ejemplo, Qwen3.5-0.8B sin fine-tune) no está disponible en la información proporcionada, ya que OneJev es un modelo de decisión y no un generador de texto, lo que limita la comparación directa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas conversacionales; solo devuelve probabilidades sobre preguntas tipadas predefinidas.
- No soporta tool calling ni razonamiento multi-paso; su diseño es de un solo paso (System One).
- El soporte de vídeo requiere el servidor PyTorch; la ruta GGUF/llama.cpp solo procesa imágenes.
- No se detallan sesgos conocidos, composición del dataset ni idiomas soportados, lo que dificulta evaluar su comportamiento en dominios distintos al entrenamiento.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento: las probabilidades pueden no ser fiables en estados visuales o tareas no representadas en OneJev-Data.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que no se detallan en la información disponible.
- No hay resultados numéricos de benchmarks publicados en el texto disponible, solo una tabla en imagen; conviene verificar el rendimiento real antes de usarlo en producción.
- La longitud de contexto no está documentada, lo que impide planificar su uso con estados o historiales largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev-0.8B
- Colección OneJev: https://huggingface.co/collections/OmniJev/onejev
- Dataset OneJev-Data: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web: https://omnijev.github.io/OneJev/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/BradNLP/OneJev
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Repositorio Flide: https://github.com/OmniJev/Flide
- Build GGUF de mradermacher: https://huggingface.co/mradermacher/OneJev-0.8B-GGUF
- OneJev-4B: https://huggingface.co/OmniJev/OneJev-4B
- OneJev-9B: https://huggingface.co/OmniJev/OneJev-9B
- OneJev-27B: https://huggingface.co/OmniJev/OneJev-27B
- OneJev-27B-FP8: https://huggingface.co/OmniJev/OneJev-27B-FP8
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
