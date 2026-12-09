# patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.50.148

## Resumen

textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.50.148 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, orientado a la resolucion de tareas del entorno TextCraft, un benchmark de planificacion y ejecucion de recetas de crafting mediante instrucciones en lenguaje natural. El modelo forma parte de la linea de experimentos "early experience" del autor, en la que primero se entrena un modelo del mundo (world modeling) y despues se aplica imitacion sobre trayectorias expertas.

La relevancia del modelo es metodologica mas que de producto: documenta un pipeline de dos etapas (prediccion de transiciones estado-accion y posterior imitacion de trayectorias expertas) sobre un transformer denso de 3.606.752.256 parametros con contexto de entrenamiento de 4.096 tokens. El checkpoint publicado es una instantanea intermedia del segundo stage (paso 50 de 148), no el modelo final, lo que condiciona su rendimiento y su uso en produccion.

No se trata de un modelo generalista: es un artefacto de investigacion con 37 descargas, sin pipeline declarado y sin datos de idiomas publicados. Su interes radica en reproducir y evaluar la receta IWM (implicit world modeling) sobre un modelo pequeno de la familia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), decoder-only |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2-3B-Instruct: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bf16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapas de entrenamiento | 2 (WM.507.507 completada; IL.50.148 en curso, 0,53 epocas) |
| Hiperparametros | lr 1e-5, cosine con 3% warmup, bf16, paged AdamW 8-bit, batch efectivo 32, seed 0 |
| Framework | LlamaFactory SFT, full fine-tune |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2-3B-Instruct: un transformer decoder-only denso con atencion causal estandar, sin mecanismos MoE ni hibridos SSM. El autor no introduce modificaciones estructurales; el trabajo se concentra en el regimen de entrenamiento. El ajuste es completo (todos los pesos), no LoRA, con precision bf16 y optimizador paged AdamW de 8 bits, sobre secuencias de hasta 4.096 tokens.

El entrenamiento se divide en dos stages secuenciales. El primero, denominado IWM (implicit world modeling, "early experience"), entrena al modelo para predecir la siguiente observacion dado un estado y una accion, usando 16.200 filas del dataset osunlp/early-experience textcraft/iwm_sft.jsonl; se completa una epoca exacta (paso 507 de 507). El segundo stage aplica imitacion sobre 2.992 trayectorias expertas de osunlp/early-experience textcraft/expert_sft.jsonl, una fila por paso, con una programacion de 148 pasos de los que solo se han ejecutado 50 (0,53 epocas). El checkpoint publicado es, por tanto, una instantanea a mitad de schedule del segundo stage, inicializada desde los pesos del primero. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento secuencial sobre el dominio TextCraft (recetas, ingredientes, pasos de crafting).
- Prediccion de transiciones estado-accion (modelo del mundo): dado un estado y una accion, estimar la siguiente observacion.
- Imitacion de trayectorias expertas para resolver objetivos de crafting en episodios multi-turno (hasta 20 rondas segun la evaluacion).
- Hereda las capacidades linguisticas y de instrucciones de Llama-3.2-3B-Instruct, aunque el ajuste esta especializado y puede degradar el comportamiento generalista.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, limitado al bucle de acciones del entorno TextCraft.
- Capacidades multilingues: no documentadas; el entrenamiento se realiza sobre un dataset en ingles presumiblemente, sin confirmacion explicita.
- Capacidades especiales: no se documenta thinking mode, vision ni audio.

## Casos de uso

- Investigacion en world modeling: usar el modelo para predecir la siguiente observacion dado un estado y una accion en TextCraft, comparando la calidad de la transicion aprendida frente a simuladores explicitos.
- Reproduccion de experimentos de "early experience": el checkpoint permite reanudar o auditar el pipeline IWM + imitacion sobre Llama-3.2-3B y contrastar con variantes de batch y schedule.
- Evaluacion de planificacion de agentes en entornos de crafting: ejecutar episodios de hasta 20 rondas sobre los 170 objetivos sin trayectoria publicada y medir tasa de exito (44,7 en la evaluacion del autor).
- Baseline para ajustes finos posteriores: al ser un full fine-tune en safetensors, sirve como inicializacion para experimentos de imitacion con mas datos o mas pasos.
- Estudio de olvido catastrofico: comparar el comportamiento generalista del modelo base frente a este checkpoint para medir la degradacion inducida por el ajuste especializado.
- Prototipado de agentes de bajo coste: con 3,6 mil millones de parametros cabe en una unica GPU consumer, lo que facilita iteraciones rapidas en laboratorio antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft | Tasa de exito | 44,7 | 170 objetivos sin trayectoria publicada, un episodio por objetivo, 20 rondas, temperatura 0,4; pesos en la actualizacion 50 de 148 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas cache KV; en la practica entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB (no se publican variantes cuantizadas, habria que generarlas).
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y despliegue concurrente; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia individual.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previo conversion a GGUF), transformers con accelerate.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWM (este) | 3,6 B | 4.096 (entrenamiento) | TextCraft, world modeling + imitacion | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (referencia del pipeline) | no disponible | no disponible | Entornos de agente, early experience | no disponible | Hugging Face |

La comparacion con el modelo base es la mas informativa: este checkpoint reduce el contexto efectivo a 4.096 tokens y especializa el comportamiento en TextCraft, a cambio de perder generalidad. No se dispone de datos de benchmarks comparables frente a otros ajustes de la misma familia.

## Limitaciones y advertencias

- Checkpoint intermedio: el segundo stage solo ha completado 50 de 148 pasos (0,53 epocas), por lo que el modelo no esta convergido y su rendimiento puede mejorar con el schedule completo.
- Especializacion estrecha: el ajuste esta orientado exclusivamente a TextCraft; su comportamiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base.
- Contexto limitado: el entrenamiento usa 4.096 tokens, muy por debajo del contexto nativo de Llama-3.2-3B-Instruct, lo que puede degradar tareas de contexto largo.
- Riesgo de alucinacion: al ser un modelo del mundo aprendido, puede predecir transiciones plausibles pero incorrectas; no debe usarse como simulador fiable sin validacion.
- Idiomas: no se documentan idiomas soportados; no hay garantia de buen rendimiento en castellano.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); es necesario revisar los terminos antes de cualquier despliegue en produccion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al derivar de Llama-3.2-3B-Instruct hereda los sesgos del modelo base.
- Madurez: 37 descargas y 0 likes indican un artefacto de investigacion sin validacion externa; no hay pipeline declarado ni demos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de world modeling: https://huggingface.co/datasets/osunlp/early-experience (textcraft/iwm_sft.jsonl)
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience (textcraft/expert_sft.jsonl)
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
