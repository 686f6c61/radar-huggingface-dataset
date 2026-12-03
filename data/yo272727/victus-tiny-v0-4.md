# Yo272727/victus-tiny-v0.4

## Resumen

Victus Tiny v0.4 es un modelo de lenguaje experimental de tipo decoder-only Transformer, desarrollado desde cero (sin partir de pesos preentrenados) por Mannan Hashmi dentro de la plataforma Nova AI Platform. Se trata de un modelo extremadamente pequeño, con 472.704 parámetros, 2 capas, dimensión oculta de 64 y una ventana de contexto de 96 tokens. No es un modelo de la librería `transformers` ni un fine-tune de Qwen, Llama o GPT-2; requiere cargarse con los scripts propios incluidos en el repositorio (`model.py`, `tokenizer.py`, `inference.py`).

El modelo fue entrenado íntegramente en CPU sobre un conjunto de datos de solo 370 conversaciones cortas de un único turno, con un vocabulario personalizado de 2.863 entradas construido exclusivamente a partir del split de entrenamiento. El checkpoint publicado corresponde al paso 1.000 de una ejecución configurada para 3.000 pasos, seleccionado por tener la mejor pérdida de validación (4,6927), ya que a partir de ese punto el modelo comenzó a sobreajustar.

Su relevancia es exclusivamente educativa y de investigación: sirve como ejemplo transparente de cómo se construye y entrena un modelo de lenguaje desde cero, con todos los artefactos de entrenamiento y evaluación publicados. El propio autor advierte que las salidas son en gran medida incoherentes y repetitivas, y que no debe usarse como asistente de propósito general ni en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (`nn.TransformerEncoder` de PyTorch con máscara causal, pre-norm, activación GELU) |
| Parametros totales | 472.704 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 96 tokens (embeddings posicionales aprendidos) |
| Tipos de cuantizacion | No disponible (solo checkpoint PyTorch en fp32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint PyTorch, `victus-tiny-v0.4.pt`, 1.958.855 bytes) |
| Capas / dimensión oculta / cabezas | 2 / 64 / 4 (dimensión feed-forward 256) |
| Dropout | 0,08 |
| Tokenizador | Palabra/puntuación, minúsculas, personalizado (`tokenizer.py`) |
| Vocabulario | 2.863 entradas (`<unk>` = índice 0) |
| Cabeza de salida | Capa lineal no atada, sin sesgo |
| Framework / hardware de entrenamiento | PyTorch 2.10.0+cpu, solo CPU |
| Inicialización | Pesos aleatorios (entrenado desde cero) |
| SHA-256 del checkpoint | `34059ce5387bc1616c549f3cfcb42786f8c552626f0a1f2c62a753a97eb578f9` |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only implementado sobre `nn.TransformerEncoder` de PyTorch con una máscara causal, normalización previa (pre-norm) y activación GELU. Consta de 2 capas, dimensión oculta de 64, 4 cabezas de atención y dimensión feed-forward de 256. Los embeddings posicionales son aprendidos y la cabeza de salida es una capa lineal no atada (untied) sin sesgo. El tokenizador es personalizado, a nivel de palabra y puntuación, en minúsculas, con un vocabulario de 2.863 entradas construido solo con los datos de entrenamiento.

El entrenamiento se realizó íntegramente en CPU sobre `victus-general-sft-v0.4.jsonl`, un conjunto de 370 conversaciones cortas de un único turno (etiqueta de origen `curated-general-v0.1`), divididas en 333 de entrenamiento y 37 de validación (10%, semilla 42). El formato de las muestras es `### User: <texto>\n### Victus: <texto>\n\n`, sin turnos de sistema. Se usó batch size 8, optimizador AdamW con learning rate 3e-4, weight decay 0,01 y semilla 42, con evaluación cada 100 pasos sobre 8 batches. El checkpoint publicado corresponde al paso 1.000 (mejor pérdida de validación muestreada: 4,6927); en pasos posteriores la pérdida de validación aumentó mientras la de entrenamiento seguía bajando, indicando sobreajuste. El estado reanudable final (`last.pt`, paso 3.000) no forma parte del repositorio. Se documenta un problema conocido en los datos: 2 respuestas del asistente superan la ventana de 96 tokens. No se aplicaron técnicas de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva básica, con decodificación greedy o por muestreo con temperatura.
- Detención de la generación en límites de turno o marcadores de rol.
- Garantía de que el token `<unk>` nunca se emite en la salida.
- Verificación del forward pass sin PyTorch mediante `verify_numpy.py` (reimplementación en NumPy, solo decodificación greedy).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe nula: solo inglés, y cualquier palabra fuera del vocabulario de 2.863 entradas se mapea a `<unk>`.
- No sigue instrucciones de forma fiable.

## Casos de uso

- Docencia sobre entrenamiento desde cero: el repositorio incluye informe de entrenamiento, métricas y scripts de evaluación, lo que permite reproducir el pipeline completo y estudiar el sobreajuste en modelos diminutos.
- Estudio del efecto del tamaño de vocabulario: la comparación con v0.1 (285k parámetros, vocabulario de 1.396) ilustra cómo el crecimiento del vocabulario afecta al recuento de parámetros sin cambiar capas ni anchura.
- Verificación de implementaciones: `verify_numpy.py` permite comprobar los pesos en máquinas sin PyTorch, útil para validar reimplementaciones del forward pass.
- Investigación sobre tokenizadores personalizados: el vocabulario construido solo con el split de entrenamiento sirve para analizar el impacto de tokens desconocidos y del tamaño de vocabulario en modelos pequeños.
- Análisis de repetición y coherencia: con una tasa de repetición de 0,5516, el modelo es un caso de estudio para métricas de degeneración en generación de texto.
- Pruebas de infraestructura de inferencia: al ser un checkpoint PyTorch de menos de 2 MB, sirve para validar pipelines de carga con `torch.load(..., weights_only=True)` y `load_state_dict` estricto antes de escalar a modelos mayores.
- Demostraciones educativas de límites de contexto: la ventana de 96 tokens y los 2 ejemplos que la exceden permiten ilustrar el truncamiento y sus efectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación es mecánica y sobre el propio split de validación del proyecto:

| Metrica | Valor |
|---|---|
| Mejor pérdida de validación muestreada (paso 1.000) | 4,6927 |
| Pérdida de validación completa en held-out (`evaluate.py`) | 4,7875 |
| Pérdida de entrenamiento final de la ejecución (paso 3.000) | 1,3344 (validación 5,6526 en ese paso) |
| Tasa de generación no vacía | 1,0000 |
| Tasa de repetición | 0,5516 |
| Tasa de tokens desconocidos en el prompt | 0,0000 |
| Comprobaciones mecánicas | superadas |

Estas comprobaciones son únicamente de sanidad mecánica: el límite de aprobación del proyecto para la tasa de repetición es 0,6 y superarlas no demuestra utilidad, precisión ni seguridad. No hay evaluación con benchmarks, ni evaluación humana, ni evaluación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (checkpoint de 1.958.855 bytes); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; el entrenamiento y la inferencia de referencia se ejecutaron en CPU con PyTorch 2.10.0+cpu.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch mediante los scripts del repositorio (`inference.py`, `model.py`, `tokenizer.py`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo `transformers` ni dispone de pesos en formato GGUF o safetensors.
- Latencia y throughput: no disponibles; por el tamaño (2 capas, 64 dimensiones) se espera latencia muy baja, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Victus Tiny v0.4 | 472.704 | 96 tokens | MIT | Hugging Face (repo propio, 157 descargas) | Entrenado desde cero, no `transformers`, salidas incoherentes |
| Victus Tiny v0.1 | ~285.000 | No disponible | No disponible | No disponible en la información | Versión anterior del mismo autor, vocabulario de 1.396 entradas |
| GPT-2 small | 124 millones | 1.024 tokens | MIT | Hugging Face, `transformers` | Modelo preentrenado con amplio corpus; no comparable en calidad con un modelo de 370 ejemplos |
| Modelos comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de información sobre alternativas equivalentes de investigación desde cero de este tamaño |

## Limitaciones y advertencias

- Las salidas son en su mayoría incoherentes, repetitivas y no fiables factualmente; el modelo no sigue instrucciones de forma dependable.
- Entrenado con solo 370 ejemplos y un vocabulario de 2.863 palabras: cualquier término fuera de ese vocabulario se mapea a `<unk>`.
- Tasa de repetición de 0,5516, cerca del límite de aprobación del proyecto (0,6).
- Ventana de contexto de 96 tokens; 2 respuestas del conjunto de datos la superan.
- Solo inglés; sin capacidades multilingües.
- Sin evaluación de sesgos, seguridad ni alucinación; no hay datos sobre sesgos conocidos.
- No es un modelo `transformers`: `AutoModel.from_pretrained` no funciona; requiere los scripts del repositorio y `torch.load(..., weights_only=True)` con `load_state_dict` estricto.
- El checkpoint publicado es el del paso 1.000, no el estado final del entrenamiento (paso 3.000), que no se distribuye.
- Licencia MIT: permite uso comercial, pero el autor declara explícitamente que no es apto para producción ni como asistente de propósito general.
- El conjunto de datos de entrenamiento no está incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Yo272727/victus-tiny-v0.4
- Informe de entrenamiento: `training/TRAINING_REPORT.md` (en el repositorio)
- Métricas de entrenamiento: `training/metrics.json` (en el repositorio)
- Configuración: `config.json` (en el repositorio)
- Evaluación: `evaluation/evaluation.json` (en el repositorio)
- Muestras greedy verificadas con NumPy: `evaluation/greedy_samples_numpy_verification.txt` (en el repositorio)
- Muestras por muestreo con temperatura: `evaluation/generation_samples_training_report.txt` (en el repositorio)
- Scripts de inferencia: `inference.py`, `model.py`, `tokenizer.py`, `verify_numpy.py` (en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
