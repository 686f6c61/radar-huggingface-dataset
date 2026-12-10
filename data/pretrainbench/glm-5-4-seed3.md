# PreTrainBench/glm-5.4-seed3

## Resumen

GLM 5.4 seed 3 es un modelo de lenguaje de 1.710 millones de parametros entrenado desde cero por el agente GLM 5.4 (en configuracion ZCode con razonamiento maximo) en el marco del benchmark PreTrainBench. El objetivo del experimento no es producir un modelo de proposito general, sino evaluar la capacidad de un agente autonomo para disenar, entrenar y entregar un modelo de lenguaje completo bajo un presupuesto fijo: dos maquinas de 8 H100 cada una durante 24 horas, sin pesos preentrenados. El resultado es un transformer denso con forma de Llama, 32 capas, anchura 2.048 y un vocabulario de 131.072 tokens.

El modelo se entreno sobre 31.500 millones de tokens con el optimizador Muon, elegido tras ejecuciones proxy frente a AdamW, y una mezcla de datos dominada por FineWeb-Edu (dos tercios) con el resto repartido entre codigo, Wikipedia, matematicas, libros y otros nueve idiomas. Alcanza un test BPB de 0,793 en la ponderacion Standard y 0,832 con pesos iguales, y 24,6 en los benchmarks few-shot v3.

Es relevante ahora como artefacto reproducible de investigacion sobre entrenamiento autonomo de LLMs: el trace completo del agente y la pagina del run estan publicados, lo que permite auditar cada decision de diseno. No es un modelo pensado para produccion ni para uso comercial general, y su licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, exportado como LlamaForCausalLM estandar |
| Parametros totales | 1.711.409.152 (1,71B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (declarado); datos de entrenamiento incluyen nueve idiomas adicionales sin detallar |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un decoder denso de 32 capas con anchura 2.048, atencion de grupo de consultas (16 cabezas de consulta de 128 dimensiones y 4 cabezas clave-valor), RoPE con base 500.000, MLP SwiGLU de 5.632 de anchura, pre-norm RMSNorm con epsilon 1e-5 mas una norma final, sin sesgos, sin normalizacion de consultas y claves, y embeddings de entrada y salida atados. La atencion causal se aplica a traves de los limites de documento dentro de cada ventana de 4.096 tokens durante el entrenamiento.

Se entreno desde cero durante 31.500 millones de tokens con el optimizador Muon, seleccionado tras ejecuciones proxy frente a AdamW. La mezcla de datos fue de dos tercios FineWeb-Edu y el resto codigo, Wikipedia, matematicas, libros y nueve idiomas adicionales. No se menciona RLHF, DPO ni ninguna fase de alineacion posterior al preentrenamiento. El tokenizador requiere Transformers 5 y exige anteponer el token de inicio a cada documento.

## Capacidades

- Generacion de texto autoregresiva en ingles, con capacidad limitada en los otros idiomas presentes en el corpus.
- Modelado de lenguaje base: no se documenta ningun ajuste por instrucciones, por lo que no cabe esperar seguimiento fiable de ordenes.
- Razonamiento y matematicas basicas derivadas del preentrenamiento, sin evaluacion publicada especifica.
- Generacion de codigo, favorecida por la inclusion de datos de codigo en el corpus.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin modo thinking, vision ni audio.
- Capacidad multilingue residual por los nueve idiomas del dataset, no declarada como soportada.

## Casos de uso

- Investigacion sobre entrenamiento autonomo de LLMs: replicar o auditar el run `1127-163437-24f4` usando el trace del agente y la pagina del run para estudiar las decisiones de diseno tomadas por el agente.
- Baseline de preentrenamiento a escala 1,7B: servir como referencia reproducible de BPB y few-shot para comparar tecnicas de mezcla de datos u optimizadores en el mismo presupuesto de computo.
- Estudio de optimizadores: analizar el efecto de Muon frente a AdamW en un regimen de 31.500 millones de tokens y 1,71B de parametros, con punto de comparacion documentado.
- Experimentos de tokenizacion: el vocabulario de 131.072 tokens permite estudiar el impacto de vocabularios grandes en modelos pequenos y en la eficiencia de tokens.
- Fine-tuning supervisado como punto de partida: al ser un LlamaForCausalLM estandar, se puede ajustar con herramientas habituales para tareas concretas en ingles.
- Evaluacion de riesgos de modelos no alineados: util para estudiar el comportamiento de un modelo puramente preentrenado ante prompts maliciosos o ambiguos en entornos controlados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,793 |
| Test BPB (pesos iguales, validacion) | 0,832 |
| Few-shot benchmarks v3 | 24,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 3,4 GB solo de pesos, mas cache KV y activaciones; en la practica unos 5-7 GB con contexto completo de 4.096 tokens.
- VRAM en cuantizacion de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 a maxima velocidad; cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4090) es suficiente para bfloat16 o cuantizacion.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`); vLLM y llama.cpp no estan documentados para este modelo, y este ultimo requeriria conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GLM 5.4 seed 3 | 1,71B | 4.096 | No disponible | Preentrenamiento desde cero por agente, sin alineacion |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Modelo instructivo con alineacion |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Preentrenado e instructivo, multilingue |
| SmolLM2 1.7B | 1,71B | 8.192 | Apache 2.0 | Preentrenado e instructivo, corpus abierto |

La comparacion con estos modelos es orientativa por tamano; no hay datos de benchmarks comunes publicados para GLM 5.4 seed 3 que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Ausencia de alineacion: al ser un modelo solo preentrenado, no sigue instrucciones de forma fiable y puede generar contenido inapropiado o peligroso.
- Riesgo alto de alucinacion: sin ajuste por instrucciones ni RLHF, la probabilidad de afirmaciones inventadas es elevada.
- Contexto limitado a 4.096 tokens, muy por debajo de los estandares actuales para tareas de contexto largo.
- Idiomas: solo el ingles esta declarado; el rendimiento en los otros nueve idiomas del corpus no esta evaluado ni garantizado.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Origen experimental: el modelo es el artefacto de un benchmark de agentes, no un producto mantenido; no hay garantia de soporte ni de actualizaciones.
- Requiere Transformers 5 para el tokenizador, lo que puede complicar la integracion en entornos con versiones anteriores.
- Sesgos: no se documenta ninguna evaluacion de sesgos; la mezcla dominada por FineWeb-Edu puede heredar los sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/glm-5.4-seed3
- Trace del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Pagina del run: https://pretrainbench.org/run/1127-163437-24f4
- Sitio de PreTrainBench: https://pretrainbench.org
