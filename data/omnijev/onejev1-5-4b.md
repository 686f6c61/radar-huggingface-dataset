# OmniJev/OneJev1.5-4B

## Resumen

OneJev1.5-4B es un modelo multimodal de decisión de "Sistema Uno" desarrollado por OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe un estado (una captura de pantalla, una foto, un vídeo o texto plano) junto con un conjunto de preguntas tipadas y devuelve, en un único pase forward, una probabilidad calibrada para cada opción de respuesta. Está construido como un fine-tune completo de Qwen/Qwen3.5-4B sobre aproximadamente 320.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión.

El modelo resuelve un problema concreto en el ámbito de los agentes autónomos: la evaluación rápida y calibrada de estados y acciones candidatas, en lugar de la generación de razonamiento extenso. Con 5.174.964.736 parámetros reales en safetensors (etiquetado comercialmente como 4B), se posiciona como una alternativa ligera para tareas de decisión dentro de pipelines de agentes GUI, automatización de escritorio y evaluación de progreso de tareas.

Su relevancia actual radica en que obtiene 54,89 en la parte pública del Decision Index 0.3 (37 benchmarks, 140.178 peticiones), el segundo mejor resultado entre los 83 modelos de menos de 8B parámetros del tablero, a solo 0,01 puntos del primero. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune completo de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 5.174.964.736 (5,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 10,4 GB |

## Arquitectura y entrenamiento

OneJev1.5-4B es un fine-tune completo (no un adaptador) del modelo base Qwen/Qwen3.5-4B, lo que hereda la arquitectura transformer de dicho modelo con capacidad de entrada imagen-texto (pipeline image-text-to-text). El modelo se entrena sobre aproximadamente 320.000 preguntas procedentes de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

La innovación técnica principal es la interfaz de decisión tipada: el modelo responde a preguntas de tipo "noul" (probabilidad de sí), "choice" (distribución de probabilidad sobre opciones con criterios definidos) y "score" (nivel esperado sobre una escala de criterios). El servidor Flide implementa la API System One de TypeSafe con un campo `media` adicional para imágenes y vídeo. No se detalla en la información disponible si se emplearon RLHF, DPO u otras técnicas de alineación, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Decisión multimodal calibrada: devuelve probabilidades por opción en un solo pase forward a partir de capturas de pantalla, fotos, vídeos o texto.
- Comprensión de estado de pantalla y GUI: evaluación de tareas en interfaces gráficas (agentes GUI).
- Preguntas tipadas: soporte de `noul` (sí/no), `choice` (elección entre opciones con criterios) y `score` (puntuación esperada en una escala).
- Procesamiento de vídeo como entrada de estado.
- Razonamiento de progreso de tarea: estimación de cuánto falta para completar un objetivo.
- Capacidades lingüísticas: el modelo obtiene la mejor puntuación en Language Understanding entre los cinco modelos comparados del Decision Index; idiomas concretos no disponibles.
- Tools & Automation: mejor puntuación en esta área entre los cinco modelos comparados.
- No se documenta soporte de tool calling generativo, agentes multi-paso autónomos ni modo thinking en la información disponible.

## Casos de uso

- Agentes GUI de escritorio: dado un screenshot y una tarea ("pagar la factura de ACME"), el modelo devuelve la probabilidad de que la tarea esté completada y la distribución sobre la siguiente acción (click, type, scroll, stop), lo que permite a un orquestador elegir la acción de mayor probabilidad sin generar texto libre.
- Automatización de atención al cliente sobre interfaces: evaluación calibrada de si un flujo de resolución en pantalla ha finalizado y cuál es el siguiente paso, integrable en sistemas de soporte con agentes visuales.
- Evaluación de progreso en pipelines de RPA: uso de preguntas de tipo `score` para medir el avance de una tarea automatizada sobre una escala definida, permitiendo reintentos o escalado a humano.
- Moderación y clasificación de contenido visual: las preguntas `noul` permiten obtener probabilidades de sí/no sobre imágenes o vídeos (por ejemplo, presencia de un objeto o condición) de forma calibrada.
- Control de calidad en vídeo: análisis de fotogramas o clips para decidir si se cumple un criterio, aprovechando la entrada de vídeo del campo `media`.
- Enrutamiento de decisiones en agentes multi-herramienta: usar `choice` con criterios para seleccionar entre un conjunto acotado de herramientas o rutas, con probabilidades comparables directamente.
- Anotación asistida y etiquetado: generación de probabilidades calibradas para datasets de decisión, útil en la construcción de datos de entrenamiento para otros agentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (Decision Index 0.3, parte pública, 37 benchmarks, 140.178 peticiones, evaluados con el kit del propio tablero; fecha 12 de octubre de 2026):

| Modelo | Puntuacion global | Notas |
|---|---|---|
| vLLM-SR d3-mini | 54,90 | Primer puesto entre modelos <8B |
| OneJev1.5-4B | 54,89 | Segundo puesto; mejor Language Understanding y Tools & Automation entre los cinco |
| CoCo-Decision-4B | 51,93 | |
| RSI-Jev v6.1 VL 4B | 50,98 | |
| ezjev 4B s2 | 50,82 | |

La model card menciona además una tabla de resultados comparando con Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking sobre el conjunto de test de OneJev, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,17B parámetros en safetensors (10,4 GB de repo), en fp16 se requieren aproximadamente 10-11 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito bajaría, aunque los tipos de cuantización no están documentados.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con margen; RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para fp16.
- GPU de consumo: cabe en GPUs consumer de 16 GB o más en fp16; en 12 GB requeriría cuantización, no documentada.
- Opciones de despliegue: el autor proporciona Flide (`flide serve --model OmniJev/OneJev1.5-4B`), que expone la API System One con endpoint `/v1/systemone`. También es compatible con transformers. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modelo está diseñado para un único pase forward por consulta, lo que reduce la latencia frente a modelos generativos con razonamiento extendido, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index (publico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.5-4B | 5,17B | No disponible | 54,89 | Apache 2.0 | Hugging Face |
| vLLM-SR d3-mini | <8B | No disponible | 54,90 | No disponible | No disponible |
| CoCo-Decision-4B | ~4B | No disponible | 51,93 | No disponible | No disponible |
| RSI-Jev v6.1 VL 4B | ~4B | No disponible | 50,98 | No disponible | No disponible |
| ezjev 4B s2 | ~4B | No disponible | 50,82 | No disponible | No disponible |

Los cuatro modelos comparados son los de mayor puntuación en el rango de 3B a 6B parámetros del Decision Index. La comparación con modelos generativos generales (Qwen3.8-27B thinking, Jev-Omni 12B) aparece mencionada en la model card, pero sin cifras disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: está diseñado exclusivamente para devolver probabilidades calibradas sobre preguntas tipadas; no es adecuado para generación, resumen o diálogo abierto.
- Riesgo de calibración fuera de distribución: las probabilidades están calibradas sobre los tipos de preguntas y estados del entrenamiento; estados o criterios muy distintos pueden degradar la calibración.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-4B y de datos de ejecuciones de agentes, puede heredar sesgos del modelo base y de los datasets públicos de decisión.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de lo que herede del modelo base.
- Longitud de contexto: no disponible, lo que impide planificar tareas con historiales largos o vídeos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datasets públicos empleados en el entrenamiento.
- Ecosistema de despliegue limitado: la información solo documenta Flide y transformers; no hay soporte confirmado para vLLM, llama.cpp u otros servidores de inferencia de alto rendimiento.
- Madurez: modelo con pocas descargas (218) y un solo like en el momento de la consulta, lo que sugiere adopción limitada y menor validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OmniJev/OneJev1.5-4B
- Organización en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web del proyecto: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Repositorio Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
