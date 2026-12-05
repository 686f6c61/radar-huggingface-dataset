# wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld

## Resumen

Llama-3.1-8B-Instruct-SFT-ALFWorld es un checkpoint de ajuste fino supervisado (SFT) publicado por el usuario wayne-SFT sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No se trata de un agente entrenado para uso general, sino de un punto de partida deliberadamente intermedio para experimentos de aprendizaje por refuerzo (RL) en el entorno ALFWorld, un banco de pruebas de tareas de manipulacion de objetos en texto. El autor detiene el entrenamiento de forma intencionada tras 15 pasos de optimizacion de un plan de 50, para obtener una politica cuya tasa de exito en validacion quede en una banda predefinida del 20-30 % en lugar de una politica ya saturada.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 con 8.030.261.248 parametros y los pesos en formato safetensors (F32, 291 tensores). El ajuste se realiza con entrenamiento supervisado de parametros completos (behavior cloning) sobre 3254 filas del dataset alf_sft_hc_n200, con una longitud maxima de secuencia de 1280 tokens y un batch global de 64 filas por paso.

Su relevancia es metodologica: documenta con detalle el proceso de seleccion del checkpoint inicial de RL, incluyendo la tasa de exito por semilla de muestreo y la curva de checkpoints evaluados. Resulta util para investigadores que replican estudios de RL agéntico multi-turno y necesitan un punto de partida reproducible con una tasa de exito controlada, no para despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (longitud maxima de secuencia en entrenamiento: 1280 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (F32, 291 tensores) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct (revision 0e9e39f249a16976918f6564b8830bc894c89659) y aplica ajuste fino supervisado de parametros completos mediante behavior cloning sobre pares (prompt, respuesta). El entrenamiento usa el entrenador fsdp_sft_trainer de verl (verl-agent, commit 20bd331, fsdp2) sobre el dataset alf_sft_hc_n200, compuesto por 3254 filas de ALFWorld. El plan completo es de 1 epoca con 50 pasos de optimizacion, batch global de 64 filas por paso (2 GPU, micro-batch de 4 por GPU) y longitud maxima de secuencia de 1280 tokens.

El optimizador es AdamW con tasa de aprendizaje maxima de 1e-05, betas [0.9, 0.95], weight decay de 0.01 y recorte de gradiente de 1. El plan de tasa de aprendizaje es coseno con calentamiento lineal durante el 10 % del plan (5 pasos). El checkpoint publicado corresponde al paso 15 de 50 (0,30 epocas), con semilla de entrenamiento 1. La seleccion del paso sigue una regla fijada de antemano: tomar el primer checkpoint que alcance el 25 % de exito en validacion, o el anterior, siempre que quede en la banda 20-30 % y sea el mas cercano al 25 %, confirmandolo con tres semillas de muestreo. No se aplican tecnicas de RLHF ni DPO; es SFT puro con parada temprana intencionada.

## Capacidades

- Generacion de texto conversacional multi-turno heredada de Llama-3.1-8B-Instruct.
- Ejecucion de episodios agénticos en ALFWorld: interpretacion de observaciones textuales del entorno y emision de acciones validas (hasta 50 acciones por episodio).
- Razonamiento de sentido comun aplicado a tareas de manipulacion de objetos en texto (localizar, tomar, calentar, limpiar, colocar).
- Seguimiento de instrucciones en formato de dialogo con rol de sistema, usuario y asistente.
- Capacidades generales del modelo base (codigo, matematicas, conocimiento general), aunque degradadas por el ajuste especifico y el bajo numero de pasos.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no documentadas en la model card.

## Casos de uso

- Punto de partida reproducible para experimentos de RL agéntico: el modelo sirve como politica inicial en estudios de RL multi-turno sobre ALFWorld, con una tasa de exito de validacion controlada del 21,19 % que permite medir la mejora atribuible al RL.
- Replicacion de estudios academicos: investigadores que necesiten reproducir la curva de aprendizaje de un pipeline de RL pueden cargar este checkpoint exacto y comparar sus resultados con los publicados por el autor.
- Analisis de curvas de SFT: util para estudiar como evoluciona la tasa de exito entre los pasos 5 (4,75 %), 10 (1,09 %), 15 (20,74 %), 20 (64,91 %), 25 (67,11 %) y 30 (80,61 %) y entender el fenomeno de saturacion temprana.
- Evaluacion de robustez de agentes: al ser un modelo a medio entrenar, permite medir la varianza entre semillas de muestreo (20,74 %, 21,38 %, 21,44 %) y estudiar la estabilidad de las politicas agénticas.
- Comparativa entre tamanos de modelo: junto con los checkpoints equivalentes de Llama-3.2-3B y Phi-4-mini en ALFWorld, permite analizar el efecto del tamano del modelo en la tasa de exito inicial.
- Docencia y formacion: ejemplo documentado de metodologia de seleccion de checkpoints con reglas fijadas a priori, util en cursos de ajuste fino y evaluacion de modelos.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las tasas de exito en validacion de ALFWorld (valid_seen con 140 juegos y valid_unseen con 134 juegos, 274 items por semilla, episodios de hasta 50 acciones, muestreo con vLLM a temperatura 0,4, top-p 1, sin top-k).

| Semilla de muestreo | Exitos | Tasa de exito |
|---|---:|---:|
| 0 | 33/140 + 24/134 | 20,74 % |
| 1 | 40/140 + 19/134 | 21,38 % |
| 2 | 36/140 + 23/134 | 21,44 % |
| Media | | 21,19 % |

Evolucion por paso de optimizacion (semilla 0):

| Paso | Tasa de exito (semilla 0) | Media de semillas 0, 1, 2 |
|---:|---:|---:|
| 5 | 4,75 % | no disponible |
| 10 | 1,09 % | no disponible |
| 15 (este checkpoint) | 20,74 % | 21,19 % |
| 20 | 64,91 % | no disponible |
| 25 | 67,11 % | no disponible |
| 30 | 80,61 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 32 GB solo para pesos (8,03 mil millones de parametros a 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en BF16/FP16: aproximadamente 16 GB para pesos; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 (40/80 GB) o H100 para F32; una RTX 4090 (24 GB) es suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado por el autor para la evaluacion), text-generation-inference (tag endpoints_compatible), llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles. El autor evalua con vLLM a temperatura 0,4 y episodios de hasta 50 acciones, sin publicar metricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito ALFWorld (validacion, media 3 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SFT-ALFWorld (este) | 8,03 B | no disponible | 21,19 % | Llama 3.1 Community | Hugging Face |
| Llama-3.2-3B-Instruct-SFT-ALFWorld | 3,2 B aprox. | no disponible | 13,71 % (18 pasos, 0,36 epocas) | Llama 3.2 Community | Hugging Face |
| Phi-4-mini-instruct-SFT-ALFWorld | no disponible | no disponible | 18,51 % (20 pasos, 0,40 epocas) | no disponible | Hugging Face |
| Llama-3.1-8B-Instruct-SFT-WebShop | 8,03 B | no disponible | 24,07 % en WebShop (entorno distinto) | Llama 3.1 Community | Hugging Face |

La comparativa directa solo es posible dentro del mismo estudio y entorno (ALFWorld), ya que las tasas de exito de WebShop y ScienceWorld no son comparables entre si.

## Limitaciones y advertencias

- Checkpoint intermedio deliberado: no es un agente entrenado ni un modelo de produccion; su tasa de exito del 21,19 % esta muy por debajo de los checkpoints posteriores del mismo plan (80,61 % en el paso 30).
- Uso previsto restringido: el autor lo define como punto de partida de experimentos de RL, no como modelo afinado para tareas reales.
- Riesgo de alucinacion: al ser un SFT parcial sobre un modelo de 8B, puede generar acciones no validas en el entorno o respuestas incoherentes fuera del dominio de ALFWorld.
- Sesgos: no documentados en la model card; hereda los sesgos del modelo base Llama-3.1-8B-Instruct.
- Limitaciones de idioma: no se documentan idiomas soportados; el entrenamiento se realiza sobre un dataset en ingles (ALFWorld).
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial esta sujeto a los terminos del modelo base (LICENSE y USE_POLICY.md de meta-llama/Llama-3.1-8B-Instruct), incluida la politica de uso aceptable.
- Longitud de contexto: aunque el modelo base soporta contextos largos, el entrenamiento usa secuencias de 1280 tokens, lo que puede degradar el comportamiento con prompts mas largos.
- Varianza entre semillas: la tasa de exito varia entre 20,74 % y 21,44 % segun la semilla de muestreo, lo que exige promediar varias ejecuciones para evaluaciones fiables.
- Fecha de creacion del repositorio: 26 de noviembre de 2026, segun los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia del modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
- Politica de uso del modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/USE_POLICY.md
- Checkpoint equivalente en Llama-3.2-3B: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint equivalente en Phi-4-mini: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint equivalente en WebShop (Llama-3.2-3B): https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint equivalente en WebShop (Phi-4-mini): https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Checkpoint equivalente en WebShop (Llama-3.1-8B): https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
