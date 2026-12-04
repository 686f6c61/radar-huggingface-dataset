# Thox-ai/ThoxNano-360M

## Resumen

ThoxNano-360M es un modelo de lenguaje de 360 millones de parámetros desarrollado por Thox-ai como fine-tune del modelo base SmolLM-360M de Hugging Face. Se trata de un ajuste LoRA de rango 32 sobre un corpus propio de 982 ejemplos de chat, uso de herramientas y factualidad, fusionado posteriormente en los pesos base. Su propósito es servir como asistente on-device para la línea de dispositivos ThoxClip, ofreciendo respuestas conversacionales breves, una voz de marca concreta y enrutamiento de intenciones hacia funciones del dispositivo y de la malla, todo ello de forma completamente offline.

El modelo está diseñado bajo una filosofía local-first: prioriza la ejecución en hardware de gama baja (incluso dispositivos con 4 GB de memoria) sobre la calidad factual absoluta. De hecho, el propio autor advierte que los pesos desnudos no son una fuente fiable de hechos y que el despliegue en producción requiere un sistema de grounding en la capa de servicio. Esto lo posiciona como un componente de identidad, voz y enrutamiento más que como un asistente de conocimiento general.

Con 361.821.120 parámetros reales, licencia Apache-2.0 y disponibilidad en safetensors y GGUF Q4_K_M (270 MB), ThoxNano-360M es relevante para desarrolladores que necesitan un modelo conversacional extremadamente ligero, desplegable en Ollama o llama.cpp, con plantilla de chat propia y capacidad de tool routing en entornos con recursos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM-360M) |
| Parámetros totales | 361.821.120 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (único publicado en el repo) |
| Idiomas soportados | Inglés (en); calidad inferior en otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (723.674.912 B) y GGUF Q4_K_M (270.590.336 B) |

## Arquitectura y entrenamiento

ThoxNano-360M parte de SmolLM-360M, un transformer decoder-only denso de 360M de parámetros. Sobre esa base, el autor aplicó un fine-tune LoRA de rango 32 utilizando un corpus propio de 982 ejemplos que combinan conversación, uso de herramientas (tool-use) y factualidad. El adaptador LoRA se fusionó posteriormente en los pesos base, por lo que el repositorio contiene los pesos completos ya mergeados, no un adaptador separado. El repositorio incluye además la plantilla de chat (`chat_template.jinja`), el tokenizador, el `Modelfile` para Ollama y un `training_summary.json` con detalles del procedimiento.

No se especifica en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica explícitamente que no se reclama ningún entrenamiento más allá del descrito en la model card. La innovación técnica destacable no reside en la arquitectura (que es la del modelo base) sino en la especialización del fine-tune para identidad de marca, voz y enrutamiento de intenciones en un dispositivo edge, con un tamaño de corpus muy reducido (982 ejemplos) que sugiere un ajuste de comportamiento más que de conocimiento.

## Capacidades

- Generación de texto conversacional breve, orientada a respuestas cortas de asistente.
- Enrutamiento de intenciones (tool routing) hacia funciones del dispositivo y de la malla (mesh).
- Uso de herramientas / function calling, entrenado explícitamente en el corpus de fine-tune.
- Voz de marca THOX: el modelo reproduce un estilo conversacional propio de la casa.
- Ejecución completamente offline y local-first, sin dependencia de servicios externos.
- Capacidad de abstención en el gate de factualidad (evaluación ponderada por abstención).
- Soporte de plantilla de chat propia (`chat_template.jinja`) para integración en pipelines conversacionales.
- Capacidades multilingües limitadas: entrenado principalmente en inglés, con calidad inferior en otros idiomas.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode) según la información disponible.

## Casos de uso

- Asistente on-device en dispositivos ThoxClip: el modelo gestiona conversaciones multi-turno breves y responde con la voz de marca, ejecutándose íntegramente en el dispositivo con 4 GB de memoria gracias a su GGUF de 0,25 GB, sin conexión a red.

- Enrutamiento de intenciones hacia funciones del dispositivo y de la malla: el fine-tune está entrenado para clasificar la intención del usuario y dirigirla a la función adecuada (tool-use), lo que lo hace adecuado como capa de routing en un asistente embebido.

- Asistente local-first en portátiles y equipos de sobremesa: mediante `ollama run Thox-ai/thoxnano-360m`, cualquier desarrollador puede desplegar un asistente conversacional ligero sin GPU dedicada, útil para prototipado y demos offline.

- Integración en pipelines de CI/CD para pruebas de chat: al ser un modelo pequeño y determinista en formato, puede usarse como componente de pruebas en sistemas que necesitan un generador de texto conversacional rápido y de bajo coste.

- Enrutamiento de comandos en aplicaciones de domótica o IoT: el modelo puede mapear frases en lenguaje natural a acciones concretas del dispositivo, con grounding de hechos proporcionado por la capa de servicio.

- Base para fine-tunes adicionales de marca: al estar bajo Apache-2.0 y con pesos completos en safetensors, sirve como punto de partida para ajustes específicos de dominio en entornos con recursos muy limitados.

- Prototipado de asistentes con abstención: su comportamiento de abstención en el gate de factualidad lo hace útil para experimentar con sistemas que deben reconocer cuándo no saben algo y delegar en una fuente externa.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| THOX GATE49 (factualidad, development set, ponderado por abstención) | 23/49 — media 2.959/5 |
| Fallos duros (hard failures) | 11 |

El autor califica explícitamente este resultado como débil. Una evaluación anterior no pudo completarse porque el modelo entró en un bucle de repetición en una de las preguntas del gate. El build se publica para comportamiento de identidad, voz y enrutamiento bajo grounding, no para recuerdo factual desde los pesos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB para el GGUF Q4_K_M; alrededor de 0,7 GB para los pesos safetensors en precisión original.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con uso mínimo de VRAM.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en dispositivos integrados.
- Dispositivos de destino declarados por el autor: ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB, ThoxUltra 16 GB (todos "Fits"); ThoxKey en host con 4 GB+ de RAM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxnano-360m`), llama.cpp (`llama-cli`), y descarga directa de safetensors o GGUF desde Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---:|---|---|---|
| ThoxNano-360M | 360M | No disponible | Apache-2.0 | safetensors, GGUF Q4_K_M | Fine-tune de SmolLM-360M para asistente on-device y tool routing |
| SmolLM-360M (base) | 360M | No disponible | Apache-2.0 | safetensors, GGUF | Modelo base generalista de Hugging Face; sin fine-tune de marca |
| Qwen2.5-0.5B | 500M | 32K (según versión) | Apache-2.0 | safetensors, GGUF | Alternativa algo mayor, multilingüe y con contexto largo |
| TinyLlama-1.1B | 1.1B | 2K | Apache-2.0 | safetensors, GGUF | Mayor tamaño y capacidad general, más coste de inferencia |

La comparativa se limita a datos de parámetros, licencia y formato; no se dispone de resultados de benchmarks comparables en la información proporcionada para ThoxNano-360M frente a estas alternativas.

## Limitaciones y advertencias

- Puede entrar en bucles de repetición en algunas prompts; se recomienda limitar la longitud de salida y mantener condiciones de parada activas.
- Puede repetir fragmentos de su texto de sistema en lugar de responder conversacionalmente.
- Las respuestas factuales desde los pesos desnudos no son fiables; el despliegue en producción requiere grounding en la capa de servicio.
- La cuantización Q4_K_M intercambia precisión por tamaño; el comportamiento y los sesgos reflejan los datos de entrenamiento, mayoritariamente en inglés.
- La calidad en idiomas distintos del inglés es inferior.
- El build no ha sido cualificado en el hardware real de los dispositivos ThoxClip.
- Uso fuera de alcance: decisiones críticas de seguridad, médicas o legales sin supervisión humana, y cualquier uso como fuente autónoma de hechos THOX.
- El resultado del gate de factualidad es débil (23/49, 11 fallos duros), lo que refuerza la necesidad de grounding externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxNano-360M
- Modelo base SmolLM-360M: https://huggingface.co/HuggingFaceTB/SmolLM-360M
- Repositorio GGUF en Ollama: `ollama pull Thox-ai/thoxnano-360m`
- Descarga directa del GGUF: https://huggingface.co/Thox-ai/ThoxNano-360M/blob/main/ThoxNano-360M.Q4_K_M.gguf
- Descarga de safetensors: https://huggingface.co/Thox-ai/ThoxNano-360M/blob/main/model.safetensors
