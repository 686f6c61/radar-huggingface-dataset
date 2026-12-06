# OmniJev/OneJev1.5g-31B

## Resumen

OneJev1.5g-31B es un modelo multimodal de decisión desarrollado por OmniJev, construido como un ajuste fino supervisado sobre `google/gemma-4-31B-it`. A diferencia de un modelo generativo convencional, su función es recibir un estado (una captura de pantalla, una foto o texto plano) junto con un conjunto de preguntas tipadas y devolver, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. El modelo se enmarca en la categoría que el autor denomina "System One": decisiones rápidas y calibradas en lugar de cadenas de razonamiento extendidas.

Con 31.273.086.512 parámetros (aproximadamente 31,3 mil millones) y un repositorio de 62,6 GB en safetensors, hereda la arquitectura y las capacidades del modelo base Gemma 4 de 31B, al que añade una capa de especialización para tareas de decisión con calibración explícita. Su orientación principal es la automatización de agentes de interfaz gráfica (GUI agents), donde el modelo debe puntuar acciones candidatas como hacer clic, escribir, desplazar o detenerse.

Es relevante ahora porque propone una interfaz distinta a la del prompting generativo: en lugar de pedir al modelo que "elija" una acción en texto libre, expone la distribución de probabilidad sobre las opciones, lo que facilita la integración en pipelines de agentes que necesitan umbrales de confianza, estimaciones de progreso y decisiones auditables. La librería de servicio `flide` implementa la API System One (endpoint `/v1/systemone`) con soporte para medios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 31.273.086.512 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 62,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer multimodal instruido, y se publica como un ajuste fino supervisado (tag `base_model:finetune`). La model card no detalla la composición del dataset de ajuste, el número de tokens empleados, ni si se aplicaron etapas de RLHF/DPO adicionales; esa información no está disponible.

La innovación destacable no es arquitectónica sino de interfaz y objetivo de entrenamiento: el modelo está especializado en producir salidas calibradas para preguntas tipadas. La API System One define tres tipos de pregunta: `noul` (probabilidad de sí para una condición booleana, p. ej. "la factura está pagada"), `choice` (distribución de probabilidad sobre un conjunto de opciones con criterios, p. ej. clic, escribir, desplazar, detener) y `score` (nivel esperado sobre una escala ordinal, p. ej. progreso de la tarea). El servicio `flide` se encarga de serializar el estado, los medios y las preguntas, y de exponer las respuestas en JSON. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Decisión multimodal: acepta imágenes (capturas de pantalla, fotos) y texto como estado de entrada.
- Salida de probabilidades calibradas por opción en un único forward pass, sin generación autoregresiva de razonamiento.
- Preguntas booleanas (`noul`) con probabilidad de sí.
- Preguntas de elección (`choice`) con distribución sobre opciones definidas por el usuario y criterios descriptivos.
- Preguntas de puntuación ordinal (`score`) con nivel esperado sobre una escala.
- Orientación a agentes GUI: evaluación de estado de pantalla y selección de siguiente acción.
- Herencia de las capacidades del modelo base Gemma 4 31B (generación de texto, visión, instrucciones), aunque la model card no las detalla explícitamente para este ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Agentes de automatización de interfaz gráfica: dado un estado con la captura de pantalla actual y una tarea ("pagar la factura de ACME"), el modelo devuelve la probabilidad de cada acción candidata (clic, escribir, desplazar, detener), lo que permite al orquestador elegir la acción con mayor confianza o pedir intervención humana si la distribución es ambigua.
- Verificación de finalización de tareas: mediante preguntas `noul`, un pipeline puede comprobar si una condición se ha cumplido (por ejemplo, "el formulario está enviado") antes de cerrar un flujo automatizado.
- Estimación de progreso en flujos multi-paso: con preguntas `score`, el sistema puede monitorizar en qué punto de una tarea se encuentra el agente y decidir si continuar, reintentar o escalar.
- Enrutamiento y triaje con confianza: el modelo puede puntuar opciones de clasificación sobre texto o imágenes y usar la probabilidad como señal para derivar casos dudosos a revisión humana.
- Control de calidad en pipelines de RPA: integrado vía `flide serve`, el modelo actúa como verificador de estado entre pasos de un robot de procesos, aportando una probabilidad auditable en lugar de una respuesta en lenguaje natural.
- Evaluación de imágenes en tareas de decisión: para inspección visual (por ejemplo, comprobar si un elemento está presente en una foto), la pregunta `noul` devuelve una probabilidad directamente consumible por lógica de negocio.
- Selección entre alternativas definidas por el usuario: cualquier escenario donde se requiera elegir entre un conjunto cerrado de opciones con criterios descriptivos, aprovechando la distribución `choice` en lugar de parsear texto generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 B parámetros, en FP16/BF16 se requieren aproximadamente 62 GB solo para pesos, más overhead de activaciones y del codificador visual; en cuantización de 8 bits, en torno a 31-35 GB; en 4 bits, en torno a 16-20 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización de 8 bits.
- GPU de consumo: no cabe en GPUs de 24 GB en precisión completa; con cuantización de 4 bits podría ajustarse en una RTX 4090 (24 GB) o RTX 3090, aunque no hay confirmación de soporte de cuantización en la librería `flide`.
- Opciones de despliegue: el autor documenta `flide serve --model OmniJev/OneJev1.5g-31B` (instalación vía `uv pip install flide torchvision`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.5g-31B | ~31,3 B | no disponible | Decisión multimodal calibrada (System One) | Apache 2.0 | Hugging Face (112 descargas) |
| google/gemma-4-31B-it | ~31 B (según modelo base) | no disponible | Generación multimodal instruida | Términos de Gemma | Hugging Face |
| Alternativas de agentes GUI multimodales | no disponible | no disponible | Decisión de acciones GUI | no disponible | no disponible |

La información disponible no incluye resultados de benchmarks ni comparaciones directas con otros modelos de decisión, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Gemma 4, puede heredar los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento: las probabilidades son calibradas según el ajuste del autor, pero no hay evidencia publicada de su fiabilidad en dominios distintos a los de entrenamiento.
- No se especifican los idiomas soportados; el uso en castellano no está garantizado ni documentado.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de tareas con estados largos o muchas opciones.
- La licencia es Apache 2.0, pero al ser un ajuste de Gemma 4 conviene verificar las condiciones del modelo base de Google para uso comercial.
- El ecosistema es muy reciente y con pocas descargas (112) y cero likes; no hay evidencia de uso en producción ni de soporte de herramientas de inferencia estándar más allá de `flide`.
- La interfaz depende de la librería `flide` y de la API System One; la integración con frameworks de agentes convencionales requiere adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.5g-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Sitio web del proyecto: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
