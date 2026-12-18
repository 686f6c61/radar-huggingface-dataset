# Snesik/ENB-4-PREWIEW

## Resumen

ENB-4-PREVIEW (V2) es un checkpoint de preentrenamiento de un modelo de lenguaje conversacional en ruso desarrollado por el usuario Snesik, entrenado desde cero (sin partir de pesos ajenos) sobre un flujo continuo de dialogos. Se trata de un transformer decoder-only de estilo GPT-2 con 197,8 millones de parametros, 13 capas, 16 cabezas de atencion y una dimension de modelo de 1024, con una ventana de contexto de 512 tokens y un vocabulario BPE de 32.768 tokens entrenado especificamente sobre corpus en ruso.

El modelo esta en fase de preentrenamiento puro: aprende la estructura y el estilo del dialogo en el formato `<|usr|>/<|bot|>`, pero no sigue instrucciones ni almacena conocimiento factual utilizable. Su relevancia es fundamentalmente metodologica: documenta un experimento reproducible de entrenamiento desde cero en CPU con el framework nanoGPT, con metricas de perplejidad y benchmarks publicados, y sirve como linea base para versiones posteriores (V3/V4) planificadas con volumenes de datos mucho mayores.

El checkpoint ocupa 791 MB en fp32 (`enb4_v2_best.pt`) y el repositorio completo 0,8 GB. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, pre-LN, framework nanoGPT |
| Parametros totales | 197,8 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch `.pt` (`enb4_v2_best.pt`, 791 MB en fp32) |

Datos adicionales de arquitectura: 13 capas, 16 cabezas de atencion, `d_model` = 1024, MLP de 4x con activacion GELU, embeddings posicionales entrenables con `lm_head` y `wte` compartidos (tied), atencion causal implementada con `F.scaled_dot_product_attention`.

Tokenizador: BPE de 32.768 tokens, densidad de 3,79 caracteres por token en ruso, fertility de 1,58 tokens por palabra, round-trip sin perdidas. Tokens especiales: `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|usr|>`, `<|bot|>`.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 197,8 M de parametros con normalizacion pre-LN, atencion escalada de producto punto y MLP de 4x con GELU. Usa embeddings posicionales aprendidos en lugar de RoPE o ALiBi, y comparte la matriz de embeddings de entrada con la proyeccion de salida del vocabulario. El codigo de definicion (`enb4/config.py`, `enb4/model.py`) no esta incluido en el repositorio y debe anadirse junto con `tokenizer.json` (3,4 MB) para poder cargar el checkpoint.

El entrenamiento se realizo desde cero en CPU con el optimizador Adafactor (factored, sin momentum, weight decay 0), autocast en bf16, batch de 5 secuencias de 256 tokens y ventanas de aproximadamente 9,5 minutos con validacion y checkpoint entre ventanas. El esquema de learning rate fue por fases segun validacion: 2,5e-4 con 120 pasos de warmup, luego 1,2e-4 y finalmente 6e-5. En el momento del preview se habian completado 3.267 pasos, con aproximadamente 4,18 millones de tokens vistos (0,15 epocas del corpus). La curva de perplejidad en validacion descendio de forma monotona: 7,997 -> 5,816 -> 5,455 -> 5,270 -> 5,196 -> 5,156 (mejor valor), lejos aun del objetivo de <= 1,10.

El corpus de preentrenamiento "v2 dialog-only" es un flujo continuo de dialogos en formato `<|bos|><|usr|>replica<|bot|>replica...<|eos|>` con una unica perdida de entropia cruzada sobre todos los tokens. Total: 191.037 dialogos de entrenamiento (28,08 millones de tokens) y 2.500 de validacion (0,37 millones de tokens). Composicion: foros RD2 (`rdev12/test_corpus`) 47%, `IlyaGusev/ru_turbo_saiga` 20%, replicas de literatura Librusec 16%, Wikipedia en ruso 6%, libros Flibusta 4%, chistes 4% y foros 2ch 3%. No se documenta RLHF, DPO ni SFT en esta version.

## Capacidades

- Continuacion de dialogos en formato `<|usr|>/<|bot|>` con coherencia estructural y de estilo.
- Generacion de texto autoregresiva en ruso con decodificacion por temperatura y top-k (ejemplo documentado: temperatura 0,8, top-k 50).
- Aprendizaje de registros y estilos presentes en el corpus (foros, literatura, enciclopedico de Wikipedia, chistes).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de razonamiento (thinking mode), vision ni audio.
- No sigue instrucciones ni responde preguntas de forma factual: es un checkpoint exclusivamente de preentrenamiento.

## Casos de uso

- Investigacion sobre entrenamiento desde cero en CPU: el modelo sirve como referencia reproducible de un pipeline nanoGPT completo con tokenizador propio, esquema de learning rate por fases y evaluacion de perplejidad, util para validar infraestructura de entrenamiento antes de escalar.
- Linea base para experimentos de SFT: al estar en fase de preentrenamiento puro y con licencia MIT, puede usarse como punto de partida para probar tecnicas de ajuste supervisado sobre dialogos en ruso y medir el salto de perplejidad y de calidad conversacional.
- Estudio de tokenizadores BPE para ruso: el tokenizador de 32.768 tokens con metricas publicadas (3,79 caracteres/token, fertility 1,58) permite comparar decisiones de vocabulario frente a otros tokenizadores en tareas de ruso.
- Analisis de contaminacion de estilo en corpus mixtos: las generaciones muestran "filtracion" de estilo enciclopedico procedente de Wikipedia, lo que convierte al modelo en un caso de estudio sobre como la mezcla de fuentes afecta al estilo generado en preentrenamiento.
- Docencia y divulgacion: por su tamano (197,8 M) y su coste de inferencia en CPU (7,5 tokens/s), es adecuado para demostrar en aula el funcionamiento de un transformer causal y la diferencia entre preentrenamiento y ajuste de instrucciones.
- Evaluacion de protocolos de benchmark en modelos pequenos: el autor publica resultados de MMLU-RU y SberQuad-MC con analisis de sesgo hacia la clase mayoritaria, util como ejemplo metodologico de por que las metricas de opcion multiple pueden enganar en modelos de baja escala.

## Benchmarks y rendimiento

Protocolo identico para V1 y V2 (CPU, bf16, semilla fija). V1 corresponde a `enb4_chat_sense` (mezcla de pesos de la linea V1); V2 es este checkpoint.

| Benchmark | V1 (chat_sense) | V2 BEST | Azar |
|---|---|---|---|
| MMLU-RU, 0-shot, 200 preguntas | 27,0% | 24,0% | 25% |
| SberQuad-MC, 150 preguntas | 24,7% | 24,7% | 25% |
| PPL en validacion dialogica (menor es mejor) | 6380,7 | 193,5 | - |
| Velocidad de generacion en CPU (tokens/s) | 7,3 | 7,5 | - |

Conclusiones publicadas por el autor: el conocimiento factual de ambas versiones esta al nivel de azar, con predicciones sesgadas hacia una unica clase (letra "A"), por lo que incluso el 27,0% de V1 es en gran medida efecto de la clase mayoritaria. La diferencia principal es la calidad linguistica: la perplejidad de V2 en validacion dialogica es aproximadamente 33 veces menor que la de V1 (193,5 frente a 6380,7), porque V2 se entreno sobre flujo de dialogo puro mientras que la linea V1 se entreno con mezclas de QA y drill con perdidas unlikelihood. La velocidad es practicamente identica por compartir arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB para los pesos, mas overhead de activaciones y contexto (del orden de 1-1,5 GB en total).
- En bf16 o fp16: aproximadamente 0,4 GB de pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; el autor reporta 7,5 tokens/s en CPU. Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) acelera la inferencia sin problemas de memoria.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el unico camino documentado es PyTorch con el codigo `enb4/` y `tokenizers` (`pip install torch tokenizers`). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, y no existen pesos en GGUF ni safetensors.
- Latencia y throughput: 7,5 tokens/s en CPU segun el benchmark del autor; no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| ENB-4-PREVIEW (V2) | 197,8 M | 512 | Ruso | MIT | Preview de preentrenamiento |
| GPT-2 small (OpenAI) | 124 M | 1024 | Ingles | MIT | Modelo publicado con pesos y codigo |
| ruGPT-3 Small (SberDevices) | ~125 M | 2048 | Ruso | No disponible en la informacion | Modelo publicado |
| TinyLlama-1.1B | 1,1 B | 2048 | Ingles (multilingue parcial) | Apache 2.0 | Modelo publicado con versiones chat |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad. ENB-4-PREVIEW destaca por su licencia MIT y por estar entrenado especificamente para ruso, pero se encuentra en una fase mucho mas temprana que los modelos citados (preentrenamiento con 4,18 millones de tokens vistos frente a volumenes de ordenes de magnitud superiores en los demas).

## Limitaciones y advertencias

- Solo preentrenamiento: no sigue instrucciones, no responde preguntas de forma sustantiva y genera un flujo "parecido a un dialogo" sin contenido factual.
- Conocimiento al nivel de azar en MMLU-RU (24,0%) y SberQuad-MC (24,7%), con sesgo hacia una unica clase de respuesta.
- Contexto muy limitado: 512 tokens, equivalentes a unos 3-5 intercambios conversacionales.
- Solo ruso; no hay capacidades multilingues documentadas.
- Entrenamiento incompleto: 0,15 epocas del corpus y perplejidad de validacion de 5,156 frente a un objetivo de <= 1,10.
- Riesgo de repeticiones y degradacion en generaciones largas, documentado por el autor.
- Filtracion de estilo enciclopedico procedente de Wikipedia en las respuestas, visible en los ejemplos publicados.
- El repositorio no incluye `tokenizer.json` ni el codigo `enb4/`, necesarios para cargar el checkpoint; sin ellos el modelo no es utilizable.
- Aunque la licencia MIT permite uso comercial, el estado de preentrenamiento y la ausencia de conocimiento factual hacen inviable su uso en produccion.
- No hay versiones cuantizadas ni soporte en motores de inferencia estandar (llama.cpp, vLLM, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/Snesik/ENB-4-PREWIEW
- Dataset `IlyaGusev/ru_turbo_saiga`: https://huggingface.co/datasets/IlyaGusev/ru_turbo_saiga
- Dataset `rdev12/test_corpus`: https://huggingface.co/datasets/rdev12/test_corpus
- Paper de nanoGPT (Karpathy): https://github.com/karpathy/nanoGPT
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
