# nicolasramos/MiniCPM-o-5_5-MLX-6bit

## Resumen

MiniCPM-o 5.5 MLX 6-bit es una conversion cuantizada del modelo omni-modal openbmb/MiniCPM-o 5.5 (revision `22e33b1e`), un MoE de 35B de parametros totales con 3B activos que cubre texto, vision, audio y habla full-duplex. La conversion la firma Nicolas Ramos el 1 de enero de 2027 y esta pensada para ejecucion local sobre Apple silicon mediante la libreria MLX y el adaptador `mlx-vlm`.

La cuantizacion es afin con tamano de grupo 64 y alcance selectivo: solo se cuantizan los pesos del modelo de lenguaje (expertos MoE enrutados a 6 bits, resto de matrices 2D del LM a 8 bits y routers en BF16), mientras que la torre de vision, el encoder de audio Whisper, el stack TTS, los embeddings y las normalizaciones permanecen en BF16. El repositorio pesa 30,53 GB.

Su relevancia actual es doble: por un lado permite inferir un modelo omni-modal de escala 35B-A3B en un Mac con memoria unificada, algo inviable en BF16; por otro, sirve como referencia practica para cuantizaciones selectivas en arquitecturas MoE multimodales donde la precision de los routers y del encoder de audio condiciona la calidad. El adaptador acepta texto, imagenes y audio grabado y devuelve texto; la salida de voz y la conversacion full-duplex no forman parte del adaptador MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE omni-modal (texto, vision, audio) con adaptador MLX; base MiniCPM-o 5.5 (35B-A3B) |
| Parametros totales | 35B (35B-A3B segun la model card del base) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin, group size 64: expertos MoE enrutados 6-bit, resto de pesos 2D del LM 8-bit, routers BF16; vision tower, encoder Whisper, TTS, embeddings y norms en BF16 |
| Idiomas soportados | no disponible (prueba de humo reportada en espanol; el base incluye evaluacion multilingue MMMLU/MMLU-ProX) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-*.safetensors` + `model.safetensors.index.json`) |
| Tamano del repositorio | 30,53 GB |
| Biblioteca | MLX (`mlx-vlm==0.8.6`, `mlx 0.33.0`) |
| Hardware objetivo | Apple silicon |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B de parametros totales con 3B activos por token, disenado como modelo omni-modal: incorpora una torre de vision, un encoder de audio Whisper y un stack TTS junto al modelo de lenguaje. El adaptador MLX conserva las componentes no lingüisticas en BF16 y aplica la cuantizacion unicamente a las matrices del LM, manteniendo los routers en BF16 para preservar las decisiones de enrutamiento, que son criticas en un MoE.

Los datos de entrenamiento del base (numero de tokens, composicion del dataset, etapas de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card del base menciona un modo instruct y evalua interaccion full-duplex (Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0), pero no detalla el proceso de entrenamiento. La conversio MLX proviene del adaptador `minicpmo55_mlx` de Xylolabs Inc. (Jiyong Youn), publicado bajo Apache-2.0.

## Capacidades

- Generacion de texto y razonamiento en modo instruct; el template de chat admite `enable_thinking=False` y etiquetas think para modo de razonamiento extendido.
- Entrada multimodal: texto, imagenes y audio grabado; la salida del adaptador MLX es solo texto.
- Razonamiento matematico avanzado (AIME 2025/2026, MATH-500, GSM8K) y comprension de conocimiento general y chino (CMMLU, C-Eval).
- Generacion de codigo (HumanEval, MBPP, LiveCodeBench v6).
- Tool calling y uso de agentes (BFCL V4, tau2-Bench).
- Capacidades multilingues evaluadas en el base (MMMLU, MMLU-ProX).
- Capacidades omni-modales del base (vision AVG 70,7; omni-modal AVG 56,2; audio y habla) reportadas en la model card oficial, si bien la salida de voz y el full-duplex no estan implementados en el adaptador MLX.
- Inferencia local sobre Apple silicon mediante MLX.

## Casos de uso

- Asistente multimodal local en un Mac: el adaptador acepta imagenes y audio grabado, lo que permite transcribir y comentar grabaciones o capturas sin salir del equipo, aprovechando que los encoders de vision y audio se mantienen en BF16.
- Atencion al cliente con tool calling: el soporte de BFCL V4 (63,8) y tau2-Bench (78,2) lo hace util para agentes que consultan APIs; conviene fijar la longitud de contexto segun el despliegue, ya que no esta documentada en la ficha de la conversion.
- Generacion de codigo asistida: HumanEval 93,3 y MBPP 87,9 lo sitúan como alternativa razonable para autocompletado y revision de codigo en flujos locales de desarrolladores con Apple silicon.
- Razonamiento matematico y tutorizacion: MATH-500 98,4 y AIME 2025 70,8 permiten resolver y explicar problemas paso a paso; el modo thinking del template de chat ayuda a exponer el razonamiento.
- Procesamiento de documentos escaneados: al combinar torre de vision y LM, sirve para extraer informacion de capturas o facturas y resumirla, aunque la precision OCR depende de la cuantizacion del LM.
- Agentes multi-paso en equipos de investigacion: las puntuaciones en BBH (90,4) y GPQA Diamond (76,1) lo hacen adecuado para tareas de razonamiento encadenado con herramientas externas en entornos controlados.
- Prototipado de investigacion en MLX: al ser una conversion reproducible con adaptador propio bajo Apache-2.0, permite estudiar el efecto de cuantizar selectivamente expertos MoE frente a mantener routers en BF16.

## Benchmarks y rendimiento

Resultados de la model card oficial del base (modo instruct):

| Tarea | Benchmark | MiniCPM-o 5.5 | MiniCPM-V 4.7 35B-A3B | Qwen3.5-Omni-Flash | Gemini 3.5 Flash-Lite |
|---|---|---:|---:|---:|---:|
| Conocimiento | CMMLU | 89,6 | 90,1 | 86,2 | 82,5 |
|  | MMLU | 91,0 | 91,5 | 89,2 | 91,7 |
|  | MMLU-Pro | 82,8 | 83,3 | 79,9 | 83,8 |
|  | MMLU-Redux | 92,4 | 92,8 | 90,0 | 92,8 |
|  | C-Eval | 92,0 | 91,2 | 86,0 | 88,9 |
|  | SuperGPQA | 60,0 | 61,2 | 54,9 | 62,8 |
| Seguimiento de instrucciones | IFEval (PLS) | 89,7 | 88,0 | 85,2 | 86,7 |
|  | IFBench (PLL) | 46,7 | 39,7 | 38,4 | 39,3 |
| Razonamiento | BBH | 90,4 | 90,8 | 82,2 | 91,3 |
|  | GPQA Diamond | 76,1 | 75,3 | 76,4 | 75,7 |
| Matematicas | AIME 2025 | 70,8 | 66,5 | 56,5 | 44,6 |
|  | AIME 2026 | 75,0 | 78,1 | 59,0 | 59,2 |
|  | MATH-500 | 98,4 | 96,8 | 94,2 | 95,2 |
|  | GSM8K | 96,4 | 96,8 | 96,1 | 96,7 |
| Codigo | HumanEval | 93,3 | 94,5 | 90,2 | 97,0 |
|  | MBPP | 87,9 | 86,8 | 82,5 | 88,3 |
|  | LiveCodeBench v6 | 57,0 | 58,3 | 56,6 | 56,8 |
| Multilingue | MMMLU | 77,2 | 77,9 | 81,4 | 76,2 |
|  | MMLU-ProX | 53,6 | 65,5 | 49,1 | 75,3 |
| Tool use y agentes | BFCL V4 | 63,8 | 60,1 | 55,3 | 55,9 |
|  | tau2-Bench | 78,2 | 84,7 | 78,0 | 46,4 |
| AVG |  | 79,1 | 79,5 | 74,6 | 75,6 |

Interaccion full-duplex (base): Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0. La model card oficial tambien reporta vision (AVG 70,7) y omni-modal (AVG 56,2). No se han publicado resultados de benchmarks especificos de esta conversion cuantizada en 6 bits.

## Requisitos de hardware

- Repositorio de 30,53 GB en disco; la inferencia requiere memoria unificada suficiente para pesos mas KV cache y activaciones, no cuantificado en la documentacion disponible.
- Hardware objetivo: Apple silicon (M-series). No hay instrucciones ni soporte documentado para GPU CUDA.
- Software: `mlx==0.33.0` y `mlx-vlm==0.8.6`, con el wheel del adaptador incluido en `adapter/`; prueba de humo realizada en Linux CPU.
- oMLX no soporta aun la arquitectura MiniCPM-o 5.5 a fecha 2027-01-01; la ruta recomendada es mlx-vlm.
- Latencia y throughput estimados: no disponibles.
- Despliegue alternativo: no disponible para vLLM, llama.cpp, Ollama o TGI, al ser pesos MLX con adaptador especifico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AVG tabla oficial) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| MiniCPM-o 5.5 (base) | 35B-A3B MoE omni-modal | no disponible | 79,1 | Apache-2.0 | Hugging Face |
| MiniCPM-V 4.7 35B-A3B | 35B-A3B MoE vision-lenguaje | no disponible | 79,5 | no disponible | Hugging Face |
| Qwen3.5-Omni-Flash | no disponible | no disponible | 74,6 | no disponible | no disponible |
| Gemini 3.5 Flash-Lite | no disponible | no disponible | 75,6 | propietaria | API |

La comparativa de rendimiento corresponde al modelo base sin cuantizar; el efecto de la cuantizacion 6-bit MLX no esta medido.

## Limitaciones y advertencias

- El adaptador MLX solo genera texto: la salida de voz y la conversacion full-duplex del modelo base no estan soportadas.
- La cuantizacion afecta unicamente al LM; no hay evaluacion publicada del impacto de la cuantizacion 6-bit en tareas de razonamiento, codigo o vision.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles.
- La longitud de contexto no esta documentada en la ficha de la conversion.
- Restriccion practica de plataforma: solo Apple silicon con mlx-vlm; oMLX no soporta aun la arquitectura.
- Licencia Apache-2.0: permite uso comercial con atribucion; consultar `LICENSE` y `NOTICE` del repositorio y las atribuciones al adaptador de Xylolabs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nicolasramos/MiniCPM-o-5_5-MLX-6bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Referencia del adaptador (Xylolabs, 4-bit): https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-4bit
