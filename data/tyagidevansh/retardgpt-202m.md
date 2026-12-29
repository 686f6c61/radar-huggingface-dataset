# tyagidevansh/retardGPT-202m

## Resumen

retardGPT 202M es un modelo de lenguaje decoder-only de 202,41 millones de parametros entrenado desde cero en MLX sobre Apple Silicon por el autor tyagidevansh. Su objetivo declarado es reproducir habla informal de internet, humor y slang, ademas de servir como motor de chat de voz local con baja latencia. El modelo se publica con pesos en `bfloat16` (safetensors para MLX) y dos cuantizaciones GGUF (Q4_K_M y Q8_0), lo que permite ejecutarlo en equipos muy modestos, incluidos Chromebooks con Celeron.

Es relevante ahora porque ejemplifica el flujo completo de un modelo "from scratch" de escala hobby entrenado en un portatil Apple: tokenizer BPE propio de 24.576 tokens, entrenamiento en tres fases (pretraining, mezcla larga de datos y SFT con enmascarado de perdida solo en el asistente), exportacion al formato `Qwen3ForCausalLM` y conversion a GGUF para `llama.cpp`, Ollama y LM Studio. Con un repositorio de 0,8 GB, descargas nulas y 0 likes en el momento de la ficha, se trata de un experimento personal reciente (subido el 29 de diciembre de 2026), sin licencia declarada y solo en ingles.

Arquitectura, contexto y datos de entrenamiento son limitados: el metadato del Hub indica 202.411.008 parametros, la libreria es MLX y el pipeline `text-generation`. No hay informacion publica sobre la longitud de contexto nativa, el numero de capas o cabezas, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (exportado en formato `Qwen3ForCausalLM`); detalles de capas/cabezas no disponibles |
| Parametros totales | 202.411.008 (202,41 M) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 130 MB), Q8_0 (GGUF, 206 MB), `bfloat16` (safetensors, 386 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, `bfloat16`), GGUF |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 202,41 M de parametros con tokenizer BPE a nivel de bytes propio de 24.576 tokens (`tokenizer_24k.json`). Se entrenó desde cero en MLX sobre Apple Silicon en cuatro etapas documentadas en la model card: (1) pretraining crudo de internet, 10.126 pasos y 663,62 M de tokens, con perdida de validacion de 3,25375; (2) traspaso en caliente, 1.440 pasos y 94,37 M de tokens, perdida 3,373125; (3) mezcla "long smart mix" con decaimiento de cooldown, 12.500 pasos y 819,20 M de tokens sobre `fineweb-edu`, `cosmopedia-v2`, `hacker-news` y texto de internet depurado, para cerrar en 3,0875; y (4) SFT `sft_chaos`, 500 pasos sobre 5.335 ejemplos de conversacion casual, comedia, chistes, slang y Discord, con enmascarado de perdida solo en las respuestas del asistente, guardando el mejor checkpoint en el paso 400 con perdida 2,8609.

El total de tokens de entrenamiento ronda los 1,58 mil millones, lo que corresponde a unas 7,8 pasadas por parametro. No consta el uso de RLHF ni DPO. La exportacion se realiza con `src/export_hf_qwen3.py` al formato de `Qwen3ForCausalLM` y posteriormente se convierte a GGUF con `llama.cpp`. El repositorio incluye tambien una interfaz web "paper-and-pencil" con FastAPI y sintesis de voz mediante Kokoro ONNX para reproduccion de audio concatenada al chat.

## Capacidades

- Generacion de texto conversacional en ingles con registro informal, humor, slang y estilo de Discord.
- Formato de chat mediante etiquetas `<|user|>` y `<|assistant|>` con token de parada `<|end|>`.
- Razonamiento multirrueda basico dentro del contexto efectivo, aunque el tamano de ventana no esta documentado.
- Inferencia local en Apple Silicon via MLX y en Windows, Linux, Mac, Ollama y LM Studio via GGUF.
- Integracion de voz: el servidor de ejemplo incluye TTS con Kokoro ONNX para chat hablado.
- Uso directo en `llama-cli` con opciones recomendadas de muestreo (`--temp 0.85`, `--repeat-penalty 1.15`).
- No dispone de tool calling, function calling, capacidades de agente multietapa, vision, audio de entrada ni modo de razonamiento especializado.

## Casos de uso

- Chat de voz local de baja latencia: con 202 M de parametros y cuantizacion Q4_K_M de 130 MB, el modelo puede alojarse en portatiles Apple Silicon junto al servidor FastAPI del repositorio, donde Kokoro ONNX sintetiza la respuesta y se obtiene una experiencia de conversacion offline sin nube.
- Prototipado de personajes comicos o bots de Discord: los 5.335 ejemplos de SFT centrados en comedia, chistes y slang hacen que el modelo sea adecuado para bots conversacionales con humor irreverente en comunidades de habla inglesa.
- Pruebas de despliegue en hardware muy limitado: la cuantizacion Q4_K_M a 130 MB cabe en Chromebooks con Celeron y permite demostrar pipelines `llama.cpp`, Ollama o LM Studio sin GPU dedicada.
- Educacion y experimentacion sobre entrenamiento desde cero: el autor publica scripts, configuraciones y el checkpoint intermedio, por lo que sirve como caso de estudio reproducible de pretraining, mezcla de datos y SFT con enmascarado de perdida solo del asistente.
- Generacion de texto creativo informal en ingles: por su sesgo hacia registro coloquial, puede emplearse para generar respuestas con jerga de foros, comentarios o subtitulos con estilo relajado.
- Evaluacion comparativa de tokenizer BPE propio: el vocabulario de 24.576 tokens es lo bastante pequeno para analizar su efecto en compresion y perplejidad frente a tokenizers estandar, sin necesidad de infraestructura costosa.
- Baseline de investigacion en modelos compactos: su rango de 200 M lo convierte en referencia para estudiar curvas de perdida, necesidad de datos y tecnicas de SFT en modelos sub-300M.
- Pruebas de servidor con UI web: el comando `src/server.py --run runs/sft_chaos --weights best.safetensors` permite montar un playground local con API compatible con endpoints, util para validar integraciones antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las perdidas de validacion de cada fase de entrenamiento: 3,25375 (pretraining), 3,373125 (traspaso caliente), 3,0875 (mezcla larga) y 2,8609 (mejor checkpoint de SFT `sft_chaos` en el paso 400). No se ofrecen comparaciones con MMLU, HumanEval, GSM8K u otras pruebas estandar.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (130 MB) funciona con menos de 0,5 GB de RAM libre; Q8_0 (206 MB) con aproximadamente 0,5-0,7 GB; `bfloat16` (386 MB) con alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier Apple Silicon con MLX para el checkpoint `bfloat16`; para GGUF, cualquier CPU x86-64 o ARM moderno, con o sin GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta actual e incluso integradas, asi como en Windows, Linux, macOS y Chromebooks antiguos con Celeron segun la model card.
- Opciones de despliegue: `llama.cpp` (`llama-cli -m retardGPT-202m-Q4_K_M.gguf -cnv`), Ollama (Modelfile con `temperature 0.85`, `repeat_penalty 1.15` y parada `<|end|>`), LM Studio, y MLX con el servidor FastAPI del repositorio.
- Latencia y throughput estimados: no disponible. El autor solo declara que sirve para chat de voz "rapido local"; no se publican tokens por segundo ni primeros tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Rendimiento publicado |
|---|---|---|---|---|---|---|
| retardGPT 202M | 202,41 M | no disponible | en | no disponible | safetensors, GGUF | no disponible (perdidas de validacion) |
| GPT-2 124M | 124 M | 1.024 tokens | en | MIT | safetensors, GGUF | documentado en literatura |
| SmolLM2-135M | 135 M | 2.048 tokens | en | Apache 2.0 | safetensors, GGUF | benchmarks publicos |
| Qwen2.5-0.5B | ~0,5 B | 32.768 tokens | multilingue | Apache 2.0 | safetensors, GGUF | benchmarks publicos |

La comparativa tiene caveats: GPT-2 124M, SmolLM2-135M y Qwen2.5-0.5B son referencias ampliamente evaluadas con licencias permisivas, mientras que retardGPT 202M carece de licencia declarada, de benchmarks y de contexto documentado. Su ventaja diferencial es el peso minimo en Q4_K_M (130 MB) y la integracion de voz local; sus desventajas son la ausencia de evaluaciones, el idioma unico y un proceso de SFT muy pequeno (5.335 ejemplos).

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica ningun tipo de licencia, por lo que el uso comercial no esta autorizado de forma explicita y requiere contactar con el autor.
- Sesgos y calidad: al tratarse de un modelo pequeno entrenado principalmente con texto coloquial de internet, el autor advierte de "confident nonsense", humor irreverente y exactitud factual desigual.
- Riesgo de alucinacion alto: 202 M de parametros y 1,58 mil millones de tokens de entrenamiento implican un conocimiento muy limitado y una propension notable a inventar hechos.
- Solo ingles: no se declara soporte para castellano u otros idiomas, y el tokenizer de 24.576 tokens penaliza el texto no ingles.
- Longitud de contexto desconocida: no hay documentacion sobre la ventana efectiva, lo que impide garantizar conversaciones largas o tareas multi-paso.
- Sin tool calling, sin agentes y sin modo de razonamiento: no es apto para pipelines que requieran llamadas a herramientas o cadenas de pensamiento estructuradas.
- Configuracion de muestreo sensible: el autor recomienda `temperature 0.85` y `repeat_penalty 1.15`; valores fuera de ese rango pueden dar bucles de repeticion o salidas inconsistentes.
- Artefacto en etapa temprana: 0 descargas y 0 likes en el Hub, sin comunidad que valide la calidad ni estabilidad de las conversiones GGUF.
- Dependencia de Kokoro ONNX para voz: el chatbot con audio requiere descargar modelos externos y, por tanto, conexion inicial y espacio adicional en disco.

## Enlaces

- Hugging Face: https://huggingface.co/tyagidevansh/retardGPT-202m
- Repositorio GitHub (codigo, scripts de entrenamiento y UI web): https://github.com/tyagidevansh/retardGPT
- Archivos relevantes en el Hub: `retardGPT-202m-Q4_K_M.gguf`, `retardGPT-202m-Q8_0.gguf`, `best.safetensors`, `config.json`, `tokenizer_24k.json`
- Script de exportacion al formato Hugging Face: `src/export_hf_qwen3.py` (en el repositorio)
- Servidor de demo con voz: `src/server.py` (en el repositorio), accesible en http://127.0.0.1:8000 tras arrancarlo
