# TrieDecision/TrieDecision-4B

## Resumen

TrieDecision-4B es un modelo multimodal de decisión probabilística de vocabulario abierto desarrollado por TrieDecision, construido mediante ajuste fino sobre Qwen/Qwen3.5-4B. A diferencia de los modelos generativos convencionales, no produce texto libre: recibe un estado multimodal compartido (texto y, opcionalmente, imágenes), una o varias preguntas tipadas (`choice`, `noul`, `score`, `multilabel`) y candidatos en lenguaje natural, y devuelve probabilidades calibradas en una única pasada hacia delante.

Su relevancia radica en que elimina la generación autorregresiva y los libros de códigos fijos de símbolos de respuesta, lo que permite evaluar múltiples preguntas y candidatos de forma conjunta y consistente. La arquitectura se describe como jerárquicamente desacoplada (contexto compartido en L1, preguntas aisladas en L2, candidatos aislados en L3, interacción simétrica de conjuntos y cabeza de puntuación compartida). El modelo tiene 4.539.265.536 parámetros y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal jerárquicamente desacoplada (L1 contexto compartido, L2 preguntas aisladas, L3 candidatos aislados, interacción simétrica de conjuntos, cabeza de puntuación compartida) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TrieDecision-4B se basa en Qwen/Qwen3.5-4B y adopta una arquitectura jerárquicamente desacoplada para decisiones multimodales de conjunto abierto. El flujo procesa un contexto compartido (texto e imágenes opcionales) en un primer nivel, aísla cada pregunta tipada en un segundo nivel y cada candidato en un tercer nivel, aplica una interacción simétrica de conjuntos y culmina en una cabeza de puntuación compartida que emite probabilidades. Este diseño evita la generación autorregresiva y los libros de códigos fijos de símbolos de respuesta, y permite evaluar todas las preguntas y candidatos en una sola pasada hacia delante.

El modelo se presenta como ajuste fino del base Qwen3.5-4B, pero la model card disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. La información de entrenamiento debe considerarse no disponible.

## Capacidades

- Decisión probabilística multimodal de vocabulario abierto sobre texto e imágenes.
- Evaluación conjunta de múltiples preguntas en una sola pasada hacia delante.
- Modos de decisión tipados: `choice` (elección entre candidatos), `noul` (sí/no con candidato único), `score` (puntuación) y `multilabel`.
- Candidatos definidos en lenguaje natural arbitrario, sin libros de códigos fijos.
- Salida de probabilidades calibradas en lugar de texto generado.
- Estabilidad frente a preguntas distractoras: 0,00 % de cambios top-1 al añadir cuatro preguntas no relacionadas en el conjunto Typed Decisions.
- Procesamiento de contexto compartido con imágenes opcionales (pipeline image-text-to-text).
- Soporte conversacional según las etiquetas del repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el texto del ticket como contexto compartido y evalúa en una sola pasada preguntas como "¿qué equipo debe gestionarlo?" (`choice`), "¿el cliente pide un reembolso?" (`noul`) y "¿qué prioridad tiene?" (`score`). El ejemplo de la model card ilustra exactamente este flujo con candidatos de billing, delivery y account.
- Moderación y clasificación de contenido multimodal: dado un texto y una imagen, se pueden evaluar simultáneamente múltiples etiquetas de política (`multilabel`) con candidatos en lenguaje natural, obteniendo probabilidades calibradas para umbrales ajustables.
- Triaje de solicitudes en pipelines de soporte: al evaluar varias preguntas tipadas sobre el mismo contexto, se reduce la latencia frente a múltiples llamadas generativas y se mantiene consistencia entre decisiones relacionadas.
- Puntuación de relevancia en recuperación de información: el modo `score` permite asignar puntuaciones calibradas a candidatos textuales o multimodales sin generar texto libre.
- Evaluación de calidad y seguridad en producción: con 0,00 % de flip top-1 ante preguntas distractoras en Typed Decisions, el modelo es adecuado para entornos donde la estabilidad de la decisión frente a cambios en el conjunto de preguntas es crítica.
- Sistemas de decisión con vocabulario abierto: al aceptar candidatos en lenguaje natural sin libros de códigos fijos, se pueden añadir nuevas categorías sin reentrenar ni recompilar el modelo.
- Verificación multimodal de solicitudes: combinando imagen y texto (por ejemplo, comprobantes de pago o capturas) con preguntas `noul` para confirmar condiciones antes de escalar a un humano.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre doce benchmarks de decisión textual y multimodal. `+4D Flip (%)` mide el porcentaje de cambios en la decisión top-1 al añadir cuatro preguntas distractoras no relacionadas en Typed Decisions. `N/S` indica suites no soportadas; `†` indica APIs cerradas alojadas; `‡` indica evaluación text-only con prefix-sharing.

| Modelo | JevB | Typed | DecB | ProcT | ZhDec | JevAlt | VDB-I | DI-T | DI-V | Tool | AG | WildJB | Avg. ↑ | +4D Flip (%) ↓ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen3.5-9B | 78.35 | 62.35 | 66.83 | 55.47 | 87.79 | 76.88 | 55.00 | 34.64 | 31.01 | 88.71 | 87.68 | 90.23 | 67.91 | 28.40 |
| OpenAI Decisions† | 90.04 | 70.60 | 74.72 | 73.90 | 87.58 | 88.17 | 77.47 | 72.63 | 70.06 | 85.81 | 87.25 | 89.05 | 80.61 | 5.80 |
| Jev-1.14.0† | 88.74 | 74.90 | 73.57 | 82.26 | 89.72 | 90.61 | 85.59 | 80.29 | 79.40 | 90.97 | 89.42 | 96.38 | 85.15 | 2.40 |
| Intern-Decision-4B | 86.58 | 80.50 | 60.53 | 60.98 | 91.65 | 88.97 | 77.94 | 36.13 | 69.95 | 96.64 | 90.79 | 89.79 | 77.54 | 8.60 |
| Clef-Flash-9B | 82.68 | 70.20 | 78.47 | 67.94 | 90.79 | 90.11 | 82.24 | 78.65 | 73.82 | 81.61 | 90.33 | 85.25 | 81.01 | 8.60 |
| Valen-Decision-1.5-4B | 83.12 | 76.70 | 83.33 | 95.57 | 92.72 | 93.64 | 86.76 | 82.78 | 80.80 | 89.68 | 90.08 | 76.24 | 85.95 | 13.40 |
| AnyJev-Tacit-4B | 70.56 | 63.25 | 47.82 | 56.37 | 86.30 | 77.66 | N/S | 65.60 | N/S | 84.19 | 88.58 | 30.45 | 67.08 | 1.20 |
| Vjev-4B | 60.61 | 57.70 | 54.25 | 56.50 | 79.87 | 75.49 | 74.24 | 59.81 | 63.14 | 87.42 | 88.87 | 83.48 | 70.11 | 0.00 |
| Visual-Jev-4B | N/S | N/S | N/S | N/S | N/S | N/S | 77.94 | N/S | 66.21 | N/S | N/S | N/S | 72.07 | 0.60‡ |
| Kev-4B | 74.03 | 66.20 | 74.66 | 63.13 | 87.15 | 86.47 | N/S | 67.25 | N/S | 87.74 | 89.57 | 93.71 | 78.99 | 0.00 |
| JevK5-4B | 88.74 | 62.85 | 76.06 | 61.51 | 87.37 | 86.97 | N/S | 71.72 | N/S | 79.68 | 89.01 | 92.85 | 79.68 | 0.00 |
| H2O-Lightning-4B | 87.45 | 71.50 | 77.42 | 84.23 | 90.58 | 88.56 | 82.06 | 81.98 | 76.31 | 95.16 | 89.62 | 94.84 | 84.98 | 0.00 |
| LightDecision-1-4B | 88.31 | 67.80 | 74.49 | 66.04 | 86.51 | 87.50 | 82.88 | 72.73 | 73.88 | 88.71 | 89.39 | 85.29 | 80.29 | 0.40 |
| **TrieDecision** | 80.22 | 75.95 | 76.41 | 98.32 | 86.10 | 92.59 | 85.24 | 75.65 | 69.98 | 94.86 | 90.56 | 97.02 | 85.24 | 0.00 |

TrieDecision-4B obtiene el segundo mejor promedio (85,24), solo por detrás de Valen-Decision-1.5-4B (85,95), y es el único modelo de 4B con 0,00 % de flip top-1 en Typed Decisions junto con Vjev-4B, Kev-4B, JevK5-4B y H2O-Lightning-4B. Destaca en ProcT (98,32, el mejor de la tabla), WildJB (97,02, el mejor) y JevAlt (92,59, el segundo mejor tras Valen-Decision-1.5-4B). Sus puntos más débiles son JevB (80,22) y ZhDec (86,10).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,1 GB de pesos (tamaño del repo), más overhead de activaciones y contexto; se recomienda al menos 16-24 GB de VRAM para bfloat16 con margen.
- No se especifican cuantizaciones soportadas en la información disponible; no se confirma soporte de GGUF ni de formatos de 4/8 bits.
- GPU recomendadas: no disponible de forma explícita; el quickstart indica CUDA con soporte de `bfloat16`, por lo que se requiere una GPU NVIDIA con esa capacidad (Ampere o superior, por ejemplo RTX 3090/4090, A100, H100).
- Encaje en GPU de consumo: previsiblemente sí en GPUs con 16-24 GB de VRAM en bfloat16, pero no está confirmado en la documentación disponible.
- Opciones de despliegue: el repositorio oficial proporciona un paquete Python `triedecision` con `TrieDecisionEngine` y extra `[fast]`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. (12 benchmarks) | +4D Flip (%) | Licencia | Disponibilidad |
| :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| TrieDecision-4B | 4,54 B | no disponible | 85,24 | 0,00 | Apache 2.0 | Pesos abiertos en HF |
| Valen-Decision-1.5-4B | ~4 B | no disponible | 85,95 | 13,40 | no disponible | no disponible |
| Intern-Decision-4B | ~4 B | no disponible | 77,54 | 8,60 | no disponible | no disponible |
| LightDecision-1-4B | ~4 B | no disponible | 80,29 | 0,40 | no disponible | no disponible |
| Jev-1.14.0 | no disponible | no disponible | 85,15 | 2,40 | API cerrada | Solo API |

Frente a Valen-Decision-1.5-4B, TrieDecision-4B pierde 0,71 puntos de promedio pero mejora drásticamente la estabilidad (0,00 % frente a 13,40 % de flip). Frente a Intern-Decision-4B y LightDecision-1-4B, gana en promedio y mantiene 0,00 % de flip. Frente a Jev-1.14.0, que es una API cerrada, queda ligeramente por encima en promedio y con la misma estabilidad, además de ofrecer pesos abiertos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto libre, sino probabilidades sobre candidatos; el riesgo se traslada a una calibración deficiente o a candidatos mal formulados, pero no se aportan datos de calibración más allá de los benchmarks.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están declarados. En ZhDec obtiene 86,10, por debajo de varios competidores (Valen-Decision-1.5-4B 92,72, Intern-Decision-4B 91,65), lo que sugiere menor rendimiento en decisiones en chino.
- Rendimiento desigual por tarea: en JevB (80,22) queda por debajo de la mayoría de modelos de 4B de la tabla, y en DI-V (69,98) también es inferior a varios competidores.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no se indican cláusulas adicionales.
- Caveats para producción: el modelo requiere el paquete `triedecision` y un formato de entrada específico (Decision, Candidate); no es un modelo de chat generativo y no debe usarse como tal. El número de descargas (39) y likes (0) indica adopción muy temprana, con poca validación comunitaria. La fecha de creación (2026-12-18) y el arXiv asociado (2612.30851) son recientes, por lo que la reproducibilidad independiente es limitada.
- No se especifican cuantizaciones ni soporte para despliegue en motores estándar (vLLM, llama.cpp, Ollama), lo que puede complicar la integración en infraestructuras existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrieDecision/TrieDecision-4B
- Paper (arXiv): https://arxiv.org/abs/2612.30851
- Repositorio GitHub: https://github.com/TrieDecision/TrieDecision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
