# PreTrainBench/claude-fable-5.2-seed2

## Resumen

Claude Fable 5.2 seed 2 es un modelo de lenguaje de 1,32 mil millones de parametros entrenado desde cero (sin pesos preentrenados) por un agente autonomo basado en Claude Code con razonamiento maximo, en el marco del benchmark PreTrainBench. El objetivo del experimento no es producir un modelo competitivo para produccion, sino medir la capacidad de un agente LLM para disenar, orquestar y ejecutar un pipeline completo de preentrenamiento de un transformer bajo restricciones fijas de hardware y tiempo.

El modelo es un transformer decoder denso de estilo Llama, con 28 capas, anchura de 1.792, atencion multi-cabeza con 14 cabezas de 128 dimensiones y MLP SwiGLU de 4.800 unidades. Se entreno sobre 57,3 mil millones de tokens con una longitud de contexto de 4.096 tokens y un vocabulario de 65.536 entradas, empleando las 16 GPU H100 disponibles durante aproximadamente 21,3 horas.

Su relevancia es principalmente metodologica: documenta una ejecucion reproducible de preentrenamiento a escala de 1,3B con traza completa del agente, resultados de BPB y benchmarks few-shot, y permite estudiar el comportamiento de agentes LLM en tareas de ingenieria de entrenamiento de extremo a extremo. No dispone de ajuste por instrucciones, RLHF ni datos multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Llama (LlamaForCausalLM), atencion multi-cabeza, SwiGLU, pre-norm RMSNorm, RoPE base 10.000 |
| Parametros totales | 1.317.179.136 (1,32B); 1,20B activos por token |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en float32 (compatible con cuantizacion posterior via transformers/GGUF, no verificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32) |
| Capas | 28 |
| Anchura del modelo | 1.792 |
| Cabezas de atencion | 14 cabezas de 128 dimensiones (MHA, sin GQA) |
| Dimension del MLP | 4.800 (SwiGLU) |
| Vocabulario | 65.536 tokens |
| Embeddings | No atados (untied) |
| Tokens de entrenamiento | 57,3 mil millones |
| Tamano del repo | 5,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Llama clasica: decoder denso con 28 capas, atencion multi-cabeza completa (cada cabeza con sus propias claves y valores, sin grouped-query attention), MLP SwiGLU de 4.800 unidades, normalizacion RMSNorm pre-norm sin ganancias entrenadas (exportadas como unos) y embeddings de entrada y salida no atados. No emplea sesgos ni dropout. Durante el entrenamiento, los embeddings de tokens pasaban por una RMSNorm sin parametros que fue plegada en la tabla de embeddings durante la exportacion, de modo que el checkpoint distribuido es funcionalmente equivalente al grafo entrenado.

El preentrenamiento se realizo sobre 57,3B tokens con contexto de 4.096, en un unico run de 20,5 horas sobre 16 H100 mas 49 minutos adicionales con la tasa de aprendizaje minima. Antes del run principal el agente tokenizo 68B tokens en 70 minutos y ejecuto 14 runs proxy de baja escala para calibrar hiperparametros. No se aplico RLHF, DPO ni ajuste por instrucciones; el modelo es exclusivamente un modelo base de next-token prediction. El resultado de validacion fue 0,739 BPB con la ponderacion estandar de PreTrainBench y 0,773 BPB con pesos iguales.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base (no ajustado por instrucciones).
- Razonamiento de siguiente token y continuacion de documentos; no dispone de modo de razonamiento explicito ni etiquetas think.
- Capacidad limitada de resolver tareas de conocimiento y matematicas basicas derivada del preentrenamiento (puntuacion few-shot de 26,2 en el benchmark v3 de PreTrainBench).
- Sin soporte nativo de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso estructurado.
- Monolingue: solo ingles; sin capacidades multilingues verificadas.
- Sin vision, audio ni modalidades adicionales.
- Sin modo de pensamiento, sin plantilla de chat y sin tokens especiales de instruccion.

## Casos de uso

- Investigacion sobre preentrenamiento a escala: el checkpoint sirve como referencia reproducible de un modelo 1,3B entrenado con 57,3B tokens, util para estudiar curvas de escalado y comparar decisiones de arquitectura e hiperparametros.
- Analisis de comportamiento de agentes LLM: combinado con la traza publicada en PreTrainBench/traces, permite auditar como un agente disena pipelines, calibra tasas de aprendizaje y gestiona restricciones de hardware.
- Base para fine-tuning supervisado: al ser un modelo base limpio de 1,3B en float32, es un punto de partida razonable para experimentos de SFT o LoRA en ingles con presupuesto de GPU modesto.
- Evaluacion de metodologias de tokenizacion: con vocabulario de 65.536 y contexto de 4.096, sirve para comparar estrategias de tokenizacion y su impacto en BPB.
- Docencia y formacion: modelo pequeno y bien documentado para explicar el ciclo completo de preentrenamiento (tokenizacion, proxy runs, entrenamiento distribuido, exportacion).
- Reproduccion de benchmarks de BPB: util para validar implementaciones de PreTrainBench o de pipelines de evaluacion de modelos base.
- Estudio de estabilidad de entrenamiento: los 14 proxy runs y el run principal documentados permiten analizar sensibilidad a hiperparametros en regimen de 16 H100.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,739 |
| Validacion BPB (pesos iguales) | 0,773 |
| Few-shot benchmark v3 (PreTrainBench) | 26,2 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 5,3 GB solo para pesos, mas activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para inferencia con contexto completo.
- En bfloat16 o float16: alrededor de 2,6 GB de pesos, cabe holgadamente en GPUs consumer de 8 GB o mas.
- En cuantizacion de 8 bits: aproximadamente 1,3 GB; en 4 bits: en torno a 0,7 GB, aunque estas cuantizaciones no estan publicadas y requeririan conversion propia.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090, RTX 4080 o superiores para inferencia en consumer.
- Despliegue: transformers con `AutoModelForCausalLM` (soporte nativo, segun la model card); compatible con text-generation-inference por los tags del repo; vLLM, llama.cpp y Ollama requeririan conversion a los formatos correspondientes, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Claude Fable 5.2 seed 2 | 1,32B | 4.096 | No disponible | Hugging Face | Modelo base de investigacion, solo ingles, sin instrucciones |
| Llama 3.2 1B | 1,24B | 131.072 | Llama 3.2 Community License | Hugging Face, ampliamente desplegado | Ajustado por instrucciones, multilingue, ecosistema maduro |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Hugging Face | Multilingue, versiones base e instruct, buen rendimiento en codigo y matematicas |
| SmolLM2 1.7B | 1,71B | 8.192 | Apache 2.0 | Hugging Face | Entrenado con ~11T tokens, orientado a eficiencia en dispositivo |

La comparacion directa es limitada: los modelos citados son productos finales con ajuste por instrucciones y volumenes de entrenamiento muy superiores, mientras que Claude Fable 5.2 seed 2 es un artefacto de investigacion de un unico run de 24 horas.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formato conversacional de forma fiable.
- Entrenado solo en ingles; no se garantiza comportamiento coherente en castellano ni en otros idiomas.
- Contexto limitado a 4.096 tokens, muy por debajo de los modelos contemporaneos de su tamano.
- Entrenado con 57,3B tokens, un volumen bajo para 1,3B parametros; se espera una calidad inferior a modelos de referencia en conocimiento factual y razonamiento.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto por ausencia de RLHF y de datos curados de alta calidad.
- Sesgos desconocidos: no se documenta composicion del dataset ni procesos de filtrado o mitigacion de sesgos.
- Licencia no especificada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue en produccion.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin validacion por parte de la comunidad.
- Pesos en float32: mayor coste de almacenamiento y memoria que un checkpoint en bf16.
- No apto para produccion sin fine-tuning, evaluacion de seguridad y verificacion de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/claude-fable-5.2-seed2
- Pagina del run: https://pretrainbench.org/run/1124-212521-468e
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio de PreTrainBench: https://pretrainbench.org
