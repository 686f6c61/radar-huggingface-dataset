# Valen-Team/Valen-Decision-1.5-4B-GGUF

## Resumen

Valen-Decision-1.5-4B es un modelo de decisión multimodal desarrollado por Valen-Team, derivado de Qwen/Qwen3.5-4B y orientado a clasificación y toma de decisiones estructuradas sobre texto e imágenes. A diferencia de un LLM generativo convencional, el modelo devuelve probabilidades para preguntas de tipo `choice`, `score`, `noul` (predicado booleano) y `bbox` (detección de cajas delimitadoras), todo en un único pase de forward. El repositorio publicado es la conversión a GGUF del modelo nativo Valen-Decision-1.5-4B, pensada para su uso con el runtime propio de Valen sobre llama.cpp (versión 0.2.0).

Con 4.213.777.709 parámetros y licencia Apache 2.0, el modelo está pensado para flujos de automatización donde se necesita una salida tipada y probabilística en lugar de texto libre: enrutado de tickets, cribado de imágenes de producto, etiquetado de vídeo y control de calidad. Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en CPU a los pipelines de clasificación basados en LLM generativos, con soporte oficial de cuantización Q8_0 y F32 y una API HTTP compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B con atención bidireccional por bloques y cabeza de grounding bbox |
| Parametros totales | 4.213.777.709 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | Q8_0 y F32 (texto); F32 para el fichero de visión (`vision-native-limits-F32.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime Valen 0.2.0 sobre llama.cpp); pesos nativos disponibles en el repo Valen-Decision-1.5-4B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y añade dos modificaciones clave descritas en la model card: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding bbox. Gracias a ello, un único forward pass devuelve simultáneamente probabilidades para preguntas de predicado, elección y puntuación, así como una caja delimitadora para cada pregunta de tipo bbox. El pipeline declarado en el Hub es `image-text-to-text`, con salida tipada estructurada y estado compartido (`shared-state`), lo que permite evaluar varias preguntas sobre el mismo estado de entrada.

El repositorio GGUF está preparado para el runtime Valen 0.2.0, que expone los endpoints `/v1/systemone` y `/v1/decisions`. La model card indica que los datos de entrenamiento de Valen-Decision-1.5 no son públicos, y no se detallan el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Existe una publicación asociada en arXiv (2612.19976) que probablemente documenta el método, pero su contenido no está incluido en la información proporcionada. El código de entrenamiento sí está publicado en el repositorio GitHub de Valen-Team.

## Capacidades

- Clasificación de texto mediante preguntas de tipo `choice` con probabilidades por candidato.
- Puntuación (`score`) de mensajes o contenidos según criterios definidos.
- Predicados booleanos (`noul`) para verificar condiciones sobre texto o imagen.
- Detección de cajas delimitadoras (`bbox`) con cabeza de grounding dedicada.
- Entrada multimodal imagen-texto: el fichero de visión `vision-native-limits-F32.gguf` habilita peticiones con imagen y bbox.
- Salida estructurada y tipada en un solo pase, sin generación autoregresiva de texto libre.
- Evaluación de múltiples preguntas sobre un mismo estado compartido en una única petición.
- API HTTP compatible con endpoints (`/v1/systemone`, `/v1/decisions`).
- Soporte de despliegue en CPU x86-64 con el runtime oficial; no se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el mensaje del cliente y devuelve probabilidades para categorías de `choice` (por ejemplo, facturación, incidencias técnicas, reclamaciones), lo que permite dirigir cada ticket al equipo adecuado con un umbral de confianza configurable.
- Cribado de imágenes de producto: con el fichero de visión, se formulan preguntas booleanas (`noul`) y `score` sobre si la imagen cumple requisitos (fondo blanco, producto centrado, resolución mínima) antes de publicarla en un catálogo.
- Etiquetado de vídeo: aplicando el modelo por fotogramas o segmentos, se identifican acciones y se generan cajas delimitadoras (`bbox`) para anotar objetos o eventos en pipelines de vídeo.
- Análisis de sentimiento en reseñas: una pregunta `choice` con criterios positivo/negativo devuelve probabilidades calibradas, útil para monitorización de opiniones a escala.
- Control de calidad documental: preguntas `noul` para verificar la presencia de campos obligatorios o firmas en documentos escaneados antes de su archivado.
- Filtrado previo en pipelines de moderación: clasificación rápida de contenido textual o visual con umbral de probabilidad, dejando los casos dudosos para revisión humana.
- Automatización de encuestas y formularios: evaluación de respuestas abiertas con preguntas `score` para asignar puntuaciones numéricas de forma consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye una comparación de fidelidad entre el runtime GGUF 0.2.0 y el modelo nativo en FP32 sobre seis peticiones (texto, imagen y cuatro bbox), con recuentos de tokens idénticos:

| Fichero | Diferencia máxima de probabilidad | Diferencia máxima de caja | Diferencia máxima de confianza bbox |
|---|---:|---:|---:|
| F32 | 0,00068 | 0,0303 | 0,0261 |
| Q8_0 | 0,01868 | 0,0296 | 0,0254 |

El umbral de aceptación del release es una diferencia de probabilidad de como máximo 0,08, que ambas cuantizaciones cumplen ampliamente.

## Requisitos de hardware

- VRAM/RAM para inferencia en Q8_0: aproximadamente 4,20 GiB para el fichero de texto; añadir 1,24 GiB si se usa el fichero de visión.
- VRAM/RAM para F32: 15,71 GiB para el fichero de texto más 1,24 GiB de visión.
- El runtime oficial documentado es CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2), por lo que el modelo puede ejecutarse sin GPU.
- Cabe en GPU de consumo: con Q8_0 (≈4,2 GiB) entra en tarjetas de 8 GB o más, como RTX 3060, RTX 4060 o RTX 4090; el despliegue oficial mostrado es en CPU.
- Opciones de despliegue: runtime Valen GGUF 0.2.0 (`serve` con `--mmproj` para visión), API HTTP en `/v1/systemone` y `/v1/decisions`; también existen pesos nativos para `transformers` con `model.predict`.
- Latencia y throughput: no disponibles en la información proporcionada; el ejemplo de despliegue usa `-t 4 --parallel 1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-4B | 4,21B | no disponible | Decisión multimodal con salida tipada y bbox | Apache 2.0 | GGUF y pesos nativos en HF |
| Valen-Decision-1.5-2B | no disponible | no disponible | Igual que el 4B, menor tamaño | Apache 2.0 (según repo) | HF |
| Valen-Decision-1.5-0.8B | no disponible | no disponible | Igual que el 4B, menor tamaño | Apache 2.0 (según repo) | HF |
| Qwen3.5-4B (base) | ≈4B | no disponible | LLM generativo multimodal | según Qwen | HF |

La comparativa con modelos de clasificación de la competencia no está disponible en la información proporcionada. La familia Valen-Decision-1.5 se ofrece en cinco tamaños (0.8B, 2B, 4B, 9B y un tamaño adicional no detallado en el extracto), lo que permite escalar según presupuesto de cómputo.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos y cobertura idiomática; los idiomas soportados no están declarados.
- El modelo devuelve probabilidades, no texto generado: no es adecuado para tareas generativas como redacción o resumen.
- El runtime GGUF documentado es específico de Valen (versión 0.2.0) y no se garantiza compatibilidad con llama.cpp estándar, vLLM u Ollama.
- La cuantización Q8_0 introduce diferencias de hasta 0,01868 en probabilidad y 0,0296 en coordenadas de caja frente a FP32; para aplicaciones sensibles a la precisión de bbox conviene usar F32.
- La longitud de contexto no está documentada; el ejemplo usa 4096 tokens y recomienda aumentar `-c`, `-b` y `-ub` conjuntamente para peticiones mayores.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea cuando las preguntas o criterios están mal definidos; se recomienda fijar umbrales de confianza y políticas de incertidumbre.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar antes de producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-GGUF
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Paper: https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- Repositorio de código y entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guía GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
