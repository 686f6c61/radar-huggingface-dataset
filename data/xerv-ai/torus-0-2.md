# Xerv-AI/Torus-0.2

## Resumen

Torus 0.2 es un modelo de lenguaje de 360,4 millones de parámetros únicos desarrollado desde cero por Xerv AI, que escala la propuesta experimental de Torus 0.1 (128,6 M) a un Transformer recurrente circular con mecanismo de *predictive coding* local desconectado (`ipc_step`). El modelo mantiene 20 capas efectivas implementadas como 10 bloques aplicados dos veces en un bucle circular, con `d_model = 1536`, 24 cabezas de atención, `d_ff = 4096` y una longitud de secuencia de 1024 tokens.

Se entrenó sobre 7,21 mil millones de tokens de `HuggingFaceFW/fineweb-edu` (subconjunto `sample-10BT`) en una única AMD Instinct MI300X durante 25,02 horas a 80.035,5 tok/s, seguido de un ajuste supervisado (SFT) de 600 pasos sobre `yahma/alpaca-cleaned`. Su relevancia radica en dos ejes: por un lado, demuestra que una arquitectura recurrente con *early exit* por confianza puede igualar o superar en tareas de razonamiento a modelos clásicos con muchas más horas de cómputo (Pythia-410M en el mismo presupuesto de tokens); por otro, es un caso poco habitual de entrenamiento íntegro en ROCm/MI300X con licencia Apache 2.0 y pesos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente circular con *predictive coding* local (`ipc_step`), 10 bloques × 2 pasos = 20 capas efectivas, *early exit* por confianza |
| Parámetros totales | 360.445.440 |
| Parámetros activos | No aplica (no es MoE); el *early exit* reduce cómputo efectivo por token |
| Longitud de contexto | 1024 tokens (`seq_len = 1024`) |
| Tipos de cuantización | No disponible (pesos publicados en `bfloat16`/PyTorch) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con código de modelado propio en PyTorch (`modeling_torus.py`) |

Dimensiones internas: `d_model = 1536`, 24 cabezas de atención, `d_ff = 4096`, tokenizador `tiktoken`. Tamaño del repositorio: 1,4 GB.

## Arquitectura y entrenamiento

El modelo abandona el apilamiento lineal de capas en favor de una recurrencia circular: 10 bloques Transformer se aplican dos veces sobre la misma representación, lo que da 20 capas efectivas con solo 360 M de parámetros únicos. Cada paso incorpora un `ipc_step` de *predictive coding* local desconectado del grafo de gradientes, una variante que busca reducir el coste de propagación de error sin necesidad de retropropagación a través de toda la recurrencia. Sobre esta base se añade un mecanismo de *early exit*: en inferencia, el modelo puede abandonar el bucle recurrente cuando la confianza de la distribución de salida supera un umbral (por defecto 0,35), reduciendo el número de capas ejecutadas por token.

El preentrenamiento consumió 7.208.960.000 tokens de `fineweb-edu` en 90.072 segundos (25,02 h) sobre una MI300X, con una tasa sostenida de 80.035,5 tok/s, 749,09 W de potencia media, 9,36 kJ por millón de tokens y un pico de 125,81 GB de VRAM. La pérdida de validación bajó de 11,1230 a 2,8738 (perplejidad de 67.713,75 a 17,70). El ajuste posterior (SFT) se realizó durante 600 pasos sobre `alpaca-cleaned` con `seq = 1024` en 258,9 segundos, reduciendo la pérdida de entrenamiento de 2,4470 a 1,5400. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 1024 tokens.
- Razonamiento básico y respuesta a preguntas de sentido común y conocimiento elemental (evaluado en ARC-Easy, HellaSwag y PIQA).
- Inferencia con *early exit* configurable por umbral de confianza, que acelera la generación a cambio de una pequeña pérdida de precisión.
- Aprendizaje continuo implícito en el diseño recurrente circular (la model card etiqueta el modelo con `continual-learning`).
- Ejecución en PyTorch puro con `tiktoken` y `safetensors`, sin dependencias de frameworks de inferencia especializados.
- No se documenta soporte de *tool calling*, *function calling*, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en arquitecturas recurrentes y *predictive coding*: el modelo sirve como banco de pruebas reproducible para estudiar el equilibrio entre profundidad efectiva, número de parámetros únicos y coste de inferencia, gracias a que el código de modelado (`modeling_torus.py`) se distribuye junto a los pesos.
- Evaluación de *early exit* en producción: permite medir en un caso real el compromiso entre tasa de salida temprana (37,9 % en la variante Base con umbral 0,35) y precisión (29,8 % → 26,3 % en LAMBADA), útil para diseñar políticas de presupuesto de cómputo adaptativo.
- Generación de texto en inglés de propósito general con recursos limitados: con 360 M de parámetros en `bfloat16` ocupa alrededor de 0,7 GB de pesos, por lo que cabe en GPU de consumo y en CPU, adecuado para prototipos de autocompletado o resumen de textos cortos.
- Clasificación y puntuación de texto mediante log-verosimilitud: el modelo se evaluó con `lm-evaluation-harness` en modo *rolling log-likelihood*, por lo que puede reutilizarse para *scoring* de candidatos en tareas de selección o filtrado.
- *Fine-tuning* ligero sobre dominios concretos: al ser Apache 2.0 y con 360 M de parámetros, es viable aplicar LoRA o ajuste completo en una sola GPU para tareas de nicho en inglés (SFT sobre alpaca demuestra que el pipeline funciona en menos de 5 minutos en MI300X).
- Docencia y reproducción de entrenamiento desde cero: el registro completo (7,21 B tokens, 25 h, métricas de potencia y VRAM) permite replicar el experimento en hardware AMD y comparar con implementaciones CUDA.
- Benchmarking de eficiencia energética: los datos de potencia media y kJ por millón de tokens publicados lo convierten en referencia para estudios de coste energético de inferencia a `batch_size = 1`.

## Benchmarks y rendimiento

Evaluación con `EleutherAI lm-evaluation-harness 0.4.13` en la misma MI300X en `bfloat16`:

| Modelo | Params | Tokens | WikiText PPL ↓ | WikiText BPB ↓ | LAMBADA Acc ↑ | ARC-Easy ↑ | HellaSwag ↑ | PIQA ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Torus 0.1 (Base) | 128,6 M | 1,05 B | 71,52 | 1,1520 | 17,87 % | 43,06 % | 28,68 % | 59,58 % |
| GPT-2 Small | 124,4 M | ~40 B | 37,79 | 0,9799 | 30,80 % | 39,90 % | 31,23 % | 62,73 % |
| Pythia-160M | 162,3 M | 300 B | 59,75 | 1,1035 | 12,34 % | 37,29 % | 30,80 % | 57,78 % |
| **Torus 0.2 (Base)** | **360,4 M** | **7,21 B** | 35,18 | 0,9606 | 30,45 % | **52,74 %** | 39,37 % | 66,76 % |
| **Torus 0.2 (SFT)** | **360,4 M** | **7,21 B + SFT** | 37,17 | 0,9755 | 29,63 % | 51,56 % | **39,63 %** | 66,21 % |
| Pythia-410M @ step4000 | 405,3 M | ~8,4 B | 39,92 | 0,9947 | 28,55 % | 38,76 % | 29,19 % | 60,77 % |
| GPT-2 Medium | 354,8 M | ~40 B | 27,07 | 0,8899 | 41,45 % | 43,35 % | 39,32 % | 66,16 % |
| OPT-350M | 331,2 M | 180 B | 25,48 | 0,8736 | 46,75 % | 40,28 % | 36,83 % | 64,04 % |

Rendimiento de sistemas (MI300X, `batch_size = 1`, 256 tokens generados):

| Modelo / modo | Throughput ↑ | Potencia media | Energía / 1 M tok ↓ | Coste no batcheado | Tasa de *early exit* |
|---|---:|---:|---:|---:|---:|
| Torus 0.2 Base (20 capas) | 96,8 tok/s | 285,6 W | 2.952,0 kJ | $5,71 | 0,0 % |
| Torus 0.2 Base (*early exit*, conf ≥ 0,35) | 113,2 tok/s | 288,8 W | 2.551,6 kJ | $4,88 | 37,9 % |
| Torus 0.2 SFT (*early exit*, conf ≥ 0,35) | 109,2 tok/s | 282,5 W | 2.587,5 kJ | $5,06 | 45,3 % |
| Pythia-410M @ step4000 | 107,2 tok/s | 231,3 W | 2.157,6 kJ | $5,16 | 0,0 % |
| GPT-2 Medium | 100,3 tok/s | 231,7 W | 2.310,4 kJ | $5,51 | 0,0 % |
| OPT-350M | 122,3 tok/s | 233,3 W | 1.907,2 kJ | $4,52 | 0,0 % |

Comprobación de precisión del *early exit* en LAMBADA (1.000 muestras, Torus 0.2 Base): 29,8 % con 20 capas completas frente a 26,3 % con umbral 0,35 (20,9 % de salida temprana), una pérdida de 3,5 puntos porcentuales.

## Requisitos de hardware

- Inferencia en `bfloat16`: alrededor de 0,7 GB solo para pesos; con caché KV y activaciones para `seq_len = 1024` y `batch_size = 1`, cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU de consumo: viable en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU, aunque sin datos de latencia publicados para ese escenario.
- GPU de datacenter: el modelo se entrenó y evaluó en AMD Instinct MI300X (pico de 125,81 GB de VRAM durante el preentrenamiento con estado de optimizador y gradientes). Para inferencia no se requiere ese hardware.
- Despliegue: no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI; el *quickstart* oficial usa PyTorch, `tiktoken`, `safetensors` y `huggingface_hub` con el módulo `modeling_torus.py` descargado del repositorio.
- Rendimiento medido en MI300X con `batch_size = 1`: 96,8 tok/s en modo completo y 113,2 tok/s con *early exit* (umbral 0,35). No hay datos de *throughput* batcheado ni de latencia por token en otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad | Punto fuerte frente a Torus 0.2 |
|---|---:|---:|---:|---|---|---|
| Torus 0.2 | 360,4 M | 1024 | 7,21 B | Apache 2.0 | Hugging Face, PyTorch | Mejor ARC-Easy, HellaSwag y PIQA en el mismo presupuesto de tokens; *early exit* |
| Pythia-410M | 405,3 M | 2048 | 300 B (completo) | Apache 2.0 | Hugging Face, múltiples frameworks | Mejor perplejidad en WikiText con entrenamiento completo; soporte en vLLM y transformers |
| GPT-2 Medium | 354,8 M | 1024 | ~40 B | MIT (código y pesos) | Hugging Face, ampliamente soportado | Mejor perplejidad y LAMBADA; ecosistema maduro |
| OPT-350M | 331,2 M | 2048 | 180 B | Apache 2.0 (con condiciones de uso) | Hugging Face, transformers | Mejor perplejidad y LAMBADA; mayor contexto |

## Limitaciones y advertencias

- El modelo solo está entrenado en inglés; no hay soporte multilingüe documentado.
- La ventana de contexto es de 1024 tokens, inferior a la de la mayoría de alternativas contemporáneas (2048 en Pythia y OPT).
- El preentrenamiento se hizo exclusivamente sobre `fineweb-edu`, sin Wikipedia ni libros de ficción, lo que explica su desventaja en perplejidad de WikiText y en LAMBADA frente a GPT-2 Medium y OPT-350M pese a ganar en tareas de razonamiento.
- El *early exit* con umbral 0,35 reduce la precisión en LAMBADA en 3,5 puntos porcentuales; debe calibrarse por caso de uso.
- El SFT sobre `alpaca-cleaned` (600 pasos) degrada ligeramente los benchmarks base (WikiText PPL de 35,18 a 37,17), por lo que conviene evaluar ambas variantes antes de desplegar.
- Riesgo de alucinación propio de un modelo de 360 M entrenado con 7,21 B tokens: no debe usarse en tareas que exijan fiabilidad factual sin verificación externa.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni integración con motores de inferencia estándar; el despliegue requiere cargar código Python propio del repositorio, lo que implica revisar `modeling_torus.py` antes de ejecutarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con métricas limitadas a un conjunto reducido de benchmarks.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.2
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Resultados crudos y gráficos: carpeta `results/` y `charts/` dentro del repositorio de Hugging Face
- Código de modelado: `modeling_torus.py` en el repositorio de Hugging Face
- No se han encontrado paper, blog técnico ni repositorio adicional en la información disponible.
