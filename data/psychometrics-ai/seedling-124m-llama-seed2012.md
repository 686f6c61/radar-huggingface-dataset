# psychometrics-ai/seedling-124m-llama-seed2012

## Resumen

Seedling-124m-llama-seed2012 es un modelo de lenguaje de 124,8 millones de parámetros con arquitectura decoder estilo Llama, desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos diseñados para investigación psicométrica comparada. El modelo se entrenó sobre 20.000 millones de tokens procedentes de una mezcla al 50 % de FineWeb y FineWeb-Edu, con el mismo orden de datos, tokenizador y configuración que el resto de la suite.

Su relevancia radica en que forma parte de un experimento controlado: existen cuatro variantes con la misma arquitectura y datos que solo difieren en la semilla aleatoria de inicialización (1974, 2012, 2015 y 2026), lo que permite estudiar la variabilidad debida al azar en el emerger de patrones de respuesta ante ítems de tests psicológicos durante el pretraining. Además, este repositorio conserva 87 checkpoints intermedios accesibles como ramas, desde la inicialización hasta los 20.000 millones de tokens, lo que lo convierte en una herramienta poco habitual para análisis longitudinal del entrenamiento.

No es un modelo orientado a producción generalista: su ventana de contexto es de 1.024 tokens, solo soporta inglés y su entrenamiento se completó en 31,38 horas con una única NVIDIA A100-SXM4-80GB, con un coste estimado de 68,71 dólares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama-style decoder (transformer causal con GQA, RoPE, RMSNorm y SwiGLU) |
| Parámetros totales | 124.766.976 (124,8 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 43,4 GB por las 87 ramas de checkpoints) |

Detalles arquitectónicos adicionales: 12 capas de decoder, dimensión de embedding 768, 12 cabezas de atención y 4 cabezas clave/valor (grouped-query attention).

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal de 12 capas con embedding de 768 dimensiones, 12 cabezas de atención y 4 cabezas de clave/valor, lo que implica grouped-query attention con una ratio de 3:1 entre cabezas de query y de clave/valor. Emplea rotary position embeddings (RoPE) para codificar la posición, RMSNorm en lugar de LayerNorm y SwiGLU como función de activación en el bloque feed-forward.

El entrenamiento consumió 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno, con una mezcla al 50 % de FineWeb y FineWeb-Edu (ambos bajo licencia ODC-By 1.0). El tokenizador es un BPE a nivel de byte compartido por toda la suite Seedling y entrenado sobre OpenWebText. Se usó AdamW con weight decay 0,1 y betas (0,9; 0,95); la tasa de aprendizaje subió linealmente hasta 0,0006 en 200 pasos y luego siguió un decaimiento coseno hasta 0,00006. La model card no menciona fases de RLHF, DPO ni instrucción supervisada: el modelo es exclusivamente un checkpoint de pretraining. Se conservaron 87 checkpoints etiquetados por número de tokens (desde la inicialización hasta `20B`) como ramas del repositorio, y el estado final del entrenamiento para continuar training está en el repositorio `seedling-124m-llama-seed2012-training`.

## Capacidades

- Generación de texto en inglés mediante decodificación autoregresiva; el checkpoint final (`20B`) es el que obtuvo menor pérdida de validación.
- Continuación de secuencias y patrones sencillos: obtiene 72,7 % en la tarea de "next in a sequence" y 33,8 % en LAMBADA.
- Comprensión gramatical: 79,3 % de precisión en BLiMP (67 subtests, 3.350 ítems).
- Conocimiento físico y de sentido común elemental: 64,6 % en PIQA y 42,0 % en HellaSwag (solo ActivityNet).
- Ciencias básicas: 51,2 % en ARC-Easy.
- Aritmética y matemáticas de nivel elemental muy limitadas: 13,3 % en matemáticas escritas graduadas y 33,3 % en elección múltiple.
- No tiene soporte de tool calling ni de function calling documentado.
- No tiene modo de razonamiento explícito, visión, audio ni capacidades multimodales.
- No ha recibido ajuste por instrucciones, por lo que no respeta prompts conversacionales.
- Multilingüismo: solo inglés (según el campo `language: en` y los datasets de entrenamiento).

## Casos de uso

- Investigación psicométrica sobre emergencia de patrones: los 87 checkpoints permiten medir en qué punto del entrenamiento aparecen respuestas correlacionadas con ítems de tests psicológicos y cómo varían entre semillas, lo que el resto de la suite (semillas 1974, 2015 y 2026) permite replicar.
- Estudios de variabilidad por semilla: comparar las curvas de pérdida y las puntuaciones de las diez pruebas de la model card frente a las variantes de la misma arquitectura para cuantificar el ruido de inicialización.
- Línea base para experimentos de scaling y arquitectura: al estar emparejado en datos, orden y tokenizador con otros modelos Seedling, sirve como control para evaluar cambios arquitectónicos.
- Análisis de dinámica de entrenamiento: los checkpoints intermedios (por ejemplo `step1` a `step128` y luego bloques por millones de tokens) permiten trazar sondas lineales, estudiar memorización temprana o medir el coste de cada fase del schedule.
- Tests de infraestructura de inferencia: con 124,8 M de parámetros y 1.024 tokens de contexto, es adecuado para validar pipelines de serving (TGI, vLLM, transformers) y para medir sobrecostes de batching o cuantización antes de pasar a modelos mayores.
- Generación de texto controlada en estudios perceptuales: sirve para producir continuaciones en inglés sobre prompts cortos, con la ventaja de que cada rama permite reproducir exactamente el comportamiento del modelo en un punto concreto del entrenamiento.
- Docencia y prototipado de investigación: por su tamaño reducido y su licencia MIT, se puede cargar en una única GPU de consumo o incluso en CPU para reproducir los resultados de la model card (WikiText-2, BLiMP, LAMBADA, HellaSwag, PIQA, ARC-Easy).

## Benchmarks y rendimiento

Métricas de la model card para el checkpoint final (`20B`):

| Medida | Valor |
|---|---|
| Pérdida de validación | 3,127 |
| Perplejidad de validación | 22,805 |
| WikiText-2 (bits per byte, zero-shot, 62 artículos) | 0,951 (menor es mejor) |

Precisión en tareas (mayor es mejor; los shots indican ejemplos resueltos en el prompt):

| Tarea | Shots | Ítems | Precisión |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0 % |
| Matemáticas graduadas, escritas | 3 | 60 | 13,3 % |
| Matemáticas graduadas, elección múltiple | 3 | 60 | 33,3 % |
| Siguiente en una secuencia | 3 | 33 | 72,7 % |
| Siguiente primo | 3 | 21 | 9,5 % |
| Gramática (BLiMP) | 0 | 3.350 | 79,3 % |
| Última palabra (LAMBADA) | 0 | 500 | 33,8 % |
| Final de historia (HellaSwag) | 0 | 500 | 42,0 % |
| Sentido físico (PIQA) | 0 | 500 | 64,6 % |
| Ciencia (ARC-Easy) | 0 | 500 | 51,2 % |

La model card incluye además una figura comparativa frente a seis modelos abiertos (dos tamaños de GPT-2, dos de SmolLM2 y dos de Pythia) en WikiText-2 y las nueve pruebas de precisión, pero no se transcriben los valores numéricos de esos modelos en el texto disponible. LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 ítems de cada conjunto; HellaSwag cubre solo ActivityNet y HellaSwag y PIQA usan precisión normalizada por longitud.

## Requisitos de hardware

- VRAM para inferencia: en fp32 los 124,8 M de parámetros ocupan aproximadamente 0,5 GB de pesos; en bf16/fp16, unos 0,25 GB; con cuantización de 8 bits, en torno a 0,13 GB, y con 4 bits, unos 0,07 GB. A esto hay que sumar la caché KV de 1.024 tokens, muy pequeña (12 capas, 4 cabezas KV, dimensión de cabeza de 64).
- GPU recomendadas: el propio entrenamiento se hizo con una única NVIDIA A100-SXM4-80GB (31,38 horas registradas), pero para inferencia basta cualquier GPU moderna; una RTX 4090 o una RTX 3060 de 12 GB es más que suficiente y sobrada.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM, y también en CPU sin problema.
- Opciones de despliegue: el repositorio está marcado como compatible con `text-generation-inference` y `endpoints_compatible`, y usa la librería `transformers` (con `AutoModelForCausalLM` y `AutoTokenizer`). No se documentan pesos GGUF ni cuantizaciones publicadas para llama.cpp u Ollama en la información disponible, aunque un modelo de 124,8 M se puede cuantizar sin dificultad si se generan esos formatos.
- Latencia y throughput: no disponibles. La model card indica que el entrenamiento duró 30,83 horas solo en pasos y 31,38 horas totales, pero no publica cifras de latencia o throughput de inferencia.
- Tamaño del repositorio: 43,4 GB, debido a que contiene 87 checkpoints en ramas separadas; el checkpoint individual final pese a tener 124,8 M de parámetros ocupa aproximadamente un orden de 0,5 GB en fp32.

## Comparativa con modelos similares

La model card menciona una comparación gráfica con dos tamaños de GPT-2, dos de SmolLM2 y dos de Pythia, pero no incluye los números concretos en el texto. En la tabla siguiente se indica lo que sí está documentado en la información disponible y se marca como no disponible el resto.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| seedling-124m-llama-seed2012 | 124,8 M | 1.024 | MIT | Checkpoint final a 20.000 M de tokens; semilla 2012 |
| seedling-124m-llama | 124,8 M | 1.024 | MIT | Misma suite, semilla 1974; 11 checkpoints en lugar de 87 |
| seedling-124m-llama-seed2015 | 124,8 M | 1.024 | MIT | Misma suite, semilla 2015; 87 checkpoints |
| seedling-124m-llama-seed2026 | 124,8 M | 1.024 | MIT | Misma suite, semilla 2026; 87 checkpoints |
| GPT-2, SmolLM2, Pythia | no disponible | no disponible | no disponible | Aparecen en la figura comparativa de la model card, sin cifras transcritas |

La información disponible no incluye los resultados numéricos de GPT-2, SmolLM2 ni Pythia, por lo que no se puede construir una tabla cuantitativa de comparación.

## Limitaciones y advertencias

- Modelo de pretraining puro: no ha recibido RLHF, DPO ni ajuste de instrucciones, por lo que no debe usarse como asistente conversacional ni como base lista para producción sin fine-tuning adicional.
- El documento de la model card se interrumpe en la sección de uso previsto y limitaciones; el texto disponible termina en "This is a pretraine", por lo que las limitaciones específicas declaradas por el autor están incompletas en la información proporcionada.
- Ventana de contexto muy corta: 1.024 tokens impiden tareas de contexto largo, RAG con documentos extensos o conversaciones multi-turno elaboradas.
- Solo inglés: un único idioma declarado y datos de entrenamiento exclusivamente en inglés (FineWeb y FineWeb-Edu).
- Rendimiento débil en matemáticas y razonamiento numérico: 0,0 % en la tabla del 9, 9,5 % en siguiente primo y 13,3 % en matemáticas escritas graduadas; 33,3 % en elección múltiple.
- Riesgo de alucinación alto en un modelo de 124,8 M entrenado con 20.000 M de tokens sin ajuste; la precisión en HellaSwag (42,0 %) y LAMBADA (33,8 %) indica un razonamiento de sentido común y de predicción de palabras muy básico.
- Sesgos conocidos: no disponibles en la información proporcionada. Al proceder de FineWeb y FineWeb-Edu, hereda los sesgos de su filtrado, pero la model card no documenta un análisis de sesgos.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; los datasets de origen (FineWeb y FineWeb-Edu) están bajo ODC-By 1.0, lo que también exige atribución.
- Uso previsto declarado: investigación psicométrica y comparación de arquitecturas; los propios autores describen el modelo como un checkpoint de pretraining para estudio, no como un sistema para aplicaciones en producción.
- Propósito del experimento: el interés científico está en comparar las cuatro semillas (1974, 2012, 2015 y 2026) sobre la misma arquitectura y datos; el checkpoint `1974` tiene 11 checkpoints frente a los 87 de esta variante, lo que conviene tener en cuenta si se va a hacer una comparación por pasos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2012
- Variante semilla 1974: https://huggingface.co/psychometrics-ai/seedling-124m-llama
- Variante semilla 2015: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2015
- Variante semilla 2026: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2026
- Estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2012-training
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de referencia (arXiv 2406.17557): https://arxiv.org/abs/2406.17557
- OpenWebText (corpus del tokenizador): http://Skylion007.github.io/OpenWebTextCorpus
