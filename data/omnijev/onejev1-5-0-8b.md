# OmniJev/OneJev1.5-0.8B

## Resumen

OneJev1.5-0.8B es un modelo multimodal de decisión de "Sistema Uno" desarrollado por el equipo OmniJev. No es un modelo generativo al uso: recibe un estado (una captura de pantalla, una foto, un vídeo o texto plano) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está diseñado para que agentes y sistemas automatizados evalúen alternativas de acción sin necesidad de generar texto libre.

Técnicamente es un fine-tune completo del modelo base Qwen/Qwen3.5-0.8B (arquitectura qwen3_5, transformer multimodal image-text-to-text) con 1.107.265.600 parámetros reales según los pesos safetensors. Se ha entrenado sobre aproximadamente 320.000 preguntas extraídas de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión.

Su relevancia radica en que ocupa un nicho poco poblado: modelos pequeños (por debajo de 1.500 millones de parámetros) capaces de emitir decisiones calibradas y multimodales para agentes GUI, con licencia Apache 2.0 y un ecosistema de despliegue propio (la librería flide). Según el autor, encabeza la parte pública del Decision Index 0.3 en su clase de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), image-text-to-text |
| Parametros totales | 1.107.265.600 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 2,2 GB) |

## Arquitectura y entrenamiento

OneJev1.5-0.8B parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text, y se ha sometido a un fine-tune completo (no se mencionan adaptadores LoRA ni destilación). El modelo incorpora un campo `media` para imágenes y vídeo, de modo que el estado de entrada puede combinar texto y contenido visual. La salida no es texto generado sino un conjunto de distribuciones de probabilidad sobre preguntas tipadas: `noul` (probabilidad de sí para una condición), `choice` (una probabilidad por opción) y `score` (nivel esperado sobre una escala de criterios).

El entrenamiento se realizó sobre aproximadamente 320.000 preguntas procedentes de ejecuciones reales de agentes, vídeos, imágenes y los splits de entrenamiento de conjuntos de datos públicos de decisión. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esa información figura como no disponible. La innovación principal es el enfoque de "Sistema Uno": una sola pasada hacia delante produce decisiones calibradas en lugar de una decodificación autoregresiva, lo que reduce la latencia y evita la deriva típica de la generación libre en tareas de decisión.

## Capacidades

- Decisión multimodal calibrada: devuelve probabilidades para opciones a partir de capturas de pantalla, fotos, vídeo o texto.
- Preguntas tipadas: soporta preguntas de tipo `noul` (sí/no), `choice` (elección entre criterios) y `score` (nivel esperado en una escala).
- Agentes GUI: pensado para decidir la siguiente acción de un agente sobre una interfaz (clic, escritura, scroll, parada).
- Procesamiento de vídeo e imagen además de texto.
- Salida en un único forward pass, sin generación autoregresiva de texto.
- Calibración de probabilidades como objetivo explícito del entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Agentes de automatización GUI: dado un estado de pantalla y una tarea ("pagar la factura de ACME"), el modelo devuelve la probabilidad de que la tarea esté completada y la distribución sobre la siguiente acción (clic, escritura, scroll, parada). Es adecuado porque emite decisiones calibradas en una sola pasada sobre la captura.
- Verificación de progreso en pipelines de agentes: la pregunta de tipo `score` permite estimar "cuánto falta" para completar una tarea, útil para decidir si continuar, reintentar o escalar a un humano.
- Enrutamiento de decisiones en sistemas multiagente: con preguntas de tipo `choice` y criterios definidos por el desarrollador, el modelo puede actuar como árbitro que asigna la siguiente subtarea o herramienta.
- Control de calidad sobre vídeo: al aceptar vídeo como estado, puede evaluar si una secuencia de acciones grabada cumple una condición (por ejemplo, si un flujo de interfaz se completó correctamente).
- Filtrado y triaje de imágenes o capturas: la pregunta `noul` permite obtener la probabilidad de una condición visual concreta ("¿aparece un error en pantalla?") sin generar texto.
- Evaluación automática de trayectorias de agentes: al devolver probabilidades por opción, se puede comparar la acción tomada por un agente con la distribución del modelo para detectar desviaciones.
- Sustituto ligero de modelos mayores en tareas de decisión: con 0,8B de parámetros y licencia Apache 2.0, puede desplegarse en entornos con recursos limitados donde un modelo de 9B o 28B no es viable.

## Benchmarks y rendimiento

La model card reporta resultados en la parte pública del Decision Index 0.3 (37 benchmarks, 140.178 peticiones, ejecutado y puntuado con el kit del propio tablero). Los datos disponibles son los siguientes:

| Modelo | Parametros | Puntuacion Decision Index (parte publica) |
|---|---|---|
| OneJev1.5-0.8B | 0,8B (0,9B segun la tabla) | 42,71 |
| Crivo-150M | 150M | 36,4 |
| EXAONE-4.0 1.2B | 1,2B | 30,7 |
| jiwo 0.8B v2 | 0,8B | 29,4 |
| DecisionTune 1.0 | no disponible | 28,9 |
| Sieve 9B | 9B | 41,9 |
| Jev-Omni | no disponible | 41,0 |
| djev | no disponible | 40,9 |
| Winnow-E4B | E4B | 40,9 |
| Bespoke Nimble 9B v2 | 9B | 39,9 |
| Solomon v1.1 | 8B | 38,1 |

Según el autor, OneJev1.5-0.8B es el mejor modelo de hasta 1,5B parámetros del tablero y lidera su clase en las cinco áreas evaluadas, además de superar a 47 modelos mayores (de 4B a 28B). Las puntuaciones de los demás modelos corresponden a la parte pública del tablero a 12 de octubre de 2026. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,1B parámetros y pesos safetensors de aproximadamente 2,2 GB, la inferencia en precisión nativa requeriría del orden de 2,5-3 GB de VRAM, y menos con cuantización (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? Por tamaño, es probable que quepa en GPUs de consumo con 6-8 GB o más, pero el autor no lo confirma.
- Opciones de despliegue: el autor documenta `flide serve --model OmniJev/OneJev1.5-0.8B` (librería flide, instalable con `uv pip install flide torchvision`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index (parte publica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.5-0.8B | 1,1B | no disponible | 42,71 | Apache 2.0 | Hugging Face, GitHub, web |
| Crivo-150M | 150M | no disponible | 36,4 | no disponible | no disponible |
| EXAONE-4.0 1.2B | 1,2B | no disponible | 30,7 | no disponible | no disponible |
| Sieve 9B | 9B | no disponible | 41,9 | no disponible | no disponible |
| Solomon v1.1 | 8B | no disponible | 38,1 | no disponible | no disponible |

La comparativa se limita a las puntuaciones del Decision Index reportadas en la model card; no hay información sobre contexto, licencia ni disponibilidad de los modelos alternativos en la información proporcionada. Frente a modelos de decisión de mayor tamaño como Sieve 9B o Solomon v1.1, OneJev1.5-0.8B obtiene puntuaciones superiores con una décima parte de parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto libre, pero sus probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; la model card no cuantifica este riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican; el autor no detalla el rendimiento fuera del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B y de las dependencias (flide, torchvision).
- Dependencia de ecosistema: el despliegue documentado depende de la librería flide y de la API System One de TypeSafe; no se documentan alternativas estándar como vLLM o llama.cpp.
- Resultados de benchmarks: las puntuaciones del Decision Index proceden del kit del propio tablero y de la parte pública; no hay resultados en benchmarks estándar independientes.
- Madurez: el modelo es reciente (creado en octubre de 2026) y cuenta con 394 descargas y 1 like en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OmniJev/OneJev1.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GitHub del proyecto: https://github.com/OmniJev/OneJev
- GitHub de Flide: https://github.com/OmniJev/Flide
- Paper de Flide: https://arxiv.org/abs/2610.42148
- Web oficial: https://omnijev.github.io/OneJev/
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/OmniJev
