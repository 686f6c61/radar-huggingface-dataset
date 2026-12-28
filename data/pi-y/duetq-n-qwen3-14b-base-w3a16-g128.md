# Pi-y/DuetQ-N-Qwen3-14B-Base-W3A16-G128

## Resumen

DuetQ-N es una versión cuantizada del modelo base Qwen3-14B-Base de Qwen, publicada por el usuario Pi-y. Aplica cuantización de pesos a 3 bits en grupos de 128 elementos (W3A16 G128) sobre 280 proyecciones de atención y MLP, manteniendo las activaciones en FP16 y sin tocar embeddings, normalizaciones ni la cabeza de lenguaje, que permanecen en FP16. El autor indica que el modelo está pensado para *text completion* (pipeline `text-generation`, con tag `conversational`).

La relevancia de esta versión radica en que reduce el peso en disco de 27,508 GiB (FP16 original) a 9,051 GiB (compresión de 3,04×) con una degradación muy contenida: WikiText-2 PPL pasa de 6,381 a 6,701 y C4 PPL de 9,784 a 10,161, con una media de seis tareas (*six-task mean*) idéntica al original (77,62 %). Frente a otros métodos de cuantización a W3A16 comparados en la model card (GPTQ, ResComp, ADMM-Q, SignRound, DuetQ-A, GuidedQuant + LNQ), DuetQ-N obtiene la mejor perplejidad en WikiText-2 y C4.

La versión incluida emplea rotaciones SpinQuant ya plegadas en los pesos y una transformada Hadamard aplicada antes de cada *down projection* del MLP; por ello requiere el cargador propietario `unpack.load_model` y no puede cargarse directamente con el cargador estándar de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-14B-Base, cuantizado) |
| Parametros totales | 14B (según el nombre del modelo base); no disponible el desglose exacto en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W3A16 G128: pesos a 3 bits en grupos de 128, activaciones FP16; 280 proyecciones cuantizadas (atención y MLP), embeddings, normalizaciones y LM head en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`duetq.safetensors`, 9.718.621.016 bytes); exportación opcional a FP16 en 8 shards densos |
| Tamano del repo | 9,7 GB |
| Modelo base | Qwen/Qwen3-14B-Base |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

DuetQ-N es una cuantización *post-training* del modelo Qwen3-14B-Base, no un entrenamiento desde cero. Cada fila de salida de las 280 proyecciones de atención y MLP se divide en grupos de 128 pesos de entrada consecutivos; a cada grupo se le asigna su propio libro de códigos no uniforme optimizado de forma independiente. Las activaciones se mantienen en FP16 y los pesos retenidos (embeddings, parámetros de normalización y cabeza de lenguaje) también permanecen en FP16.

La técnica incorpora rotaciones SpinQuant aprendidas que ya están plegadas en los pesos publicados, de modo que no deben volver a aplicarse. Además, el cargador aplica una transformada Hadamard restante antes de cada *down projection* del MLP; esta etapa se omite si se usa el cargador estándar de Transformers. El proceso de calibración emplea 128 secuencias de C4 de 2.048 tokens, las mismas que el resto de métodos comparados. Las métricas de perplejidad se miden sobre el test de WikiText-2 y 512 ventanas fijas de 2.048 tokens del conjunto de validación de C4 (row numbers y offsets documentados en `c4_windows.csv`). La evaluación de referencia se realizó con EleutherAI LM Evaluation Harness (commit `d6de81643928d653435c431bae19945d41d32520`).

## Capacidades

- Generación de texto / *text completion* (pipeline `text-generation`).
- Punto de partida para razonamiento, código y matemáticas heredados del modelo base Qwen3-14B-Base, sin ajuste específico documentado en la model card.
- No se documenta soporte de *tool calling* ni *function calling* en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües no documentadas.
- Carga mediante el cargador propietario `unpack.load_model` incluido en el repositorio.
- Exportación opcional a pesos densos FP16 mediante `unpack.py` (no recupera los pesos originales, preserva los valores cuantizados).
- Evaluación reproducible mediante `evaluate_qwen.py` con el suite `all` o `tasks`.

## Casos de uso

- **Inferencia con presupuesto de VRAM reducido**: el modelo pesa 9,051 GiB en 3 bits frente a 27,508 GiB del FP16, lo que permite desplegarlo en dos GPU de 24 GiB (según la model card, con `device="auto"` coloca 18 bloques en la primera y 22 en la segunda) o en una única GPU con capacidad suficiente.
- **Generación de texto en lotes sobre CPU/GPU**: el autor indica que el cargador de referencia expande los pesos en memoria, permitiendo ejecutar la inferencia sin escribir ficheros densos a disco; útil en pipelines de generación offline donde prima la huella de almacenamiento.
- **Evaluación comparativa de métodos de cuantización**: la model card publica tablas de PPL en WikiText-2 y C4, además de seis tareas zero-shot (ARC-E, ARC-C, HellaSwag, PIQA, WinoGrande, BoolQ) con el mismo calibrado, lo que permite reproducir y comparar variantes W2A16, W3A16, GPTQ o SignRound en condiciones controladas.
- **Base para experimentos de compresión extrema**: con la variante W2A16 disponible en el mismo autor (5,990 GiB, compresión 4,59×), DuetQ-N puede servir como punto de referencia para estudiar la frontera entre compresión y degradación de calidad.
- **Despliegue de bajo coste en entornos con almacenamiento limitado**: 9,7 GB de repo frente a decenas de GB del FP16, adecuado para nodos con disco reducido o contenedores con límite de tamaño de imagen.
- **Fine-tuning posterior sobre pesos cuantizados**: aunque la model card no lo documenta, el modelo hereda la licencia Apache 2.0 del base y puede usarse como base de partida en proyectos que requieran un Qwen3 de 14B con menor huella.

## Benchmarks y rendimiento

Resultados publicados en la model card (perplejidad menor es mejor; six-task mean mayor es mejor):

| Configuración | Pesos (GiB) | Compresión | WikiText-2 PPL ↓ | C4 PPL ↓ | Six-task mean (%) ↑ |
|---|---:|---:|---:|---:|---:|
| FP16 original | 27,508 | 1,00× | 6,381 | 9,784 | 77,62 |
| W2A16 per channel | 5,990 | 4,59× | 9,218 | 13,120 | 71,97 |
| W2A16 G128 | 6,744 | 4,08× | 8,670 | 12,552 | 72,42 |
| **W3A16 G128 (incluida)** | 9,051 | 3,04× | 6,701 | 10,161 | 77,62 |

Comparación frente a otros métodos a W3A16 G128 (mismo calibrado: 128 secuencias de C4 de 2.048 tokens):

| Método | WikiText-2 PPL ↓ | C4 PPL ↓ | Six-task mean (%) ↑ |
|---|---:|---:|---:|
| GPTQ | 7,447 | 10,772 | 74,95 |
| ResComp | 6,963 | 10,477 | 76,36 |
| ADMM-Q | 6,888 | 10,332 | 77,12 |
| SignRound | 7,066 | 10,533 | 76,73 |
| DuetQ-A | 6,802 | 10,275 | 77,65 |
| GuidedQuant + LNQ | 6,812 | 10,249 | 77,26 |
| DuetQ-N | 6,701 | 10,161 | 77,62 |

Desglose por tarea (zero-shot accuracy, %):

| Configuración | ARC-E | ARC-C | HellaSwag | PIQA | WinoGrande | BoolQ |
|---|---:|---:|---:|---:|---:|---:|
| FP16 original | 81,99 | 59,22 | 81,45 | 81,99 | 74,35 | 86,76 |
| W2A16 per channel | 79,17 | 52,13 | 70,16 | 78,13 | 71,03 | 81,19 |
| W2A16 G128 | 80,13 | 53,33 | 71,70 | 79,00 | 72,61 | 77,77 |
| W3A16 G128 | 83,50 | 60,49 | 79,93 | 81,28 | 74,74 | 85,78 |

Conviene señalar que en la comparativa de métodos el autor indica que GPTQ y SignRound usan el modelo base original, mientras que el resto comparte rotaciones SpinQuant aprendidas; DuetQ-A usa niveles equiespaciados y DuetQ-N optimiza los niveles de forma independiente. La variante GuidedQuant + LNQ agrupada es una extensión G128 implementada por el autor.

## Requisitos de hardware

- **VRAM estimada para inferencia**: la model card indica explícitamente que se necesitan dos GPU de 24 GiB o una única GPU con espacio suficiente para los 27,51 GiB de pesos y búferes de ejecución (el total en memoria incluye los pesos expandidos, no solo el fichero cuantizado de 9,051 GiB).
- **GPU recomendadas por modelo**: la model card cita dos GPU de 24 GiB (por ejemplo RTX 4090, A5000, L4) con colocación automática de 18 y 22 bloques respectivamente, o una GPU única con más de 27,51 GiB disponibles (A100 40/80 GiB, H100).
- **Ajuste en GPU de consumo**: con dos RTX 4090 de 24 GiB es viable según las instrucciones del autor; con una sola GPU de consumo no cabe por los 27,51 GiB de pesos más búferes.
- **Opciones de despliegue**: el autor documenta un cargador propio `unpack.load_model` con PyTorch 2.5.1 (CUDA 12.4), Transformers 4.57.6, tokenizers 0.22.2, safetensors 0.4.5 y accelerate 1.10.1. Usa `fast-hadamard-transform` en CUDA si está disponible y cae a PyTorch en caso contrario. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- **Exportación FP16**: `unpack.py --input . --output ../qwen3-w3-expanded` requiere al menos 29 GiB de disco libre y escribe 8 shards densos.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuetQ-N Qwen3-14B-Base W3A16 G128 | 14B (base) | No disponible | WikiText-2 PPL 6,701; C4 PPL 10,161; six-task 77,62 % | Apache 2.0 | Hugging Face (Pi-y) |
| Qwen3-14B-Base FP16 original | 14B | No disponible en la info | WikiText-2 PPL 6,381; C4 PPL 9,784; six-task 77,62 % | Apache 2.0 | Hugging Face (Qwen) |
| DuetQ-N W2A16 per channel | 14B (base) | No disponible | WikiText-2 PPL 9,218; C4 PPL 13,120; six-task 71,97 % | Apache 2.0 | Hugging Face (Pi-y) |
| DuetQ-N W2A16 G128 | 14B (base) | No disponible | WikiText-2 PPL 8,670; C4 PPL 12,552; six-task 72,42 % | Apache 2.0 | Hugging Face (Pi-y) |

Frente a otras técnicas de cuantización W3A16 (GPTQ, ResComp, ADMM-Q, SignRound, DuetQ-A, GuidedQuant + LNQ), DuetQ-N obtiene la mejor perplejidad publicada en WikiText-2 y C4 dentro de la comparativa del autor, con un six-task mean de 77,62 % frente al 77,65 % de DuetQ-A. El modelo base Qwen3-14B-Base mantiene el mismo six-task mean (77,62 %) que DuetQ-N, con PPL ligeramente inferior.

## Limitaciones y advertencias

- **Cargador obligatorio**: no usar el cargador estándar de Transformers; hay que emplear `unpack.load_model`, que aplica la transformada Hadamard restante antes de cada *down projection*. Omitirla altera los resultados.
- **Rotaciones ya plegadas**: las rotaciones SpinQuant están incorporadas en los pesos; volver a aplicarlas degrada la salida.
- **Pérdida de calidad respecto al FP16**: WikiText-2 PPL empeora de 6,381 a 6,701 (+5,0 %) y C4 PPL de 9,784 a 10,161 (+3,9 %); en tareas individuales, ARC-C baja de 59,22 a 60,49 (mejora) pero BoolQ baja de 86,76 a 85,78 y HellaSwag de 81,45 a 79,93.
- **Exportación FP16 sin recuperación**: la expansión a 8 shards densos preserva los valores cuantizados, no recupera los pesos pretrenados originales.
- **Idiomas no documentados**: no hay información sobre cobertura multilingüe.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene verificar que las dependencias (Transformers, CUDA, `fast-hadamard-transform`) tienen licencias compatibles.
- **Fecha de creación**: el repositorio se creó el 2026-12-28; a la fecha de la ficha tiene 0 descargas y 0 likes, por lo que hay poca evidencia de validación de la comunidad.
- **Contexto y longitudes máximas**: no documentados en la información proporcionada; conviene consultar la model card del base Qwen3-14B-Base antes de asumir longitudes de contexto concretas.
- **Rendimiento de backend**: la model card advierte que las diferencias de hardware y de backend pueden afectar a los resultados; las métricas publicadas corresponden a un entorno concreto (Linux, Python 3.11, CUDA, PyTorch 2.5.1).
- **Métricas limitadas**: los benchmarks consisten en perplejidad y seis tareas zero-shot; no se publican resultados de razonamiento, código o matemáticas que permitan validar la degradación en esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pi-y/DuetQ-N-Qwen3-14B-Base-W3A16-G128
- Modelo base Qwen3-14B-Base: https://huggingface.co/Qwen/Qwen3-14B-Base/tree/0b0bd3732e2c374d483664439ea334928b65f304
- Variante W2A16 per channel: https://huggingface.co/Pi-y/DuetQ-N-Qwen3-14B-Base-W2A16
- SpinQuant (repositorio de referencia): https://github.com/facebookresearch/SpinQuant
- fast-hadamard-transform: https://github.com/Dao-AILab/fast-hadamard-transform
- EleutherAI LM Evaluation Harness: https://github.com/EleutherAI/lm-evaluation-harness
- Licencia (en el repositorio): sección `LICENSE` del modelo
