# runelab-ai/Domr-Decide-Loop-4B-v1

## Resumen

Domr Decide Loop (Domr-Decide-Loop-4B-v1) es un modelo de decisión de pesos abiertos desarrollado por RuneLab.ai, con 4.539 millones de parámetros (aproximadamente 4,5B) y licencia Apache 2.0. Está construido sobre perplexity-ai/pplx-decider-flash-v1.3 (arquitectura Qwen3.5-4B) y se especializa en toma de decisiones estructurada: dada una representación de estado y preguntas de tipo `Choice` (hasta 255 opciones), `Noul` (binarias) o `Score` (ordinales), devuelve probabilidades calibradas sobre las opciones en un único paso forward no generativo.

El modelo está pensado para enrutamiento de agentes, firewalls de políticas (RuneGate), selección de herramientas y reranking de recuperación, con una latencia mediana declarada de 52,5 ms (31,5 ms en DecideBench v2) y 9,23 GB de VRAM en una NVIDIA RTX PRO 6000. Su relevancia actual radica en que ofrece una alternativa de menos de 5B parámetros, desplegable on-premise, que según el autor supera a modelos más grandes como GLiDE-9B en varias categorías y reduce a la mitad la tasa de inversión de orden en preguntas de elección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) sobre Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor reporta 9,23 GB de VRAM en inferencia) |
| Idiomas soportados | en, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se describe como un "looped transformer" construido sobre perplexity-ai/pplx-decider-flash-v1.3, que a su vez se apoya en Qwen3.5-4B. La innovación declarada es que el bucle no añade parámetros extra: el modelo reutiliza los pesos existentes para profundizar el cálculo de decisión, de modo que el coste de inferencia se mantiene bajo mientras mejora la calibración y la consistencia. La salida es no generativa: en un único forward pass se obtienen probabilidades calibradas sobre las opciones, lo que evita la generación de texto y reduce la latencia.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor sí reporta métricas de calibración (ECE de 7,38 % en su RuneLab Hard Pilot v2) y de simetría de orden (tasa de inversión de orden del 5,56 %), lo que sugiere que el ajuste se orientó explícitamente a calibración y consistencia frente al orden de las opciones.

## Capacidades

- Clasificación y toma de decisiones estructurada: preguntas de elección discreta (hasta 255 opciones), binarias (`Noul`) y ordinales (`Score`), con probabilidades calibradas.
- Reranking de recuperación y selección de herramientas (tool calling) para pipelines de agentes.
- Enrutamiento de agentes (agent routing) y revisión de acciones (action review).
- Firewall de políticas y guardrails: filtrado de contenido y control de cumplimiento en flujos de decisión.
- Modo de decisión no generativo: una pasada forward, sin texto intermedio.
- Capacidades multilingües limitadas a inglés y turco.
- Integración compatible con endpoints (tag `endpoints_compatible`) y con la librería transformers.

## Casos de uso

- Enrutamiento de agentes en producción: el modelo decide a qué subagente o herramienta enviar cada petición con una latencia mediana de 52,5 ms, lo que permite evaluarlo en cada paso del bucle de un agente sin convertirse en el cuello de botella.
- Firewall de políticas (RuneGate): clasifica acciones o contenidos frente a reglas de cumplimiento antes de ejecutarlos, con probabilidades calibradas que permiten fijar umbrales de aceptación y rechazo.
- Selección de herramientas en function calling: dada una consulta y un catálogo de herramientas, devuelve la distribución de probabilidad sobre las candidatas, útil para sistemas con muchas herramientas donde la generación libre es lenta o inestable.
- Reranking de recuperación en RAG: reordena pasajes candidatos según relevancia para la consulta, con la ventaja de que la salida probabilística facilita combinar con puntuaciones de otros recuperadores.
- Moderación de contenido: el autor reporta un 96 % de acierto en la categoría `content_moderation` de DecideBench v2, por encima del 94 % de GLiDE-9B, lo que lo hace adecuado como primera capa de filtrado.
- Revisión de acciones y políticas de devoluciones: con mejoras declaradas de +8,0 puntos en `rollout_gate` y +4,0 en `returns_policy`, encaja en flujos empresariales de aprobación automática de operaciones.
- Despliegue on-premise en entornos con requisitos de soberanía de datos: al ser Apache 2.0 y caber en 9,23 GB de VRAM, puede ejecutarse en una única GPU profesional sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| DecideBench v2 (test) | Item Accuracy | 84,67 |
| DecideBench v2 (test) | Contrastive Pair Accuracy | 71,11 |
| Decision Index 0.3 Public (37 benchmarks) | Decision Index | 63,89 |

Datos adicionales reportados en la model card (no presentes en el model-index):

| Comparacion | Metrica | Domr Decide Loop 4B | Base pplx-decider-flash-v1.3 |
|---|---|---|---|
| DecideBench v2 | Item Accuracy | 84,67 % | 82,67 % (+2,00 pts) |
| DecideBench v2 | Pair Accuracy | 71,11 % | 67,56 % (+3,56 pts) |
| DecideBench v2 | Brier score | 0,2430 | 0,2592 |
| RuneLab Hard Pilot v2 (36 dominios, 300 preguntas) | Accuracy | 78,00 % | 74,33 % (+3,67 pts) |
| RuneLab Hard Pilot v2 | ECE | 7,38 % | 9,89 % (-2,51 pts) |
| RuneLab Hard Pilot v2 | Choice Order-Flip Rate | 5,56 % (6/108) | 12,04 % (13/108) |
| Decision Index 0.3 Public | Decision Index | 63,89 | 63,33 (+0,56) |

El autor indica además que iguala o supera a GLiDE-9B (2,25 veces más grande) en 4 de 9 categorías de DecideBench v2, incluyendo `content_moderation` (96 % frente a 94 %), `agent_routing` (96 %), `action_review` (92 %) y `support_intent` (98 %).

## Requisitos de hardware

- VRAM estimada: 9,23 GB en inferencia según el autor, medido en una NVIDIA RTX PRO 6000 con los pesos en safetensors (el repositorio ocupa 9,1 GB).
- GPU recomendadas: NVIDIA RTX PRO 6000 (referencia del autor); por tamaño de pesos, cualquier GPU con 12 GB o más de VRAM debería poder alojarlo, aunque no se han publicado mediciones en otras tarjetas.
- GPU de consumo: cabe en tarjetas consumer de 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080), si bien no hay datos de latencia en esas GPU.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 52,5 ms de latencia mediana general y 31,5 ms en DecideBench v2, en una única RTX PRO 6000. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DecideBench v2 (Item / Pair) | Decision Index 0.3 | Licencia |
|---|---|---|---|---|---|
| Domr Decide Loop 4B v1 | 4,54B | no disponible | 84,67 % / 71,11 % | 63,89 | Apache 2.0 |
| pplx-decider-flash-v1.3 (base) | 4B (Qwen3.5-4B) | no disponible | 82,67 % / 67,56 % | 63,33 | no disponible |
| GLiDE-9B | 9B (2,25x mayor) | no disponible | superado en 4 de 9 categorías según el autor | no disponible | no disponible |

La comparativa se limita a los modelos citados por el autor; no se dispone de datos de otros modelos de decisión de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un modelo de decisión no generativo, el riesgo se traslada a clasificaciones erróneas; el ECE reportado (7,38 %) indica que las probabilidades no son perfectamente calibradas y conviene aplicar umbrales conservadores.
- Cobertura de idiomas limitada a inglés y turco; no hay datos de rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (perplexity-ai/pplx-decider-flash-v1.3) tiene licencia no disponible en la información, por lo que conviene verificar sus términos antes de un despliegue comercial.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); las comparaciones con GLiDE-9B y con el modelo base provienen de pruebas propias del autor.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso en estados de agente muy largos.
- El modelo no genera texto: no sirve para tareas generativas y debe combinarse con un LLM para producir respuestas finales.

## Enlaces

- Hugging Face: https://huggingface.co/runelab-ai/Domr-Decide-Loop-4B-v1
- Página del modelo (EN): https://runelab.ai/en/models/domr-decide-loop
- Página del modelo (TR): https://runelab.ai/models/domr-decide-loop
- Resultados completos Decision Index 0.3: https://huggingface.co/datasets/runelab-ai/Domr-Decide-Loop-4B-v1-decision-index-0.3
- RuneGate (gateway de decisión): https://runelab.ai/en/runegate
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
