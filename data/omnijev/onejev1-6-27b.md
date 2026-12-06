# OmniJev/OneJev1.6-27B

## Resumen

OneJev1.6-27B es un modelo de decisión multimodal de tipo "System One" desarrollado por OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe una captura de pantalla, una foto, un vídeo o texto plano junto con varias preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está pensado como componente de decisión dentro de agentes, especialmente agentes de interfaz gráfica (GUI agents).

Es un fine-tune completo de Qwen/Qwen3.8-27B, con 27.356.728.560 parámetros (unos 27,36 mil millones) y un repositorio de 54,7 GB en safetensors. Se ha entrenado sobre aproximadamente 440.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión.

Su relevancia actual radica en que ofrece una alternativa calibrada y de bajo coste computacional frente a pedir a un LLM generativo que "elija" una acción: en lugar de generar tokens de razonamiento, emite directamente distribuciones de probabilidad sobre opciones definidas por el usuario, lo que facilita la integración en pipelines de agentes y la evaluación cuantitativa del riesgo de cada acción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune completo de Qwen/Qwen3.8-27B); no se detalla la arquitectura interna en la información disponible |
| Parámetros totales | 27.356.728.560 (≈27,36 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; al ser safetensors, admite las cuantizaciones habituales del ecosistema, pero no se documentan |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B mediante un fine-tune completo (no se mencionan adaptadores LoRA ni destilación). La arquitectura subyacente es la de Qwen3.8-27B, un transformer multimodal con pipeline image-text-to-text; la model card no detalla número de capas, dimensión oculta, mecanismo de atención ni configuración del codificador visual.

El entrenamiento se realizó sobre aproximadamente 440.000 preguntas procedentes de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. La innovación central es el paradigma de "System One": el modelo no genera una secuencia de tokens, sino que produce en un solo forward pass probabilidades calibradas para cada opción de un conjunto de preguntas tipadas (tipos `noul`, `choice` y `score` en la API de ejemplo). La calibración es, por tanto, parte explícita del objetivo de entrenamiento, y el modelo se evalúa con el kit propio del Decision Index.

## Capacidades

- Decisión multimodal: acepta imágenes (capturas de pantalla, fotos), vídeo y texto plano como estado de entrada.
- Salida de probabilidades calibradas por opción en un único forward pass, sin generación autorregresiva de texto.
- Preguntas tipadas: booleanas (`noul`, probabilidad de sí), de elección múltiple (`choice`, una probabilidad por opción) y de puntuación ordinal (`score`, nivel esperado).
- Soporte de múltiples preguntas simultáneas sobre un mismo estado (por ejemplo, "¿está terminada la tarea?", "¿qué acción viene ahora?", "¿cuánto progreso hay?").
- Orientado a agentes GUI: razonamiento sobre el estado de una pantalla para decidir clics, escritura, scroll o parada.
- Comprensión de vídeo como estado de entrada para decisiones secuenciales.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling generativo: no disponible; el modelo sustituye la generación por decisión probabilística.
- Modo "thinking" explícito: no disponible.

## Casos de uso

- Agentes de automatización de interfaz gráfica: dado un screenshot y el objetivo de la tarea, el modelo devuelve la probabilidad de cada acción posible (clic, escribir, scroll, parar), lo que permite seleccionar la acción con mayor probabilidad o aplicar umbrales de confianza antes de actuar.
- Verificación de finalización de tareas: la pregunta de tipo `noul` ("¿se ha completado la tarea?") permite a un orquestador de agentes decidir si detener el bucle sin depender de un LLM generativo, reduciendo latencia y coste.
- Enrutado y triaje con incertidumbre: en pipelines de atención al cliente o back-office, usar las probabilidades por categoría para derivar casos ambiguos a revisión humana cuando la confianza cae por debajo de un umbral.
- Evaluación de riesgo de acciones en agentes autónomos: al obtener una distribución calibrada sobre las acciones candidatas, se pueden implementar políticas de seguridad que bloqueen acciones de baja probabilidad o alta entropía.
- Análisis de vídeo para decisiones secuenciales: seguimiento de estados en grabaciones (por ejemplo, progreso de un proceso en una línea de producción o en una demo de software) y estimación de nivel de avance con la pregunta de tipo `score`.
- Monitorización de progreso en tareas largas: la pregunta de puntuación ordinal permite registrar el avance de un agente en pasos intermedios y detectar estancamientos.
- Investigación en calibración y modelos de decisión: servir como referencia reproducible (Apache 2.0) para comparar políticas de decisión basadas en probabilidades frente a LLM generativos en los 37 benchmarks del Decision Index.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren al Decision Index 0.3 (parte pública: 37 benchmarks, 140.178 peticiones), evaluado con el kit del propio board. No se publican resultados de MMLU, HumanEval, GSM8K ni similares.

| Modelo | Decision Index (parte pública) |
|---|---|
| StartLux-Decision v1.1 27B | 72,88 |
| OneJev1.6-27B | 69,49 |
| KnowLine 35B-A3B Gen1 | 69,49 |
| Perplexity Decider v1.2 (27B) | 67,74 |
| RSI-Jev v6.1 VL 27B (effort auto) | 65,64 |

OneJev1.6-27B mejora a OneJev1.5-27B (63,64) y queda segundo de los 172 modelos del board, empatado con KnowLine 35B-A3B Gen1. La model card menciona además una tabla de resultados frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking sobre el conjunto de test de OneJev, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 27,36 B parámetros en safetensors, en BF16 se necesitan aproximadamente 55 GB solo para pesos; en cuantización de 8 bits, unos 27-28 GB; en 4 bits, unos 14-15 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un despliegue en BF16 requiere GPUs de 80 GB (A100/H100) o reparto multi-GPU; las variantes cuantizadas podrían caber en GPUs de consumo de 24 GB (RTX 4090) en 4 bits.
- ¿Cabe en GPU de consumo? No confirmado; solo previsiblemente en cuantizaciones agresivas, sin datos oficiales.
- Opciones de despliegue: el autor documenta `flide serve --model OmniJev/OneJev1.6-27B`, que expone la API System One de TypeSafe con campo `media` en `http://localhost:8000/v1/systemone`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index (parte pública) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.6-27B | 27,36 B | no disponible | 69,49 | Apache 2.0 | Hugging Face |
| StartLux-Decision v1.1 27B | 27 B (aprox.) | no disponible | 72,88 | no disponible | no disponible |
| KnowLine 35B-A3B Gen1 | 35 B (MoE, 3 B activos según nombre) | no disponible | 69,49 | no disponible | no disponible |
| Perplexity Decider v1.2 (27B) | 27 B (aprox.) | no disponible | 67,74 | no disponible | no disponible |

Los cuatro modelos comparados son los de mayor puntuación del rango 25-36 B en el Decision Index, según la model card (datos del 16 de octubre de 2026). Los detalles de licencia y disponibilidad de los competidores no se recogen en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas conversacionales; solo emite probabilidades sobre opciones predefinidas por el usuario.
- Depende de la calidad del diseño de las preguntas y de las opciones: una taxonomía de acciones incompleta o mal definida degrada directamente la utilidad de la salida.
- Riesgo de calibración fuera de distribución: aunque se entrena para calibrar, no se documentan garantías de calibración en dominios distintos a los de entrenamiento (ejecuciones de agentes, vídeo e imágenes de los datasets usados).
- Idiomas soportados no disponibles: no se puede asegurar un rendimiento multilingüe fuera del inglés sin evaluación.
- Longitud de contexto no disponible: no se puede planificar el uso con estados muy largos (vídeos extensos o historiales de agente grandes) sin pruebas.
- Sesgos: no se documentan análisis de sesgo; al entrenarse con ejecuciones reales de agentes y datasets públicos, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de los datasets de entrenamiento, no detalladas en la model card.
- Ecosistema de despliegue limitado: la librería `flide` es específica del autor; no hay evidencia de soporte en motores de inferencia estándar.
- Madurez: modelo reciente (creado en octubre de 2026) con 573 descargas y 5 likes en el momento de la consulta; comunidad pequeña y poca validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.6-27B
- Organización en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web del proyecto: https://omnijev.github.io/OneJev/
- Librería Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
