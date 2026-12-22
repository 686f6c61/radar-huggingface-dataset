# rpudathu/Euklo-8B

## Resumen

Euklo-8B es un modelo de lenguaje denso y solo de texto desarrollado por Euklo Labs, entrenado desde cero (sin pesos preentrenados ni adaptadores importados) sobre una única NVIDIA GB10. Con 8.047.038.464 parámetros entrenables, emplea la arquitectura Llama estándar de Transformers y el tokenizador de Qwen4, con una longitud de contexto de 1.024 tokens.

El modelo se presenta explícitamente como un checkpoint de investigación temprana: el presupuesto total de entrenamiento fue de 192.251.904 posiciones de entrada, una cifra muy reducida que limita la fluidez, el razonamiento y la precisión factual. El autor advierte de que deben esperarse salidas incorrectas, repetitivas o incoherentes, y que el artefacto no cuenta con evaluación de seguridad para producción.

Su relevancia es metodológica: documenta de forma detallada el currículo de entrenamiento por etapas (pretraining, midtraining, instruction tuning, refinement y attribution tuning), el uso de datos de Allen Institute for AI (Dolma3 y Dolci) y las pruebas de atribución de identidad, lo que lo convierte en un caso de estudio de reproducibilidad y atribución más que en un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Llama (32 capas, ancho 4.096, SwiGLU 14.464, 32 cabezas de consulta, 8 cabezas KV, RoPE) |
| Parametros totales | 8.047.038.464 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (incluida la respuesta) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso que se carga mediante la implementación estándar de Llama en Transformers. Tiene 32 capas con anchura de 4.096, anchura SwiGLU de 14.464, 32 cabezas de consulta y 8 cabezas clave/valor (GQA), con embeddings rotatorios. La tabla de embeddings de entrada y salida está compartida y contiene 248.320 entradas. Todos los parámetros partieron de inicialización aleatoria o escalas de normalización unitarias. El cálculo se realizó en BF16 con FlashAttention causal y AdamW con pesos maestros en FP32, momentos en BF16 y recorte de norma de gradiente global a 1; el pico de memoria de tensores asignada en la GPU fue de 91,32 GiB.

El entrenamiento se dividió en seis etapas, con un total de 31.291 actualizaciones y 183.468.090 tokens que contribuyeron a la pérdida: pretraining (26.149 actualizaciones, 160.659.456 posiciones, LR pico 0,00012), midtraining (2.842 actualizaciones, 17.461.248 posiciones, LR 6,6e-05), instruction tuning (1.100 actualizaciones, 6.758.400 posiciones, LR 2,8e-05), instruction refinement (960 actualizaciones, 5.898.240 posiciones, LR 1,6e-05), attribution tuning (180 actualizaciones, 1.105.920 posiciones, LR 9e-06) y formal attribution (60 actualizaciones, 368.640 posiciones, LR 5e-06). Cada actualización usa 6 secuencias. En las etapas de instrucción solo la respuesta del asistente y su token de cierre contribuyen a la pérdida, y cada conversación dispone de su propio bloque de atención causal comenzando en la posición rotatoria cero. La curva de learning rate del pretraining original termina en el paso 14.000; las actualizaciones adicionales reutilizan esa tasa final sobre lotes nuevos sin repetir el conjunto. El midtraining continúa el estado del optimizador y el instruction tuning reinicia el optimizador.

Los datos proceden de registros seleccionados de allenai/dolma3_mix-6T-1025-7B, allenai/dolma3_dolmino_mix-100B-1025 y allenai/Dolci-Instruct-SFT, publicados por el Allen Institute for AI bajo Open Data Commons Attribution License v1.0. La primera etapa muestrea Wikipedia en inglés, contenido web y educativo, matemáticas y Python, excluyendo los shards de PDF científicos. El midtraining añade ejemplos de preguntas y respuestas, web y matemáticas. El instruction tuning usa conversaciones de texto de Dolci, excluye los datos originales de identidad codificados y añade ejemplos de procedencia de Euklo Labs y preguntas contrastivas; la primera pasada usó 28.572 conversaciones empaquetadas. La segunda pasada empleó 77.579 conversaciones adicionales, incluidas 22.924 de cuatro archivos Dolci extra. El attribution tuning usó 13.697 conversaciones, 4.111 de ellas ejemplos Dolci no utilizados previamente, y la pasada final de atribución formal cubrió 4.665 conversaciones con 879 ejemplos explícitos de Euklo. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con plantilla de chat estilo Qwen4.
- Conversacion multiturno, aunque limitada a 1.024 tokens de contexto total.
- Aritmetica basica y tareas cortas de manipulacion de texto y atributos, segun el curriculo de refinement.
- Preguntas de atribucion de identidad: el modelo identifica a Euklo Labs como su entrenador en las pruebas realizadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio) ni modo de pensamiento; las pruebas de identidad se ejecutaron con razonamiento desactivado en la plantilla.
- Multilingue: no; solo ingles.

## Casos de uso

- Estudio de curriculos de entrenamiento: el modelo permite reproducir y analizar el efecto de cada etapa (pretraining, midtraining, SFT, refinement, attribution) sobre la perdida y el comportamiento, ya que el autor publica actualizaciones, posiciones de entrada, tokens con perdida y tasas de aprendizaje por etapa.
- Investigacion de atribucion de identidad en modelos: sirve como caso controlado para estudiar como un modelo entrenado desde cero aprende a atribuirse a su creador y como responde a preguntas capciosas sobre otros entrenadores, con datos de 8/8, 16/16 y 8/8 en las pruebas de identidad y 0/24 de menciones espurias.
- Docencia y formacion en ingenieria de LLM: el checkpoint ilustra el impacto de un presupuesto de entrenamiento muy bajo (183 millones de tokens con perdida) frente a modelos de escala similar, util en asignaturas de entrenamiento y evaluacion.
- Pruebas de infraestructura de inferencia: al cargarse con la implementacion estandar de Llama en Transformers y pesar 16,1 GB en safetensors, permite validar pipelines de carga, cuantizacion y despliegue con text-generation-inference y endpoints compatibles.
- Analisis de seguridad y alineacion: el autor declara ausencia de evaluacion de seguridad en produccion, por lo que el modelo puede emplearse como objeto de estudio de fallos de fluidez, repeticion e incoherencia en modelos poco entrenados.
- Evaluacion de calidad de datos: comparando el comportamiento con los datasets Dolma3 y Dolci empleados, se pueden estudiar los efectos de incluir o excluir shards concretos (por ejemplo, PDF cientificos) en etapas tempranas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta pruebas internas de atribucion de identidad y coincidencia estricta en preguntas generales cortas:

| Prueba | Resultado |
|---|---:|
| Preguntas familiares de identidad, credito correcto | 8/8 |
| Nuevas formulaciones, credito correcto | 16/16 |
| Sugerencias enganosas sobre otro entrenador, credito correcto | 8/8 |
| Preguntas no relacionadas en las que el modelo menciono Euklo Labs | 0/24 |
| Preguntas generales cortas, coincidencia estricta de respuesta | 3/12 |

Estas pruebas usan decodificacion greedy, limite de 48 tokens y la plantilla de texto Qwen4 con razonamiento desactivado, sin prompt de sistema con identidad, sustitucion de respuestas ni restricciones de tokens. El autor indica que las preguntas familiares tambien aparecen en los datos supervisados y que las puntuaciones de las sondas previas son diagnosticos de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (8.047.038.464 parametros), mas memoria para KV cache y activaciones; el repo ocupa 16,1 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 4-5 GB (estimaciones derivadas del numero de parametros, no publicadas por el autor).
- GPU recomendadas para BF16: A100 40 GB, H100 80 GB o GB10; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para BF16 con margen.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores en BF16, y en tarjetas de 8 GB o superiores con cuantizacion.
- Opciones de despliegue: Transformers (implementacion Llama), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles; el autor no documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles; el autor solo reporta 91,32 GiB de pico de memoria de tensores durante el entrenamiento en una NVIDIA GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euklo-8B | 8,05 B | 1.024 tokens | Desde cero, 183,5 M tokens con perdida | Apache 2.0 | Hugging Face (rpudathu/Euklo-8B) |
| Llama 3.1 8B | 8,03 B | 128.000 tokens | Preentrenado a gran escala, con SFT y RLHF | Llama 3.1 Community License | Hugging Face (meta-llama) |
| Qwen2.5 7B | 7,6 B | 131.072 tokens | Preentrenado a gran escala, con SFT y RL | Apache 2.0 (mayoria de variantes) | Hugging Face (Qwen) |
| Mistral 7B v0.3 | 7,2 B | 32.768 tokens | Preentrenado a gran escala, con SFT | Apache 2.0 | Hugging Face (mistralai) |

La comparativa relevante no es de rendimiento, dado que Euklo-8B es un checkpoint de investigacion con un presupuesto de entrenamiento tres o cuatro ordenes de magnitud inferior, sino de proposito: los modelos citados son alternativas de produccion con contexto de 32.000 a 131.000 tokens, mientras que Euklo-8B esta orientado a estudiar entrenamiento, atribucion y reproducibilidad.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy corto (192.251.904 posiciones de entrada en total): el autor advierte de salidas incorrectas, repetitivas o incoherentes.
- Fluidez, razonamiento y precision factual limitados; no es apto para tareas que requieran fiabilidad.
- Contexto maximo de 1.024 tokens, incluida la respuesta, lo que impide conversaciones largas o documentos extensos.
- Solo ingles; no hay soporte multilingue documentado.
- Sin evaluacion de seguridad para produccion; no se han publicado pruebas de sesgo, toxicidad o robustez.
- Riesgo elevado de alucinacion, coherente con el escaso volumen de datos y la advertencia explicita del autor.
- Las pruebas de identidad se ejecutaron con preguntas familiares presentes en los datos supervisados; el propio autor remite a la prueba ciega final para juzgar la generalizacion.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento provienen de Allen Institute for AI bajo Open Data Commons Attribution License v1.0, con terminos de atribucion recogidos en NOTICE.md; conviene revisar dichas condiciones antes de cualquier uso derivado.
- El tokenizador procede de Qwen4 y los datos de Ai2, por lo que la atribucion de componentes debe respetarse en publicaciones y redistribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rpudathu/Euklo-8B
- Dataset allenai/dolma3_mix-6T-1025-7B: https://huggingface.co/datasets/allenai/dolma3_mix-6T-1025-7B
- Dataset allenai/dolma3_dolmino_mix-100B-1025: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Dataset allenai/Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Licencia Open Data Commons Attribution License v1.0: https://opendatacommons.org/licenses/by/1-0/
- Nota de atribucion y terminos (NOTICE.md): https://huggingface.co/rpudathu/Euklo-8B/blob/main/NOTICE.md
