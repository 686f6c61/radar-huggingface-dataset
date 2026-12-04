# RyxnWxst/qwen-pokemon-adapter

## Resumen

Qwen Pokémon Adapter es un adaptador LoRA publicado por RyxnWxst sobre el modelo base Qwen/Qwen3-0.6B, entrenado para jugar combates de Pokémon Showdown en el formato gen9randombattle. El adaptador se ha entrenado por imitación (supervised fine-tuning) del jugador heurístico SimpleHeuristicsPlayer de la librería poke-env, de modo que el modelo aprende a replicar las decisiones de un bot experto en lugar de aprender por refuerzo.

El interés del proyecto es doble. Por un lado, es un ejemplo compacto de cómo aplicar un modelo de lenguaje pequeño (0,6 mil millones de parámetros) a un entorno de decisión secuencial con reglas estrictas y estado parcialmente observable. Por otro, demuestra que un adaptador de bajo coste puede superar de forma clara a un jugador heurístico de referencia: según la model card, la versión ajustada gana el 93 % de los combates contra MaxBasePowerPlayer en 200 partidas, frente al 88,5 % del experto heurístico sin teracristalización y el 8,5 % del modelo base sin ajustar.

El repositorio pesa solo 0,1 GB, lo que refleja que se distribuyen únicamente los pesos del adaptador y no el modelo completo. Está publicado bajo licencia Apache 2.0 y la fecha de creación registrada en Hugging Face es el 30 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-0.6B); no se detallan rangos ni módulos objetivo |
| Parametros totales | No disponible (el modelo base Qwen3-0.6B tiene 0,6 mil millones; el adaptador añade un número no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-0.6B, sin confirmar) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamano del repositorio | 0,1 GB |
| Dominio de entrenamiento | Pokémon Showdown, formato gen9randombattle |
| Descargas | 21 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) aplicado sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. No se especifican en la model card el rango del adaptador, los módulos objetivo ni los hiperparámetros de entrenamiento. El modelo se entrena por imitación de SimpleHeuristicsPlayer, el jugador heurístico incluido en poke-env, lo que sitúa el enfoque dentro del aprendizaje supervisado por comportamiento (behavior cloning) y no del aprendizaje por refuerzo.

No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La evaluación publicada se limita a 200 combates contra MaxBasePowerPlayer en gen9randombattle, con intervalos de confianza al 95 % para cada tasa de victoria. El código fuente del proyecto está enlazado en un repositorio de GitHub (theoriclabs/letsusecompute) bajo el directorio posts/qwen-pokemon.

## Capacidades

- Juego de Pokémon Showdown en el formato gen9randombattle: selección de movimientos y cambios en combates por turnos.
- Imitación de un jugador heurístico experto (SimpleHeuristicsPlayer de poke-env) en lugar de razonamiento general.
- Toma de decisiones en un entorno con estado parcialmente observable y reglas estrictas.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- El adaptador está especializado en un único dominio; no se ha evaluado su rendimiento en tareas generales de texto.

## Casos de uso

- Investigación en aprendizaje por imitación: el adaptador sirve como referencia reproducible para comparar behavior cloning con jugadores heurísticos en un entorno con reglas deterministas.
- Benchmark de agentes en entornos con estado parcialmente observable: permite medir la brecha entre un modelo pequeño ajustado y un bot heurístico experto en 200 partidas con intervalos de confianza.
- Evaluación de técnicas de adaptación eficiente (LoRA) sobre modelos de 0,6 mil millones de parámetros: el tamaño del repositorio (0,1 GB) facilita experimentos repetidos en hardware modesto.
- Docencia y divulgación: ejemplo didáctico de cómo conectar un modelo de lenguaje a poke-env y evaluar tasas de victoria con rigor estadístico.
- Generación de oponentes sintéticos: el adaptador puede usarse como rival de entrenamiento para otros agentes o para pruebas de robustez de bots.
- Reproducción de experimentos: el código enlazado en GitHub permite reentrenar y comparar variantes del adaptador con el mismo protocolo de evaluación.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a MaxBasePowerPlayer en gen9randombattle, con 200 combates por configuración:

| Jugador | Victorias | Combates | Tasa de victoria | IC 95 % |
|---|---|---|---|---|
| qwen_sft (adaptador) | 186 | 200 | 0,930 | 0,8859 – 0,9578 |
| expert_no_tera (SimpleHeuristicsPlayer) | 177 | 200 | 0,885 | 0,8334 – 0,9221 |
| random | 23 | 200 | 0,115 | 0,0779 – 0,1666 |
| qwen_untuned (Qwen3-0.6B sin ajustar) | 17 | 200 | 0,085 | 0,0537 – 0,1319 |

No se han publicado resultados de benchmarks en la información disponible para tareas distintas del juego (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador sobre un modelo de 0,6 mil millones de parámetros, la huella es reducida, pero no se confirma una cifra.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no se documenta una configuración concreta.
- Opciones de despliegue: la librería indicada es peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en gen9randombattle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Pokémon Adapter (este) | 0,6 mil millones (base) + LoRA | No disponible | 93,0 % vs MaxBasePowerPlayer | Apache 2.0 | Hugging Face |
| SimpleHeuristicsPlayer (poke-env) | Heurístico, sin parámetros neuronales | No aplica | 88,5 % vs MaxBasePowerPlayer | Según poke-env | Código abierto |
| Qwen3-0.6B sin ajustar | 0,6 mil millones | No disponible | 8,5 % vs MaxBasePowerPlayer | Apache 2.0 | Hugging Face |
| Jugador aleatorio | No aplica | No aplica | 11,5 % vs MaxBasePowerPlayer | No aplica | Referencia interna |

No se dispone de comparaciones con otros adaptadores de Pokémon Showdown en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en gen9randombattle; no se ha evaluado en otros formatos ni en el juego completo de Pokémon.
- El entrenamiento por imitación de un heurístico limita el techo de rendimiento al del jugador imitado y puede reproducir sus sesgos y errores sistemáticos.
- La evaluación se limita a 200 combates contra un único oponente (MaxBasePowerPlayer); no hay datos frente a otros rivales ni en enfrentamientos entre el propio adaptador.
- Riesgo de alucinación: no evaluado en tareas de texto general; el adaptador no está pensado para generación abierta.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene sus propias condiciones que deben respetarse.
- No se especifican los hiperparámetros del LoRA ni el dataset de entrenamiento, lo que dificulta la reproducibilidad completa.
- El repositorio tiene 21 descargas y 0 likes, por lo que no cuenta con validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RyxnWxst/qwen-pokemon-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Código fuente del proyecto: https://github.com/theoriclabs/letsusecompute/tree/main/posts/qwen-pokemon
