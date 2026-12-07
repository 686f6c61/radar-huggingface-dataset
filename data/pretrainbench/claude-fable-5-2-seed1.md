# PreTrainBench/claude-fable-5.2-seed1

## Resumen

Claude Fable 5.2 seed 1 es un modelo de lenguaje de 2.213 millones de parametros entrenado desde cero (sin pesos preentrenados) por un agente autonomo basado en Claude Code con razonamiento maximo, en el marco del benchmark PreTrainBench. El experimento consistio en una unica ejecucion de 24 horas sobre dos maquinas de 8 GPU H100 cada una (16 H100 en total), durante la cual el agente diseno los datos, entreno el modelo y lo dejo listo para su publicacion. El resultado es un decoder denso de estilo Llama exportado como `LlamaForCausalLM` nativo, con 30 capas, anchura 2.304 y 2.060 millones de parametros activos por token.

El modelo entrena 36.400 millones de tokens con una ventana de contexto de 4.096 tokens y un vocabulario de 65.536 entradas, y se distribuye en float32 (8,9 GB de repositorio). Su interes no reside tanto en el rendimiento absoluto como en la metodologia: sirve como referencia reproducible de lo que un agente de IA puede conseguir en un presupuesto fijo de computo, con traza completa publicada y resultados de validacion medidos en bits por byte (BPB). La model card reporta un BPB de test de 0,741 con la ponderacion estandar y 0,773 con pesos iguales, ademas de 27,4 en el benchmark few-shot v3.

Es relevante ahora porque documenta de forma transparente el proceso de preentrenamiento desde cero y permite estudiar decisiones de arquitectura, tokenizacion y datos tomadas por un agente, algo poco habitual en modelos publicados. No obstante, se trata de un artefacto de investigacion con licencia no especificada y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Llama (multi-head attention, SwiGLU, pre-norm RMSNorm, RoPE) |
| Parametros totales | 2.213.160.192 (2,21B) |
| Parametros activos | 2,06B por token (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32), compatible con transformers |
| Capas | 30 |
| Anchura del modelo | 2.304 |
| Cabezas de atencion | 18 cabezas de 128 dimensiones, con claves y valores propios por cabeza |
| MLP | SwiGLU de 6.144 de anchura |
| Vocabulario | 65.536 tokens |
| Tokens de entrenamiento | 36.400 millones (36,4B) |
| Embeddings | no atados (untied) |
| Biases / dropout | ninguno |
| Base RoPE | 10.000 |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de 30 capas con atencion multi-cabeza clasica (18 cabezas de 128 dimensiones, cada una con sus propias claves y valores, es decir, sin GQA), MLP SwiGLU de 6.144 de anchura, normalizacion RMSNorm pre-norm con ganancias aprendidas, RoPE con base 10.000 y embeddings de entrada y salida no atados. No usa sesgos ni dropout. Se exporta como `LlamaForCausalLM` nativo, lo que permite cargarlo con `AutoModelForCausalLM` de transformers sin codigo personalizado.

El entrenamiento se realizo integramente desde cero en una sola ejecucion de 24 horas sobre 16 H100, con 36.400 millones de tokens procesados y un total de 21 horas de entrenamiento efectivo tras la fase de tokenizacion de datos. Durante esa fase el agente ejecuto 20 pilotos pequenos para decidir hiperparametros y composicion del dataset. La model card no detalla la composicion exacta del corpus, el uso de RLHF o DPO (no se mencionan) ni innovaciones como decodificacion especulativa o atencion lineal; el diseno es deliberadamente convencional y orientado a la reproducibilidad. La traza completa del agente esta publicada en el dataset `PreTrainBench/traces`.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte de plantilla de chat no documentado.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano y el presupuesto de entrenamiento.
- Generacion de codigo y matematicas elementales, sin garantias de calidad en tareas complejas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No dispone de modo thinking, vision ni audio.
- Requiere anteponer el token de inicio del tokenizer a cada documento, segun indica la model card.

## Casos de uso

- Investigacion sobre preentrenamiento desde cero: el modelo y su traza permiten reproducir y auditar las decisiones de un agente (datos, tokenizacion, hiperparametros) en un presupuesto de computo fijo de 16 H100 durante 24 horas.
- Baseline de referencia en experimentos de scaling: con 2,21B parametros y 36,4B tokens, sirve como punto de comparacion controlado para estudiar leyes de escalado a baja escala.
- Evaluacion de metodologias de agentes: al estar publicada la traza completa, se puede analizar como un agente autonomo gestiona la fase de tokenizacion, los pilotos y el entrenamiento final.
- Generacion de texto en ingles para prototipos internos: adecuado para tareas de continuacion de texto y demostraciones tecnicas donde no se requiera alta calidad.
- Docencia y formacion: ejemplo real y documentado de arquitectura Llama minima (30 capas, 2.304 de anchura) para explicar atencion multi-cabeza, SwiGLU y RMSNorm con numeros concretos.
- Pruebas de infraestructura de inferencia: util para validar pipelines con transformers, text-generation-inference o endpoints compatibles antes de desplegar modelos mayores, dado su tamano moderado y pesos en float32.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,741 |
| Test BPB (pesos iguales, validacion) | 0,773 |
| Few-shot benchmarks v3 | 27,4 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites estandar, ni comparaciones numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 8,9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene reservar 12-16 GB.
- En float16/bfloat16 (conversion manual, no publicada): alrededor de 4,5 GB de pesos.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a gran escala; una RTX 4090 (24 GB) o RTX 3090 (24 GB) basta para inferencia en float32 o precision reducida.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en float32 y en tarjetas de 8-12 GB si se convierte a precision reducida.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference y endpoints compatibles segun los tags del repositorio; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Claude Fable 5.2 seed 1 | 2,21B | 4.096 | no disponible | Entrenado desde cero por un agente en 24 h sobre 16 H100; solo ingles |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Preentrenado con corpus masivo y alineado; mucho mas capable en tareas generales |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Multilingue, con versiones instruct y cuantizaciones amplias |
| SmolLM2 1.7B | 1,7B | 8.192 | Apache 2.0 | Entrenado con ~11 billones de tokens; orientado a eficiencia |

La comparacion es orientativa: los modelos de referencia se han entrenado con ordenes de magnitud mas de computo y datos, por lo que la comparacion directa de calidad no es significativa. No se dispone de benchmarks comunes publicados para este modelo.

## Limitaciones y advertencias

- Modelo de investigacion entrenado en 24 horas: la calidad esperada en razonamiento, codigo y matematicas es muy inferior a la de modelos preentrenados con billones de tokens.
- Sesgos desconocidos: la model card no documenta analisis de sesgo ni composicion del dataset, lo que impide evaluar riesgos de toxicidad o sesgo de dominio.
- Riesgo elevado de alucinacion en conocimiento factual, dado el limitado presupuesto de entrenamiento y el contexto de 4.096 tokens.
- Solo soporta ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el repositorio no incluye terminos explicitos.
- Pesos en float32: el repositorio ocupa 8,9 GB y no se ofrecen cuantizaciones oficiales, lo que limita el despliegue en entornos con poca memoria.
- Requiere anteponer el token de inicio del tokenizer a cada documento; ignorarlo degrada la calidad de la generacion.
- No hay garantias de mantenimiento, soporte ni actualizaciones por parte del autor.
- El nombre del modelo puede inducir a confusion: no es un modelo de Anthropic ni esta afiliado a Claude; es un artefacto generado por un agente en el benchmark PreTrainBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/claude-fable-5.2-seed1
- Pagina del benchmark: https://pretrainbench.org
- Pagina de la ejecucion: https://pretrainbench.org/run/1120-133749-50e5
- Traza del agente: https://huggingface.co/datasets/PreTrainBench/traces
