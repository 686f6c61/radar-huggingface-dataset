# OmniJev/OneJev1.5-9B

## Resumen

OneJev1.5-9B es un modelo multimodal de decisión de tipo "System One" desarrollado por OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe un estado (una captura de pantalla, una foto, un vídeo o texto plano) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está pensado, por tanto, como un componente de decisión dentro de agentes, no como un chatbot.

El modelo es un fine-tune completo del Qwen/Qwen3.5-9B, con 9.409.813.744 parámetros totales y un repositorio de 18,8 GB en safetensors. Se ha entrenado sobre aproximadamente 320.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. Su licencia es Apache 2.0 y se sirve mediante la librería Flide, que expone la API System One de TypeSafe con un campo adicional para imágenes y vídeo.

Su relevancia actual radica en el enfoque: en lugar de pedir a un LLM que razone en lenguaje natural y luego parsear la respuesta, OneJev1.5-9B devuelve directamente distribuciones de probabilidad sobre opciones discretas (elección múltiple, sí/no, puntuaciones de progreso), lo que simplifica la integración en bucles de agente y permite umbrales de confianza explícitos. Según la model card, encabeza la parte pública de Decision Index 0.3 con 59,03 puntos, la mejor puntuación entre modelos de hasta 10B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune completo de Qwen3.5-9B); decodificador con codificador visual para image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 18,8 GB) |

## Arquitectura y entrenamiento

OneJev1.5-9B parte de Qwen/Qwen3.5-9B, un transformer multimodal de 9,4B parámetros, y se obtiene mediante un fine-tune completo (no LoRA) sobre aproximadamente 320.000 preguntas. La composición del dataset combina ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos públicos de decisión. La model card no detalla el número total de tokens vistos ni si se aplicaron etapas de RLHF o DPO; tampoco especifica innovaciones de atención o decodificación más allá del propio esquema de inferencia.

La innovación principal no está en el backbone, sino en la interfaz y el objetivo de entrenamiento: el modelo aprende a mapear un estado multimodal y un conjunto de preguntas tipadas (elección, sí/no, puntuación) a probabilidades calibradas en una sola pasada. Esto elimina la generación autoregresiva de texto en la fase de decisión y reduce la latencia frente a enfoques que obligan a un LLM a razonar y luego a parsear la salida. El servidor Flide se encarga de la API System One y del campo `media` para imágenes y vídeo.

## Capacidades

- Decisión multimodal calibrada: devuelve una probabilidad por opción en un único forward pass, a partir de imagen, vídeo o texto.
- Preguntas tipadas: soporta elección múltiple (`choice`), sí/no (`noul`) y puntuaciones ordinales (`score`), con criterios e instrucciones por pregunta.
- Comprensión de capturas de pantalla y GUI: orientado a agentes que operan interfaces (click, escribir, scroll, detener).
- Procesamiento de vídeo e imagen fija junto con estado textual de la tarea.
- Calibración de confianza: las probabilidades permiten fijar umbrales para escalar a un modelo mayor o pedir intervención humana.
- Integración como componente de agente: encaja en bucles multi-paso donde cada paso requiere una decisión discreta.
- No genera texto libre: su salida es estructurada (probabilidades), no conversacional.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de automatización de GUI: el modelo recibe la captura de pantalla y el estado de la tarea y devuelve la probabilidad de cada acción (click, type, scroll, stop), lo que permite seleccionar la acción con mayor confianza o detenerse si ninguna supera el umbral.
- Verificación de finalización de tareas: con una pregunta `noul` del tipo "la factura ha sido pagada", el agente obtiene la probabilidad de que la tarea esté completada y decide si continuar o cerrar el bucle.
- Seguimiento de progreso en pipelines largos: mediante preguntas `score` ("no iniciado", "a medias", "casi hecho", "hecho") el orquestador estima el avance esperado y detecta estancamientos.
- Enrutado y triaje con umbral de confianza: dado un estado y varias opciones de siguiente paso, el modelo devuelve la distribución y el sistema deriva a un modelo mayor o a un humano cuando la probabilidad máxima es baja.
- Análisis de vídeo para decisión: en robótica o monitorización, el modelo evalúa fotogramas o clips junto con el estado textual y responde preguntas discretas sobre lo que ocurre o lo que conviene hacer.
- Evaluación automática de agentes: al puntuar decisiones paso a paso sobre ejecuciones registradas, sirve como juez de calibración en suites de evaluación de agentes.
- Control de calidad en soporte técnico: clasificar capturas de error y decidir la siguiente acción del flujo de resolución con probabilidades explícitas por opción.

## Benchmarks y rendimiento

La model card reporta resultados en la parte pública de Decision Index 0.3 (37 benchmarks, 140.178 peticiones), ejecutados y puntuados con el kit del propio board. Los datos disponibles son:

| Modelo | Parametros | Puntuacion Decision Index (parte publica) |
|---|---|---|
| OneJev1.5-9B | 9,4B | 59,03 |
| Nace.AI Drex v1.5 | no disponible | 58,1 |
| Bespoke Nimble 9B v3 | 9B | 57,2 |
| Cloudflare clef-flash | no disponible | 56,1 |
| Sieve 9B Plus | 9B | 53,4 |

Según la model card, OneJev1.5-9B supera a 31 de los 43 modelos de 25B a 36B parámetros del board (por ejemplo, linne-fern 1.0 con 58,9, Surogate Rune v3 con 58,3, GEV-26B-Decide con 58,0). También se menciona una tabla de resultados frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking en el conjunto de test de OneJev, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19 GB solo para pesos, más memoria para activaciones y procesamiento visual; en la práctica conviene contar con 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con margen limitado; para lotes grandes o vídeo, A100/H100.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16; en GPUs de 16 GB requeriría cuantización, que no está documentada oficialmente.
- Opciones de despliegue: servidor Flide (`flide serve --model OmniJev/OneJev1.5-9B`), que expone la API System One sobre HTTP; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño de un único forward pass sugiere menor latencia que esquemas generativos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index (parte publica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.5-9B | 9,4B | no disponible | 59,03 | Apache 2.0 | Hugging Face (OmniJev) |
| Bespoke Nimble 9B v3 | 9B | no disponible | 57,2 | no disponible | no disponible |
| Sieve 9B Plus | 9B | no disponible | 53,4 | no disponible | no disponible |
| GEV-26B-Decide | 26B | no disponible | 58,0 | no disponible | no disponible |

La comparación se limita a la puntuación del board; no hay datos públicos de contexto, licencia ni disponibilidad de los competidores en la información proporcionada. Frente a un LLM generativo como Qwen3.8-27B thinking, la diferencia clave es la interfaz: OneJev devuelve probabilidades calibradas en una pasada, mientras que un LLM genera razonamiento y requiere parseo posterior.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni conversación; solo responde a preguntas tipadas predefinidas.
- Sesgos conocidos: no documentados en la model card; al entrenarse con ejecuciones reales de agentes, puede heredar sesgos de esas trazas y de los datasets públicos de decisión.
- Riesgo de calibración deficiente fuera de distribución: las probabilidades pueden no ser fiables en dominios, idiomas o tipos de pregunta no representados en entrenamiento.
- Idiomas soportados no especificados: no hay garantía de rendimiento multilingüe más allá de lo que herede de Qwen3.5-9B.
- Longitud de contexto no documentada: limita la planificación en tareas con estados muy largos o vídeos extensos.
- Dependencia de la librería Flide y de su API propietaria de facto para el serving; no hay soporte documentado en ecosistemas estándar (vLLM, llama.cpp).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documenta evaluaciones de seguridad.
- Los resultados de benchmarks provienen del propio autor y del board citado; conviene replicarlos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OmniJev/OneJev1.5-9B
- Organización en Hugging Face: https://huggingface.co/OmniJev
- GitHub: https://github.com/OmniJev/OneJev
- Web del proyecto: https://omnijev.github.io/OneJev/
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Decision Index 0.3 (parte pública): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
