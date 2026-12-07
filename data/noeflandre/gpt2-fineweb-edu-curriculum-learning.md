# NoeFlandre/gpt2-fineweb-edu-curriculum-learning

## Resumen

`gpt2-fineweb-edu-curriculum-learning` es un experimento de investigación sobre ordenación de datos (curriculum learning) en el preentrenamiento de modelos de lenguaje. El autor, NoeFlandre, entrena cuatro modelos GPT-2 idénticos de 45,2 millones de parámetros desde cero sobre exactamente los mismos 899,7 millones de tokens de FineWeb-Edu, variando únicamente el orden en que se presentan los documentos según su puntuación educativa: aleatorio (`shuffle`), ascendente, descendente y una estrategia de "cooldown" (primero el 80 % de menor puntuación, luego el 20 % de mayor puntuación).

El objetivo no es producir un modelo útil para producción, sino medir empíricamente si el orden de los datos afecta a la pérdida de validación y a los benchmarks. Cada una de las cuatro ordenaciones se entrena con seis semillas (42 a 47), lo que da 24 ejecuciones completas y permite estimar la variabilidad entre semillas. El resultado principal es que las diferencias entre ordenaciones son pequeñas (del orden de centésimas de nat) y, en la mayoría de los casos, quedan dentro del ruido entre semillas.

Arquitectónicamente es un GPT-2 pequeño (6 capas, anchura 512, 8 cabezas, contexto de 1.024 tokens, vocabulario BPE de 50.304 con embeddings de entrada y salida atados). El interés del repositorio es metodológico: sirve como referencia reproducible para estudiar el efecto del curriculum learning en el preentrenamiento a pequeña escala, no como modelo de generación de texto de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 6 capas, anchura 512, 8 cabezas de atención |
| Parámetros totales | 45,2 M (18,9 M excluyendo embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (solo se distribuyen pesos en `model.pt` y `checkpoint.pt`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`model.pt`), checkpoint de entrenamiento (`checkpoint.pt`), configuración en `config.json` |
| Vocabulario | BPE de GPT-2, 50.304 (con padding), embeddings de entrada y salida atados |
| Dataset | HuggingFaceFW/fineweb-edu, `sample-10BT` |
| Tokens de entrenamiento | 899,7 M por ejecución (1.716 pasos × 524.288 tokens) |
| Tamaño del repositorio | 86,2 GB (24 ejecuciones con checkpoints) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 estándar de 6 capas con anchura 512, 8 cabezas de atención y contexto de 1.024 tokens, con embeddings de entrada y salida atados y un vocabulario BPE de 50.304 entradas. No incorpora innovaciones arquitectónicas: el interés está en el protocolo de entrenamiento. Se usan AdamW (β = 0,9 y 0,95), weight decay 0,1 sobre matrices de pesos, pico de learning rate 6e-4 con warmup lineal de 18 pasos y decaimiento coseno hasta 6e-5, clipping de gradiente a 1,0 y autocast en bf16. El entrenamiento se ejecutó en GPUs NVIDIA L40S y RTX A5000 de Grid'5000 (Grenoble).

Los datos provienen de una porción mezclada de FineWeb-Edu `sample-10BT` (aproximadamente 1,3 de sus 14 ficheros), muestreada con un buffer de mezcla de 10.000 documentos. Todos los documentos del sample puntúan al menos 2,5, por lo que el umbral no elimina ninguno. La mezcla por puntuación educativa es del 57,2 % de documentos en [2,5; 3,0), 29,5 % en [3,0; 3,5), 11,2 % en [3,5; 4,0) y 2,1 % en [4,0; 5,0]. La partición de validación es idéntica en las 24 ejecuciones y cada pool de entrenamiento excluye sus documentos; el autor señala que una versión anterior se retiró porque 16 documentos de validación se filtraron al pool de entrenamiento de la semilla 42, y las 24 ejecuciones se reentrenaron con el setup corregido. La semilla controla solo la inicialización del modelo; la semilla de datos es 42 en todas las ejecuciones.

## Capacidades

- Generación de texto autoregresiva básica en inglés, limitada por el tamaño del modelo (45,2 M de parámetros) y por un entrenamiento de menos de 1.000 millones de tokens.
- Modelado de lenguaje a nivel de token: la pérdida de validación final ronda 4,01 nats por token, coherente con un modelo de esta escala y presupuesto.
- Evaluación de comprensión superficial: HellaSwag, PIQA y ARC-Easy quedan cerca del azar en las cuatro ordenaciones.
- No soporta tool calling ni function calling: no hay plantilla de chat, ni formato de instrucciones, ni entrenamiento posterior (SFT/RLHF/DPO).
- No soporta razonamiento multi-paso ni modo de pensamiento; no hay etiquetas think ni cadena de pensamiento.
- Sin capacidades multimodales (visión, audio) ni de agente.
- Multilingüismo nulo más allá de lo que el tokenizador BPE de GPT-2 arrastra del inglés: el modelo solo se entrenó con datos en inglés.

## Casos de uso

- Reproducción de experimentos de curriculum learning: el repositorio contiene 24 ejecuciones completas con `metrics.jsonl` por paso, lo que permite replicar y extender el estudio del efecto del orden de documentos sobre la pérdida de validación.
- Referencia de línea base para preentrenamiento a pequeña escala: sirve para comparar nuevas estrategias de ordenación de datos contra `shuffle`, `ascending`, `descending` y `cooldown` con seis semillas y presupuesto fijo de 899,7 M tokens.
- Estudio de la variabilidad entre semillas: las tablas de pérdida por semilla permiten calibrar cuánta diferencia es significativa en modelos de 45 M de parámetros, algo útil para dimensionar experimentos de ablación.
- Docencia y formación: un GPT-2 de 45 M con configuración y métricas públicas es un caso práctico manejable para explicar preentrenamiento, schedules de learning rate y evaluación por buckets de calidad de datos.
- Investigación sobre calidad de datos: los resultados por bucket de puntuación educativa ([2,5; 3,0) hasta [4,0; 5,0]) permiten analizar si el orden afecta de forma distinta a documentos de distinta calidad.
- Análisis de la relación entre pérdida de validación y benchmarks: el repositorio documenta explícitamente que mejoras marginales en pérdida no se traducen en mejoras en HellaSwag, PIQA o ARC-Easy, útil como evidencia para discutir métricas proxy.

## Benchmarks y rendimiento

Resultados del checkpoint final tras 1.716 pasos, media ± desviación típica sobre seis semillas. Pérdida de validación en nats por token (menor es mejor); benchmarks en precisión normalizada (porcentaje). El azar es 25 % en HellaSwag, 50 % en PIQA y 25 % en ARC-Easy.

| Orden | Val loss | [2,5; 3) | [3; 3,5) | [3,5; 4) | [4; 5] | HellaSwag | PIQA | ARC-Easy |
|---|---|---|---|---|---|---|---|---|
| `shuffle` | 4,013 ± 0,006 | 4,141 ± 0,007 | **4,035 ± 0,007** | 3,976 ± 0,006 | 3,900 ± 0,006 | **25,5 ± 0,2** | **56,1 ± 0,6** | **34,2 ± 1,2** |
| `ascending` | 4,022 ± 0,008 | 4,183 ± 0,007 | 4,055 ± 0,008 | 3,972 ± 0,008 | **3,876 ± 0,007** | 25,1 ± 0,3 | 55,5 ± 0,6 | 33,1 ± 0,5 |
| `descending` | 4,036 ± 0,013 | **4,130 ± 0,013** | 4,046 ± 0,013 | 4,012 ± 0,013 | 3,957 ± 0,012 | 25,3 ± 0,1 | 55,9 ± 0,3 | 33,1 ± 0,6 |
| `cooldown` | **4,010 ± 0,010** | 4,156 ± 0,010 | 4,038 ± 0,010 | **3,967 ± 0,009** | 3,881 ± 0,010 | 25,1 ± 0,2 | 55,9 ± 0,3 | 33,9 ± 0,4 |

Pérdida de validación por semilla:

| Orden | 42 | 43 | 44 | 45 | 46 | 47 | Media |
|---|---|---|---|---|---|---|---|
| `shuffle` | 4,004 | 4,013 | 4,013 | 4,010 | 4,014 | 4,024 | 4,013 |
| `ascending` | 4,022 | 4,036 | 4,013 | 4,017 | 4,020 | 4,020 | 4,022 |
| `descending` | 4,039 | 4,012 | 4,036 | 4,037 | 4,044 | 4,048 | 4,036 |
| `cooldown` | 4,010 | 4,003 | 4,030 | 4,007 | 4,007 | 4,006 | 4,010 |

Conclusiones que reporta el autor: `cooldown` y `shuffle` empatan en la menor pérdida media (4,010 frente a 4,013; `cooldown` gana en cuatro semillas y `shuffle` en dos, dentro del ruido); `shuffle` supera a `descending` en cinco de seis semillas (diferencia media de 0,023 nats) y a `ascending` en cinco (0,009 nats); `descending` tiene la peor pérdida en cinco de seis semillas. Los benchmarks están cerca del azar en las cuatro ordenaciones y sus diferencias quedan dentro del ruido entre semillas.

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene 45,2 M de parámetros; en fp32 ocupa aproximadamente 180 MB de pesos, y en bf16 alrededor de 90 MB. Con overhead de activaciones y contexto de 1.024 tokens, cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve para inferencia; para reproducir el entrenamiento el autor usó NVIDIA L40S y RTX A5000. Una RTX 3060, RTX 4060 o superior es suficiente para reentrenar con el mismo presupuesto en tiempos razonables.
- Cabe en GPU consumer: sí, sin restricciones prácticas, incluidas GPUs de gama baja y portátiles.
- Opciones de despliegue: al distribuirse solo como `state_dict` de PyTorch, requiere cargarlo con `torch.load` y la configuración de `config.json`. No hay pesos en GGUF ni integración directa con llama.cpp, Ollama o vLLM; para usarlo con esas herramientas habría que convertirlo previamente.
- Latencia y throughput: no disponible en la información proporcionada. Por escala, la inferencia es de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt2-fineweb-edu-curriculum-learning` | 45,2 M | 1.024 | Estudio de ordenación de datos sobre FineWeb-Edu | MIT | Hugging Face (pesos `model.pt`) |
| GPT-2 small original (OpenAI) | 124 M | 1.024 | Modelo preentrenado generalista en inglés | MIT | Hugging Face, ampliamente integrado |
| GPT-2 45M estilo nanoGPT | ~45 M | 1.024 | Reproducciones de preentrenamiento a pequeña escala | variable según autor | Repositorios de investigación |
| Modelos de 50-150 M con instrucciones (p. ej. variantes TinyLlama/SmolLM de gama baja) | 100-150 M | 2.048-8.192 | Preentrenamiento + SFT para uso conversacional | Apache-2.0 / MIT según modelo | Hugging Face, GGUF disponible |

La comparación relevante no es de rendimiento: este modelo no compite con GPT-2 small ni con modelos instruidos, ya que su presupuesto de entrenamiento (899,7 M tokens) y su tamaño (45,2 M) lo sitúan por debajo en capacidad. Su valor es como artefacto de investigación reproducible frente a otras reproducciones de nanoGPT o estudios de curriculum learning, donde la ventaja es la documentación de 24 ejecuciones con seis semillas y métricas por bucket de calidad.

## Limitaciones y advertencias

- Calidad de generación muy limitada: 45,2 M de parámetros y menos de 1.000 millones de tokens de entrenamiento producen texto incoherente fuera de continuaciones cortas y locales.
- Benchmarks cerca del azar: HellaSwag (25,5 %), PIQA (56,1 %) y ARC-Easy (34,2 %) no indican comprensión ni razonamiento fiables; no debe usarse para tareas que requieran conocimiento factual.
- Solo inglés: el modelo se entrenó exclusivamente con datos en inglés de FineWeb-Edu; no hay soporte multilingüe.
- Riesgo alto de alucinación: sin entrenamiento de instrucciones ni alineación, el modelo continúa texto plausible sin ninguna garantía de veracidad.
- Sesgos heredados de FineWeb-Edu: los datos filtrados por puntuación educativa arrastran los sesgos de la web filtrada; el autor no documenta evaluaciones de sesgo.
- Sin plantilla de chat ni soporte de herramientas: no es adecuado para agentes, function calling ni pipelines conversacionales sin un post-entrenamiento adicional.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; aun así, la calidad del modelo hace inviable su uso comercial directo como generador.
- Caveat de reproducibilidad: la versión anterior del repositorio se retiró por fuga de 16 documentos de validación al pool de entrenamiento; conviene usar solo las 24 ejecuciones reentrenadas y no resultados previos.
- Formato de pesos no estándar para ecosistemas de inferencia: no hay GGUF ni safetensors publicados, lo que añade fricción para desplegarlo con llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoeFlandre/gpt2-fineweb-edu-curriculum-learning
- Dashboard de Trackio con las curvas de las 24 ejecuciones: https://huggingface.co/spaces/NoeFlandre/gpt2-fineweb-edu-curriculum-learning
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Imagen de portada del repositorio: https://huggingface.co/NoeFlandre/gpt2-fineweb-edu-curriculum-learning/resolve/main/assets/hero.svg
- Paper de FineWeb-Edu (referencia del dataset): no disponible en la información proporcionada
- Repositorio de código del entrenamiento: no disponible en la información proporcionada
