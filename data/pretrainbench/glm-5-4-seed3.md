# PreTrainBench/glm-5.4-seed3

## Resumen

GLM 5.4 seed 3 es un modelo de lenguaje de 1.710 millones de parametros entrenado desde cero por el agente GLM 5.4 (en configuracion ZCode con razonamiento maximo) dentro del banco de pruebas PreTrainBench. No se trata de un modelo de produccion de Zhipu AI ni de una version del GLM comercial: es el resultado de una ejecucion automatica de 24 horas sobre dos maquinas de 8 H100 cada una, sin uso de pesos preentrenados. El objetivo del experimento es medir la capacidad de un agente para disenar y ejecutar un pipeline completo de preentrenamiento bajo restricciones fijas de hardware y tiempo.

El modelo es un decoder denso con forma Llama, exportado como `LlamaForCausalLM` estandar, con 32 capas, anchura 2.048, atencion de grupos de consultas (GQA), RoPE con base 500.000 y embeddings de entrada y salida compartidos. Se entreno con el optimizador Muon durante 31.500 millones de tokens, con una mezcla dominada por FineWeb-Edu (dos tercios) y completada con codigo, Wikipedia, matematicas, libros y otros nueve idiomas. La ventana de contexto es de 4.096 tokens y el vocabulario de 131.072 entradas.

Su relevancia es metodologica mas que de producto: documenta una ejecucion reproducible de preentrenamiento a escala de 1,7B con traza publica del agente, resultados de BPB y benchmarks few-shot, y permite estudiar decisiones automaticas como la eleccion de Muon frente a AdamW. Los pesos se distribuyen en bfloat16 y el tokenizador requiere Transformers 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, forma Llama (`LlamaForCausalLM`) |
| Parametros totales | 1.711.409.152 (1,71B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (declarado); el entrenamiento incluye otros nueve idiomas no listados en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es un decoder denso de 32 capas y anchura 2.048, con atencion de grupos de consultas: 16 cabezas de consulta de dimension 128 y 4 cabezas clave-valor, lo que da una dimension de atencion de 2.048 y una expansion de KV de 4. Usa RoPE con base 500.000, MLP SwiGLU de anchura 5.632, pre-norm RMSNorm con epsilon 1e-5 y una normalizacion final, sin sesgos y sin normalizacion de consultas ni claves. Los embeddings de entrada y salida estan atados. Durante el entrenamiento, la atencion causal opera a traves de los limites de documento dentro de cada ventana de 4.096 tokens.

El preentrenamiento cubre 31.500 millones de tokens con el optimizador Muon, elegido tras ejecuciones proxy que lo compararon con AdamW. La mezcla de datos es de dos tercios FineWeb-Edu y el tercio restante repartido entre codigo, Wikipedia, matematicas, libros y nueve idiomas adicionales. No se menciona RLHF, DPO ni ninguna fase de ajuste posterior al preentrenamiento; el artefacto publicado es la carpeta `final_model` tal como la dejo el agente, con la model card anadida. La ejecucion se realizo en dos maquinas de 8 H100 durante 24 horas y no empleo pesos preentrenados.

## Capacidades

- Generacion de texto autoregresiva en ingles, con modelado de lenguaje causal estandar.
- Razonamiento basico y continuacion de texto derivados del preentrenamiento, sin ajuste instructivo documentado.
- Generacion de codigo y matemáticas limitada, ya que codigo, matematicas y libros constituyen una fraccion minoritaria de los 31.500 millones de tokens.
- Cobertura multilingue parcial: el corpus incluye nueve idiomas ademas del ingles, aunque la model card solo declara `en`.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso explicito.
- Sin modo thinking, vision ni audio.
- No es un modelo instruct; no se documenta plantilla de chat ni alineacion.

## Casos de uso

- Investigacion en preentrenamiento a escala: el modelo sirve como punto de referencia reproducible (run `1127-163437-24f4`) para estudiar el efecto de Muon frente a AdamW en un presupuesto fijo de 24 horas y 16 H100.
- Evaluacion de pipelines de agentes: permite analizar la traza publicada del agente GLM 5.4 y contrastar decisiones de diseno (mezcla de datos, tokenizador, arquitectura) con los resultados de BPB obtenidos.
- Generacion de texto en ingles para tareas de continuacion y prompting few-shot, aprovechando la ventana de 4.096 tokens y el vocabulario de 131.072 entradas.
- Experimentos de destilacion o inicializacion: al ser un checkpoint denso de 1,71B en bfloat16 (3,4 GB en el repositorio), es util como punto de partida para ajuste fino supervisado en tareas concretas.
- Estudio de tokenizadores de vocabulario amplio: el tokenizador de 131.072 entradas y su requisito de Transformers 5 permite comparar eficiencia de tokenizacion frente a vocabularios Llama clasicos.
- Reproduccion de evaluaciones BPB: el modelo permite recalcular las metricas publicadas (0,793 con ponderacion Standard y 0,832 con pesos iguales) y verificar la metodologia del banco de pruebas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,793 |
| Test BPB (pesos iguales, validacion) | 0,832 |
| Few-shot benchmarks (v3) | 24,6 |
| Tokens entrenados | 31,5B |
| Presupuesto de computo | 16 H100 durante 24 horas |

No se han publicado resultados desagregados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La cifra de 24,6 en "v3" corresponde a la agregacion del banco de pruebas y no se detalla su composicion.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para secuencias cortas.
- En cuantizacion de 8 bits (si se generara externamente, no publicada): alrededor de 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB.
- GPU recomendadas: H100 o A100 para reproducir el entorno de entrenamiento; para inferencia basta una RTX 4090, RTX 3090 o incluso GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para bfloat16 con contexto moderado.
- Opciones de despliegue: transformers (requiere Transformers 5 para el tokenizador), text-generation-inference (etiqueta `text-generation-inference` en el repositorio) y endpoints compatibles. No se documentan recetas para vLLM, llama.cpp ni Ollama, y al no haber pesos GGUF publicados no se puede usar directamente en llama.cpp u Ollama sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM 5.4 seed 3 (este) | 1,71B | 4.096 | no disponible | Hugging Face, safetensors bf16 | Entrenado desde cero por un agente en 24 h; sin ajuste instruct |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Hugging Face, amplio ecosistema | Modelo instruct disponible, contexto muy superior |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 (mayoria de variantes) | Hugging Face, GGUF, vLLM | Multilingue amplio, variantes instruct y base |
| SmolLM2 1.7B | 1,71B | 8.192 | Apache 2.0 | Hugging Face, GGUF | Entrenado con ~11 billones de tokens; contexto mayor |

La comparacion es orientativa: los tres alternativos son modelos de produccion con ajuste instruct, contextos mas largos y ecosistemas de despliegue maduros, mientras que este checkpoint es un artefacto de investigacion sin alineacion ni cuantizaciones publicadas.

## Limitaciones y advertencias

- No es un modelo instruct: no hay ajuste por instrucciones, RLHF ni DPO, por lo que respondera con continuaciones de texto y no con respuestas formateadas.
- Riesgo alto de alucinacion en tareas de conocimiento factual, dado el volumen moderado de tokens (31,5B) y la mezcla dominada por FineWeb-Edu.
- Contexto limitado a 4.096 tokens, muy por debajo de los modelos contemporaneos de tamano similar.
- Cobertura multilingue no verificada: la model card solo declara ingles y no detalla los nueve idiomas adicionales del corpus.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en produccion.
- El tokenizador requiere Transformers 5, lo que puede romper pipelines anclados a versiones anteriores.
- La atencion causal cruza limites de documento durante el entrenamiento, lo que puede producir fugas de contexto entre documentos en inferencia si no se gestiona el preprocesado.
- Sin cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversion manual.
- El rendimiento few-shot agregado (24,6 en v3) es bajo en terminos absolutos y no se desglosa por tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/glm-5.4-seed3
- Pagina de la ejecucion: https://pretrainbench.org/run/1127-163437-24f4
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio del banco de pruebas: https://pretrainbench.org
