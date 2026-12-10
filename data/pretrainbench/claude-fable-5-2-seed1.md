# PreTrainBench/claude-fable-5.2-seed1

## Resumen

Claude Fable 5.2 seed 1 es un modelo de lenguaje de 2.213 millones de parametros (2,21B) entrenado desde cero por el agente Claude Fable 5.2 (Claude Code en modo de razonamiento maximo) en una unica ejecucion del benchmark PreTrainBench. El experimento mide la capacidad de un agente de IA para disenar y ejecutar de forma autonoma el preentrenamiento completo de un modelo, partiendo de cero y sin pesos preentrenados, sobre un presupuesto fijo de dos maquinas con ocho H100 cada una durante 24 horas.

El modelo es un decoder denso de estilo Llama exportado como LlamaForCausalLM nativo, con 30 capas, anchura 2.304 y una ventana de contexto de 4.096 tokens. Se entrenaron 36.4B tokens con pesos en float32 y un vocabulario de 65.536 entradas. Su relevancia es fundamentalmente metodologica: no compite con modelos de produccion, sino que documenta hasta donde llega un agente automatizado en la tarea de preentrenar un modelo de lenguaje con recursos acotados.

El resultado reportado es un Test BPB de 0.741 con la ponderacion estandar del benchmark (0.773 con pesos iguales en validacion) y 27.4 en los benchmarks few-shot v3. El repositorio tiene un tamano de 8,9 GB y acumula 340 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Llama (LlamaForCausalLM nativo) |
| Parametros totales | 2.213.160.192 (2,21B) |
| Parametros activos | No aplica (modelo denso; 2,06B usados por token segun la model card) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es un decoder denso de estilo Llama con atencion multi-head de 18 cabezas de 128 dimensiones, cada una con sus propias claves y valores (sin GQA), MLP SwiGLU de 6.144 de anchura, pre-norm con RMSNorm de ganancias aprendidas, RoPE con base 10.000, embeddings no atados (untied) y sin sesgos ni dropout. La profundidad es de 30 capas y la anchura de 2.304, con un vocabulario de 65.536 tokens.

El entrenamiento se realizo integramente desde cero, sin pesos preentendidos, sobre 16 H100 repartidas en dos maquinas durante aproximadamente 21 horas de entrenamiento efectivo, tras 20 pilotos pequenos ejecutados mientras se tokenizaban los datos. Se procesaron 36.4B tokens. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores, ni la composicion detallada del dataset. La innovacion principal no es arquitectonica, sino de proceso: el diseno, la orquestacion y la entrega del modelo los realizo un agente autonomo dentro de PreTrainBench.

## Capacidades

- Generacion de texto autoregresiva en ingles, con tokenizador propio y token de inicio (bos) que debe anteponerse a cada documento.
- Modelado de lenguaje base (next-token prediction) entrenado sobre 36.4B tokens; no se documenta ajuste por instrucciones.
- Razonamiento de contexto corto limitado a 4.096 tokens.
- Capacidad multilingue practicamente nula: la model card declara unicamente ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking).
- Evaluado mediante Test BPB y benchmarks few-shot (v3), lo que indica cierto rendimiento en tareas de conocimiento y razonamiento de formato estandar.

## Casos de uso

- Investigacion en preentrenamiento automatizado: sirve como referencia reproducible del resultado que un agente puede alcanzar con 16 H100 durante 24 horas, util para estudiar la viabilidad de pipelines autonomos de entrenamiento.
- Baseline academico de modelos de 2B: su BPB de 0.741 y su puntuacion few-shot de 27.4 permiten comparar tecnicas de tokenizacion, curricula de datos o configuraciones de entrenamiento bajo un presupuesto fijo.
- Estudio de escalado y eficiencia: al conocer tokens (36.4B), parametros (2,21B) y horas de GPU, se puede analizar la relacion compute-optima en regimenes de recursos limitados.
- Reproduccion y auditoria de experimentos: la traza completa del agente esta publicada, lo que permite reconstruir decisiones de diseno (arquitectura, tokenizador, datos) y auditar el proceso.
- Generacion de texto en ingles para tareas de completado simples: con 4.096 tokens de contexto puede emplearse en prototipos de continuacion de texto o generacion de documentos cortos donde no se requiera instruccion ni alineacion.
- Docencia y divulgacion: ejemplo didactico de como se construye un Llama desde cero, con codigo de carga minimo y pesos en float32 faciles de inspeccionar.
- Evaluacion de frameworks de inferencia: util para validar despliegues de transformers y TGI con modelos Llama nativos de 2B y contexto corto.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0.741 |
| Test BPB (pesos iguales, validacion) | 0.773 |
| Few-shot benchmarks v3 | 27.4 |

No se han publicado en la informacion disponible resultados desagregados por tarea (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 8,9 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para inferencia comoda.
- En cuantizacion a 8 bits (si se generara) rondaria los 2,2-2,5 GB; en 4 bits, en torno a 1,2-1,5 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 16 GB o mas, como RTX 4090, RTX A6000, L40S, A100 o H100; el modelo cabe sobradamente en una sola GPU profesional.
- Cabe en GPU de consumo: si, en RTX 3090, 4080, 4090 y superiores en float32; en GPUs de 8 GB requeriria cuantizacion, no disponible oficialmente.
- Opciones de despliegue: transformers (soporte nativo LlamaForCausalLM), text-generation-inference (tag endpoints_compatible) y, potencialmente, llama.cpp u Ollama si se convirtieran los pesos a GGUF, conversion no publicada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Claude Fable 5.2 seed 1 | 2,21B | 4.096 | No disponible | Hugging Face, safetensors float32 |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | Hugging Face, amplio ecosistema |
| Llama 3.2 3B | 3,21B | 128K | Llama 3.2 Community License | Hugging Face, amplio ecosistema |
| Qwen2.5 1.5B | 1,54B | 32K | Apache 2.0 (mayoria de variantes) | Hugging Face, amplio ecosistema |

La comparacion de rendimiento numerico con estas alternativas no esta disponible en la informacion proporcionada. Frente a ellas, la principal diferencia es que Claude Fable 5.2 seed 1 es un modelo de investigacion entrenado desde cero sin alineacion, con contexto mucho mas corto y solo en ingles.

## Limitaciones y advertencias

- Modelo de investigacion: no ha pasado por RLHF, DPO ni ajuste por instrucciones, por lo que no debe esperarse un comportamiento de asistente.
- Ventana de contexto muy corta (4.096 tokens) frente a los 32K-128K de modelos contemporaneos de tamano similar.
- Solo ingles; sin capacidad multilingue documentada.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo elevado de alucinacion y de generar contenido sesgado o toxico, dado el preentrenamiento puro sobre datos no documentados en detalle.
- Rendimiento modesto segun el propio benchmark (27.4 en few-shot v3), lejos de modelos de 2B alineados de proposito general.
- Pesos en float32 (8,9 GB), lo que encarece el almacenamiento y el ancho de banda frente a alternativas en bf16.
- Sin garantias de mantenimiento ni soporte por parte del autor; el valor principal es la reproducibilidad del experimento.
- El nombre del modelo puede inducir a confusion con modelos comerciales de Anthropic; no guarda relacion con ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/claude-fable-5.2-seed1
- Pagina del run en PreTrainBench: https://pretrainbench.org/run/1120-133749-50e5
- Trazas del agente (dataset): https://huggingface.co/datasets/PreTrainBench/traces
- Sitio de PreTrainBench: https://pretrainbench.org
