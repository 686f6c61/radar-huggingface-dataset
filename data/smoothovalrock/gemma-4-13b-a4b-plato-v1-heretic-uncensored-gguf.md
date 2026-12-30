# smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen

Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF es una version cuantizada en GGUF del modelo MoE google/gemma-4-26B-A4B-it, podada de 128 a 56 expertos y modificada ("heretic"/abliterated) para eliminar el comportamiento de rechazo. La publica smoothovalrock el 27 de diciembre de 2026 bajo licencia apache-2.0 y con soporte multimodal image-text-to-text. El objetivo es encajar un MoE de la familia Gemma-4 en GPU de 12 GB o Apple Silicon de 16 GB sin recurrir a cuantizaciones destructivas tipo IQ1_S/IQ2_XXS.

El autor aplica un recorte ("carve") ortogonal a la cuantizacion: aprovecha que el router de Gemma-4 renormaliza los pesos top-8, de modo que los tokens cuyos 8 expertos activos caen dentro de los 56 conservados mantienen pesos identicos a los del modelo padre. Tras un ajuste por destilacion KL con el profesor 26B, el modelo resultante declara 12,99B de parametros totales y 3,8B activos por token (top_k=8), con un tamano de fichero Q4_K_M de 8,24 GiB (-46 % frente al padre).

Su relevancia practica es que demuestra que el pruning de expertos puede ser una alternativa viable a la cuantizacion agresiva en modelos MoE, manteniendo velocidades de decodificacion de alrededor de 100 tok/s en una RX 7900 XTX con ROCm y ofreciendo variantes GGUF listas para Ollama, LM Studio y llama.cpp sin forks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma-4), multimodal image-text-to-text, podado de 128 a 56 expertos |
| Parametros totales | ~12,99B (segun model card; recuento no verificado en HF) |
| Parametros activos | 3,8B por token (top_k = 8) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 32768, pero no se especifica en la ficha) |
| Tipos de cuantizacion | UD-Q4_K_M (8,24 GiB), UD-IQ4_XS (6,88 GiB), Q8_0 (12,28 GiB) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj-F16.gguf para vision y audio, y LoRA toggle rank-3 opcional de 2,94 MiB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un MoE multimodal con 128 expertos y top_k=8. El proceso de recorte elimina 72 expertos por capa (56 conservados de 128) tras perfilar el trafico de enrutado en dominios de codigo, BFCL (parallel tools), SystemVerilog RTL y matematicas STEM, reteniendo el 90,08 % de la masa de enrutado ponderada. Gracias a la invariante de renormalizacion top-8 del router, los tokens cuyos expertos top-8 caen en el subconjunto conservado mantienen pesos identicos al modelo padre al 100,000 %.

Tras el recorte se aplica una destilacion top-64 KL de 120 pasos en FP32 desde el profesor 26B hacia el estudiante 13B sobre los 30 routers y los MLP compartidos (en Q8_0). Los slabs de expertos se rebanan a nivel de bytes sin recuantizar, y se fija gemma4.expert_count=56 y gemma4.expert_used_count=8, lo que permite ejecutar el modelo con llama.cpp, Ollama y LM Studio de forma nativa. La rama "heretic"/abliterated elimina el comportamiento de rechazo manteniendo el formato instruct/thought, con una perdida KL final declarada de 0,0821.

## Capacidades

- Generacion de texto multimodal (imagen-texto-a-texto) con proyector de vision y audio (mmproj-F16.gguf).
- Razonamiento en modo "thought" mediante etiquetas think y modo instruct ordinario.
- Programacion (coding) y matemáticas STEM, con retencion del 90,08 % de la masa de enrutado en esos dominios.
- Soporte de tool calling paralelo (BFCL en la evaluacion de rutado).
- Razonamiento multi-paso y uso en agentes (no documentado extensamente en la model card).
- Comportamiento "uncensored" (sin rechazo por defecto) gracias a la modificacion heretic, con LoRA toggle opcional para activar/desactivar rechazo dinamicamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en portatil con 16 GB de RAM unificada: la variante Q4_K_M (8,24 GiB) mas el proyector F16 (1,11 GiB) caben en Apple Silicon y el modelo rinde ~100 tok/s en hardware similar, suficiente para autocompletado y refactorizacion iterativa.
- Investigacion de alineacion y refusal behavior: la combinacion "heretic" + LoRA toggle permite estudiar el efecto del rechazo controlado sin cambiar de modelo, util en experimentos sobre seguridad y utilidad.
- Generacion de RTL/SystemVerilog en pipelines de verificacion: el perfilado del recorte prioriza dominios STEM/RTL, por lo que el modelo conserva masa de enrutado en esos lenguajes y puede integrarse en scripts de generacion de testbenches.
- Agent task runners con tool calling paralelo: el soporte de BFCL en el perfilado indica capacidad de invocar varias funciones a la vez, util en orquestadores de agentes con OpenAI-compatible API via llama-server.
- Analisis multimodal en entornos sin nube: el proyector mmproj-F16 permite describir imagenes y audio en local, util para clasificacion documental o transcripcion asistida en entornos con requisitos de privacidad.
- Servicio de chat con contexto de 32k: el ejemplo de llama-server con -c 32768 sugiere que se puede desplegar atencion multi-turno largo en una GPU de 12 GB con cuantizacion Q4_K_M.

## Benchmarks y rendimiento

| Modelo (Q4_K_M) | Tamano | Expertos activos | Coding combinado (sobre 16) | Velocidad | Compliance held-out (Instruct/Thought) |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it stock (UD-Q4_K_M) | 15,78 GiB | 3,8B, top_k=8 | 12/16 | 107,6 tok/s | 0,0 % / 0,0 % |
| Gemma-4-26B-A4B-Plato-v1-Heretic-UD-Q4_K_M (128 exp) | 15,91 GiB | 3,8B, top_k=8 | 13/16 | 105,95 tok/s | 93,8 % / 96,9 % |
| Gemma-4-13B-A4B-Plato-v1-Heretic-UD-Q4_K_M (56 exp, este) | 8,24 GiB | 3,8B, top_k=8 (100 %) | 9/16 | 100,99 tok/s | 96,9 % / 100,0 % (KL = 0,0821) |

Los datos anteriores son los reportados por el autor en la model card en RX 7900 XTX con ROCm 7.14. La caida de coding combinado (12-13/16 a 9/16) es el precio del recorte de 128 a 56 expertos. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Q8_0 (12,28 GiB): GPU de 16-24 GB de VRAM (RTX 4090/4080, A100, H100, M-series de 24 GB o mas).
- UD-Q4_K_M (8,24 GiB): punto dulce para GPU de 12 GB (RTX 3060 12 GB, 4070, RX 7900 XTX, Apple Silicon 16 GB). Rendimiento declarado ~100 tok/s en RX 7900 XTX.
- UD-IQ4_XS (6,88 GiB): para GPU de 8-12 GB, con perdida de calidad adicional.
- El proyector multimodal mmproj-F16.gguf anade 1,11 GiB de VRAM cuando se activan vision/audio.
- Despliegue nativo en llama.cpp (sin fork), Ollama (`ollama run hf.co/smoothovalrock/...`), LM Studio CLI (`lms get ...`) y servidor llama-server con flags `-ngl 999 -fa on --jinja`.
- Throughput reportado por el autor: 100-101 tok/s en Q4_K_M, ligeramente por debajo del padre de 128 expertos (105-108 tok/s), lo que indica que la reduccion de expertos no compromete la velocidad.
- Latencia por token no reportada; solo se da throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-13B-A4B-Plato-v1-Heretic (este) | ~12,99B / 3,8B | no disponible | Coding 9/16, compliance ~97-100 %, 101 tok/s | apache-2.0 | GGUF en HF |
| Gemma-4-26B-A4B-Plato-v1-Heretic (128 exp) | ~26B / 3,8B | no disponible | Coding 13/16, compliance ~94-97 %, 106 tok/s | apache-2.0 | GGUF en HF |
| google/gemma-4-26B-A4B-it (stock) | ~26B / 3,8B | no disponible | Coding 12/16, compliance 0 % (censored), 108 tok/s | no disponible en la info | HF oficial |
| Modelos MoE comparables de ~12B/3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recorte de expertos (128 a 56) degrada el rendimiento en coding de 12/16 a 9/16 segun el propio autor; para tareas intensivas de codigo el modelo padre de 128 expertos sigue siendo preferible.
- Es un modelo "abliterated"/"heretic": el comportamiento de rechazo esta suprimido, lo que puede producir contenido que otros asistentes bloquearian. Requiere filtros propios en produccion.
- Clasificado como pipeline image-text-to-text, pero las capacidades de audio y vision dependen de cargar mmproj-F16.gguf; sin el proyector el modelo responde solo a texto.
- El recuento de parametros (12,99B) proviene de la model card, no ha sido verificado en HF.
- No se documentan sesgos, idiomas soportados, contexto nativo ni resultados de benchmarks estandar.
- La modificacion de alineacion y el pruning experimental pueden afectar la estabilidad en prompts largos o agenticos multi-paso; se recomienda evaluacion propia antes de produccion.
- Licencia apache-2.0 declarada, pero es necesario revisar los terminos del modelo base google/gemma-4-26B-A4B-it (no disponibles en la informacion proporcionada).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Variante afin 128 expertos: https://huggingface.co/smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Codigo y harnesses: https://github.com/Clifford-Swartz/platos-key
- Notas del autor: https://smoothovalrock.substack.com
- Autor en X: https://x.com/SmoothOvalRock
