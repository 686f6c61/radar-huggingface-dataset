# wys99/Lumine2-FP8

## Resumen

Lumine2-FP8 es una versión cuantizada en FP8 de Lumine 2, un agente generalista multimodal orientado a videojuegos desarrollado por Lumine Research. El modelo está construido sobre Qwen3.5-9B (arquitectura híbrida Gated DeltaNet + atención completa) y se especializa en jugar videojuegos observando la pantalla y controlando teclado y ratón, con capacidad de razonamiento adaptativo (piensa cuando lo necesita). Según la model card, completa historias principales de juegos AAA como Cyberpunk 2077 o Marvel's Spider-Man 2 de forma autónoma y generaliza a juegos no vistos durante el entrenamiento.

Esta ficha corresponde a la build FP8 (no oficial) publicada por el usuario wys99, que reduce los pesos de 19,31 GB a 10,68 GB. Es relevante porque permite ejecutar el agente en tiempo real en una única GPU de consumo (RTX 5090) compartida con el propio juego, a unos 136 ms por paso y 5 Hz de captura de pantalla. La cuantización FP8 exige reemplazar el `engine.py` del servidor de inferencia, ya que de lo contrario los pesos FP8 se interpretan erróneamente como BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B híbrida (Gated DeltaNet + atención completa), multimodal imagen-texto |
| Parámetros totales | 9.654.826.846 (~9,65 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (hasta 120 frames recientes ≈ 24 s + 15 episodios de razonamiento) |
| Tipos de cuantización | FP8 (pre-cuantizado localmente desde BF16; pesos reducidos de 19,31 GB a 10,68 GB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 10,7 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-9B, una arquitectura híbrida que combina Gated DeltaNet con atención completa, adaptada como modelo imagen-texto. La entrada consiste en capturas de pantalla a 720p y 5 Hz, junto con un prompt de sistema del juego y la instrucción de la tarea; la salida es un pensamiento opcional seguido de una acción de teclado/ratón cada 200 ms. Lumine 2 añade cinco tokens especiales al vocabulario de Qwen3.5 para delimitar pensamiento, acción y separadores de campos de ratón y teclas.

El entrenamiento utiliza el dataset LumineResearch/Lumine2-data y el modelo soporta dos modos: Adaptive Thinking (razona cuando es necesario; si no ha razonado en 119 pasos consecutivos, el servidor fuerza un pensamiento) e Instant (solo acciones). Incorpora una memoria de dos escalas temporales: los últimos 24 s de frames más hasta 15 episodios de razonamiento anteriores, gestionados mediante inferencia SASH para permitir sesiones de decenas de horas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones de teclado y ratón en tiempo real (30 Hz de pulsación, 5 Hz de observación).
- Razonamiento adaptativo opcional (Adaptive Thinking) con memoria de episodios de razonamiento.
- Comprensión multimodal de capturas de pantalla a 720p.
- Control de agentes de juego de larga duración (sesiones de decenas de horas).
- Generalización a juegos no vistos durante el entrenamiento.
- Soporte multilingüe en inglés y chino (el modelo base tiende a pensar en chino; existe una variante Lumine2-EN con mayor proporción de inglés).
- Modo Instant para respuestas directas sin razonamiento.
- No se menciona soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Automatización de pruebas de videojuegos: el agente puede ejecutar partidas completas de forma autónoma para detectar bugs o validar misiones, gracias a su capacidad de completar historias principales de juegos AAA y su memoria de 24 s más episodios de razonamiento.
- Investigación en agentes generalistas: permite reproducir los resultados del informe técnico y estudiar generalización a juegos no vistos con 35 juegos evaluados, 14 de ellos no vistos.
- Asistencia en juegos con interfaz en chino: la variante Lumine2 (esta build) está recomendada para juegos con HUD en chino, ya que piensa en chino de forma natural.
- Benchmarking de agentes multimodales en tiempo real: sirve como referencia para comparar latencia (136 ms/paso) y uso de VRAM (14,1 GB pico) en una RTX 5090.
- Prototipado de control por teclado y ratón en entornos simulados: el formato de salida estructurado (tokens de acción y separadores) facilita integrarlo en pipelines de control.
- Despliegue en una única GPU de consumo: al ocupar ~14 GB en FP8, puede convivir con el juego en una RTX 5090, lo que lo hace adecuado para demostraciones locales.
- Evaluación de cuantización FP8: útil para medir el impacto de la cuantización en un agente multimodal de 9,65 B parámetros frente a los pesos BF16 originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta resultados cualitativos y de duración de partida:

| Tarea | Resultado reportado |
|---|---|
| Cyberpunk 2077 (historia principal) | 23,7 h, más rápido que el jugador humano medio |
| Marvel's Spider-Man 2 (historia principal) | ~23 h |
| Genshin Impact (Mondstadt, cuenta nueva) | 14,3 h |
| World of Warcraft (nivel 31, personaje nuevo) | 21 h |
| Cyberpunk 2077: Phantom Liberty (no visto en entrenamiento) | Completado sin entrenamiento específico |
| Latencia por paso | 136 ms de media |
| VRAM pico | 14,1 GB (compartiendo RTX 5090 D v2 con Genshin Impact) |

## Requisitos de hardware

- VRAM estimada: ~14,1 GB en pico según la model card (build FP8); los pesos BF16 originales ocupaban 19,31 GB.
- GPU recomendada: RTX 5090 (probado en RTX 5090 D v2 compartiendo GPU con el juego). No se detallan otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090; no se confirma compatibilidad con GPU de menor VRAM.
- Opciones de despliegue: el modelo requiere un servidor de inferencia con `engine.py` reemplazado para leer correctamente los pesos FP8; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 136 ms por paso de media, captura a 5 Hz y pulsaciones a 30 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-FP8 (esta build) | 9,65 B | 128K | Agente de juego multimodal FP8 | apache-2.0 | Hugging Face (wys99/Lumine2-FP8) |
| Lumine2 (oficial) | 9,65 B (BF16) | 128K | Agente de juego multimodal | apache-2.0 | Hugging Face (LumineResearch/Lumine2) |
| Lumine2-EN | 9,65 B | 128K | Variante con más inglés | apache-2.0 | Hugging Face (LumineResearch/Lumine2-EN) |
| Qwen3.5-9B (base) | 9,65 B | no disponible | Modelo multimodal general | no disponible | Hugging Face (Qwen/Qwen3.5-9B) |

No se dispone de comparativas numéricas con otros agentes de juego en la información proporcionada.

## Limitaciones y advertencias

- Esta build FP8 no es el checkpoint oficial: es una cuantización local de wys99 desde los pesos BF16, con posibles diferencias de calidad frente al original.
- Es obligatorio reemplazar el `engine.py` del servidor antes de usarla; de lo contrario, los pesos FP8 se interpretan como BF16 y el modelo falla.
- El modelo base Lumine2 tiende a pensar en chino incluso en juegos con interfaz en inglés; para pensamientos en inglés se recomienda Lumine2-EN.
- La variante Lumine2-EN no ha sido evaluada tan exhaustivamente como Lumine2.
- Riesgo de alucinación y errores de acción en juegos no vistos: la generalización se reporta en 35 juegos, pero no se detallan tasas de fallo.
- La licencia apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-9B.
- El despliegue en tiempo real requiere hardware específico (RTX 5090) y compartir GPU con el juego, lo que puede afectar la latencia.
- No se detallan sesgos conocidos ni limitaciones idiomáticas más allá de en/zh en la información disponible.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/wys99/Lumine2-FP8
- Modelo oficial Lumine2: https://huggingface.co/LumineResearch/Lumine2
- Variante Lumine2-EN: https://huggingface.co/LumineResearch/Lumine2-EN
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Página del proyecto: https://www.lumine2-ai.org/
- Repositorio GitHub: https://github.com/LumineResearch/Lumine2
- Informe técnico (arXiv): https://arxiv.org/abs/2612.02332
- arXiv adicional citado en tags: https://arxiv.org/abs/2511.08892
