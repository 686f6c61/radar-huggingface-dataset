# perplexity-ai/hydra-1-flash

## Resumen

Perplexity Hydra 1 Flash es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 321.323 millones de parámetros totales y 288 expertos por capa, de los cuales se activan 8 por token. Lo desarrolla Perplexity AI como un post-entrenamiento mediante reinforcement learning puro sobre el modelo base zai-org/GLM-5.3-Flash, y está orientado específicamente a investigación web en modo single-agent y multi-agent.

Su rasgo diferencial es el entrenamiento asíncrono de múltiples "peers" que comparten los mismos pesos de política, ejecutan búsquedas web y código en un sandbox de JavaScript y se coordinan a través de un tablero de mensajes compartido. El entrenamiento se realizó con LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y shaping de latencia de ruta crítica y coste de herramientas, sin supervisión directa sobre los mensajes entre agentes.

Es relevante porque demuestra que el escalado del número de agentes (de K=1 a K=4, con generalización zero-shot a K=8 y K=16) mejora la recompensa media y reduce la latencia modelada, y porque se distribuye con licencia MIT y pesos FP8-GPTQ fusionados, lo que facilita su despliegue en motores de inferencia compatibles con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos por capa, 8 activos por token) |
| Parametros totales | 321.323.031.390 (~321B) |
| Parametros activos | 8 de 288 expertos por token (parametros activos exactos no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8-GPTQ (pesos fusionados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8-GPTQ fusionado) |

## Arquitectura y entrenamiento

El modelo parte de zai-org/GLM-5.3-Flash, un MoE de 321B parámetros totales con 288 expertos por capa y 8 activos por token, y se post-entrena con RL puro: LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto (niveles low, high y max de razonamiento) y shaping de latencia de ruta crítica junto con coste de herramientas. No hay supervisión sobre los mensajes entre agentes, de modo que la coordinación multi-agent emerge del propio bucle de recompensa.

El entrenamiento abarcó aproximadamente 212.000 millones de tokens procesados en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días. Los peers comparten los mismos pesos de política, ejecutan búsquedas web y código en un sandbox de JavaScript y se coordinan de forma asíncrona mediante un tablero de mensajes compartido. El harness y la CLI están escritos en Rust (perplexityai/hydra) y exponen JavaScript Code Mode, tablero de mensajes e inferencia compatible con OpenAI Chat Completions.

## Capacidades

- Generación de texto conversacional y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Investigación web (deep research) con ejecución de búsquedas y de código en sandbox de JavaScript.
- Coordinación multi-agent asíncrona entre peers con pesos compartidos y tablero de mensajes común.
- Razonamiento multi-paso y uso de herramientas (tool calling) dentro del harness.
- Escalado zero-shot del tamaño de equipo: entrenado hasta K=4 y evaluado con generalización a K=8 y K=16.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think gestionado por el harness.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Investigación legal automatizada: el modelo alcanza el 55,77% en Legal Research Bench v2 de Vals AI a un coste de 0,09 USD por tarea, frente al 47,60% a 0,23 USD del modelo base, lo que lo hace adecuado para pipelines de revisión documental legal con restricciones de coste.
- Análisis financiero con agentes: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD frente a 60,59% a 0,07 USD del base, útil para flujos de extracción y síntesis de datos financieros con herramientas externas.
- Deep research multi-agent: desplegando K=4 peers en esfuerzo high se pasa de 65,5% a 80,6% de recompensa media en WANDR y se reduce la latencia modelada de 97 a 69,3 minutos, adecuado para informes de investigación amplios con presupuesto de tiempo.
- Orquestación de agentes con sandbox de código: el harness en Rust permite ejecutar código JavaScript y búsquedas web coordinadas, útil para tareas que requieren calcular, consultar y sintetizar en un mismo bucle.
- Serving local con motores OpenAI-compatible: los pesos FP8-GPTQ pueden servirse con vLLM o SGLang y conectarse a la CLI de Hydra, lo que facilita integrar el modelo en infraestructura propia sin depender de la API del proveedor.
- Evaluación comparativa de políticas de investigación: al compartir pesos entre peers y no supervisar los mensajes inter-agente, sirve como banco de pruebas para estudiar coordinación emergente y escalado de equipos en RL.

## Benchmarks y rendimiento

| Benchmark | Hydra 1 Flash | GLM-5.3-Flash (base) | Notas |
|---|---|---|---|
| WANDR, recompensa media K=1 | +35 puntos porcentuales sobre el base a esfuerzo equivalente | — | Supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea |
| WANDR, recompensa media K=4 (high) | 80,6% | — | K=1 high: 65,5%; latencia modelada de 97 a 69,3 minutos |
| Legal Research Bench v2 (Vals AI) | 55,77% a 0,09 USD | 47,60% a 0,23 USD | #1 open-weight a 16 de diciembre de 2026 |
| Finance Agent v2.1 (Vals AI) | 63,52% a 0,06 USD | 60,59% a 0,07 USD | Cerca de la frontera coste-precisión pública |

Los resultados de Vals AI se obtuvieron con harnesses y herramientas de recuperación externos, comparando Hydra (K=1), GLM-5.3-Flash, GPT-6.2 Sol y modelos de la frontera pública coste-precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 321B parámetros en FP8-GPTQ el peso ronda los 321 GB, por lo que se requiere hardware de clase servidor con memoria agregada muy superior a una GPU consumer.
- GPU recomendadas: el entrenamiento se realizó en 1.000 NVIDIA GB300; para inferencia se espera hardware de clase H100/B200/GB300 con suficiente VRAM y, previsiblemente, paralelismo tensor.
- GPU consumer: no cabe en GPU consumer (RTX 4090, etc.) por el tamaño de los pesos.
- Opciones de despliegue: vLLM y SGLang con soporte OpenAI-compatible para los pesos FP8-GPTQ, más la CLI y harness en Rust de perplexityai/hydra (`cargo install --locked --git https://github.com/perplexityai/hydra.git hydra-harness`).
- Latencia y throughput: no disponibles de forma directa; la latencia modelada de la evaluación WANDR pasa de 97 a 69,3 minutos al escalar de K=1 a K=4 en esfuerzo high, lo que refleja la coordinación asíncrona más que el rendimiento por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perplexity Hydra 1 Flash | 321B MoE (8/288 activos) | no disponible | 55,77% Legal Research Bench v2; 80,6% WANDR K=4 high | MIT | Hugging Face (perplexity-ai/hydra-1-flash) |
| zai-org/GLM-5.3-Flash | 321B MoE (8/288 activos) | no disponible | 47,60% Legal Research Bench v2; 60,59% Finance Agent v2.1 | no disponible | Hugging Face (zai-org/GLM-5.3-Flash) |
| Claude Sonnet 5.5 | no disponible | no disponible | Superado por Hydra en WANDR a esfuerzo equivalente | propietaria | API comercial |
| Claude Opus 5.5 | no disponible | no disponible | Empatado por Hydra en WANDR a menor coste por tarea | propietaria | API comercial |
| GPT-6.2 Sol | no disponible | no disponible | Comparado en las fronteras de Vals AI | propietaria | API comercial |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al tratarse de un modelo post-entrenado con RL sobre datos de investigación web, puede heredar sesgos del modelo base y de las fuentes recuperadas.
- Riesgo de alucinación: no se cuantifica; el uso de búsqueda web y sandbox de código mitiga parcialmente el problema, pero no lo elimina.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar comportamiento multilingüe.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligación habitual de conservar el aviso de copyright y la licencia.
- Caveats de producción: el modelo está diseñado para ejecutarse con el harness de Rust de Perplexity (JavaScript Code Mode, tablero de mensajes, inferencia OpenAI-compatible); fuera de ese harness las capacidades multi-agent no están garantizadas. El repo ocupa 328,4 GB y los pesos son FP8-GPTQ fusionados, lo que exige motores con soporte de cuantización FP8. La escala de entrenamiento (1.000 GB300) implica costes de inferencia elevados en comparación con modelos densos de menor tamaño.
- El informe técnico ("Hydra: Scaling Multi-Agent Reinforcement Learning for Research") está anunciado como "coming soon", por lo que faltan detalles de metodología y evaluación reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Harness y CLI: https://github.com/perplexityai/hydra
- Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- Informe técnico: Hydra: Scaling Multi-Agent Reinforcement Learning for Research (anunciado, próximamente)
