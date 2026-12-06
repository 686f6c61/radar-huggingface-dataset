# OmniJev/OneJev1.6-9B

## Resumen

OneJev1.6-9B es un modelo multimodal de decisión de tipo "System One" desarrollado por OmniJev. No es un modelo generativo conversacional al uso: recibe una captura de pantalla, una foto, un vídeo o texto plano junto con una serie de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción planteada. Se trata de un fine-tune completo del modelo base Qwen/Qwen3.5-9B sobre aproximadamente 440.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión.

El modelo está pensado para tareas de agente, especialmente agentes de interfaz gráfica (GUI agents) y evaluación de progreso en tareas multi-paso. Su relevancia radica en que obtiene 65,31 puntos en la parte pública del Decision Index 0.3 (37 benchmarks, 140.178 peticiones), lo que lo sitúa en sexta posición de 172 modelos, por delante de modelos de 25B a 36B parámetros en 52 de los 57 casos. Con 9.409.813.744 parámetros (9,4B) y licencia Apache 2.0, es una opción compacta y desplegable en hardware asequible para integrarse como cabecera de decisión en pipelines de agentes.

La arquitectura subyacente es la del transformer multimodal de Qwen3.5-9B, servida mediante la librería `flide`, que implementa la API System One de TypeSafe con un campo adicional `media` para imágenes y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), fine-tune completo para decisión tipo System One |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; servido vía librería `flide` (compatible con transformers) |

## Arquitectura y entrenamiento

OneJev1.6-9B es un fine-tune completo (full fine-tune) del modelo Qwen/Qwen3.5-9B, un transformer multimodal que procesa texto e imágenes (y vídeo, según la model card). Sobre esa base, OmniJev ha entrenado el modelo para una tarea concreta: dado un estado (texto de tarea, captura de pantalla o vídeo) y un conjunto de preguntas tipadas (`noul` para probabilidad de sí/no, `choice` para distribución sobre opciones, `score` para nivel esperado), producir probabilidades calibradas en una sola pasada hacia delante.

El entrenamiento se realizó sobre aproximadamente 440.000 preguntas procedentes de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el enfoque de "System One": en lugar de generar texto libre, el modelo emite directamente distribuciones de probabilidad calibradas sobre opciones predefinidas, lo que facilita su integración como componente de decisión en agentes y permite medir calibración de forma objetiva.

## Capacidades

- Decisión multimodal: acepta capturas de pantalla, fotos, vídeo y texto plano como estado de entrada.
- Preguntas tipadas: soporta preguntas de tipo `noul` (probabilidad de sí), `choice` (probabilidades por opción con criterios) y `score` (nivel esperado sobre una escala ordinal).
- Calibración: devuelve probabilidades calibradas en un único forward pass, sin generación autoregresiva.
- Agentes GUI: diseñado para decidir la siguiente acción de un agente sobre una interfaz (clic, escritura, scroll, parada).
- Evaluación de progreso: estima el grado de avance de una tarea multi-paso.
- Procesamiento de vídeo: la model card indica soporte de vídeo como entrada de estado.
- Integración vía API: servido con `flide serve`, expone el endpoint `/v1/systemone` compatible con la API System One de TypeSafe.
- Multilingüe: no disponible (la model card no especifica idiomas).

## Casos de uso

- Agentes GUI automatizados: el modelo recibe una captura de pantalla y la tarea actual, y devuelve la probabilidad de cada acción posible (clic, escritura, scroll, parada), lo que permite a un agente elegir la acción más probable sin generación de texto libre.
- Verificación de finalización de tareas: mediante preguntas `noul` del tipo "¿se ha pagado la factura?", el modelo estima la probabilidad de que una tarea esté completada, útil para orquestadores de agentes que necesitan un criterio de parada fiable.
- Seguimiento de progreso en flujos multi-paso: con preguntas `score`, estima el nivel de avance ("no iniciado", "a medias", "casi terminado", "terminado") para priorizar o reencaminar tareas.
- Automatización de RPA con validación visual: en pipelines de automatización de procesos, el modelo puede comprobar el estado de una pantalla tras cada paso y decidir si continuar, reintentar o detener.
- Moderación y clasificación de contenido visual: usando preguntas `choice` con criterios definidos, se puede clasificar una imagen o fotograma de vídeo en categorías con probabilidades calibradas.
- Evaluación de calidad en pipelines de datos: para anotar o puntuar imágenes y vídeos con escalas ordinales (`score`), aprovechando la calibración del modelo en lugar de generar texto.
- Enrutamiento de decisiones en asistentes: integrar el modelo como cabecera de decisión que, dada una captura y un conjunto de opciones, elige la rama más probable en un sistema mayor.

## Benchmarks y rendimiento

La model card reporta resultados en la parte pública del Decision Index 0.3 (37 benchmarks, 140.178 peticiones, evaluado con el kit del propio board). Los datos disponibles son:

| Modelo | Puntuación Decision Index (parte pública) |
|---|---|
| OneJev1.6-9B | 65,31 |
| Nace.AI Drex v1.5 | 58,08 |
| vLLM-SR d3-flash (9B) | 57,79 |
| Standard One 8B SH (v4) | 57,40 |
| Bespoke Nimble 9B v3 | 57,19 |

OneJev1.6-9B mejora los 59,03 de OneJev1.5-9B, ocupa la sexta posición de 172 modelos y supera a 52 de los 57 modelos de 25B a 36B parámetros del board (por ejemplo, Torchcast Decision 65,1; Amos 1 Large 64,9; Decider 31B 64,3; linne-oak 1.0 63,9; span-02 26B-A4B 63,6; Matilda Jev v1.5 63,5). La model card también menciona una tabla de resultados frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking, pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,4B parámetros en safetensors (18,8 GB de repo), la inferencia en fp16 requiere aproximadamente 19-20 GB de VRAM; en cuantización de 8 bits, unos 10-11 GB; en 4 bits, unos 6-7 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8 bits.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización de 4-8 bits, aunque la model card no confirma los formatos de cuantización soportados.
- Opciones de despliegue: `flide serve --model OmniJev/OneJev1.6-9B` es el método documentado; al ser compatible con transformers, podría desplegarse con vLLM o TGI, aunque no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Decision Index (pública) | Licencia | Disponibilidad |
|---|---|---|---|---|
| OneJev1.6-9B | 9,4B | 65,31 | Apache 2.0 | Hugging Face |
| Nace.AI Drex v1.5 | no disponible | 58,08 | no disponible | no disponible |
| vLLM-SR d3-flash (9B) | 9B | 57,79 | no disponible | no disponible |
| Standard One 8B SH (v4) | 8B | 57,40 | no disponible | no disponible |
| Torchcast Decision | 26-33B (rango) | 65,1 | no disponible | no disponible |
| Qwen3.8-27B thinking | 27B | no disponible en el texto | no disponible | no disponible |

La comparativa se limita a las puntuaciones del Decision Index reportadas en la model card; no se dispone de datos de benchmarks estándar ni de especificaciones detalladas de los modelos competidores.

## Limitaciones y advertencias

- El modelo no es un generador de texto libre: solo responde a preguntas tipadas (`noul`, `choice`, `score`) y devuelve probabilidades, no texto.
- La model card no especifica idiomas soportados; el rendimiento en castellano u otros idiomas distintos del inglés no está garantizado.
- No se detalla la longitud de contexto, lo que limita la planificación de entradas largas o vídeos extensos.
- Riesgo de alucinación y de calibración incorrecta en dominios alejados de los datos de entrenamiento (ejecuciones de agentes, imágenes y vídeos de tipo GUI).
- Las probabilidades calibradas deben validarse en el dominio de despliegue concreto antes de usarse en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de la librería `flide`.
- La librería `flide` es específica del ecosistema OmniJev; la portabilidad a otros servidores de inferencia no está confirmada.
- No se han publicado datos de sesgos, robustez adversarial ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.6-9B
- Organización OmniJev en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web del proyecto: https://omnijev.github.io/OneJev/
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
