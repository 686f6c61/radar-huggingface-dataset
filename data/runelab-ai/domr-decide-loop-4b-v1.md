# runelab-ai/Domr-Decide-Loop-4B-v1

## Resumen

Domr Decide Loop (Domr-Decide-Loop-4B-v1) es un modelo de decisión de pesos abiertos de 4B parámetros desarrollado por RuneLab.ai, construido sobre perplexity-ai/pplx-decider-flash-v1.3 (que a su vez parte de Qwen3.5-4B). No es un modelo generativo de texto al uso: dado un estado estructurado y una mezcla de preguntas discretas de tipo Choice (hasta 255 opciones), binarias Noul o ordinales Score, devuelve probabilidades calibradas sobre las opciones en un único pase forward no generativo.

Resuelve un problema muy concreto en pipelines de agentes: la selección de herramientas, el enrutamiento de decisiones, los cortafuegos de políticas y el reranking de recuperación, donde se necesita baja latencia y calibración fiable más que fluidez de lenguaje. Según el autor, alcanza 52,5 ms de latencia mediana (31,5 ms en DecideBench v2) consumiendo 9,23 GB de VRAM en una sola NVIDIA RTX PRO 6000, sin generar texto ni añadir parámetros extra de bucle.

Su relevancia actual radica en la combinación de licencia Apache 2.0, tamaño contenido (4.539 millones de parámetros) y un enfoque de transformer con bucles (looped transformer) que mejora la simetría ante el orden de las opciones, un problema clásico de los clasificadores usados como enrutadores en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) sobre Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification / feature-extraction |
| Modelo base | perplexity-ai/pplx-decider-flash-v1.3 |
| Tamano del repo | 9,1 GB |

## Arquitectura y entrenamiento

La model card describe el modelo como un looped transformer de menos de 5B parámetros, derivado por ajuste fino del modelo perplexity-ai/pplx-decider-flash-v1.3, que a su vez se apoya en Qwen3.5-4B. La innovación declarada es el uso de bucles internos que incrementan la profundidad efectiva de cómputo sin añadir parámetros nuevos, lo que según el autor mejora la consistencia de las decisiones ante permutaciones del orden de las opciones (Choice Order-Flip Rate reducido de 12,04% a 5,56%).

El modelo no genera texto: produce directamente probabilidades calibradas sobre opciones discretas en un único pase forward. El autor menciona comparaciones frente a una variante LoRA previa (denominada Arm 4c) y frente al modelo base sin ajustar, lo que sugiere un proceso de ajuste supervisado sobre datos de decisión estructurada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de tipo Choice (hasta 255 opciones), binarias Noul y ordinales Score con probabilidades calibradas.
- Enrutamiento de agentes: selección de la siguiente acción o herramienta en un pipeline multi-paso.
- Cortafuegos de políticas (policy firewall): evaluación de si una acción cumple las reglas definidas (etiquetado como RuneGate).
- Selección de herramientas (tool calling): elección de la herramienta adecuada dentro de un conjunto cerrado de opciones.
- Reranking de recuperación: reordenación de candidatos recuperados según relevancia.
- Moderación de contenido: clasificación de contenido según categorías de política (96% declarado en content_moderation).
- Calibración de probabilidades: puntuaciones con error de calibración esperado (ECE) declarado del 7,38% en el piloto RuneLab Hard Pilot v2.
- Capacidades multilingües limitadas a inglés y turco.
- No soporta generación de texto libre, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de agentes en producción: el modelo decide, en cada paso de un agente, qué herramienta o acción ejecutar entre un conjunto cerrado de opciones, con latencia mediana de 52,5 ms y 9,23 GB de VRAM, lo que permite integrarlo como componente síncrono en bucles de agente sin dominar el presupuesto de latencia.
- Cortafuegos de políticas previo a la ejecución: antes de que un agente ejecute una acción, el modelo evalúa si cumple las políticas definidas (por ejemplo, devoluciones, acceso a datos), actuando como guardrail determinista y calibrado.
- Reranking en pipelines RAG: dado un conjunto de documentos recuperados, el modelo puntúa y reordena los candidatos para mejorar la precisión del contexto entregado al modelo generativo.
- Moderación de contenido automatizada: clasificación de textos o acciones según categorías de política, con un 96% declarado en la categoría content_moderation de DecideBench v2.
- Revisión de acciones (action review): validación automática de las acciones propuestas por un agente antes de su confirmación, con un 92% declarado en la categoría action_review.
- Clasificación de intención en soporte: detección de la intención del usuario en conversaciones de atención al cliente (98% declarado en support_intent) para dirigir el caso al flujo adecuado.
- Despliegue on-premise: al ser Apache 2.0 y caber en una sola GPU, puede ejecutarse en infraestructura propia sin dependencia de APIs externas, útil en entornos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Domr Decide Loop 4B | Modelo base pplx-decider-flash-v1.3 | Diferencia |
|---|---|---|---|---|
| DecideBench v2 (test) | Item accuracy | 84,67% | 82,67% | +2,00 pts |
| DecideBench v2 (test) | Contrastive pair accuracy | 71,11% | 67,56% | +3,56 pts |
| DecideBench v2 (test) | Brier score | 0,2430 | 0,2592 | mejora |
| RuneLab Hard Pilot v2 (300 preguntas) | Accuracy | 78,00% | 74,33% | +3,67 pts |
| RuneLab Hard Pilot v2 | ECE | 7,38% | 9,89% | -2,51 pts |
| RuneLab Hard Pilot v2 | Choice Order-Flip Rate | 5,56% (6/108) | 12,04% (13/108) | 2,17x mejor |
| Decision Index 0.3 Public (37 benchmarks) | Decision Index | 63,89 | 63,33 | +0,56 |

El autor indica que las mejoras en DecideBench v2 y Decision Index 0.3 quedan fuera del intervalo de confianza del 95% emparejado, con cero regresiones por categoría en DecideBench v2 (5 victorias, 4 empates, 0 derrotas). También declara igualar o superar a GLiDE-9B (2,25 veces mayor) en 4 de 9 flujos de trabajo, incluyendo content_moderation (96% frente a 94%), agent_routing (96%), action_review (92%) y support_intent (98%). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,23 GB según el autor (medido en una NVIDIA RTX PRO 6000).
- GPU recomendadas: NVIDIA RTX PRO 6000 (medición oficial); por tamaño, cabría en GPUs consumer con 12-16 GB o más de VRAM, aunque no se confirma en la información disponible.
- Cabe en GPU consumer: probablemente sí en modelos con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), si bien no hay confirmación explícita.
- Opciones de despliegue: transformers (librería declarada); endpoints_compatible según los tags. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia: 52,5 ms mediana general; 31,5 ms en DecideBench v2.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DecideBench v2 (item / pair) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Domr Decide Loop 4B v1 | 4,54B | no disponible | 84,67% / 71,11% | Apache 2.0 | Hugging Face |
| pplx-decider-flash-v1.3 (base) | no disponible | no disponible | 82,67% / 67,56% | no disponible | Hugging Face |
| GLiDE-9B | ~9B (2,25x mayor) | no disponible | no disponible (superado en 4 de 9 categorías) | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y turco; no se declara soporte de castellano ni de otros idiomas.
- No es un modelo generativo: no produce texto libre, por lo que no sirve para tareas de generación, resumen o diálogo abierto.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El ECE del 7,38% indica que las probabilidades, aunque calibradas, mantienen un error de calibración no despreciable en dominios no vistos.
- El Choice Order-Flip Rate del 5,56% implica que una fracción de las decisiones aún cambia si se permuta el orden de las opciones.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegues.
- Riesgo de sesgo y alucinación no documentado en la información disponible; al ser un clasificador, el riesgo se traslada a decisiones mal clasificadas en dominios fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (perplexity-ai/pplx-decider-flash-v1.3) antes de producción.
- Modelo con muy pocas descargas (106) y ningún like en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/runelab-ai/Domr-Decide-Loop-4B-v1
- Pagina del modelo (EN): https://runelab.ai/en/models/domr-decide-loop
- Pagina del modelo (TR): https://runelab.ai/models/domr-decide-loop
- Resultados completos Decision Index 0.3: https://huggingface.co/datasets/runelab-ai/Domr-Decide-Loop-4B-v1-decision-index-0.3
- Decision Gateway RuneGate: https://runelab.ai/en/runegate
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
