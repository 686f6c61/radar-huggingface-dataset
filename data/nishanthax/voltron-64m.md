# Nishanthax/voltron-64m

## Resumen

Voltron-64m es un modelo de lenguaje de 64,6 millones de parámetros entrenado desde cero por un único desarrollador (Nishanthax, proyecto Audora) y publicado bajo licencia Apache-2.0. Se trata de un transformer decoder-only con embeddings ligados a la cabeza de salida, 12 capas, dimensión oculta de 640, 10 cabezas de atención y una ventana de contexto de 512 tokens. No es un fine-tune: el autor entrenó el modelo íntegramente sobre un corpus propio de 1.500 millones de tokens mixto de datos de instrucciones con licencias permisivas (FLAN v2, OpenOrca, muestra de FineWeb-EDU y otros conjuntos menores).

El modelo emplea un tokenizador BPE a nivel de byte de 8.192 tokens entrenado sobre el mismo corpus y se distribuye en float16 safetensors (129 MB) y en cuantización Q8_0 en formato GGUF (69 MB), con verificación de carga en llama.cpp b13792 y Wllama 4.1.0. Su propósito declarado no es resolver tareas complejas, sino continuar texto con el formato de instrucciones con el que fue entrenado: dada una apertura con las etiquetas de usuario y asistente, el modelo completa la respuesta en el mismo registro.

Es relevante en el contexto actual de modelos pequeños y entrenados from scratch —cada vez más frecuentes por la caída del coste de cómputo y la disponibilidad de datasets permisivos—, y sirve como referencia didáctica de qué cabe en 64M parámetros entrenados a 25.000 tokens por segundo en una T4 gratuita. Sus cifras reales (pérdida de validación de 2,6071 y un ejemplo documentado que desvía la tarea de traducción hacia un plan por pasos) lo sitúan como experimento de investigación más que como herramienta de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (cabecera de salida ligada a los embeddings) |
| Parámetros totales | 64.584.960 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | float16 safetensors; Q8_0 en GGUF |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16) y GGUF (Q8_0) |

Otras especificaciones: 12 capas, dimensión oculta 640, 10 cabezas de atención, capa feed-forward de 2560, LayerNorm con epsilon 1e-5, activación GELU tanh, tokenizador BPE a nivel de byte de 8.192 tokens y 7.932 merges con pre-tokenizador `gpt-2` y token EOS `<|end|>` (id 3). Capas lineales sin sesgo (los GGUF incluyen sesgos cero explícitos por requisito del cargador `gpt2` de llama.cpp).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional, sin innovaciones arquitectónicas destacables más allá de la ligación de pesos entre `wte.weight` y `head.weight` (no almacenados dos veces). El checkpoint publicado corresponde al paso 122.400, con 1.504.051.200 tokens vistos y una pérdida de validación de 2,6071 medida sobre tokens reservados de la cola del corpus.

El corpus de entrenamiento está formado por datos de instrucciones con licencias permisivas: aproximadamente 795M de tokens de FLAN v2 (Apache-2.0), ~409M de OpenOrca (MIT), ~391M de una muestra de FineWeb-EDU (ODC-BY), 2,86M de Databricks Dolly 15k (CC-BY-SA-3.0), 2,56M de OpenAssistant oasst1 (Apache-2.0) y 2.052 pares propios. El autor no menciona RLHF ni DPO: el entrenamiento es exclusivamente de pre-entrenamiento/ajuste supervisado sobre los datos anteriores. Se ejecutó en una T4 gratuita de Kaggle en float16, con lotes de 24×512 y un rendimiento aproximado de 25.000 tokens por segundo.

## Capacidades

- Generación de texto autoregresiva mediante continuación de texto y de respuesta en el formato de instrucción con el que se entrenó.
- Continuación de tareas en inglés y, en menor medida, en hindi, según la distribución del corpus.
- Sigue el formato de prompt con etiquetas de usuario y asistente (por ejemplo `<|user|> ... <|assistant|>`) para producir respuestas.
- Generación controlable con decodificación voraz o top-k (temperatura 0,5 y top-k 40 en el ejemplo publicado; documentado también con `--temp 0`).
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multietapa, visión o audio.
- Capacidad específica limitada por el contexto: el autor indica que aperturas más largas dirigen el modelo con mayor precisión, pero la ventana completa es de 512 tokens.

## Casos de uso

- Experimentación académica y didáctica sobre entrenamiento de modelos desde cero: el repositorio incluye `model.py` (un módulo PyTorch de ~4 KB), `config.json`, `tokenizer.json` y un conjunto de evaluación fijo de 70 ítems con su script de puntuación, lo que permite reproducir la evaluación y estudiar el efecto de cambios arquitectónicos.
- Evaluación de pipelines de inferencia en CPU: con 129 MB en float16 y 69 MB en Q8_0, el modelo cabe íntegramente en cualquier máquina y sirve para validar integraciones con llama.cpp, Wllama o LM Studio antes de desplegar modelos grandes.
- Pruebas de entorno web sin GPU: el GGUF se carga en Wllama 4.1.0 (con `n_gpu_layers: 0` en máquinas sin WebGPU) y permite prototipar aplicaciones de navegador muy ligeras.
- Generación de texto trivial en entornos con restricciones extremas de memoria, como dispositivos embebidos, donde otros modelos de generación no caben.
- Investigación sobre formatos de prompt y tokenización en modelos pequeños: el modelo usa un vocabulario de 8.192 tokens con pre-tokenizador gpt-2, útil para comparar el impacto del tokenizador en el rendimiento de modelos de este tamaño.
- Educación sobre cuantización: sirve para comparar cuantitativamente la salida en float16 frente a Q8_0 con decodificación voraz, y el autor documenta que ambas coinciden token a token en sus prompts de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la pérdida de validación de 2,6071 sobre tokens reservados del corpus (paso 122.400, 1.504.051.200 tokens vistos). El autor incluye un ejemplo de salida real a temperatura 0,5 y top-k 40 donde el modelo responde a una petición de traducción con un plan por pasos ("further steps to translate the sentence to French: 1. Identify the main components..."), lo que ilustra su comportamiento cualitativo pero no constituye un benchmark estandarizado.

## Requisitos de hardware

- VRAM estimada: 129 MB en float16 y 69 MB en Q8_0, más el overhead de la runtime; cabe en CPU.
- GPU recomendadas: cualquier GPU consumer, incluso modelos con 4 GB o menos; también entrada de gama. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~0,5 GB disponible.
- Opciones de despliegue: llama.cpp (probado en b13792), Wllama 4.1.0, LM Studio, y carga directa con el módulo PyTorch incluido (`model.py` + safetensors). El autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no hay mediciones publicadas para inferencia; el único dato de rendimiento es de entrenamiento (~25.000 tokens/s en una T4 de Kaggle en float16).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Voltron-64m | 64,6M | 512 | en, hi | Apache-2.0 | HF, GGUF | from-scratch, PyTorch, flower dataset propio |
| GPT-2 small | 124M | 1024 | en | MIT | HF, GGUF | referencia natural por arquitectura y formato GGUF gpt2 |
| GPT-Neo 125M | 125M | 2048 | en | Apache-2.0 | HF | alternativa de tamaño similar en licencia |
| SmolLM-135M | 135M | 2048 | en (código) | Apache-2.0 | HF, GGUF | modelo pequeño moderno con LM mejor optimizado |

Voltron-64m es aproximadamente la mitad de parámetros que GPT-2 small y con una ventana cuatro veces menor (512 frente a 1024), aunque se distribuye en GGUF y safetensors con licencia Apache-2.0. La ausencia de benchmarks publicados impide comparar calidad de generación o seguimiento de instrucciones frente a estas alternativas. Su principal diferencia es el proceso: entrenamiento from scratch por una sola persona con datos de instrucciones permisivos, frente a modelos de organizaciones con datasets y cómputo de mayor escala.

## Limitaciones y advertencias

- Modelo de 64M parámetros y contexto de 512 tokens: no apto para tareas de razonamiento complejo, programación, matemáticas avanzadas ni conversaciones largas.
- El ejemplo documentado muestra desviación de la tarea (pide una traducción y devuelve un plan de pasos), lo que evidencia riesgo alto de alucinación y de seguir el formato sin resolver la instrucción.
- Sesgos: no se han documentado análisis de sesgo; el corpus incluye datos de instrucciones de terceros y pares propios (2.052) sin auditoría visible.
- Cobertura lingüística limitada a inglés e hindi; el hindi depende de la representación en un corpus predominantemente inglés, por lo que su calidad es dudosa.
- Licencia Apache-2.0 para los pesos y el código; los datos de entrenamiento tienen sus propias licencias (MIT, ODC-BY, CC-BY-SA-3.0, etc.) cuyas condiciones deben verificarse para usos comerciales derivados del corpus, aunque el modelo en sí es Apache-2.0.
- En Wllama sin WebGPU, debe usarse `n_gpu_layers: 0`; solicitar capas de GPU provoca el aborto de la carga.
- La cuantización Q8_0 del GGUF coincide token a token con el checkpoint en decodificación voraz según el autor, pero no se documentan comparaciones con otras cuantizaciones o temperaturas.
- No se han publicado benchmarks estandarizados ni evaluación de producción: cualquier uso más allá de la experimentación debe validarse con el conjunto de evaluación incluido (70 ítems) u otro propio.

## Enlaces

- Hugging Face: https://huggingface.co/Nishanthax/voltron-64m
- Space de imágenes Chhavi: https://huggingface.co/spaces/Nishanthax/chhavi64
- Modelo Audora Hinglish: https://huggingface.co/Nishanthax/Audora
- Repositorio de datos de evaluación incluido: `eval/eval_set.jsonl` y `eval/run_eval.py` en el propio repositorio de Hugging Face (no hay enlaces externos adicionales en la información disponible).
