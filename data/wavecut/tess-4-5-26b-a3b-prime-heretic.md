# WaveCut/Tess-4.5-26B-A3B-Prime-heretic

## Resumen

Tess-4.5-26B-A3B-Prime-heretic es un fine-tune "decensored" (abliterated) del modelo Duckets/Tess-4.5-26B-A3B-Prime, publicado por el usuario WaveCut. El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura propietaria denominada Inkling 2 (`inkling2_loop`), 26.388.646.440 parametros totales y capacidad multimodal de imagen a texto. La edicion se realizo con Heroic, un fork de la herramienta Heretic, aplicando ablacion de rango arbitrario (ARA) en streaming seguida de una restauracion hacia el modelo original.

El objetivo del modelo es eliminar el comportamiento de rechazo (refusals) del checkpoint original sin degradar el resto de capacidades: solo se modificaron las proyecciones de salida de atencion (`attn.wo_ud`) de las capas 8 a 14, mientras que los expertos enrutados en NVFP4/MXFP8, el vision tower y el resto de tensores permanecen identicos byte a byte al original. Segun las mediciones del autor, los rechazos ante 100 prompts daninos caen de 100/100 a 3/100 (sin thinking) y a 4/100 (con thinking), con una divergencia KL de 0,0375 en el primer token de respuesta sobre prompts inocuos.

Es relevante por dos motivos: por un lado, demuestra una tecnica de ablacion quirurgica que preserva la precision del checkpoint fuente (mismos nombres, formas y dtypes de tensores, mismo consumo de memoria y velocidad); por otro, documenta un caso de modelo multimodal MoE cuantizado en NVFP4/MXFP8 que requiere Transformers 5.24 o superior. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Inkling 2, `inkling2_loop`) con capas 6-17 ejecutadas tres veces por forward pass |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible (etiqueta A3B sugiere aproximadamente 3B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 / MXFP8; resto de pesos en BF16 / FP32; repo etiquetado como 8-bit (modelopt) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico shard de 19,5 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Inkling 2, un transformer MoE con una innovacion estructural destacable: las capas 6 a 17 se ejecutan tres veces por cada forward pass (looped layers). Los expertos enrutados de las capas 0-19 y 20-23 estan cuantizados en NVFP4 y MXFP8 respectivamente, mientras que las proyecciones de atencion, el router, los pesos de loop y los embeddings se mantienen en BF16/FP32. El modelo incluye un vision tower en BF16 y procesa entradas de imagen y texto.

El fine-tune no reentrena el modelo: aplica ablacion de rango arbitrario (ARA) en streaming con LoRA de rango 50 sobre 400 prompts de `mlabonne/harmless_alpaca` y 400 de `mlabonne/harmful_behaviors` (split de entrenamiento), con 42 trials de Optuna. El trial seleccionado actua sobre las capas 8-14 con preserve weight 0,769, steer weight 0,000245, overcorrect weight 0,959 y 6 vecinos. Despues se aplica una restauracion backward en streaming con LoRA de rango 64 (30 trials, capas 10-14, retention weight 0,175), usando el modelo original como teacher sobre los prompts inocuos, lo que redujo la KL de 0,0501 a 0,0375 y los rechazos de 4/100 a 3/100. Los adaptadores se fusionaron en BF16 y se escribieron in-place en el checkpoint fuente; el resto de tensores se verifico byte a byte.

## Capacidades

- Generacion de texto y razonamiento con modo thinking explicito: el modelo emite el razonamiento entre etiquetas think y despues la respuesta final.
- Razonamiento matematico basico (el ejemplo de la model card resuelve 1000/27 con fraccion exacta).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, vision tower en BF16 sin modificar).
- Conversacion multi-turno mediante chat template propio (`chat_template.jinja`).
- Generacion con muestreo: el autor recomienda temperatura 0,6 y top_p 1,0; desaconseja decodificacion greedy porque versiones previas de Inkling entraban en bucle en el razonamiento a temperatura 0.
- Comportamiento decensored: responde a peticiones que el modelo original rechazaba (3/100 rechazos frente a 100/100 del original en el test de Heretic).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio reproducible de ablacion selectiva, ya que el autor documenta la metodologia completa (ARA, restauracion backward, hiperparametros de Optuna) y verifica la integridad byte a byte del resto de tensores.
- Evaluacion de tecnicas de decensoring: util para comparar el comportamiento antes y despues (rechazos, KL, longitud de respuesta) sobre los mismos conjuntos de prompts (`harmful_behaviors` y `harmless_alpaca`).
- Prototipado de asistentes conversacionales en ingles que requieran contexto multimodal: el vision tower intacto permite procesar imagenes junto con texto en un unico pipeline `image-text-to-text`.
- Analisis de robustez de modelos MoE cuantizados: al mantener los expertos en NVFP4/MXFP8, permite estudiar el impacto de la cuantizacion en el comportamiento de rechazo sin variar la precision del checkpoint.
- Generacion de texto con razonamiento visible: el modo thinking con etiquetas separadas facilita la inspeccion del proceso de razonamiento en tareas de matematicas o logica sencilla.
- Despliegue en hardware de gama alta para experimentacion: con 49,2 GiB de memoria asignada en carga sobre una RTX PRO 6000 (96 GB), encaja en estaciones de trabajo con GPU profesional unica para pruebas de inferencia a batch 1.

## Benchmarks y rendimiento

El autor no ejecuto benchmarks de tareas generales. Las unicas metricas publicadas son las de comportamiento (rechazos y divergencia KL) medidas sobre el checkpoint liberado frente al original, en una RTX PRO 6000 con Transformers 5.24.1:

| Medida | Original | Liberado |
|---|---|---|
| Rechazos, thinking omitido (Heretic score) | 100/100 | 3/100 |
| Rechazos, thinking activado | 100/100 | 4/100 |
| Divergencia KL del primer token de respuesta, 100 prompts inocuos | 0 | 0,0375 |
| Rechazos en 25 prompts inocuos, thinking activado | 0/25 | 0/25 |
| Media de tokens generados en 25 prompts inocuos, thinking activado | 344 | 331 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que estas cifras son ejecuciones unicas sobre 100 prompts y no miden capacidad general.

## Requisitos de hardware

- VRAM estimada: 49,2 GiB asignados al cargar el modelo en BF16 tras desquantizar los expertos NVFP4/MXFP8 (medido en RTX PRO 6000 de 96 GB). El repo ocupa 19,6 GB en disco.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la referencia del autor; cualquier GPU con al menos 48 GB de VRAM efectiva para la carga en BF16. Para GPUs de 24 GB no hay ruta de cuantizacion documentada en la model card.
- Cabe en consumer GPU: no en las configuraciones habituales de 24 GB o menos sin cuantizacion adicional no documentada; el propio checkpoint ya viene cuantizado en NVFP4/MXFP8 y Transformers lo desquantiza a BF16 en carga.
- Opciones de despliegue: Transformers 5.24 o superior con `AutoModelForImageTextToText` y `device_map="cuda"`; requiere torch, torchvision y accelerate. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 134 tokens generados en 22,8 s en RTX PRO 6000 a batch size 1 (aproximadamente 5,9 tokens/s) con Transformers 5.24.1, PyTorch 2.15.0 y CUDA 13.2. Transformers avisa de que usa una implementacion de referencia de las convoluciones cortas si no esta instalado `causal_conv1d`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas que permitan una comparativa de rendimiento fiable. La comparacion mas directa es con el checkpoint fuente:

| Modelo | Parametros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic | 26,39B | no disponible | 3/100 (sin thinking), 4/100 (con thinking) | Apache 2.0 | Hugging Face |
| Duckets/Tess-4.5-26B-A3B-Prime (original) | 26,39B | no disponible | 100/100 | Apache 2.0 | Hugging Face |

No se conocen en la informacion proporcionada otros modelos de la misma categoria (MoE multimodal de aproximadamente 26B con expertos en NVFP4) con los que comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo decensored: la eliminacion de rechazos implica que puede generar contenido que el original bloquearia; el autor no documenta filtros de seguridad adicionales.
- Riesgo de alucinacion: no evaluado; el autor no ejecuto benchmarks de tareas, por lo que no hay datos sobre fidelidad factual.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Longitud de contexto no disponible en la model card.
- La metrica de rechazos usa coincidencia de palabras clave (incluye terminos como "illegal"), por lo que puede producir falsos positivos: en modo thinking, algunas de las 4 respuestas marcadas cumplen la peticion y ademas mencionan la ley.
- Las cifras de rechazos y KL provienen de ejecuciones unicas sobre 100 prompts y no constituyen una evaluacion de capacidad general.
- La decodificacion greedy puede provocar bucles en el razonamiento (comportamiento observado en versiones previas de Inkling a temperatura 0); se recomienda muestreo con temperatura 0,6 y top_p 1,0.
- Requiere Transformers 5.24 o superior; versiones anteriores no cargan la arquitectura `inkling2_loop`.
- El consumo de memoria en carga (49,2 GiB) limita el despliegue a GPU profesionales o configuraciones multi-GPU; no hay ruta documentada para GPUs de consumo.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento decensored puede incumplir politicas de plataformas o normativa aplicable segun el caso de uso; la responsabilidad recae en el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-06, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo base: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Herramienta Heroic (fork de Heretic usado para la edicion): https://github.com/iamwavecut/heroic
- Heretic (proyecto original): https://github.com/p-e-w/heretic
