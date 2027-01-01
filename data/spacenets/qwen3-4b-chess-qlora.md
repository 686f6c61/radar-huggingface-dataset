# spacenets/qwen3-4b-chess-qlora

## Resumen

`spacenets/qwen3-4b-chess-qlora` es un adaptador LoRA entrenado con QLoRA de 4 bits (NF4) sobre el modelo base `Qwen/Qwen3-4B`, orientado a la predicción de jugadas de ajedrez en notación UCI a partir de una posición dada en formato FEN. Lo publica el usuario `spacenets` como parte de una serie experimental de cinco adaptadores de modelos de clase 4B comparados entre sí para la misma tarea.

El adaptador se ha entrenado con `SFTTrainer` de TRL sobre posiciones del dataset Lichess Elite 2020-08, pero se trata explícitamente de una ejecución de prueba de humo (`SMOKE_TEST=True`) de solo 100 pasos (0,386 épocas, 258.968 tokens), con pérdida final de 2,634 en entrenamiento y 2,684 en evaluación. El repositorio ocupa 0,1 GB e incluye los pesos del adaptador en safetensors, la configuración PEFT, los ficheros del tokenizador, los registros de entrenamiento y el cuaderno original de Kaggle.

Su relevancia es metodológica más que práctica: documenta de forma transparente un modo de fallo concreto (colapso de la decodificación voraz a la jugada `e1g1` tras solo 100 pasos) y muestra que la selección de jugadas por rango de verosimilitud (`legal_rank`) elimina las jugadas ilegales, aunque el modelo sigue sin superar a Stockfish con Elo 1320. Es, por tanto, un punto de partida reproducible para experimentos de ajuste fino de LLM en ajedrez, no un motor de juego listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Qwen3-4B; QLoRA 4 bits NF4 con doble cuantizacion |
| Parametros totales | No disponible de forma explicita; modelo base Qwen3-4B (4B) mas adaptador LoRA con r=16 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita para el adaptador; el entrenamiento uso `max_length=256` |
| Tipos de cuantizacion | Base en 4 bits NF4 con doble cuantizacion durante el entrenamiento (QLoRA); los pesos del adaptador se distribuyen en safetensors |
| Idiomas soportados | No disponible (prompt de entrenamiento en ingles) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`adapter_model.safetensors`) con `adapter_config.json` en formato PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B` (`AutoModelForCausalLM`) mediante PEFT con `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `bias="none"`, `task_type="CAUSAL_LM"` y `target_modules="all-linear"` (las siete proyecciones lineales del transformer). El entrenamiento emplea QLoRA de 4 bits NF4 con `bnb_4bit_use_double_quant=True`, optimizador `paged_adamw_8bit`, planificador coseno con `lr=1e-4` y `warmup_steps=0.03`, durante un máximo de 100 pasos (258.968 tokens, `max_length=256`, 0,386 épocas).

El objetivo de entrenamiento es SFT con `SFTTrainer` de TRL usando `completion_only_loss=True` y texto plano sin plantilla de chat: el prompt indica la posición FEN y pide exactamente una jugada en notación UCI. El conjunto de datos es Lichess Elite 2020-08, con 8.280 posiciones de entrenamiento, 808 de validación y 912 de test (FEN únicos), con submuestreo de aperturas al 35 % para `ply < 20`. No se documenta RLHF, DPO ni ninguna innovación arquitectónica adicional; la contribución es el propio proceso de ajuste y la evaluación de modos de fallo.

## Capacidades

- Predicción de una jugada de ajedrez en notación UCI a partir de una posición FEN, con formato de prompt fijo en inglés.
- Generación de texto causal heredada del modelo base Qwen3-4B (no se documenta ninguna evaluación de capacidades generales tras el ajuste).
- Evaluación por rango de verosimilitud de jugadas legales (`legal_rank`), que reduce la tasa de jugadas ilegales al 0,0 % en la evaluación realizada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documentan capacidades multilingües ni un modo de razonamiento específico.

## Casos de uso

- Investigación reproducible sobre ajuste fino de LLM en ajedrez: el repositorio incluye `training_manifest.json`, `trainer_state.json` y el cuaderno de Kaggle, lo que permite repetir o ampliar el experimento desde un punto de partida documentado.
- Análisis de modos de fallo en SFT de bajo presupuesto: el caso de colapso de la decodificación voraz a `e1g1` en 8/8 posiciones de apertura sirve como ejemplo didáctico de por qué 100 pasos no bastan y de cómo mitigarlo con selección por verosimilitud.
- Componente de una batería comparativa de modelos 4B: forma parte de una serie de cinco adaptadores (Nemotron Mini 4B, Gemma 3 4B, Qwen3 4B, Phi-4-mini y Qwen3.5 4B) con la misma tarea, útil para comparar arquitecturas bajo un protocolo común.
- Prototipado de anotadores de partidas: con `legal_rank` la tasa de jugadas ilegales es del 0,0 %, por lo que puede usarse en pipelines experimentales que necesitan una jugada legal sugerida a partir de un FEN, no una jugada fuerte.
- Generación de datos sintéticos de aperturas: aunque el nivel de juego es bajo, el adaptador produce jugadas de apertura razonables como `b1c3`, `e4e5`, `g1f3` o `d4d5` al puntuar por verosimilitud.
- Evaluación de estrategias de decodificación restringida: sirve como banco de pruebas para comparar decodificación voraz frente a reordenamiento por verosimilitud de movimientos legales en tareas de salida estructurada.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Perdida de entrenamiento (paso 10) | 11,298 |
| Perdida de entrenamiento (paso 20) | 3,540 |
| Perdida de entrenamiento (paso 100) | 2,634 |
| Perdida de evaluacion (paso 50) | 2,790; exactitud por token 44,1 % |
| Perdida de evaluacion (paso 100) | 2,684; exactitud por token 45,4 % |
| Partidas contra jugador aleatorio legal (20 partidas, `legal_rank`) | 0 victorias, 17 tablas, 3 derrotas; puntuacion 0,425; 0,0 % de jugadas ilegales |
| Partidas contra Stockfish con Elo UCI 1320 (20 partidas, `legal_rank`) | 0 victorias, 0 tablas, 20 derrotas; puntuacion 0,000; 0,0 % de jugadas ilegales |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion. Con el modelo base Qwen3-4B en float16 (como en el ejemplo de uso, `torch_dtype=torch.float16`) el peso ronda los 8 GB; con cuantizacion de 4 bits el consumo se reduce aproximadamente a la mitad.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en GPU de Kaggle segun el cuaderno incluido.
- Cabe en GPU de consumo: previsiblemente si, con modelos de 4B en cuantizacion de 4 u 8 bits en tarjetas con 8-16 GB de VRAM; no se proporciona una lista verificada.
- Opciones de despliegue: el ejemplo de uso oficial emplea `transformers` con `AutoModelForCausalLM` y `PeftModel` (`merge_and_unload`), mas `torch`. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT no se distribuyen pesos en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Adaptador | Modelo base | Rango LoRA | Pasos | Ambito de entrenamiento | Perdida final |
|---|---|---|---|---|---|
| `spacenets/qwen3-4b-chess-qlora` | Qwen/Qwen3-4B | r=16, alpha=32 | 100 | Smoke test Lichess Elite 2020-08 (8,28k train) | train 2,634 / eval 2,684 |
| `spacenets/nemotron-mini-4b-chess-qlora` | nvidia/Nemotron-Mini-4B-Instruct | r=32, alpha=64 | 540 | ~34,5k posiciones solo ganadoras | train 1,176 |
| `spacenets/gemma-3-4b-chess-qlora` | google/gemma-3-4b-it | r=16, alpha=32 | 502 | 10k posiciones Lichess Elite (1 epoca) | train 0,915 / eval 0,908 |
| `spacenets/phi-4-mini-chess-qlora` | microsoft/Phi-4-mini-instruct | r=16, alpha=32 | 36 | 571 posiciones de apertura (1 epoca) + libro de aperturas | eval 0,829 |
| `spacenets/qwen3.5-4b-chess-qlora` | Qwen/Qwen3.5-4B | r=16, alpha=32 | 6 | 176 posiciones de apertura (1 epoca) + libro de aperturas | eval 1,108 |

La comparativa de licencias, contexto y rendimiento frente a motores de ajedrez clasicos o a otros adaptadores no esta disponible mas alla de los datos anteriores.

## Limitaciones y advertencias

- Entrenado durante solo 100 pasos (0,386 épocas): la perdida de evaluación es de 2,684, muy lejos de los 0,908 del adaptador de Gemma 3 4B con 502 pasos.
- Colapso en decodificación voraz libre: tras 100 pasos el adaptador emite `e1g1` en 8/8 posiciones de apertura de test, jugada legal solo en 2 de ellas. El uso directo con generación codiciosa produce jugadas ilegales; se necesita `legal_rank` o un esquema equivalente de puntuacion de jugadas legales.
- Nivel de juego insuficiente: 0,000 de puntuacion contra Stockfish con Elo UCI 1320 en 20 partidas, y 0,425 contra un jugador aleatorio legal, sin victorias.
- Licencia no disponible: no se puede garantizar el uso comercial del adaptador ni del modelo base sin verificar la licencia de `Qwen/Qwen3-4B` por separado.
- Idiomas no disponibles: el entrenamiento usa un prompt fijo en inglés sin plantilla de chat (`completion_only_loss=True`); el comportamiento fuera de ese formato no esta evaluado.
- Longitud de contexto del adaptador no disponible; el entrenamiento se limito a `max_length=256` tokens.
- Riesgo de alucinacion de jugadas: el modelo genera texto libre en UCI, por lo que en ausencia de validacion externa contra el estado del tablero puede producir jugadas inexistentes o ilegales.
- Sin datos de sesgo, seguridad ni evaluación de capacidades generales tras el ajuste fino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spacenets/qwen3-4b-chess-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Adaptador Nemotron Mini 4B: https://huggingface.co/spacenets/nemotron-mini-4b-chess-qlora
- Adaptador Gemma 3 4B: https://huggingface.co/spacenets/gemma-3-4b-chess-qlora
- Adaptador Phi-4-mini: https://huggingface.co/spacenets/phi-4-mini-chess-qlora
- Adaptador Qwen3.5 4B: https://huggingface.co/spacenets/qwen3.5-4b-chess-qlora
- Repositorio de evaluacion citado: https://huggingface.co/siddo0/eval-of-qwen3-4b
