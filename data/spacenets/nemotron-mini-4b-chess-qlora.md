# spacenets/nemotron-mini-4b-chess-qlora

## Resumen

`spacenets/nemotron-mini-4b-chess-qlora` es un adaptador LoRA cuantizado en 4 bits (QLoRA, NF4) entrenado mediante supervisión (SFT) sobre el modelo base `nvidia/Nemotron-Mini-4B-Instruct`, de 4.000 millones de parámetros. Lo desarrolla el usuario de Hugging Face `spacenets` y su objetivo es predecir jugadas de ajedrez en notación UCI a partir de una posición dada en formato FEN, el turno de juego y la lista ordenada de movimientos legales.

Forma parte de una serie experimental de cinco adaptadores QLoRA de clase 4B comparados entre sí (con bases Gemma 3 4B, Qwen3 4B, Phi-4-mini y Qwen3.5 4B), todos orientados a la predicción de jugadas UCI. El adaptador se entrenó en GPUs T4 de Kaggle con 540 pasos de optimización sobre unos 34.500–36.000 posiciones extraídas de partidas PGN, con una pérdida de entrenamiento final de 1,176.

Su relevancia es metodológica más que práctica: sirve como referencia reproducible de cómo un modelo de lenguaje pequeño puede ajustarse con QLoRA para una tarea estructurada de dominio (motor de ajedrez basado en LLM), y como base para experimentos de comparación entre arquitecturas de 4B en el mismo corpus. No hay resultados de benchmarks públicos ni métricas de fuerza de juego (Elo, precisión top-1) publicadas en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Nemotron-Mini-4B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 4.000 millones en el modelo base (el adaptador LoRA ocupa 0,2 GB en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó `max_len=384` |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (`bnb_4bit_use_double_quant=True`), computo en fp16 |
| Idiomas soportados | no disponible (la tarea es de dominio: notacion UCI/FEN, independiente del idioma) |
| Licencia | no disponible |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA) + `adapter_config.json`; requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/Nemotron-Mini-4B-Instruct`, un transformer causal de 4B parámetros. El ajuste se realiza con QLoRA en 4 bits NF4 (`r=32`, `lora_alpha=64`, `lora_dropout=0.05`, `bias="none"`, `task_type="CAUSAL_LM"`) sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj` y `down_proj`; la model card indica que el MLP de Nemotron no es *gated*, razón por la que no aparece `gate_proj`. La pérdida es entropía cruzada solo sobre la completación (los tokens del prompt se enmascaran con `-100`).

El dataset se compone de hasta 36.000 posiciones muestreadas de partidas PGN (3 posiciones por partida, `ply >= 6`, movimientos del ganador y tablas), con una partición train/val/test a nivel de partida de 96 %/2 %/2 %. El entrenamiento usa `paged_adamw_8bit`, schedule coseno, `lr=2e-4`, `warmup_steps=30`, una época y 540 pasos de optimizador con batch efectivo de 64 en 2×T4 (`grad_accum=32`, `max_len=384`). El formato de prompt es `FEN: ... / Side: ... / Legal: ... / Best move:` y el objetivo es `" " + <uci_move> + <eos>`. No hubo RLHF ni DPO.

## Capacidades

- Generación de texto con fine-tuning específico para predicción de jugadas de ajedrez en notación UCI.
- Recepción de posición FEN, turno de juego y lista ordenada de movimientos legales, y devolución de una jugada UCI.
- El cuaderno de entrenamiento incluye un *scorer* de verosimilitud sobre movimientos legales (`score_moves`) y un envoltorio táctico de mate en uno / evitación de mate en uno a 1 ply.
- Capacidades generales heredadas del modelo base (`nvidia/Nemotron-Mini-4B-Instruct`): generación de texto conversacional en formato instruct. No se documentan en esta ficha.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada para el adaptador.
- Capacidades multilingües: no disponible.
- Capacidad especial: el adaptador está restringido al dominio del ajedrez; fuera de ese formato de prompt su comportamiento no está documentado.

## Casos de uso

- Generación de jugadas en prototipos de motores basados en LLM: dado un `chess.Board()`, se construye el prompt con FEN, turno y movimientos legales y se obtiene una jugada UCI con `max_new_tokens=8` y decodificación greedy. El adaptador ha sido entrenado exactamente en ese formato, lo que reduce la probabilidad de emitir jugadas ilegales frente a un modelo no ajustado.
- Análisis replicable de posiciones desde PGN: a partir de partidas en formato PGN (donde el dataset de entrenamiento se muestreó con 3 posiciones por partida y `ply >= 6`), se puede puntuar cada posición y comparar la jugada predicha con la jugada real del ganador.
- Estudio comparativo de arquitecturas de 4B: el adaptador forma parte de una serie de cinco modelos (Gemma 3 4B, Qwen3 4B, Phi-4-mini y Qwen3.5 4B) con el mismo pipeline QLoRA, útil para evaluar qué base aprende mejor una tarea estructurada bajo un presupuesto de cómputo de 2×T4.
- Envoltorio táctico en pipelines de ajedrez: el cuaderno de entrenamiento incluye un comprobador de mate en uno y evitación de mate en uno a 1 ply que puede envolver la salida del modelo antes de aplicarla.
- Extracción y validación de formatos FEN/UCI en herramientas de ajedrez: el formato de prompt fijo (`FEN`, `Side`, `Legal`, `Best move`) sirve como plantilla para construir validadores de consistencia entre la jugada emitida y la lista de legales.
- Educación y demostración de QLoRA sobre GPUs consumer/T4: con un adaptador de 0,2 GB y 540 pasos, el pipeline completo (cuantización NF4, `PeftModel.from_pretrained`, inferencia) es reproducible en hardware modesto como ejemplo de ajuste de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica publicada es la curva de pérdida de entrenamiento (entropía cruzada de completación, `trainer_state.json`, checkpoint 540): 2,008 en el paso 10, 1,327 en el paso 50, 1,257 en el paso 200, 1,214 en el paso 400 y 1,176 en el paso 540. No hay datos de precisión top-1 sobre movimientos legales, Elo de juego ni comparativas cuantitativas con los otros adaptadores de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4-bit NF4 con doble cuantización ocupa aproximadamente 2–2,5 GB de pesos, más overhead de activaciones y KV cache; en la práctica el conjunto cabe en GPUs con 8–12 GB.
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM. El entrenamiento se realizó en 2×T4 de Kaggle (16 GB cada una, ~32 GB en total). Para inferencia, una RTX 4090 (24 GB) deja margen amplio; una A100 o H100 es sobredimensionada para la tarea.
- Cabe en GPU consumer: sí, con 8 GB de VRAM o más (RTX 3060 8 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090, etc.) usando cuantización 4-bit.
- Opciones de despliegue: la model card solo documenta el flujo con `transformers` + `BitsAndBytesConfig` + `peft.PeftModel` (4-bit NF4, fp16) y `device_map="auto"`. No se ha publicado configuración para vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput estimados: no disponible. La generación en el ejemplo de uso está limitada a `max_new_tokens=8` con decodificación greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Entrenamiento | Loss final | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `spacenets/nemotron-mini-4b-chess-qlora` | `nvidia/Nemotron-Mini-4B-Instruct` | 4B | no disponible (`max_len=384` en entrenamiento) | r=32, α=64; 540 pasos; ~34,5k posiciones | train: 1,176 | no disponible | HF (PEFT) |
| `spacenets/gemma-3-4b-chess-qlora` | `google/gemma-3-4b-it` | 4B | no disponible | r=16, α=32; 502 pasos; 10k posiciones de Lichess Elite | train: 0,915 / eval: 0,908 | no disponible | HF |
| `spacenets/qwen3-4b-chess-qlora` | `Qwen/Qwen3-4B` | 4B | no disponible | r=16, α=32; 100 pasos; 8,28k posiciones de Lichess Elite | train: 2,634 / eval: 2,684 | no disponible | HF |
| `spacenets/phi-4-mini-chess-qlora` | `microsoft/Phi-4-mini-instruct` | ~3,8B | no disponible | r=16, α=32; 36 pasos; 571 posiciones de aperturas | eval: 0,829 | no disponible | HF |
| `spacenets/qwen3.5-4b-chess-qlora` | `Qwen/Qwen3.5-4B` | 4B | no disponible | r=16, α=32; 6 pasos; 176 posiciones de aperturas | eval: 1,108 | no disponible | HF |

Las pérdidas no son directamente comparables entre adaptadores: difieren el tamaño y composición del dataset (partidas completas filtradas frente a posiciones de Lichess Elite o aperturas) y el número de pasos. No hay datos de precisión de jugada ni Elo de los cinco modelos para establecer una jerarquía de rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: la model card no especifica licencia. La licencia del adaptador depende además de la del modelo base `nvidia/Nemotron-Mini-4B-Instruct`, que el autor no reproduce. Antes de cualquier uso comercial es imprescindible comprobar ambas por separado.
- Es un adaptador, no un modelo completo: sin cargar el modelo base `nvidia/Nemotron-Mini-4B-Instruct` en 4 bits no hay inferencia posible; el repo solo contiene 0,2 GB de pesos LoRA y ficheros de tokenizador y configuración.
- Riesgo de alucinación y jugadas ilegales: aunque el prompt incluye la lista de movimientos legales, el modelo puede emitir una jugada fuera de esa lista. La model card no documenta una tasa de ilegalidad ni una garantía de cumplimiento del formato UCI; se recomienda validar la salida contra `board.legal_moves` antes de aplicarla.
- Sin métricas publicadas: no hay benchmarks, ni precisión top-1, ni comparación cuantitativa contra motores de ajedrez; no se puede afirmar su fuerza de juego a partir de la información disponible.
- Sesgos y dominio: entrenado solo con posiciones de partidas ganadas (más tablas) y 3 posiciones por partida en `ply >= 6`, la distribución de datos está sesgada hacia posiciones ya favorables y hacia la fase de apertura/media; no se ha documentado cobertura de posiciones triviales de final.
- Limitaciones de idioma: no se han documentado idiomas soportados, aunque la tarea utiliza notación FEN/UCI, independiente del idioma.
- Longitud de contexto: el entrenamiento se hizo con `max_len=384`; el modelo base puede soportar más, pero la longitud de la lista de movimientos legales en posiciones abiertas puede exceder el reparto previsto si no se recorta.
- Datos insuficientes de evaluación fuera del dominio: el comportamiento del adaptador ante prompts que no sigan la plantilla `FEN / Side / Legal / Best move` no está documentado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/spacenets/nemotron-mini-4b-chess-qlora
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Adaptador Gemma 3 4B de la misma serie: https://huggingface.co/spacenets/gemma-3-4b-chess-qlora
- Adaptador Qwen3 4B de la misma serie: https://huggingface.co/spacenets/qwen3-4b-chess-qlora
- Adaptador Phi-4-mini de la misma serie: https://huggingface.co/spacenets/phi-4-mini-chess-qlora
- Adaptador Qwen3.5 4B de la misma serie: https://huggingface.co/spacenets/qwen3.5-4b-chess-qlora
- Artifacts en el repo: `adapter_model.safetensors`, `adapter_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `trainer_state.json`, `training_notebook.ipynb`
