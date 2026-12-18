# nmicic/TinyLlama-1.1B-Chat-v1.0-MGWI

## Resumen

TinyLlama-1.1B-Chat-v1.0-MGWI es una conversión del modelo TinyLlama-1.1B-Chat-v1.0 de 1.100 millones de parámetros a un formato de pesos en punto fijo denominado MGWI, en el que cada peso se almacena como un entero con signo de 16 bits (dos bytes). Lo publica el usuario nmicic dentro de su línea de trabajo «int-llm», orientada a inferencia entera exacta sobre CPU y GPU sin dependencia de frameworks de aprendizaje profundo. El checkpoint no introduce entrenamiento nuevo: redondea los pesos BF16 originales a 12 bits fraccionarios en las proyecciones de atención y feed-forward y a 11 bits en el resto.

El interés del modelo es metodológico más que de capacidad: sirve como banco de pruebas reproducible para medir cuánta calidad se pierde al sustituir BF16 por aritmética entera de 16 bits con acumulación Q16.16 en activaciones y caché KV, y para comparar el rendimiento de motores enteros propios (C++ en CPU y CUDA en GPU) frente a PyTorch BF16. La arquitectura subyacente es la de TinyLlama: un transformer decoder-only de 1,1B parámetros con ventana de contexto de 2.048 tokens, entrenado sobre aproximadamente 3 billones de tokens y afinado para conversación.

Es relevante ahora porque documenta de forma cuantitativa la degradación numérica de la cuantización de punto fijo (divergencia KL frente a FP32, coincidencia de token top-1) y publica tiempos de ejecución medidos en hardware concreto, algo poco habitual en derivados de cuantización. El modelo solo procesa inglés y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | 1.100 millones (1,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Punto fijo entero de 16 bits por peso (formato MGWI): 12 bits fraccionarios en proyecciones de atención y feed-forward, 11 bits en el resto; activaciones y caché KV en Q16.16 (32 bits con 16 fraccionarios) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MGWI (archivo único `tinyllama.mgwi`, 2.200.116.192 bytes); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de TinyLlama-1.1B-Chat-v1.0: un transformer decoder-only con atención multi-cabeza y normalización RMSNorm, 22 capas, dimensión oculta de 2.048 y 32 cabezas de atención, con 1.100 millones de parámetros. El modelo base se entrenó con unos 3 billones de tokens (predominantemente inglés, con mezcla de código y matemáticas) en el proyecto TinyLlama, y posteriormente se afinó para chat mediante instrucciones y preferencias. El modelo MGWI hereda íntegramente vocabulario y tokenizador del checkpoint base fijado (commit `5243d158d6f4b356f1142ea8fd6a99cb5ac2c0e1`).

La innovación técnica de esta derivación está en el formato de pesos y en el motor de ejecución. El conversor del repositorio `int-llm-precision-ladder` transforma directamente los tensores safetensors BF16 a MGWI, almacenando cada peso como entero con signo de 16 bits con 12 o 11 bits fraccionarios según el tipo de proyección. La inferencia se realiza con enteros de 32 bits en formato Q16.16 para activaciones y caché KV, sin operaciones en coma flotante. El runtime `int-llm-exact-inference` (v0.1.0) incluye motores para CPU (C++, con OpenMP) y CUDA, y una variante `cuda-stream` que construye los planos de pesos bajo demanda. El autor explora además el uso del teorema chino del resto (CRT) con extremidades de byte para acelerar los productos escalares enteros, con mejoras en el tiempo de prefill en diez de doce comparaciones.

## Capacidades

- Generación de texto en inglés, con continuación greedy de un prefijo de texto crudo (el runner añade BOS y emite la continuación).
- Conversación multi-turno heredada del ajuste de chat de TinyLlama-1.1B-Chat-v1.0.
- Razonamiento básico, respuesta a preguntas y tareas de conocimiento general propias de un modelo de 1,1B parámetros.
- Generación de código y matemáticas elementales, limitada por el tamaño del modelo.
- Inferencia numéricamente determinista en punto fijo: el motor entero reproduce exactamente los logits de la referencia con signo de 128 bits (28.160.000 logits por motor verificados en la comparación publicada).
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Validación de motores de inferencia entera: el checkpoint sirve para comparar la fidelidad numérica de implementaciones en punto fijo frente a FP32 y BF16 usando las métricas publicadas (KL y coincidencia top-1 en WikiText-2), antes de portar el motor a modelos mayores.
- Despliegue en CPU sin GPU: con el runner C++ y ocho hilos en un Ryzen 7 7700, el modelo completa un prompt residente de 64 tokens más 32 pasos de decodificación en 0,934 s (mediana), lo que permite ejecutar un chatbot ligero en servidores sin acelerador.
- Investigación sobre cuantización de precisión fija: el formato MGWI con 12/11 bits fraccionarios y activaciones Q16.16 permite estudiar el efecto del redondeo en cada capa y comparar con alternativas como cuantización de 8 bits o GPTQ.
- Reproducción de experimentos de aritmética entera: los repositorios asociados incluyen instrucciones de compilación y protocolos de medición, útiles para replicar resultados de rendimiento en CUDA (RTX 5090) y CPU.
- Educación y docencia sobre formatos numéricos: el modelo ilustra de forma concreta cómo se representa un transformer completo en enteros de 16 bits y qué errores acumula la aritmética de punto fijo.
- Evaluación de latencia en GPU de gama alta: en una RTX 5090, el motor con planos de pesos en caché tarda 53,89 ms y la variante con planos en streaming 56,50 ms para 64 tokens de prompt más 32 de decodificación, frente a 93,30 ms de PyTorch 2.8 BF16 con CUDA graphs, lo que permite comparar alternativas de despliegue.
- Prototipado de asistentes en inglés de bajo coste computacional, aceptando las limitaciones de un modelo de 1,1B parámetros y 2.048 tokens de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son métricas de fidelidad numérica y tiempos de ejecución:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 con PyTorch BF16 (32 ventanas WikiText-2, 768 tokens) | 750 de 768 (97,66 %) |
| Perplejidad de muestra (punto fijo) | 17,327 |
| Perplejidad de muestra (PyTorch BF16) | 17,303 |
| Predicciones correctas del siguiente token observado (ambos) | 323 |
| Diferencias top-1 frente a FP32 (punto fijo) | 8 |
| Diferencias top-1 frente a FP32 (BF16, según dispositivo) | 8 a 13 |
| KL media frente a FP32 (64 ventanas largas, 511 predicciones cada una) | 0,001250 (v0.1.0) frente a 0,000330 (PyTorch BF16) |
| KL con redondeo una sola vez tras la suma | 0,000309 |
| Latencia RTX 5090, 64 tokens de prompt + 32 de decodificación | 53,89 ms (planos en caché) / 56,50 ms (streaming) |
| Latencia PyTorch 2.8 BF16 con CUDA graphs (RTX 5090) | 93,30 ms |
| Latencia CPU Ryzen 7 7700, 8 hilos | 0,934 s (entero empaquetado) / 1,818 s (PyTorch BF16) |

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 2,2 GB (dos bytes por peso); con activaciones y caché KV en Q16.16, el uso total ronda los 2,5-3 GB en GPU, aunque la información disponible no desglosa el consumo exacto.
- GPU recomendadas: el autor publica mediciones en una RTX 5090 con arquitectura `sm_120`; no se documentan pruebas en A100, H100 ni otras GPU.
- GPU de consumo: cabe en cualquier GPU con al menos 4 GB de VRAM; no se han publicado mediciones en RTX 4090, 3090 u otras tarjetas de consumo.
- Despliegue: el modelo no se ejecuta con vLLM, llama.cpp, Ollama ni TGI, ya que el formato MGWI no es compatible con esos runtimes. Requiere el repositorio `int-llm-exact-inference` (motores CPU y CUDA) y el tokenizador `tokenizers==0.21.4` con el `tokenizer.json` del modelo base.
- Latencia y throughput: 53,89 ms (planos en caché) y 56,50 ms (streaming) en RTX 5090 para 64 tokens de prompt más 32 de decodificación; 0,934 s en CPU de ocho hilos (Ryzen 7 7700) para la misma forma. No se publica throughput agregado ni latencia por token en otros escenarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-MGWI | 1,1B | 2.048 | MGWI (entero 16 bits) | Apache-2.0 | HF + runtime propio |
| TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2.048 | Safetensors (BF16) | Apache-2.0 | HF + ecosistema estándar |
| TinyLlama-1.1B-Chat en GGUF (cuantización Q4/Q8) | 1,1B | 2.048 | GGUF | Apache-2.0 | llama.cpp, Ollama |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Safetensors, GGUF | Apache-2.0 | HF + ecosistema estándar |

El modelo MGWI se distingue de las alternativas por su formato entero de precisión fija y su motor propio, no por capacidades: mantiene el tamaño y el contexto de TinyLlama, mientras que alternativas como Qwen2.5-1.5B-Instruct ofrecen mayor contexto y multilingüismo a cambio de más parámetros. No hay datos de benchmarks de calidad que permitan comparar directamente el rendimiento de tareas entre estos modelos.

## Limitaciones y advertencias

- Solo inglés: el modelo base está entrenado principalmente en inglés y la model card lo declara monolingüe.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Tamaño de 1,1B parámetros: capacidad de razonamiento, matemáticas y código claramente inferior a modelos de mayor escala; riesgo de alucinación elevado en conocimiento factual.
- La cuantización en punto fijo introduce desviaciones numéricas: KL media de 0,001250 frente a FP32 (frente a 0,000330 de BF16) y 8 diferencias top-1 en 768 tokens; el autor señala que el redondeo hacia abajo en la atención se corregirá en la próxima versión.
- El formato MGWI no es estándar: no funciona con vLLM, llama.cpp, Ollama, TGI ni transformers sin el runtime propio, lo que limita su integración en producción.
- El runner solo acepta un prefijo de texto crudo y produce continuación greedy; no se documenta muestreo, plantillas de chat ni API de servidor.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de TinyLlama y conviene revisar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la versión del runtime es v0.1.0: se trata de software experimental sin garantías de estabilidad.
- No hay soporte de tool calling, agentes, visión ni audio.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/nmicic/TinyLlama-1.1B-Chat-v1.0-MGWI
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Pesos originales fijados: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0/tree/5243d158d6f4b356f1142ea8fd6a99cb5ac2c0e1
- Runtime de inferencia: https://github.com/nmicic/int-llm-exact-inference
- Runtime v0.1.0: https://github.com/nmicic/int-llm-exact-inference/tree/v0.1.0
- Instrucciones de compilación: https://github.com/nmicic/int-llm-exact-inference/blob/v0.1.0/docs/REPRODUCE.md
- Informe de tiempos: https://github.com/nmicic/int-llm-exact-inference/blob/v0.1.0/RESULTS.md
- Comparación de métodos: https://github.com/nmicic/int-llm-exact-inference/blob/v0.1.0/inference/WIDTH.md
- Puntuaciones de acuerdo numérico: https://github.com/nmicic/int-llm-exact-inference/blob/v0.1.0/results/float-agreement.json
- Conversor y formato de pesos: https://github.com/nmicic/int-llm-precision-ladder/blob/main/TINYLLAMA_RESULTS.md#direct-safetensors-to-mgwi-conversion
- Motor original int-llm: https://github.com/nmicic/int-llm
- Motor Q16.16: https://github.com/nmicic/int-llm-q16-16
- Búsqueda de cadenas de Cunningham: https://github.com/nmicic/cunningham-chain-search
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
