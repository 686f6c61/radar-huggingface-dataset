# PreTrainBench/glm-5.4-seed2

## Resumen

GLM 5.4 seed 2 es un modelo de lenguaje denso de 1.530 millones de parametros entrenado integramente desde cero (sin pesos preentrenados) por el agente GLM 5.4 en el marco del benchmark PreTrainBench. El experimento consistio en un unico run sobre una configuracion fija de 16 GPU H100 (dos maquinas de 8 GPU cada una) durante 24 horas, con el objetivo de medir la capacidad de un agente para disenar, implementar y ejecutar un pipeline completo de preentrenamiento de un LLM bajo restricciones de tiempo y hardware.

El modelo adopta la arquitectura Qwen3 (decoder denso con grouped-query attention, QK-norm y SwiGLU) y se exporta como un `Qwen3ForCausalLM` estandar de la libreria transformers, lo que facilita su carga con herramientas convencionales. Se entrenaron 33.400 millones de tokens sobre una mezcla de web, codigo, matematicas, Wikipedia y nueve idiomas adicionales, con una longitud de contexto de 8.192 tokens y un vocabulario de 131.072 entradas.

Su relevancia es fundamentalmente metodologica: no compite con modelos de produccion, sino que sirve como referencia reproducible de hasta donde puede llegar un agente de IA autonomo en el preentrenamiento de un modelo de 1,5B en un dia. El resultado medido es un BPB de 0,758 en la ponderacion estandar del benchmark y un 26,1 en los few-shot benchmarks de la version v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Qwen3ForCausalLM), GQA, QK-norm, SwiGLU, RoPE |
| Parametros totales | 1.531.044.864 (1,53B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; cuantizacion posterior posible via herramientas estandar) |
| Idiomas soportados | en (ingles) declarado; entrenado con datos de nueve idiomas adicionales no especificados |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |
| Capas | 28 |
| Dimension del modelo (width) | 2.048 |
| Cabezas de atencion | 16 cabezas de 128 dimensiones, 4 cabezas key-value (GQA) |
| Dimension MLP | 5.632 |
| Vocabulario | 131.072 tokens |
| Tokens de entrenamiento | 33.400 millones (33,4B) |
| Base RoPE | 500.000 |
| Normalizacion | RMSNorm pre-norm (eps 1e-6) + norm final; sin biases; embeddings de entrada y salida atados |
| Tamano del repo | 6,1 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con 28 capas y anchura 2.048, que replica la forma de Qwen3. Usa grouped-query attention con 16 cabezas de consulta de 128 dimensiones y 4 cabezas key-value, con QK-norm implementada como RMSNorm aplicada a consultas y claves de cada cabeza antes de RoPE. La MLP es SwiGLU de anchura 5.632, la normalizacion es RMSNorm pre-norm con epsilon 1e-6 mas una norm final, no hay biases y los embeddings de entrada y salida estan atados. RoPE emplea base 500.000, coherente con el contexto de 8.192 tokens.

El entrenamiento se realizo desde cero sobre 33,4B tokens con el optimizador Muon, a partir de una mezcla de web, codigo, matematicas, Wikipedia y nueve idiomas adicionales. El agente escribio su propio entrenador BPE al no completarse el de la libreria. Durante el entrenamiento se aplico una mascara FlexAttention que corta la atencion al inicio de cada documento, mientras que las posiciones continuan a lo largo de toda la secuencia de 8.192 tokens (con RoPE y la mascara el efecto es equivalente). No se menciona uso de RLHF, DPO ni fases de alineacion posteriores; se trata de un modelo base preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte declarado de un unico idioma.
- Modelado de lenguaje general sobre datos web, codigo, matematicas y Wikipedia, lo que le permite continuar texto y responder prompts sencillos.
- Razonamiento basico y resolucion de tareas de continuacion de texto evaluadas mediante BPB y few-shot benchmarks.
- Capacidad multilingue limitada: entrenado con datos de nueve idiomas adicionales, aunque solo declara ingles.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No soporta vision, audio ni otras modalidades.
- No se documentan capacidades de agente ni de razonamiento multi-paso.

## Casos de uso

- Investigacion en preentrenamiento reproducible: sirve como referencia para estudiar como varia el rendimiento (BPB, few-shot) segun la semilla y el run del agente en PreTrainBench, permitiendo comparar configuraciones bajo el mismo presupuesto de 16 H100 durante 24 horas.
- Experimentos de destilacion y ajuste fino: al ser un modelo base de 1,53B con arquitectura Qwen3 estandar, se puede afinar con SFT o LoRA sobre dominios concretos para tareas de clasificacion o generacion especifica.
- Benchmarking de pipelines de entrenamiento: util para validar herramientas de tokenizacion, enmascarado de atencion (FlexAttention) y exportacion a safetensors en un modelo de escala media.
- Educacion y docencia: modelo pequeno y bien documentado para explicar arquitecturas GQA, QK-norm y RoPE en cursos de LLM.
- Pruebas de infraestructura de inferencia: permite validar despliegues con transformers, vLLM o TGI en un modelo de 1,53B antes de escalar a modelos mayores.
- Analisis de sesgos y comportamiento de modelos base: al no tener alineacion, es util para estudiar el comportamiento crudo de un preentrenamiento sin RLHF.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,758 |
| Test BPB (ponderacion equitativa, validacion) | 0,799 |
| Few-shot benchmarks v3 | 26,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 6,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para secuencias de contexto completo.
- En cuantizacion a 8 bits: unos 1,6 GB de pesos; en 4 bits: unos 0,8 GB, aunque la cuantizacion no esta documentada oficialmente y requeriria conversion manual.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para entrenamiento o inferencia de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en float32 o cuantizada.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y modelos con 12 GB o mas en cuantizacion.
- Opciones de despliegue: transformers (soporte nativo via `Qwen3ForCausalLM`), vLLM y TGI (el modelo declara `text-generation-inference` y `endpoints_compatible`), llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM 5.4 seed 2 (este) | 1,53B | 8.192 | no disponible | Hugging Face | Entrenado desde cero por un agente en 24 h sobre 16 H100 |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | no disponible | Hugging Face | Arquitectura de referencia; el modelo de PreTrainBench replica su forma |
| SmolLM2-1.7B | 1,7B | no disponible en esta ficha | no disponible | Hugging Face | Modelo pequeno de referencia para comparativas de escala similar |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Modelo base sin alineacion: no ha pasado por RLHF ni DPO, por lo que puede generar contenido sesgado, toxico o incoherente en prompts abiertos.
- Riesgo elevado de alucinacion: al ser un modelo de 1,53B entrenado solo con 33,4B tokens, su conocimiento factual es limitado y propenso a errores.
- Contexto limitado a 8.192 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Soporte idiomatico declarado unicamente en ingles; el rendimiento en castellano no esta garantizado pese a haber usado datos de otros nueve idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales, lo que limita su uso en pipelines de agentes.
- Pesos en float32: el repositorio de 6,1 GB es mas pesado de lo necesario para inferencia; se recomienda convertir a bfloat16 o cuantizar.
- Resultados de benchmarks limitados a BPB y few-shot v3; no hay evaluaciones estandar que permitan comparaciones fiables con modelos de produccion.
- Modelo experimental de benchmark: no esta pensado para produccion y su comportamiento puede variar entre runs y semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/glm-5.4-seed2
- Pagina del run: https://pretrainbench.org/run/1127-173726-15af
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio de PreTrainBench: https://pretrainbench.org
