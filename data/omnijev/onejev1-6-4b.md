# OmniJev/OneJev1.6-4B

## Resumen

OneJev1.6-4B es un modelo multimodal de decisión de tipo "System One" desarrollado por OmniJev. A diferencia de los modelos conversacionales convencionales, no genera texto libre: recibe un estado (una captura de pantalla, una foto, un vídeo o texto plano) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está pensado como el componente de decisión rápida dentro de agentes autónomos, especialmente agentes de interfaz gráfica (GUI agents).

El modelo es un fine-tune completo (full fine-tune) de Qwen/Qwen3.5-4B, con 4.539.265.536 parámetros reales según los safetensors, y se ha entrenado sobre aproximadamente 440.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. Su relevancia actual radica en que ofrece un rendimiento de decisión que, según la model card, supera a modelos de 25B-36B parámetros en más de 40 de los 57 casos comparados del Decision Index 0.3, con solo 4,5B de parámetros.

La arquitectura subyacente es la de Qwen3.5-4B (transformer multimodal para image-text-to-text), servida mediante la librería Flide, que implementa la API System One de TypeSafe con un campo adicional `media` para imágenes y vídeo. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), fine-tune de Qwen/Qwen3.5-4B |
| Parámetros totales | 4.539.265.536 (4,54B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB), servido con Flide |

## Arquitectura y entrenamiento

OneJev1.6-4B parte de Qwen/Qwen3.5-4B, un transformer multimodal que procesa imagen y texto. Sobre esa base se aplica un full fine-tune orientado a una tarea muy concreta: la emisión de probabilidades calibradas sobre preguntas tipadas (tipos como `noul` para probabilidad de sí/no, `choice` para distribución sobre opciones con criterios, y `score` para nivel esperado sobre una escala ordinal). El modelo no está diseñado para generar texto libre, sino para producir una distribución de probabilidad en un solo forward pass, lo que reduce la latencia frente a esquemas de razonamiento multi-paso.

El entrenamiento se realizó sobre aproximadamente 440.000 preguntas procedentes de ejecuciones reales de agentes, vídeos, imágenes y splits de entrenamiento de conjuntos públicos de decisión. La model card no detalla la composición exacta del dataset, el número de tokens, ni si se aplicaron etapas de RLHF o DPO. La innovación principal es el paradigma "System One": decisión rápida e intuitiva (una pasada, probabilidades calibradas) en contraposición a los modelos "System Two" que razonan paso a paso. El servido se realiza con Flide, que expone la API System One de TypeSafe con soporte de `media` para imágenes y vídeo.

## Capacidades

- Decisión multimodal: recibe capturas de pantalla, fotos, vídeo o texto y devuelve probabilidades calibradas por opción en un único forward pass.
- Preguntas tipadas: soporta `noul` (probabilidad de sí), `choice` (distribución sobre opciones con criterios), `score` (nivel esperado en escala ordinal).
- Agentes GUI: diseñado específicamente para decidir la siguiente acción de un agente sobre una interfaz (clic, escritura, scroll, parada).
- Procesamiento de vídeo: la API de Flide incluye un campo `media` que admite vídeo además de imagen.
- Calibración de probabilidades: las salidas son probabilidades, no texto, lo que permite umbrales y políticas de decisión.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible (el modelo no genera llamadas, sino distribuciones sobre opciones predefinidas).
- Modo thinking: no disponible; el modelo es explícitamente "System One", sin razonamiento multi-paso.

## Casos de uso

- Agentes de automatización de interfaz gráfica: dado un screenshot y el estado de la tarea, el modelo devuelve la probabilidad de cada acción posible (clic, escribir, scroll, parar), lo que permite al agente elegir la acción con mayor probabilidad. Es adecuado por su entrenamiento específico en ejecuciones reales de agentes.
- Verificación de finalización de tareas: con la pregunta tipada `noul` ("¿se ha completado la tarea?"), el modelo estima la probabilidad de que un objetivo se haya cumplido, útil como comprobador en pipelines de agentes.
- Enrutamiento y triaje: usar preguntas `choice` para clasificar una entrada (imagen, vídeo o texto) entre un conjunto cerrado de categorías con probabilidades calibradas, integrable en sistemas de atención al cliente o moderación.
- Seguimiento de progreso en tareas largas: con preguntas `score` sobre una escala ordinal ("no iniciado", "a medias", "casi hecho", "hecho"), el modelo estima el avance de un proceso, útil para monitorización de agentes.
- Decisión rápida en robótica o visión embebida: al ser un modelo de 4,5B con una sola pasada, puede desplegarse en entornos con requisitos de latencia estrictos para decidir entre opciones discretas a partir de imagen o vídeo.
- Evaluación automática de trayectorias de agentes: dado un vídeo o una secuencia de capturas, el modelo puede puntuar la calidad o el progreso de una ejecución, sirviendo como juez ligero en pipelines de evaluación.
- Filtrado previo en sistemas RAG o de recomendación: usar `choice` para seleccionar entre candidatos con probabilidades calibradas antes de invocar un modelo generativo mayor.

## Benchmarks y rendimiento

La model card reporta resultados en el Decision Index 0.3 (parte pública: 37 benchmarks, 140.178 peticiones), ejecutados y puntuados con el kit del propio board.

| Modelo | Parámetros | Decision Index (parte pública) |
|---|---|---|
| OneJev1.6-4B | 4,5B | 62,01 |
| Perplexity Decider Flash v1.2 | 4B | 60,06 |
| CoCo-Decision-4B 2.3.0 | 4B | 55,38 |
| vLLM-SR d3-mini | 4B | 54,90 |
| RSI-Jev v6.1 VL | 4B | 50,98 |
| OneJev1.5-4B (versión anterior) | 4B | 54,89 |

Según la model card, OneJev1.6-4B supera a 42 de los 57 modelos de 25B-36B parámetros del board, y tiene la mejor puntuación en cuatro de las cinco áreas entre los cinco modelos comparados, y la segunda mejor en Comprensión del Lenguaje. También se menciona una comparativa frente a Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking en un test set propio de OneJev, pero los valores numéricos de esa tabla no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,54B parámetros, en fp16 se requieren aproximadamente 9,1 GB de pesos, más memoria para activaciones y el codificador visual; en cuantizaciones de 8 bits o 4 bits el requisito bajaría sustancialmente, aunque el modelo no documenta cuantizaciones oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una GPU consumer de 16-24 GB (RTX 4090, RTX 4080) debería poder alojar el modelo en fp16; para producción se recomendarían A100 o H100 por throughput.
- ¿Cabe en GPU consumer? Probablemente sí en fp16 en GPUs de 16 GB o más, aunque no está confirmado oficialmente.
- Opciones de despliegue: Flide (`flide serve --model OmniJev/OneJev1.6-4B`), que expone la API System One de TypeSafe con endpoint `/v1/systemone`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El diseño de una sola pasada sugiere baja latencia frente a modelos de razonamiento multi-paso, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index (parte pública) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.6-4B | 4,5B | no disponible | 62,01 | Apache 2.0 | Hugging Face, GitHub |
| Perplexity Decider Flash v1.2 | 4B | no disponible | 60,06 | no disponible | no disponible |
| CoCo-Decision-4B 2.3.0 | 4B | no disponible | 55,38 | no disponible | no disponible |
| vLLM-SR d3-mini | 4B | no disponible | 54,90 | no disponible | no disponible |
| RSI-Jev v6.1 VL | 4B | no disponible | 50,98 | no disponible | no disponible |

Los cuatro modelos comparables son, según la model card, los de mayor puntuación en el rango de 3B a 6B parámetros del board. No se dispone de información sobre licencia, contexto ni disponibilidad de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: está diseñado exclusivamente para devolver probabilidades sobre preguntas tipadas. No es adecuado para tareas generativas o conversacionales.
- Es un modelo "System One": no realiza razonamiento multi-paso ni cadenas de pensamiento; para tareas que requieran planificación compleja debe combinarse con un modelo "System Two".
- Riesgo de alucinación: al emitir probabilidades calibradas, una calibración deficiente en dominios fuera de distribución puede llevar a decisiones erróneas con alta confianza. No se documentan estudios de calibración fuera del Decision Index.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: no se especifican los idiomas soportados; el entrenamiento se describe sobre datos de agentes y datasets públicos sin desglose lingüístico.
- Longitud de contexto: no disponible, lo que dificulta planificar su uso en tareas con estados muy largos o vídeos extensos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de la librería Flide.
- Dependencia de la librería Flide: el quick start usa `flide serve` y el endpoint `/v1/systemone`; no se documentan alternativas de servido estándar (vLLM, TGI, llama.cpp), lo que puede limitar la integración en infraestructuras existentes.
- Los benchmarks reportados son de la parte pública del Decision Index y con el kit del propio board; no se dispone de resultados independientes.

## Enlaces

- Hugging Face: https://huggingface.co/OmniJev/OneJev1.6-4B
- GitHub: https://github.com/OmniJev/OneJev
- Web oficial: https://omnijev.github.io/OneJev/
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Repositorio Flide: https://github.com/OmniJev/Flide
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
