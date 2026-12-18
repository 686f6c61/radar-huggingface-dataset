# servantofares/Lumine2

## Resumen

Lumine 2 es un agente generalista multimodal para videojuegos desarrollado por LumineResearch y publicado bajo el identificador `servantofares/Lumine2` en Hugging Face. Se trata de un fine-tuning de Qwen3.5-9B (9.653.104.368 parámetros) que observa la pantalla a 5 Hz, emite acciones de teclado y ratón a 30 Hz y decide de forma adaptativa cuándo razonar antes de actuar. Su propuesta central es operar en tiempo real sobre un único GPU de consumo (RTX 5090) mientras el juego se ejecuta en paralelo.

El modelo está orientado a una tarea muy específica: jugar videojuegos de forma autónoma, incluyendo títulos AAA completos y juegos no vistos durante el entrenamiento. Según la model card, completa la historia principal de *Cyberpunk 2077* en 23,7 horas y la de *Marvel's Spider-Man 2* en unas 23 horas, además de progresar en 35 juegos evaluados, 14 de ellos no vistos. Es relevante ahora porque demuestra que un modelo de 9B con memoria de dos escalas temporales puede sostener sesiones de decenas de horas en hardware de consumo, algo poco habitual en agentes multimodales.

La arquitectura subyacente es Qwen3.5-9B con Gated DeltaNet más atención completa, ventana de contexto de 128K tokens y soporte de entrada image-text-to-text. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (Gated DeltaNet + atención completa), fine-tuning multimodal image-text-to-text |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (hasta 120 frames recientes, ~24 s, más 15 episodios de razonamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entrada | capturas de pantalla 720p a 5 Hz + system prompt del juego + instrucción de tarea |
| Salida | pensamiento opcional + una acción de teclado/ratón cada 200 ms |
| Modos de inferencia | Adaptive Thinking (razona cuando lo necesita) e Instant (solo acciones) |
| Tokens especiales añadidos | 5 (`thought_start`, `thought_end`, `action_start`, `action_end`, `action_sep`) |
| Tamano del repo | 19,3 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset | LumineResearch/Lumine2-data |

## Arquitectura y entrenamiento

Lumine 2 parte de Qwen3.5-9B, un transformer con capas Gated DeltaNet combinadas con atención completa, y lo adapta a un bucle de agente visual en tiempo real. En cada paso el modelo recibe el frame actual junto con su historial y decide entre actuar directamente o razonar primero y actuar después. Los pasos en los que razona se almacenan como "episodios" en memoria de largo plazo, de modo que minutos más tarde el agente conserva qué decidió y por qué. La memoria tiene dos escalas: los últimos 24 segundos de frames (hasta 120) y hasta 15 episodios de razonamiento anteriores, gestionados mediante inferencia SASH para sostener sesiones de decenas de horas dentro de los 128K tokens de contexto.

El formato de salida se estructura con cinco tokens especiales añadidos al vocabulario de Qwen3.5: `thought_start`/`thought_end` para envolver el razonamiento, `action_start`/`action_end` para envolver la acción y `action_sep` para separar el campo de ratón de los seis bloques de teclas. El primer token de cada paso determina el modo: si es `thought_start`, el modelo razona antes de actuar; si es `action_start`, actúa directamente. En modo Adaptive Thinking, si el modelo no ha razonado durante 119 pasos consecutivos (unos 24 s), el servidor de inferencia fuerza un pensamiento. En modo Instant siempre actúa directamente. Cada acción cubre los siguientes 200 ms e incluye desplazamiento de ratón (`dx dy whe...`) y hasta seis bloques de teclas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona el dataset LumineResearch/Lumine2-data y dos referencias arXiv (2612.02332 y 2511.08892), pero no detalla el proceso de alineamiento.

## Capacidades

- Percepción visual en tiempo real: procesa capturas de pantalla a 720p con una frecuencia de 5 Hz.
- Control de teclado y ratón: emite una acción cada 200 ms (30 Hz) con desplazamiento de ratón y hasta seis bloques de teclas por paso.
- Razonamiento adaptativo: decide cuándo pensar antes de actuar (modo Adaptive Thinking) o actuar directamente (modo Instant).
- Memoria de dos escalas temporales: 24 s de frames recientes más 15 episodios de razonamiento que abarcan minutos.
- Generalización a juegos no vistos: progresa en 14 juegos no incluidos en el entrenamiento según la model card.
- Ejecución de sesiones largas: completa historias principales de juegos AAA de más de 20 horas.
- Soporte multilingüe limitado a inglés y chino; el modelo tiende a pensar en chino incluso con interfaz en inglés.
- No se menciona soporte de tool calling, function calling ni capacidades de audio.

## Casos de uso

- Automatización de pruebas de videojuegos: el agente puede ejecutar partidas completas de forma autónoma para detectar regresiones, bloqueos de progresión o bugs en misiones, gracias a su capacidad de completar historias principales de más de 20 horas sin intervención humana.
- Benchmarking de agentes visuales: sirve como referencia reproducible para evaluar a otros agentes en tareas de juego reales, ya que la model card documenta resultados en 35 juegos y el modelo base y el dataset son públicos.
- Investigación en memoria de largo plazo: su esquema de 120 frames recientes más 15 episodios de razonamiento con inferencia SASH es un caso de estudio concreto para diseñar agentes que operen durante decenas de horas dentro de un contexto finito de 128K tokens.
- Asistencia y coaching en tiempo real: integrado en un servidor de inferencia que comparta GPU con el juego, puede analizar la pantalla a 5 Hz y sugerir acciones o detectar situaciones (por ejemplo, diálogos activos o marcadores de misión) con una latencia media de 136 ms por paso.
- Prototipado de agentes generalistas: al estar construido sobre Qwen3.5-9B y usar tokens especiales explícitos para pensamiento y acción, su formato de salida es reutilizable para otras tareas de control secuencial (robótica simulada, automatización de escritorio) que requieran alternar razonamiento y acción.
- Despliegue en hardware de consumo: con un pico de 14,1 GB de VRAM compartiendo una RTX 5090 con el propio juego, es viable para laboratorios o desarrolladores individuales que quieran reproducir experimentos sin clústeres de GPUs.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los datos de rendimiento disponibles son de tipo cualitativo y operativo:

| Metrica | Valor |
|---|---|
| *Cyberpunk 2077* (historia principal) | 23,7 h, más rápido que el jugador humano medio |
| *Marvel's Spider-Man 2* (historia principal) | ~23 h |
| *Genshin Impact* (Mondstadt, cuenta nueva) | 14,3 h |
| *World of Warcraft* (personaje nuevo) | nivel 31 en 21 h |
| *Cyberpunk 2077: Phantom Liberty* | completado sin entrenamiento previo |
| Juegos evaluados | 35 (14 no vistos) |
| Frecuencia de percepción | 5 Hz |
| Frecuencia de acción | 30 Hz |
| Latencia media por paso | 136 ms |
| VRAM pico | 14,1 GB (compartiendo RTX 5090 D v2 con *Genshin Impact*) |

No se han publicado resultados de benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,1 GB en pico según la model card, con el juego ejecutándose en paralelo en la misma GPU. El repo pesa 19,3 GB en safetensors, por lo que la carga completa en precisión nativa requeriría más memoria que el pico reportado; no se detalla la cuantización empleada en la medición.
- GPU recomendadas: RTX 5090 (validada por el autor, con pico de 14,1 GB). No se han publicado mediciones en A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, en RTX 5090 según la model card. No hay datos para GPUs de gama inferior.
- Opciones de despliegue: la model card menciona un servidor de inferencia propio con gestión de memoria SASH, pero no especifica soporte de vLLM, llama.cpp, Ollama o TGI. El formato safetensors es compatible con stacks de Hugging Face Transformers.
- Latencia y throughput: 136 ms de media por paso, con percepción a 5 Hz y acción a 30 Hz.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. Como referencia estructural, el modelo se compara con su propia familia y con su base:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2 (este repo) | 9,65B | 128K | Agente de juego multimodal, Adaptive Thinking | Apache 2.0 | Hugging Face |
| Lumine2-EN | no disponible | 128K | Misma receta con mayor proporción de inglés; no evaluado tan exhaustivamente | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | Modelo multimodal generalista image-text-to-text | no disponible | Hugging Face |

No se han identificado en la información disponible otros agentes de juego open source comparables en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgo lingüístico: Lumine2 tiende a razonar en chino incluso en juegos con interfaz en inglés. Para pensamientos en inglés se recomienda Lumine2-EN, que no ha sido evaluado con el mismo rigor.
- Idiomas soportados limitados a inglés y chino; no hay soporte declarado para español ni otros idiomas.
- Riesgo de alucinación en el razonamiento: los episodios de pensamiento pueden contener interpretaciones incorrectas del estado del juego; el mecanismo de forzar un pensamiento tras 119 pasos sin razonar mitiga la deriva, pero no la elimina.
- Dependencia de hardware específico: las métricas de tiempo real (136 ms por paso, 14,1 GB de VRAM) se midieron en una RTX 5090 D v2 compartida con el juego; el rendimiento en otras GPUs no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y el dataset LumineResearch/Lumine2-data tienen sus propias condiciones que deben verificarse antes de un despliegue comercial.
- Uso previsto restringido a agentes de juego: el formato de salida con tokens especiales de acción está diseñado para control de teclado y ratón; su uso fuera de ese dominio requeriría reentrenamiento o adaptación.
- Ausencia de benchmarks estandarizados: no hay resultados publicados en MMLU, HumanEval u otros, lo que dificulta comparar su calidad general frente a otros modelos de 9B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/servantofares/Lumine2
- Repositorio original en Hugging Face: https://huggingface.co/LumineResearch/Lumine2
- Variante en inglés: https://huggingface.co/LumineResearch/Lumine2-EN
- Página del proyecto: https://www.lumine2-ai.org/
- GitHub: https://github.com/LumineResearch/Lumine2
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Informe técnico (arXiv 2612.02332): https://arxiv.org/abs/2612.02332
- Referencia arXiv adicional (2511.08892): https://arxiv.org/abs/2511.08892
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
