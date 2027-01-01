# spacenets/qwen3.5-4b-chess-qlora

## Resumen

El repositorio `spacenets/qwen3.5-4b-chess-qlora` contiene un adaptador LoRA cuantizado de 4 bits (QLoRA) sobre el modelo base `Qwen/Qwen3.5-4B`, entrenado mediante SFT supervisado para predecir movimientos de ajedrez en notación UCI a partir de posiciones en formato FEN. No es un modelo independiente, sino un adaptador PEFT (de aproximadamente 0,2 GB) que debe cargarse sobre los pesos del modelo base mediante `PeftModel`. Ha sido publicado por el usuario `spacenets` como parte de una serie experimental de cinco modelos de tamaño 4B comparados en la misma tarea (ajedrez UCI).

Su relevancia es limitada pero clara: sirve como estudio de caso reproducible de ajuste fino QLoRA de bajo coste (6 pasos de optimización, 176 posiciones de apertura, 14.997 tokens) sobre un modelo multimodal de Qwen, y demuestra cómo integrar un adaptador LoRA con un libro de aperturas (`opening_book.json`) y registros de evaluación contra Stockfish. La evaluación muestra que el adaptador queda muy por detrás de un enfoque basado en heurísticas para el modelo base: frente a un jugador aleatorio obtiene 0,475 de puntuación (0–19–1) mientras el modelo base con un arnés táctico de prompt alcanza 0,800 (12–8–0), y frente a Stockfish con Elo 1320 pierde las 20 partidas en ambos casos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5 con capas de atención lineal gated delta-net y MLP; el adaptador se aplica a módulos lineales (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj` y proyecciones estándar de atención y MLP) |
| Parámetros totales | No disponible (el adaptador tiene tamaño de repo de 0,2 GB; el modelo base tiene 4B en su nombre pero no se detalla su conteo exacto) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información del adaptador; el entrenamiento usó `max_length=256` |
| Tipos de cuantización | QLoRA 4-bit NF4 con doble cuantización (`bnb_4bit_use_double_quant=True`) durante el entrenamiento; el adaptador puede fusionarse en el modelo base en fp16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json`; archivos de tokenizador (`tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`) |

Configuración LoRA:

| Parámetro | Valor |
|---|---|
| Rango (`r`) | 16 |
| Alpha (`lora_alpha`) | 32 |
| Dropout | 0,05 |
| `bias` | `none` |
| `task_type` | `CAUSAL_LM` |
| `target_modules` | `all-linear` |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3.5-4B`, cargado con `AutoModelForMultimodalLM`. El ajuste se realiza con QLoRA: el modelo base se cuantiza a 4 bits NF4 con doble cuantización y se aplican adaptadores LoRA de rango 16 y alpha 32 sobre todos los módulos lineales, incluidos los de las capas de atención lineal gated delta-net características de Qwen3.5. El entrenamiento se ejecuta en GPUs de Kaggle con `SFTTrainer` de TRL en modo `completion_only_loss=True` sobre texto plano de prompt.

El conjunto de datos es un PGN de aperturas con 176 posiciones de entrenamiento, 17 de validación y 66 de prueba. El entrenamiento se extiende 1 época con 6 pasos de optimización, 14.997 tokens vistos, `max_length=256`, optimizador `paged_adamw_8bit`, programación de LR coseno y `lr=1e-4`. En el paso 6 se obtiene `eval_loss=1.108` y una precisión media de token de 61,1%. El repositorio incluye además `opening_book.json` (libro de aperturas por votación mayoritaria de 24 posiciones), `training_manifest.json`, `trainer_state.json`, los logs de evaluación (`eval/results.jsonl`, `eval/games.pgn`) y el cuaderno original de entrenamiento (`training_notebook.ipynb`).

## Capacidades

- Generación de texto y predicción de movimientos de ajedrez en notación UCI a partir de una posición dada en FEN.
- Salida restringida a un único movimiento, siguiendo el formato de prompt exacto: instrucción + línea `FEN: <fen>` + `Move:`.
- Capacidad multimodal heredada del modelo base (`AutoModelForMultimodalLM`), aunque no se documenta su uso en el adaptador.
- Ajuste de seguimiento de instrucciones estructurales sencillas (devolver solo la cadena UCI) gracias al SFT sobre este formato.
- Integración con un libro de aperturas externo por búsqueda en `opening_book.json` y con Stockfish para evaluación.
- No se documentan soporte de tool calling, capacidades de agente, modo de razonamiento (etiquetas think) ni otras capacidades específicas.

## Casos de uso

- Validación de pipelines de QLoRA en modelos de 4B: el repositorio sirve como ejemplo reproducible de configuración LoRA, `SFTTrainer` y evaluación para equipos que quieran replicar el flujo en GPUs de consumo o Kaggle.
- Motor de sugerencia de aperturas en asistentes de ajedrez: consultando `opening_book.json` (24 posiciones) antes de invocar al adaptador, se puede ofrecer la jugada de libro cuando la posición está en la tabla.
- Prueba de integración de modelos de lenguaje en interfaces de tableros: el formato de prompt FEN → UCI encaja directamente en un servicio que convierte el estado de un tablero en una llamada al modelo y valida la legalidad del movimiento con `python-chess`.
- Generación de datos sintéticos de partidas para evaluación comparativa: el script y los PGN de `eval/games.pgn` permiten reproducir torneos cortos contra jugadores aleatorios o Stockfish con Elo controlado.
- Investigación sobre el impacto del tamaño del dataset en SFT: la serie de cinco adaptadores del mismo autor permite comparar 176, 571, 10.000 y 34.500 posiciones con pérdidas finales de 1,108, 0,829, 0,908 y 1,176 respectivamente.
- Docencia y talleres sobre ajuste fino eficiente: por su costo de entrenamiento (6 pasos, 14.997 tokens) y trazas completas, resulta adecuado para explicar el ciclo completo de preparación de datos PGN, entrenamiento, evaluación y publicación en Hugging Face.

## Benchmarks y rendimiento

Métricas de entrenamiento y validación del adaptador:

| Métrica | Valor |
|---|---|
| `eval_loss` (paso 6) | 1,108 |
| `eval_mean_token_accuracy` | 61,1% |
| Pasos de optimización | 6 |
| Tokens vistos | 14.997 |

Evaluación con partidas (`eval/results.jsonl`, modo `legal_rank`, 40 partidas):

| Oponente | Partidas | V–E–D | Puntuación | Media de plies |
|---|---|---|---|---|
| Jugador aleatorio legal | 20 | 0–19–1 | 0,475 | 242,4 |
| Stockfish (Elo UCI 1320) | 20 | 0–0–20 | 0,000 | 38,7 |

Para comparación, el modelo base `Qwen/Qwen3.5-4B` con un arnés de prompt con tablero ASCII, avisos de piezas colgadas, avisos de mate en 1 y comprobación de blunder a 1 ply obtiene 12–8–0 (0,800) frente a aleatorio y 0–0–20 frente a Stockfish 1320.

## Requisitos de hardware

- VRAM estimada: el adaptador por sí solo ocupa 0,2 GB; el modelo base `Qwen/Qwen3.5-4B` en fp16 requiere del orden de 8 GB de VRAM para pesos, más memoria de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 8–10 GB de VRAM para fp16 (RTX 3080/3090, RTX 4070/4080/4090, A10, L4); A100 o H100 si se quiere margen y batching alto. El entrenamiento original se realizó en GPUs de Kaggle con QLoRA 4-bit NF4, que reduce la huella del base a unos 2–3 GB.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080, RTX 4090, siempre y cuando se respete el presupuesto de memoria para el modelo base más el adaptador fusionado.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card, con `merge_and_unload()`), vLLM o TGI tras fusionar el adaptador en el base; llama.cpp/Ollama no están documentados para esta combinación. El modelo base se carga con `AutoModelForMultimodalLM`, lo que puede limitar compatibilidad con herramientas que no soporten esa clase.
- Latencia y throughput: no disponibles; la generación se configura con `max_new_tokens=8` y `do_sample=False`, lo que implica inferencia muy corta por llamada.

## Comparativa con modelos similares

Adaptadores de la misma serie del autor sobre modelos de 4B, todos con QLoRA 4-bit NF4 y SFT:

| Repositorio | Modelo base | LoRA | Pasos | Alcance del entrenamiento | Pérdida final |
|---|---|---|---|---|---|
| `spacenets/qwen3.5-4b-chess-qlora` | `Qwen/Qwen3.5-4B` | r=16, α=32 | 6 | 176 posiciones de apertura (1 época) + libro | eval 1,108 |
| `spacenets/nemotron-mini-4b-chess-qlora` | `nvidia/Nemotron-Mini-4B-Instruct` | r=32, α=64 | 540 | ~34,5k posiciones solo ganadoras con movimientos legales en el prompt | train 1,176 |
| `spacenets/gemma-3-4b-chess-qlora` | `google/gemma-3-4b-it` | r=16, α=32 | 502 | 10k posiciones de Lichess Elite (1 época) | train 0,915 / eval 0,908 |
| `spacenets/qwen3-4b-chess-qlora` | `Qwen/Qwen3-4B` | r=16, α=32 | 100 | Lichess Elite 2020-08 (8,28k train) | train 2,634 / eval 2,684 |
| `spacenets/phi-4-mini-chess-qlora` | `microsoft/Phi-4-mini-instruct` | r=16, α=32 | 36 | 571 posiciones de apertura (1 época) + libro | eval 0,829 |

Comparativa con alternativas de la misma categoría (modelos de lenguaje aplicados a ajedrez): no se dispone de información en el material proporcionado sobre otros adaptadores de ajedrez de terceros; las únicas referencias disponibles son las del propio autor. Frente al modelo base sin ajuste con arnés táctico, el adaptador obtiene peor puntuación (0,475 frente a 0,800 vs aleatorio), lo que indica que el SFT con 6 pasos no mejora al base en este caso.

## Limitaciones y advertencias

- Dataset extremadamente pequeño: 176 posiciones de apertura y 6 pasos de optimización; el propio autor lo describe como experimento de validación de pipeline, no como jugador de ajedrez autónomo.
- Rendimiento pobre: 0,475 de puntuación frente a un jugador aleatorio (0 victorias, 19 tablas, 1 derrota) y 0–20 frente a Stockfish 1320; no debe desplegarse como motor de ajedrez sin un motor externo (Stockfish) o el libro de aperturas.
- El prompt debe respetarse literalmente (instrucción + `FEN:` + `Move:`); desviaciones del formato pueden degradar la salida, y la salida debe validarse con `python-chess` por si el modelo emite jugadas ilegales.
- Licencia no disponible en la metadata pública de Hugging Face; no se puede confirmar el uso comercial del modelo base ni del adaptador sin consultar la licencia de `Qwen/Qwen3.5-4B` y del repositorio del autor.
- Idiomas soportados no disponibles; el entrenamiento se realizó únicamente con prompts en inglés y salidas UCI.
- Longitud de contexto no documentada para el adaptador; el entrenamiento usó `max_length=256`, por lo que no se ha verificado comportamiento con contextos largos.
- Riesgo de alucinación de jugadas: en el modo `legal_rank` que se describe en los logs, parte del rendimiento depende de heurísticas externas para filtrar movimientos ilegales.
- El repositorio no ha recibido descargas ni likes en el momento de la consulta, por lo que carece de validación comunitaria; las conclusiones se basan solo en los datos del autor.
- Dependencia de `AutoModelForMultimodalLM` para cargar el base: no se garantiza compatibilidad con librerías que esperen `AutoModelForCausalLM`.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/spacenets/qwen3.5-4b-chess-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador Nemotron-Mini-4B: https://huggingface.co/spacenets/nemotron-mini-4b-chess-qlora
- Adaptador Gemma-3-4B: https://huggingface.co/spacenets/gemma-3-4b-chess-qlora
- Adaptador Qwen3-4B: https://huggingface.co/spacenets/qwen3-4b-chess-qlora
- Adaptador Phi-4-mini: https://huggingface.co/spacenets/phi-4-mini-chess-qlora
- Librería PEFT: https://huggingface.co/docs/peft
- Librería TRL: https://huggingface.co/docs/trl
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Paper QLoRA: https://arxiv.org/abs/2305.14314
