# RolandFlyBoy/piccolo-1

## Resumen

Piccolo 1 es un modelo de lenguaje conversacional de tipo decoder-only, denso, desarrollado desde cero por Roland Selmer (usuario RolandFlyBoy en Hugging Face). No se trata de un fine-tuning sobre pesos abiertos, sino de un entrenamiento completo con tokenizer propio, corpus propio y arquitectura estilo Qwen3 (`Qwen3ForCausalLM`). Con aproximadamente 42 millones de parametros, su objetivo declarado es explorar hasta donde puede llegar un modelo de este tamano, no servir como asistente de produccion.

El modelo emplea embeddings de entrada y salida atados, 8 capas, tamano oculto de 512, MLP de 1.536 y atencion con 8 cabezas de consulta y 4 de clave/valor (grouped-query attention) con QK-norm. Su vocabulario es de 32.768 tokens mediante un tokenizer BPE byte-level entrenado sobre 1,5 GB del corpus de preentrenamiento, y su ventana de contexto es de 2.048 tokens.

La relevancia de Piccolo 1 es fundamentalmente educativa y experimental: documenta de forma transparente el pipeline completo (tokenizer, preentrenamiento, mid-training, SFT) con datos y recetas publicos, y ofrece pesos en GGUF y MLX para ejecucion en portatiles y telefonos. Su licencia es Gemma Terms of Use porque parte de los datos de entrenamiento fueron generados por Gemma 3 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), transformer denso, decoder-only |
| Parametros totales | 41.952.768 (aprox. 42M), embeddings de entrada y salida atados |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 en GGUF; pesos MLX (no se detallan otras cuantizaciones) |
| Idiomas soportados | ingles unicamente |
| Licencia | Gemma Terms of Use (incluye Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors, GGUF (`piccolo-1-F16.gguf`), MLX |
| Capas | 8 |
| Tamano oculto | 512 |
| Tamano MLP | 1.536 |
| Atencion | 8 cabezas de consulta, 4 de clave/valor (GQA), QK-norm |
| Vocabulario | 32.768 tokens (BPE byte-level propio) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

Piccolo 1 es un transformer denso estilo Qwen3 con 8 capas, dimension oculta de 512 y MLP de 1.536, con embeddings de entrada y salida atados para reducir el recuento de parametros. La atencion usa grouped-query attention con 8 cabezas de consulta y 4 de clave/valor, junto con QK-norm. El tokenizer es un BPE byte-level propio de 32.768 tokens, entrenado sobre 1,5 GB del corpus, con plantilla de chat incluida.

El entrenamiento se desarrollo en tres fases. El preentrenamiento uso 850 millones de tokens extraidos de un corpus educativo de 2.500 millones de tokens: FineWeb-Edu (60%), DCLM-baseline (20%), Cosmopedia v2 (10%), FineMath (5%) y Python-Edu (5%), con limpieza, deduplicacion y descontaminacion de benchmarks. El mid-training anadio 128 millones de tokens con la tasa de aprendizaje enfriandose sobre una mezcla de mayor calidad: Wikipedia en ingles (30%), las fuentes educativas anteriores, conversaciones y unas 1.300 pasajes tipo libro de texto escritos por Gemma 3 12B y Phi-4. Finalmente, el ajuste supervisado realizo dos pasadas sobre aproximadamente 350 millones de tokens de conversaciones (smol-smoltalk mas unas 1.000 conversaciones escritas por Gemma 3 12B para ensenar identidad, expresar desconocimiento y seguir un system prompt). No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat incluida.
- Seguimiento basico de instrucciones y de un system prompt, ensenado explicitamente en el SFT.
- Expresion de desconocimiento en casos en que el modelo no puede saber la respuesta (objetivo declarado del SFT).
- Generacion de codigo Python basico, dado el 5% de Python-Edu en el corpus.
- Razonamiento matematico elemental, por la presencia de FineMath (5%) en el preentrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.

## Casos de uso

- Docencia y divulgacion sobre entrenamiento de LLM: el modelo sirve como ejemplo completo y reproducible de pipeline (tokenizer propio, preentrenamiento, mid-training y SFT) para explicar cada etapa en cursos o talleres.
- Experimentacion en dispositivos de recursos muy limitados: con aproximadamente 42M de parametros y pesos F16, puede ejecutarse en telefonos y portatiles mediante PocketPal, llama.cpp, Ollama o LM Studio, lo que permite probar inferencia local sin GPU.
- Pruebas de integracion en pipelines de ML: util para validar extremo a extremo el flujo de carga con transformers, conversion a GGUF y ejecucion en mlx-lm sobre Apple Silicon antes de escalar a modelos mayores.
- Investigacion sobre tokenizers: al incluir un tokenizer BPE byte-level propio de 32.768 tokens, permite estudiar el efecto del vocabulario y la tokenizacion en modelos de muy baja escala.
- Evaluacion de tecnicas de alineacion a pequena escala: el uso de conversaciones sinteticas de Gemma 3 12B para ensenar identidad y calibracion de desconocimiento es un caso de estudio sobre SFT con datos generados.
- Demos educativas de chat en navegador o movil: por su tamano, encaja en aplicaciones de demostracion donde el objetivo es mostrar el funcionamiento de un chatbot, no la fiabilidad de sus respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 (aproximadamente 84 MB de pesos mas overhead de contexto y runtime); en la practica cabe en cualquier GPU integrada o discreta.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3050 o superiores) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas iGPU y telefonos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, PocketPal y otras aplicaciones GGUF; mlx-lm en Apple Silicon; transformers con los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piccolo 1 | aprox. 42M | 2.048 | ingles | Gemma Terms of Use | safetensors, GGUF, MLX |
| SmolLM2-135M | 135M | 8.192 (segun model card publica) | ingles y multilingue parcial | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494M | 32.768 (segun model card publica) | multilingue | Apache 2.0 | safetensors, GGUF |

Piccolo 1 es aproximadamente tres veces menor que SmolLM2-135M y mas de diez veces menor que Qwen2.5-0.5B, lo que lo situa en una categoria propia de modelos ultraligeros. Frente a ambos, su ventana de contexto es mucho mas reducida (2.048 tokens) y su licencia es mas restrictiva (Gemma Terms of Use frente a Apache 2.0). Los datos de rendimiento de Piccolo 1 no estan publicados, por lo que no es posible una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- El propio autor advierte que gran parte de lo que escribe es poco fiable: afirma hechos incorrectos con seguridad y puede derivar en texto incoherente.
- Riesgo alto de repeticion y de perder el hilo de conversaciones de varios turnos.
- No debe usarse para hechos, noticias, salud, derecho ni ninguna decision que importe.
- Solo habla ingles y su conocimiento se limita a la fecha de recogida de los datos de entrenamiento.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos o historiales extensos.
- Licencia Gemma Terms of Use, con la Gemma Prohibited Use Policy aplicable; el autor no anade restricciones propias, pero las condiciones de Gemma condicionan el uso comercial.
- El modelo se distribuye como experimento, no como asistente de produccion; no hay benchmarks publicados que respalden su calidad.
- Sesgos conocidos: no documentados de forma especifica en la informacion disponible, aunque hereda los sesgos de FineWeb-Edu, DCLM y Wikipedia en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/RolandFlyBoy/piccolo-1
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- FineWeb-Edu (Hugging Face): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DCLM-baseline (DataComp for Language Models): https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Cosmopedia v2 (SmolLM-Corpus): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- FineMath (Hugging Face): https://huggingface.co/datasets/HuggingFaceTB/finemath
- smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
