# RikkaBotan/NexteraBERTv2-base-rte-gguf

## Resumen

NexteraBERTv2-base-rte-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-base-rte, un encoder de tipo BERT orientado a clasificacion de secuencias (tarea RTE, reconocimiento de implicacion textual) y afinado para ingles. Lo publica el investigador independiente japones RikkaBotan bajo licencia MIT, y esta pensado para ejecutar la inferencia de clasificacion con pesos reducidos en lugar de cargar el checkpoint original en precision completa.

El modelo cuenta con 128.751.832 parametros (aproximadamente 129 millones, coherente con un BERT-base) y se distribuye en seis variantes de cuantizacion que van desde F32 (494,6 MiB) hasta Q4_K_M (90,6 MiB). Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. La particularidad principal es que estos GGUF no son compatibles con llama.cpp, sino con el runtime propio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

Su relevancia es acotada pero util: permite desplegar un clasificador BERT afinado para RTE con un footprint de memoria inferior a 100 MiB en la variante de 4 bits, manteniendo una precision casi identica a la del modelo fp32 (87,36 frente a 86,64 en Q4_K_M sobre 277 ejemplos de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo BERT (NexteraBERTv2) |
| Parametros totales | 128.751.832 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml, runtime propio NexteraBERTv2.cpp) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de la familia NexteraBERTv2, con 128,75 millones de parametros, afinado para la tarea RTE (Reconocimiento de Implicacion Textual) como clasificador de secuencias. La model card no detalla la composicion del dataset de preentrenamiento ni del ajuste fino, ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable esta en el formato de distribucion: los archivos GGUF usan los formatos de cuantizacion de ggml (los mismos que emplea llama.cpp), pero llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. Se cargan mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas de un multiplo de 256 pesos, y el resto de filas usan el tipo uniforme mas cercano (regla de llama.cpp).

## Capacidades

- Clasificacion de secuencias en ingles (pipeline `text-classification`).
- Evaluacion de pares de frases para la tarea RTE (implicacion textual), con soporte para una o dos frases de entrada.
- Inferencia con pesos cuantizados de 4 a 32 bits, con precision casi identica al modelo fp32.
- Carga autocontenida: cada archivo GGUF incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificacion, no un modelo generativo.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Clasificacion de implicacion textual en pipelines de NLP: el modelo evalua si una frase implica, contradice o es neutral respecto a otra, usando la cabeza de clasificacion RTE incluida en el GGUF.
- Filtrado de pares de preguntas y respuestas en sistemas de FAQ: permite descartar respuestas no implicadas por la pregunta con un modelo de menos de 100 MiB en Q4_K_M.
- Deteccion de contradicciones en bases de conocimiento: comparar afirmaciones extraidas de documentos para marcar pares inconsistentes antes de indexarlos.
- Verificacion de coherencia en resumenes automaticos: comprobar si cada frase del resumen esta implicada por el texto fuente.
- Clasificacion de pares en entornos con memoria limitada: la variante Q4_K_M (90,6 MiB) cabe en CPU y en GPUs consumer de gama baja, util para servicios de clasificacion en edge.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como caso de estudio para medir el impacto de F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M sobre la precision de un encoder (87,36 en fp32 frente a 86,64 en Q4_K_M).

## Benchmarks y rendimiento

La model card publica la precision sobre 277 ejemplos de validacion (posiciones enmascaradas para un encoder) y la concordancia con el modelo fp32:

| Archivo | Precision | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 87,36 | - | - |
| F32 | 87,36 | 100,00 | 1,0000 |
| F16 | 87,36 | 100,00 | 1,0000 |
| Q8_0 | 87,36 | 99,28 | 0,9987 |
| Q6_K | 87,00 | 98,92 | 0,9824 |
| Q5_K_M | 87,36 | 99,28 | 0,9861 |
| Q4_K_M | 86,64 | 97,11 | 0,9504 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SuperGLUE) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 90,6 MiB (Q4_K_M) y 494,6 MiB (F32) solo para los pesos; el modelo es lo bastante pequeno para ejecutarse en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso iGPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en todas las gamas, incluida la mayoria de iGPU con memoria compartida.
- Opciones de despliegue: no es compatible con llama.cpp, vLLM, TGI ni Ollama; se carga con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime a PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-base-rte-gguf | 128,75 M | No disponible | Clasificacion RTE (en) | MIT | GGUF via NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-base-rte | 128,75 M | No disponible | Clasificacion RTE (en) | MIT | Checkpoint PyTorch original |
| BERT-base (google-bert/bert-base-uncased) | ~110 M | 512 tokens | Encoder general (en) | Apache 2.0 | PyTorch, safetensors, GGUF via llama.cpp |
| RoBERTa-base | ~125 M | 512 tokens | Encoder general (en) | MIT | PyTorch, safetensors |

La diferencia clave frente a BERT-base y RoBERTa-base es que NexteraBERTv2-base-rte-gguf esta afinado especificamente para RTE y su GGUF no es compatible con llama.cpp, lo que limita su portabilidad frente a los encoders estandar.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Es un encoder de clasificacion: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Los archivos GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) ni en runtimes estandar; requieren el script propio de NexteraBERTv2.cpp.
- La precision se evaluo sobre solo 277 ejemplos de validacion, una muestra pequena que limita la fiabilidad estadistica de las cifras.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en pares fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero el modelo base y el runtime deben verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validacion externa conocida; conviene evaluarlo en el dominio objetivo antes de produccion.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-rte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-rte
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
