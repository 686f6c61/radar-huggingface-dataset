# the-sithum/gpt2-reuters-cs4681

## Resumen

gpt2-reuters-cs4681 es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero (pesos inicializados aleatoriamente, sin checkpoints preentrenados) por el autor Sithum para la asignatura CS4681 - Assignment 02: Self Supervised Learning. Se trata de un transformer decoder compacto de 4 capas, 4 cabezas de atención y dimensión oculta de 256, con un total de 16.537.088 parámetros, entrenado sobre el corpus `ingeniumacademy/reuters_articles`, una colección de artículos financieros de Reuters de 1987 de aproximadamente 13 MB.

El modelo resuelve un problema puramente académico y demostrativo: ilustrar el ciclo completo de preentrenamiento autosupervisado (predicción del siguiente token) sobre un corpus de dominio específico, partiendo de cero. No compite con modelos fundacionales; su valor está en servir como referencia educativa de dinámicas de entrenamiento, distribuciones de probabilidad de tokens y atención en decoders pequeños.

Es relevante ahora únicamente en el contexto de docencia e investigación sobre preentrenamiento de transformers pequeños: su ventana de contexto es de 256 tokens, su tokenizador BPE propio tiene un vocabulario de 52.000 entradas y su licencia MIT facilita su reutilización con fines didácticos. El modelo fue creado el 27 de noviembre de 2026 y acumula 87 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo GPT-2 (4 capas, 4 cabezas de atención, hidden dim 256) |
| Parametros totales | 16.537.088 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en FP16/FP32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (~66 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder autoregresivo de arquitectura GPT-2 reducida: 4 capas, 4 cabezas de atención y dimensión oculta de 256, lo que resulta en 16,5 millones de parámetros. Emplea un tokenizador BPE propio (`ingeniumacademy/gpt2-reuters-tokenizer`) con vocabulario de 52.000 tokens, distinto del tokenizador GPT-2 estándar. La longitud máxima de secuencia durante el entrenamiento fue de 256 tokens, con padding dinámico mediante `DataCollatorForLanguageModeling` y `pad_token = eos_token`.

El entrenamiento se realizó desde cero con pesos gaussianos aleatorios, sin inicialización desde ningún checkpoint preentrenado. Los datos consisten en 17.262 artículos de entrenamiento, 2.158 de validación y 2.158 de test del dataset `ingeniumacademy/reuters_articles`, concatenando los campos `title` y `body` con doble salto de línea. Se usó precisión mixta FP16, optimizador AdamW con learning rate 5e-4, warmup lineal de 100 pasos, weight decay 0,01, batch size 32 y 5 épocas (2.700 pasos de optimización). El entrenamiento completo se ejecutó en una NVIDIA Tesla T4 de Google Colab en 527 segundos (~8,78 minutos). No se documenta RLHF, DPO ni ninguna técnica de alineación posterior.

## Capacidades

- Generación de texto autoregresiva limitada a continuaciones de estilo telegráfico financiero de los años 80.
- Aprendizaje de terminología financiera y estructura sintáctica de cables de agencia (wire journalism).
- Generación de continuaciones de titulares y cuerpos de noticias de Reuters de 1987.
- Análisis de dinámicas de aprendizaje autosupervisado y distribuciones de probabilidad de tokens.
- Estudio de redirección de atención mediante pares mínimos (minimal pair attention redirection).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe nula: solo inglés, y exclusivamente inglés financiero de 1987.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Docencia sobre preentrenamiento autosupervisado: sirve como ejemplo reproducible de un ciclo completo de entrenamiento desde cero en menos de 10 minutos en una T4, ideal para asignaturas de aprendizaje autosupervisado.
- Análisis de curvas de aprendizaje: comparar las dos ejecuciones documentadas (2 épocas frente a 5 épocas) permite estudiar la evolución de la perplejidad y la pérdida en corpus de dominio específico.
- Estudio de atención en decoders pequeños: sus 4 capas y 4 cabezas facilitan la inspección manual de mapas de atención y la experimentación con pares mínimos.
- Generación de texto histórico simulado: producir continuaciones de cables financieros de 1987 con fines ilustrativos o de reconstrucción estilística, nunca como información factual.
- Baseline para comparativas académicas: punto de referencia para medir la brecha entre un modelo entrenado desde cero con 13 MB y modelos fundacionales preentrenados en tareas de generación de dominio.
- Experimentación con tokenizadores BPE de dominio: permite evaluar el impacto de un vocabulario de 52.000 tokens entrenado sobre corpus financiero frente a tokenizadores generalistas.
- Reproducción de experimentos de investigación: al ser MIT y ligero, facilita la replicación de resultados y la extensión a otros corpus de dominio.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de pérdida y perplejidad sobre el split de test oficial (2.158 artículos), no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Configuracion | Epocas | Tiempo de entrenamiento | Validation loss | Validation PPL | Test loss | Test PPL |
|---|---|---|---|---|---|---|
| Run 1 (baseline) | 2 | 226,8 s (3,78 min) | 4,7566 | 116,35 | 4,4077 | 82,08 |
| Run 2 (modelo final) | 5 | 527,0 s (8,78 min) | 4,2145 | 67,66 | 3,9115 | 49,97 |

Perplejidad sobre prompts concretos:

| Prompt | PPL con 2 epocas | PPL con 5 epocas |
|---|---|---|
| `PENTAGON STOPS NEW BUSINESS WITH TOSHIBA` | 31,34 | 18,34 |
| `VENEZUELA WANTS 2.4 BILLION DLRS EXPORT FINANCE` | 15,81 | 11,28 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (66 MB de pesos más activaciones y caché KV para 256 tokens); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA Tesla T4 (15,64 GB).
- Cabe en GPU consumer: sí, en cualquier modelo moderno (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: `transformers` (referencia oficial), text-generation-inference (el modelo declara compatibilidad con endpoints), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su publicación.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (16,5 M de parámetros) se espera latencia de milisegundos por token en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-reuters-cs4681 | 16,5 M | 256 tokens | ~13 MB Reuters 1987, desde cero | MIT | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | WebText (~40 GB), preentrenado | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1.024 tokens | Destilado de GPT-2 | Apache 2.0 | Hugging Face |
| Modelos GPT-2 pequeños de dominio (genéricos) | 10-50 M | 128-512 tokens | Corpus específicos | variable | variable |

La comparación directa no es significativa en rendimiento: gpt2-reuters-cs4681 es entre 5 y 8 veces más pequeño que GPT-2 small y DistilGPT-2, y su corpus de entrenamiento es tres órdenes de magnitud menor. Su interés es académico y de dominio, no de rendimiento general.

## Limitaciones y advertencias

- Sesgo de dominio y temporal: entrenado exclusivamente con ~13 MB de artículos financieros de Reuters de 1987; carece de conocimiento de eventos posteriores a 1987, tecnología moderna, ciencia o inglés conversacional general.
- Sesgo de estilo: los prompts fuera de dominio se fuerzan hacia terminología corporativa financiera, produciendo respuestas incoherentes o anacrónicas.
- Riesgo de alucinación elevado: con solo 4 capas y 4 cabezas, la ventana de atención efectiva es limitada y puede entrar en bucles repetitivos o generar texto inventado en secuencias de más de 50-80 tokens.
- Limitación de contexto: 256 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Limitación de idioma: solo inglés; no soporta castellano ni otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no es apto para producción real; el autor declara explícitamente fuera de alcance cualquier uso financiero, de trading o de asesoramiento de inversión, así como la respuesta a preguntas factuales de dominio abierto.
- Caveat para producción: debe tratarse como demostración académica de modelado de lenguaje causal, no como fuente de información histórica o financiera fiable.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-sithum/gpt2-reuters-cs4681
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Repositorio del modelo (misma URL que Hugging Face): https://huggingface.co/the-sithum/gpt2-reuters-cs4681
