# THUSI-Lab/GameScaling-2B-S1

## Resumen

GameScaling-2B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de Honkai de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un fine-tuning por preentrenamiento continuado (continued pre-training) del modelo base Qwen/Qwen3.5-2B, orientado a la actuación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón.

El modelo resuelve el problema de dotar a un modelo de lenguaje y visión de tamaño medio (2.721.801.024 parámetros) de la capacidad de interpretar fotogramas de juego y emitir acciones de control de bajo nivel (pulsaciones de teclas y movimientos de ratón) en distintos mundos virtuales. Forma parte de la familia GameScaling, que incluye variantes de 0.8B, 2B, 9B y 27B, cada una en versiones S1 y S3, lo que permite estudiar el escalado de capacidades agénticas en videojuegos.

Su relevancia actual radica en que aborda el preentrenamiento continuado sobre datos de juego para agentes encarnados, un área con escasa cobertura en modelos generalistas. La licencia Apache 2.0 y su integración con la librería transformers facilitan su evaluación y despliegue por parte de desarrolladores e investigadores interesados en agentes de juego y control multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de tipo image-text-to-text, y se somete a un proceso de preentrenamiento continuado (continued pre-training) sobre datos de videojuegos, según indican las etiquetas `continued-pretraining`, `gamescaling`, `game-agent`, `embodied-agent` y `keyboard-mouse`. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, por lo que estos datos deben considerarse no disponibles.

La innovación principal declarada es el uso de datos de múltiples mundos virtuales diversos para entrenar a un agente encarnado que emite acciones de teclado y ratón, en lugar de texto libre. La familia GameScaling se presenta en dos variantes (S1 y S3) y cuatro escalas (0.8B, 2B, 9B, 27B), lo que sugiere un estudio sistemático del efecto del escalado en este dominio. No se especifica si hubo RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Interpretación de fotogramas de videojuego como entrada visual (pipeline image-text-to-text).
- Emisión de acciones de control de teclado y ratón para agentes encarnados en entornos virtuales.
- Capacidad de actuación multi-paso en entornos de juego (game-agent, embodied-agent).
- Soporte de conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes de juego automatizados: el modelo puede recibir fotogramas del juego y emitir secuencias de teclas y movimientos de ratón para completar tareas dentro del entorno, gracias a su entrenamiento específico en control keyboard-mouse.
- Investigación en agentes encarnados: sirve como banco de pruebas a escala 2B para estudiar cómo el preentrenamiento continuado en videojuegos afecta a la actuación agéntica, comparándolo con las variantes 0.8B, 9B y 27B de la misma familia.
- Evaluación de escalado en dominios de juego: al existir versiones S1 y S3, permite analizar el impacto de distintas configuraciones de entrenamiento sobre el rendimiento en tareas de control.
- Prototipado de NPCs controlados por modelo: un estudio o empresa puede integrar el modelo en un bucle de inferencia que traduzca observaciones visuales en acciones de teclado y ratón para personajes no jugadores.
- Benchmarking de modelos multimodales pequeños: con 2.7B parámetros y licencia Apache 2.0, es adecuado para comparar alternativas de bajo coste en tareas de percepción-acción.
- Educación e investigación académica: su disponibilidad abierta y su origen universitario lo hacen útil para reproducir experimentos de preentrenamiento continuado en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.721.801.024 parámetros, en precisión FP16 se requieren aproximadamente 5,4 GB solo para los pesos, más memoria para activaciones y KV cache; en cuantización de 8 bits rondaría 2,7 GB y en 4 bits unos 1,4 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para FP16, una GPU con 12-16 GB de VRAM es suficiente en la práctica; una RTX 4090 (24 GB) o A100/H100 ofrecen margen para lotes mayores y contexto extendido.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en FP16 o cuantizado; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: transformers (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-2B-S1 | 2,72B | no disponible | Apache 2.0 | Agente de juego multimodal (keyboard-mouse) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Modelo multimodal generalista |
| GameScaling-0.8B-S1 | ~0,8B | no disponible | Apache 2.0 | Misma familia, menor escala |
| GameScaling-9B-S1 | ~9B | no disponible | Apache 2.0 | Misma familia, mayor escala |

La comparación con modelos de otras familias orientados a agentes de juego no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés (`language: en`), lo que limita su uso en castellano u otros idiomas.
- Al ser un fine-tuning de preentrenamiento continuado sobre videojuegos, puede degradar capacidades generalistas del modelo base fuera del dominio de juego.
- Riesgo de alucinación en la generación de texto y en la interpretación de fotogramas, especialmente fuera de los entornos virtuales vistos en entrenamiento.
- No se documentan sesgos conocidos; al entrenarse sobre datos de juego, puede reproducir sesgos presentes en dichos datos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones adicionales que conviene verificar.
- No se especifica la longitud de contexto, lo que dificulta planificar tareas de contexto largo.
- El modelo está pensado para control de teclado y ratón en entornos simulados; su uso en sistemas reales requiere validación adicional.
- El tamaño del repositorio (5,5 GB) sugiere pesos en precisión alta; conviene verificar la disponibilidad de cuantizaciones antes de desplegar en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper: https://huggingface.co/papers/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Project page: https://gamescaling.github.io
- Variante 0.8B-S1: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Variante 0.8B-S3: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Variante 2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante 9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante 9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante 27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
