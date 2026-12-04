# VTXAI/micro-jev-1

## Resumen

micro-jev-1 es un modelo de decisión "System-1" sin cabeza generativa (headless) de 9,98 millones de parámetros desarrollado por VTXAI. Se construye convirtiendo el backbone looped-transformer `MinimaLabs/min-spark-1.7` (arquitectura Meiosis) en un motor de decisión programático de un solo paso, con atención lineal de coste O(N) y contexto nativo de 2.048 tokens ampliable mediante streaming.

A diferencia de un modelo generativo que produce texto token a token, micro-jev proyecta su estado oculto final a través de la matriz de embeddings compartida en un único forward pass y puntúa slots reservados de tokens de decisión (4096–4123) para tres operaciones: Choice (elección entre opciones), Score (puntuación continua 0.0–1.0) y Noul (probabilidad booleana calibrada). Esto elimina la necesidad de cabezas de clasificación adicionales.

El modelo es relevante por su enfoque de eficiencia extrema: con menos de 10 millones de parámetros logra enrutamiento de dominio rápido (~36 ms en T4) y confianza calibrada (ECE de 0,02–0,04 en AG News y MNLI). Está entrenado en inglés sobre AG News, SST-2 y MNLI, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer (Meiosis) con atención lineal asociativa O(N) |
| Parametros totales | 9,98 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens nativos; streaming hasta 32K+ con StreamingKVCache |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; librería pytorch) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; carga vía `MicroJev.from_pretrained`) |

## Arquitectura y entrenamiento

micro-jev-1 parte del backbone `MinimaLabs/min-spark-1.7`, un looped-transformer con bucle Meiosis, y lo convierte en un motor de decisión de un solo paso. La innovación clave es la sustitución de la atención cuadrática O(N²) por atención lineal asociativa O(N) mediante la formulación φ(Q)(φ(K)ᵀV) con φ(x) = elu(x) + 1. Según la model card, esto reduce la latencia en CPU a 2K de contexto de 3,08 s a 1,85 s y alcanza 43.955 tok/s en una Tesla T4. El contexto se gestiona con RoPE escalado por NTK (`rope_base=100000.0`, `max_seq_len=2048`) y un `StreamingKVCache` con 4 tokens sink de atención más una ventana deslizante de 2.044 tokens, lo que permite memoria constante en streaming.

El entrenamiento se realizó en Modal sobre NVIDIA A10G en `bfloat16`, con datos de `fancyzhx/ag_news`, `stanfordnlp/sst2` y `nyu-mll/glue` (subconjunto mnli), usando `label_smoothing=0.1` y `weight_decay=0.05`. Se reporta una precisión de validación agregada del 64,73% sobre 1.500 muestras reservadas. La carga de pesos se hace en modo `strict=True`, sin cabezas de clasificación extra: la decisión se obtiene proyectando el estado oculto final a través de la matriz de embeddings compartida y puntuando slots de tokens reservados.

## Capacidades

- Clasificación y enrutamiento de temas en un solo paso (operación Choice) entre opciones arbitrarias.
- Puntuación continua de 0.0 a 1.0 sobre un estado de entrada (operación Score).
- Decisión booleana calibrada con probabilidad asociada (operación Noul).
- Confianza calibrada: ECE de 0,04 en AG News y 0,0239 en MNLI.
- Contexto largo mediante streaming de memoria constante hasta 32K+ tokens.
- Inferencia headless sin generación de texto token a token.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo System-1 de decisión única).
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de decisión calibrada, no dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: usar `choice()` para clasificar un mensaje entrante en categorías (World, Sports, Business, Sci/Tech) en ~36 ms, adecuado para pre-filtrado de colas de atención al cliente de alto volumen.
- Filtro de moderación binaria: usar `noul()` para decidir si un texto cumple una condición booleana (por ejemplo, sentimiento negativo) con probabilidad calibrada, útil como primera etapa antes de un modelo mayor.
- Gating de confianza en pipelines: usar `score()` para asignar una puntuación 0.0–1.0 a un estado y derivar a revisión humana los casos por debajo de un umbral, gracias a su calibración ECE baja.
- Clasificación de sentimiento en streaming: procesar flujos de comentarios con `StreamingKVCache` y ventana deslizante para mantener memoria constante en cargas sostenidas.
- Análisis de noticias a gran escala: clasificar titulares con AG News en un solo paso a 43.955 tok/s en T4 para agregación de tendencias por tema.
- Inferencia de relación textual (NLI): usar la operación de elección de 3 clases para tareas de implicación/contradicción/neutralidad en preprocesado de datasets.
- Despliegue en CPU o dispositivos de borde: al tener menos de 10 M de parámetros, cabe en entornos sin GPU para decisiones de baja latencia.

## Benchmarks y rendimiento

Evaluado sobre 500 muestras reservadas por tarea con `forward_logits()` de un solo paso y ECE de 10 bins, en Tesla T4 con `bfloat16`:

| Benchmark | Tipo de tarea | Precisión | ECE | Latencia T4 |
|---|---|---|---|---|
| AG News (`test[:500]`) | Enrutamiento de tema, 4 clases | 86,60% | 0,0400 | 36,64 ms |
| SST-2 (`validation[:500]`) | Noul binario / sentimiento | 66,40% | 0,1327 | 35,42 ms |
| MNLI (`validation_matched[:500]`) | NLI, 3 clases | 38,20% | 0,0239 | 35,59 ms |

Precisión de validación agregada reportada: 64,73% sobre 1.500 muestras reservadas. Throughput en T4: 43.955 tok/s con atención lineal.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bfloat16 (9,98 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: funciona en Tesla T4 (mediciones oficiales); cualquier GPU con soporte bfloat16 o fp32 es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: librería propia `micro_jev` (`MicroJev.from_pretrained`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~36 ms por inferencia en T4; 43.955 tok/s; en CPU 1,85 s para 2K de contexto (frente a 3,08 s con atención cuadrática).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Por categoría (clasificadores pequeños de decisión) podrían considerarse alternativas como clasificadores basados en DistilBERT o MiniLM, pero no se aportan métricas comparativas en la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| micro-jev-1 | 9,98 M | 2.048 (32K+ streaming) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no soporta otros idiomas.
- No es un modelo generativo: no produce texto, solo decisiones, puntuaciones y probabilidades.
- Rendimiento bajo en NLI: 38,20% de precisión en MNLI indica escasa capacidad para tareas de inferencia textual complejas.
- SST-2 con calibración deficiente: ECE de 0,1327 es notablemente alto frente a AG News y MNLI.
- Riesgo de alucinación no aplica en el sentido generativo, pero las decisiones pueden ser erróneas fuera de los dominios de entrenamiento (noticias, sentimiento, NLI).
- Con solo 9,98 M de parámetros, la capacidad de generalización es limitada; no se recomienda para tareas fuera de su distribución de entrenamiento.
- Repo de 0.0 GB y 0 descargas/likes: disponibilidad y mantenimiento no verificables en el momento de la ficha.
- El quickstart de la model card referencia el ID `Abhaykoul/micro-jev`, distinto del ID del repo (`VTXAI/micro-jev-1`); conviene verificar la ruta de carga.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse la licencia del modelo base `MinimaLabs/min-spark-1.7`.

## Enlaces

- Hugging Face: https://huggingface.co/VTXAI/micro-jev-1
- Modelo base: https://huggingface.co/MinimaLabs/min-spark-1.7
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
