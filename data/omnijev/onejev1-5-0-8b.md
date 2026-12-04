# OmniJev/OneJev1.5-0.8B

## Resumen

OneJev1.5-0.8B es un modelo multimodal de decisión de tipo "System One" desarrollado por el equipo OmniJev. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe una captura de pantalla, una fotografía, un vídeo o texto plano junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está construido como un fine-tune completo de Qwen/Qwen3.5-0.8B.

El modelo se entrena sobre aproximadamente 320.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. Su relevancia radica en que aborda una tarea distinta a la generación de lenguaje: la evaluación rápida y calibrada de estados y opciones, algo directamente útil para agentes GUI, robótica de bajo nivel y sistemas de enrutamiento.

Con 1.107.265.600 parámetros reales (etiquetado comercialmente como 0.8B) y un repositorio de 2,2 GB, se posiciona como la opción de menor tamaño de su familia y compite en la Decision Index 0.3 con modelos de hasta 28B parámetros. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-0.8B, fine-tune completo) |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 1,1B parámetros reales, y se somete a un fine-tune completo (no LoRA ni adaptadores) sobre un corpus de unas 320.000 preguntas. Estas preguntas proceden de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión, lo que orienta el modelo hacia la evaluación de estados y opciones en lugar de la generación de texto.

La innovación principal es la formulación de la tarea: en lugar de generar una respuesta, el modelo recibe un "estado" (por ejemplo, una tarea y una pantalla) y un conjunto de preguntas tipadas (`noul` para probabilidad binaria sí/no, `choice` para distribución sobre opciones, `score` para nivel esperado) y devuelve probabilidades calibradas en un solo paso. El servicio se expone mediante Flide, que implementa la API System One de TypeSafe añadiendo un campo `media` para imágenes y vídeo. No se especifican en la información disponible detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Evaluación multimodal de estados: acepta capturas de pantalla, fotografías, vídeo y texto plano como entrada.
- Preguntas tipadas: soporta preguntas binarias (`noul`), de elección múltiple (`choice`) y de puntuación ordinal (`score`), devolviendo probabilidades calibradas.
- Decisión en un único forward pass: no requiere decodificación autoregresiva larga, lo que reduce latencia.
- Agente GUI: diseñado para decidir la siguiente acción sobre una pantalla (clic, escribir, desplazar, detener).
- Evaluación de progreso de tareas: estima el grado de avance mediante niveles ordinales.
- Procesamiento de vídeo: admite entradas de vídeo además de imagen fija.
- Integración vía API: compatible con el endpoint `/v1/systemone` de Flide y con `endpoints_compatible`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling genéricos: no disponibles como capacidad declarada; la interfaz es la API System One.

## Casos de uso

- Agentes GUI automatizados: el modelo recibe una captura de pantalla y la tarea actual y devuelve la probabilidad de cada acción posible (clic, escribir, desplazar, detener), lo que permite a un agente de navegación elegir el siguiente paso con incertidumbre cuantificada.
- Verificación de finalización de tareas: mediante preguntas `noul` del tipo "¿se ha pagado la factura?", el modelo estima si un objetivo se ha cumplido, útil para orquestadores que necesitan confirmar el éxito de un flujo.
- Enrutamiento y triaje: con preguntas `choice` sobre categorías, puede clasificar tickets, correos o estados de un proceso en una sola pasada, aprovechando su calibración para umbrales de confianza.
- Supervisión de vídeo: al aceptar entradas de vídeo, puede evaluar el progreso de una tarea física o de una secuencia de acciones y emitir puntuaciones ordinales.
- Robótica y control de bajo nivel: la formulación como probabilidad calibrada permite integrarlo en políticas que necesitan distribuciones sobre opciones discretas sin generar texto.
- Evaluación de calidad en pipelines de datos: puede puntuar imágenes o estados según criterios ordinales (`score`), sirviendo como filtro automático en procesos de curación.
- Asistentes de accesibilidad: dado un estado de pantalla y preguntas sobre el contenido, devuelve probabilidades que alimentan interfaces de ayuda contextual.

## Benchmarks y rendimiento

La model card reporta resultados en la parte pública de Decision Index 0.3 (37 benchmarks, 140.178 peticiones), con una puntuación global de 42,71. No se detallan en la información proporcionada los resultados por benchmark individual (MMLU, HumanEval, GSM8K u otros), por lo que no se presentan cifras adicionales.

| Modelo | Parametros | Decision Index 0.3 (parte publica) |
|---|---|---|
| OneJev1.5-0.8B | ~0,9B (1,1B reales) | 42,71 |
| Crivo-150M | 150M | 36,4 |
| EXAONE-4.0 1.2B | 1,2B | 30,7 |
| jiwo 0.8B v2 | 0,8B | 29,4 |
| DecisionTune 1.0 | no disponible | 28,9 |

Según la model card, supera también a 47 modelos mayores del tablero, entre ellos Sieve 9B (41,9), Jev-Omni (41,0), djev (40,9), Winnow-E4B (40,9), Bespoke Nimble 9B v2 (39,9) y Solomon v1.1 (38,1). Estas cifras corresponden a las puntuaciones públicas del tablero a 12 de octubre de 2026 y no han sido verificadas de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,1B parámetros en fp16 se estiman alrededor de 2,2 GB de pesos, más overhead de activaciones y del codificador visual.
- GPU recomendadas: no especificadas en la información proporcionada.
- Compatibilidad con GPU de consumo: probable por tamaño (una RTX 4090 o incluso GPUs con 8 GB deberían albergarlo en fp16), aunque no se confirma en la documentación disponible.
- Opciones de despliegue: Flide (`flide serve --model OmniJev/OneJev1.5-0.8B`), que expone la API System One; compatible con `transformers` y con `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la arquitectura de un solo forward pass sugiere baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.5-0.8B | ~1,1B | no disponible | 42,71 | Apache 2.0 | Hugging Face |
| Crivo-150M | 150M | no disponible | 36,4 | no disponible | no disponible |
| EXAONE-4.0 1.2B | 1,2B | no disponible | 30,7 | no disponible | no disponible |
| jiwo 0.8B v2 | 0,8B | no disponible | 29,4 | no disponible | no disponible |

La comparativa se limita a la categoría de modelos de decisión evaluados en la misma Decision Index 0.3; no se dispone de datos de contexto, licencia ni disponibilidad de los competidores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; su salida son probabilidades sobre opciones predefinidas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con ejecuciones reales de agentes, puede heredar sesgos de esos datos.
- Riesgo de alucinación: menor en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican, lo que impide garantizar su comportamiento en textos largos o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B y de los conjuntos de datos de decisión utilizados.
- Dependencia de Flide: el flujo de despliegue documentado requiere el servidor Flide, lo que añade una dependencia de infraestructura.
- Benchmarks no verificados: las puntuaciones de la Decision Index son las reportadas por el autor y no se han contrastado de forma independiente en la información disponible.
- Madurez: modelo reciente (octubre de 2026) con pocas descargas (347) y un solo "like", lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev1.5-0.8B
- Organización OmniJev: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web del proyecto: https://omnijev.github.io/OneJev/
- Repositorio Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
