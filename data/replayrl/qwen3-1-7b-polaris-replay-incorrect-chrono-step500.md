# replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step500

## Resumen

qwen3-1.7b-polaris-replay-incorrect-chrono-step500 es un checkpoint de investigacion publicado por replayRL, un proyecto centrado en el estudio del aprendizaje por refuerzo mediante la reproduccion (replay) de rollouts archivados. El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only denso de 1.720.574.976 parametros desarrollado por Alibaba Qwen, y se ha entrenado mediante maximo verosimil (maximum-likelihood) sobre las respuestas incorrectas (recompensa 0) generadas durante las primeras 500 actualizaciones online de un entrenamiento MaxRL en el entorno Polaris-53K de matematicas.

La relevancia de este checkpoint es metodologica, no de producto: no es un modelo afinado para uso general ni para produccion, sino una pieza de un experimento que aísla el efecto de reentrenar con las trayectorias fallidas de un proceso de RL. El autor documenta explicitamente que no hay interaccion con el entorno ni recompensas en la funcion de perdida; las recompensas solo se usan para filtrar que respuestas se reproducen.

El modelo conserva la arquitectura y el tokenizador del Qwen3-1.7B-Base, pero su comportamiento esperado esta sesgado hacia la reproduccion de patrones de razonamiento incorrectos, por lo que su interes practico se limita a la investigacion sobre dinamica de RL, sobreajuste a distribuciones de error y analisis de fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors en transformers, admite cuantizacion posterior con herramientas estandar (bitsandbytes, GPTQ, AWQ, GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3-1.7B-Base: un transformer decoder-only denso de aproximadamente 1.700 millones de parametros, con atencion por cabezas agrupadas (GQA) y el tokenizador de Qwen3. El autor no detalla en la model card la configuracion exacta de capas, dimension oculta ni ventana de contexto; estos datos deben tomarse de la model card del modelo base.

El entrenamiento es un replay de maxima verosimilitud sobre los rollouts archivados de una ejecucion online MaxRL en verl. La receta online original usa Qwen3-1.7B-Base, 256 prompts por paso con 16 rollouts cada uno, learning rate 1e-6, gradient clip 0.3, sin termino KL, temperatura de muestreo 1.0 y un limite de 4.096 tokens por respuesta. El replay parte del mismo modelo base, aplica token-mean NLL con AdamW, weight decay 0.01, gradient clip 1.0 y una actualizacion por cada paso archivado, con learning rate 1e-6 y 500 actualizaciones. La innovacion metodologica es el filtrado por recompensa: solo se reproducen las respuestas con recompensa 0 (incorrectas), en orden cronologico de generacion, sin que la recompensa entre en la perdida. El archivo de rollouts esta publicado como dataset en replayRL/rollouts-qwen3-1.7b-polaris-maxrl.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base Qwen3-1.7B-Base.
- Razonamiento matematico: el entrenamiento se realizo sobre el entorno Polaris-53K de matematicas, por lo que el modelo esta expuesto a problemas de ese dominio, aunque el replay se hizo solo con respuestas incorrectas.
- Generacion de cadenas de razonamiento largas: los rollouts originales permitian hasta 4.096 tokens por respuesta, lo que mantiene la capacidad de producir trazas extensas.
- Conversacion multi-turno: la etiqueta "conversational" figura en los tags del repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion sobre dinamica de RL: el checkpoint permite comparar un modelo entrenado solo con trayectorias fallidas frente al base y frente al modelo online, para estudiar como se codifican los errores en los pesos.
- Analisis de fallos y taxonomias de error: al reproducir respuestas con recompensa 0, sirve como generador controlado de errores tipicos en problemas de matematicas para construir clasificadores o anotadores de fallos.
- Estudio de sobreajuste a distribuciones de error: util para medir si el reentrenamiento con NLL sobre respuestas incorrectas degrada o no el rendimiento en math500 y aime25 respecto al base.
- Reproducibilidad de experimentos de RL: al estar publicado el archivo de rollouts y documentada la receta, permite replicar el replay paso a paso y validar resultados de investigaciones sobre offline RL.
- Benchmarking de tecnicas de filtrado de datos: sirve como linea base negativa para evaluar estrategias de curacion de datos de entrenamiento (por ejemplo, descartar respuestas incorrectas frente a reproducirlas).
- Docencia y divulgacion: ejemplo concreto y reproducible de como se construye un checkpoint de replay a partir de un archivo de rollouts, util en cursos sobre RLHF y RL con verificadores.
- No es adecuado como asistente de produccion, atencion al cliente ni generacion de codigo, dado su sesgo hacia respuestas incorrectas y la ausencia de evaluaciones generales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 68,3 % |
| math500 | pass@16 | 91,2 % |
| aime25 | mean@64 | 4,9 % |
| aime25 | pass@64 | 43,3 % |

Muestreo: temperatura 0,6, top-p 0,95. No se proporcionan resultados del modelo base ni de alternativas en la informacion disponible, por lo que no es posible establecer una comparacion cuantitativa directa.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): en torno a 3,5 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica, unos 5-6 GB con contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 1,8-2 GB de pesos; a 4 bits: aproximadamente 1-1,2 GB de pesos.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con holgura en bf16; tambien en GPUs de 8 GB con cuantizacion 8 o 4 bits.
- GPU de datacenter recomendadas para lotes grandes o evaluacion a gran escala: A100 40/80 GB, H100, L40S.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag tgi), vLLM, llama.cpp y Ollama previa conversion a GGUF, y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 1,7B, se espera un throughput alto en GPUs modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-incorrect-chrono-step500 | 1,72B | no disponible | math500 mean@16 68,3 %; aime25 mean@64 4,9 % | no disponible | Hugging Face (replayRL) |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible en esta ficha | no disponible en la informacion proporcionada | no disponible en esta ficha | Hugging Face (Qwen) |
| Checkpoint online MaxRL del mismo experimento | 1,72B | no disponible | no disponible en la informacion proporcionada | no disponible | referenciado en la receta, no enlazado |
| Otros replay checkpoints de replayRL (por ejemplo, solo correctas) | 1,72B | no disponible | no disponible | no disponible | Hugging Face (replayRL) |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; la unica referencia solida es el modelo base Qwen3-1.7B-Base, del que este checkpoint es un fine-tuning.

## Limitaciones y advertencias

- Sesgo estructural hacia respuestas incorrectas: el modelo se ha entrenado exclusivamente con respuestas de recompensa 0, por lo que puede reproducir patrones de error con mayor facilidad que el modelo base.
- Riesgo elevado de alucinacion y de razonamiento defectuoso en matematicas, precisamente el dominio de entrenamiento.
- No es un modelo de proposito general: no hay evaluaciones de conocimiento, codigo, multilingue ni seguridad.
- Licencia no disponible: no se puede asumir uso comercial permitido; debe consultarse al autor antes de cualquier despliegue.
- Idiomas no declarados: se desconoce si conserva el multilingueismo del base o si el replay lo ha degradado.
- Longitud de contexto no documentada en esta ficha; debe verificarse en la model card del base.
- Sin soporte documentado de tool calling ni de modo thinking; no debe asumirse.
- Procede de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de los resultados.
- Los benchmarks reportados usan muestreo especifico (temperatura 0,6, top-p 0,95); comparaciones con otras configuraciones no son directamente validas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step500
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Organizacion replayRL en Hugging Face: https://huggingface.co/replayRL
- Paper, blog o repositorio del proyecto replayRL: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
