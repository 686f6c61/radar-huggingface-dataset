# spacenets/gemma-3-4b-chess-qlora

## Resumen

`spacenets/gemma-3-4b-chess-qlora` es un adaptador LoRA entrenado con QLoRA (4 bits NF4) sobre `google/gemma-3-4b-it`, publicado por el usuario `spacenets` en Hugging Face. Su objetivo es la predicción de jugadas de ajedrez en notación UCI: recibe una posición en formato FEN y devuelve exactamente una jugada legal como respuesta. Forma parte de una serie experimental de cinco adaptadores de modelos de la clase 4B comparados bajo el mismo cámbrico de fine-tuning (QLoRA + TRL `SFTTrainer`).

El adaptador se entrenó durante una época completa (502 pasos) sobre 10.000 posiciones únicas extraídas de partidas de Lichess Elite, con una partición aproximadamente 83 % / 8 % / 9 % para entrenamiento, validación y test. La pérdida final es de `0.915` en entrenamiento y `0.908` en validación, con una precisión a nivel de token del 63-64 % en el conjunto de evaluación.

Es relevante porque demuestra que un adaptador de bajo rango (r=16) sobre un modelo base de 4.000 millones de parámetros puede aprender una tarea de dominio estrecha (selección de jugada) con recursos de consumo, y sirve como referencia reproducible de un pipeline QLoRA completo con métricas, notebook y artefactos de entrenamiento incluidos. El repositorio ocupa 0,1 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, `Gemma3ForConditionalGeneration`) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base; adaptador LoRA de bajo rango (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (entrenamiento con `max_length=256`) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (`bnb_4bit_use_double_quant=True`) para el entrenamiento e inferencia del ejemplo |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`adapter_model.safetensors`) |
| Modelo base | `google/gemma-3-4b-it` |
| Configuracion LoRA | r=16, alpha=32, dropout=0.05, `target_modules="all-linear"`, `task_type="CAUSAL_LM"` |
| Libreria | PEFT (`peft`), Transformers, TRL |
| Pipeline | `text-generation` |
| Tamano del repositorio | 0,1 GB |
| Tarea | Prediccion de jugada de ajedrez en UCI a partir de FEN |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer multimodal de Google (la clase `Gemma3ForConditionalGeneration`), con LoRA insertado en todas las capas lineales (`target_modules="all-linear"`), rango 16 y alpha 32. El fine-tuning se realizó con QLoRA de 4 bits NF4 empleando cuantización de doble precisión y `attn_implementation="eager"`. El entrenamiento usó el `SFTTrainer` de TRL con `completion_only_loss=True` y `loss_type="nll"`, es decir, la pérdida se calcula solo sobre los tokens de la respuesta (la jugada), no sobre el prompt.

Los datos provienen de 10.000 posiciones FEN únicas extraídas de partidas de Lichess Elite, con una partición realizada por hash de partida (aproximadamente 83 % entrenamiento, 8 % validación y 9 % test) para evitar fugas entre posiciones del mismo juego. Se entrenó una época con 502 pasos, tamaño de lote efectivo 16, `max_length=256` (734.867 tokens en total), optimizador `paged_adamw_8bit`, programación de LR coseno con `lr=1e-4`, 15 pasos de warmup y `weight_decay=0.01`. El prompt de entrenamiento envuelve la posición FEN en la plantilla de chat de Gemma 3 mediante `processor.apply_chat_template` y pide "exactamente una jugada en notación UCI y nada más".

La serie experimental a la que pertenece este adaptador compara cinco modelos de la clase 4B (Nemotron-Mini-4B-Instruct, Gemma-3-4b-it, Qwen3-4B, Phi-4-mini-instruct y Qwen3.5-4B) con el mismo tipo de QLoRA; este adaptador es el que mejor pérdida de evaluación reporta de la serie (`0.908`), aunque la comparación no es estrictamente homogénea porque el número de pasos y el alcance de datos difieren entre los cinco.

## Capacidades

- Predicción de jugada de ajedrez en notación UCI a partir de una posición FEN, devolviendo una única jugada como texto.
- Recepción de la posición dentro de la plantilla de chat de Gemma 3 mediante `processor.apply_chat_template`.
- Generación de texto autoregresiva con la interfaz estándar de Transformers (`model.generate`).
- Soporte de carga mediante PEFT (`PeftModel.from_pretrained`) sobre el modelo base cuantizado en 4 bits NF4.
- No se documenta soporte de tool calling, function calling, uso como agente, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking) en la información disponible.
- No hay datos de capacidades multilingues ni de otros idiomas distintos del inglés (el prompt de entrenamiento está en inglés).

## Casos de uso

- Predicción de jugadas de ajedrez en un motor o tutor: dado un FEN, el adaptador devuelve una jugada UCI que puede alimentar un tablero `chess.Board` y servir como sugerencia en un analizador de partidas.
- Generación de datasets sintéticos etiquetados: el modelo puede usarse para proponer jugadas candidatas sobre posiciones de un PGN, que luego se validan con un motor como Stockfish.
- Evaluación de técnicas de fine-tuning: el repositorio incluye `trainer_state.json` y un notebook de entrenamiento, por lo que sirve como referencia reproducible de un pipeline QLoRA+SFT con origende datos real.
- Prototipado educativo de NLP aplicado a ajedrez: un caso de estudio para enseñar cómo adaptar un LLM de 4B a una tarea de dominio estrecha con recursos de GPU de consumo.
- Investigación sobre errores de LLM en dominios de reglas formales: al pedir la jugada en UCI, se pueden medir tasas de jugadas ilegales, alucinaciones de casillas o formatos incorrectos sobre el conjunto de test.
- Integración en pipelines de extracción de datos de ajedrez: completar o filtrar posiciones de un corpus PGN basándose en la jugada predicha como heurística de calidad.
- Banco de pruebas de cuantización: comparar la calidad de la predicción bajo distintas configuraciones de bits y preparaciones (NF4 frente a FP16) sobre el mismo adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta curvas de pérdida y precisión a nivel de token del propio entrenamiento:

| Paso | Perdida train | Precision token train | Perdida eval | Precision token eval |
|---:|---:|---:|---:|---:|
| 10 | 7.845 | 17,7 % | — | — |
| 20 | 1.645 | 38,6 % | — | — |
| 50 | 1.364 | 47,3 % | — | — |
| 100 | 1.168 | 55,6 % | 1.157 | 56,4 % |
| 200 | 1.019 | 59,7 % | 1.027 | 61,3 % |
| 300 | 0.914 | 64,9 % | 0.943 | 63,5 % |
| 400 | 0.912 | 64,1 % | 0.910 | 64,2 % |
| 500 | 0.915 | 63,0 % | 0.908 | 64,2 % |
| 502 | — | — | 0.908 | 64,1 % |

La precisión a nivel de token no equivale a tasa de jugadas correctas ni a tasa de jugadas legales; la model card no reporta esas métricas.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en 4 bits NF4 consume aproximadamente 2,5-3,5 GB de pesos, más overhead de activaciones y del adaptador; el repositorio de adaptador ocupa 0,1 GB, por lo que cabe en GPUs de consumo de 8 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070), y con margen amplio en A100, H100 o una RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más si se carga el modelo base en cuantización 4 bits NF4 como en el ejemplo de la model card.
- Opciones de despliegue: Transformers + PEFT (flujo usado en la model card), `peft` con `BitsAndBytesConfig`. No se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponibles. La generación del ejemplo está limitada a `max_new_tokens=12` y decodificación greedy (`do_sample=False`), lo que da una idea de la salida esperada (jugada corta en UCI) pero no de la latencia real.
- El ejemplo de uso recomienda `torch_dtype=torch.float16` y `device_map="auto"`.

## Comparativa con modelos similares

Comparativa con los otros adaptadores de la misma serie experimental de 4B entrenados para predicción de jugada:

| Repositorio | Modelo base | Rango LoRA | Pasos | Alcance del entrenamiento | Perdida final |
|---|---|---|---:|---|---|
| `spacenets/nemotron-mini-4b-chess-qlora` | Nemotron-Mini-4B-Instruct | r=32, alpha=64 | 540 | ~34,5k posiciones, solo ganadores | train: 1.176 |
| `spacenets/gemma-3-4b-chess-qlora` (este) | gemma-3-4b-it | r=16, alpha=32 | 502 | 10k posiciones de Lichess Elite (1 epoca) | train: 0.915 / eval: 0.908 |
| `spacenets/qwen3-4b-chess-qlora` | Qwen3-4B | r=16, alpha=32 | 100 | Lichess Elite 2020-08 (8,28k train) | train: 2.634 / eval: 2.684 |
| `spacenets/phi-4-mini-chess-qlora` | Phi-4-mini-instruct | r=16, alpha=32 | 36 | 571 posiciones de apertura | eval: 0.829 |
| `spacenets/qwen3.5-4b-chess-qlora` | Qwen3.5-4B | r=16, alpha=32 | 6 | 176 posiciones de apertura | eval: 1.108 |

Las cifras no son directamente comparables entre filas: cambian el número de pasos, el número de posiciones y el criterio de partición. La comparación con motores de ajedrez clásicos (Stockfish, Leela Chess Zero) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La licencia del adaptador no está disponible; además, el modelo base `google/gemma-3-4b-it` requiere aceptar la licencia de Google Gemma en Hugging Face, con las restricciones que imponga dicha licencia en uso comercial.
- El adaptador solo aprende a emitir una jugada en UCI a partir de un FEN y un prompt de entrenamiento concretos; fuera de ese formato, el comportamiento no está documentado.
- La precisión reportada es a nivel de token (63-64 % en evaluación); no se ha reportado la tasa de jugadas legales ni la calidad de la jugada frente a un motor, por lo que no puede asumirse que las jugadas generadas sean siempre legales o fuertes.
- El entrenamiento se realizó con `max_length=256`, lo que limita la longitud de secuencias vista durante el fine-tuning aunque el contexto nominal del modelo base sea mayor.
- El modelo no dispone de búsqueda ni evaluación de posiciones: no sustituye a un motor de ajedrez y no se recomienda como referencia de nivel de juego.
- No hay información sobre idiomas distintos del inglés ni sobre sesgos específicos.
- Riesgo de alucinación: el modelo puede generar jugadas en formato UCI inválido o mover piezas de forma ilegal en posiciones concretas; conviene validar la salida con `chess.Board` antes de usarla.
- El repositorio no registra descargas ni "likes" y el adaptador es de publicación reciente; no hay evidencia de uso externo en producción.
- La versión de `transformers`, `peft` y `bitsandbytes` del ejemplo puede requerir instalación específica; el autor no documenta versiones fijadas.
- El ejemplo pide `torch_dtype=torch.float16` y carga el modelo base en 4 bits; cargar el adaptador en otro tipo de cuantización o en FP16 completo no está documentado y podría degradar la calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spacenets/gemma-3-4b-chess-qlora
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-3-4b-it
- Adapter similar en la misma serie: https://huggingface.co/spacenets/nemotron-mini-4b-chess-qlora
- Otro adaptador de la serie: https://huggingface.co/spacenets/qwen3-4b-chess-qlora
- Otro adaptador de la serie: https://huggingface.co/spacenets/phi-4-mini-chess-qlora
- Otro adaptador de la serie: https://huggingface.co/spacenets/qwen3.5-4b-chess-qlora
- Artefactos incluidos en el repo: `adapter_model.safetensors`, `adapter_config.json`, `trainer_state.json`, `training_notebook.ipynb` (presentes en el propio repositorio).
- No se han encontrado en la información disponible papers, blogs ni demos adicionales.
