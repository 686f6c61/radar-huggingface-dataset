# walter-bd/Qwen3.5-0.8B-DiscoLoop

## Resumen

Qwen3.5-0.8B-DiscoLoop es un modelo de generacion de texto en castellano derivado de la base `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`), desarrollado por el usuario de Hugging Face walter-bd. Aplica un metodo llamado **DiscoLoop** (`k=1` single-pass prefill) entrenado con bucles discretos multi-paso (`Arm3_Idempotent`), anadiendo +1,2 M de parametros entrenables sobre las capas de atencion completa del modelo base, con adaptadores LoRA activos durante la inferencia sobre `[R][W][ANS]` y las etiquetas think.

El modelo ocupa 753.597.248 parametros de pesos completos segun los metadatos del Hub y un repositorio de 1,5 GB. Resuelve el problema de razonar con cadenas de pensamiento largas manteniendo el coste de una unica pasada de prefill (k=1), es decir, sin re-ejecutar el modelo varias veces por cada paso de razonamiento. Es relevante porque propone un mecanismo de razonamiento alternativo a la decodificacion iterativa clasica sobre una arquitectura base pequena (0,8 B), con evaluacion publica completa en MMLU-Pro.

La licencia es Apache-2.0, igual que el modelo base, y se distribuye en formato `safetensors` para `transformers` con `trust_remote_code=True`, lo que implica codigo personalizado (`qwen3_5_discoloop`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B con DiscoLoop (bucles discretos multi-paso, prefill single-pass k=1) y LoRA en inferencia |
| Parametros totales | 753.597.248 |
| Parametros activos | No disponible (no es MoE; +1,2 M parametros entrenables adicionales sobre capas de atencion completa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y sustituye el regimen de inferencia habitual por el modo DiscoLoop: durante el entrenamiento se aplican bucles discretos multi-paso (`Arm3_Idempotent`) con +1,2 M de parametros entrenables en las capas de atencion completa, y en produccion se despliega como una unica pasada de prefill (`k=1`). Los adaptadores LoRA permanecen activos en inferencia sobre los segmentos `[R][W][ANS]` y sobre la decodificacion de las etiquetas think y de la respuesta final.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica evidencia de entrenamiento y evaluacion publicada es el registro `.eval_results/mmlu_pro.yaml`, evaluado con la definicion oficial de la tarea en el Hub (Inspect AI, `multiple_choice` zero-shot con scorer `choice`) y el muestreo oficial de Qwen3.5 Thinking: `enable_thinking=True`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`, `max_new_tokens=8192` con reintentos selectivos en items truncados.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y modo de razonamiento activable (`enable_thinking`).
- Razonamiento multi-paso mediante cadenas de pensamiento: el 74,9 % de los items de MMLU-Pro completaron la etiqueta think dentro del limite de 8192 tokens.
- Resolucion de problemas de matematicas elementales (el ejemplo de la model card es `17 * 24`).
- Razonamiento de opcion multiple en 14 categorias academicas: biologia (62,34 %), psicologia (48,50 %), economia (46,33 %), matematicas (43,67 %), fisica (39,34 %), informatica (39,02 %), quimica (37,54 %), salud (36,06 %), otros (30,95 %), historia (26,25 %), filosofia (25,85 %), derecho (17,89 %) e ingenieria (15,89 %).
- Inferencia en una sola pasada de prefill (k=1) con LoRA activado, lo que evita el coste de multiples pasadas de razonamiento.
- Soporte de tool calling, function calling, uso como agente, vision, audio o multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- **Evaluacion de tecnicas de razonamiento en modelos pequenos**: el modelo sirve como banco de pruebas para medir el efecto de DiscoLoop (k=1) frente al razonamiento iterativo clasico sobre una base de 0,8 B, usando el registro MMLU-Pro publicado como linea base reproducible.
- **Asistentes conversacionales ligeros en local**: con 753,6 M de parametros y pesos safetensors de 1,5 GB, cabe en GPUs de consumo para generar respuestas de chat en tareas de baja criticidad, siempre que se active `enable_thinking`.
- **Clasificacion y resolucion de preguntas academicas de opcion multiple**: pipelines de generacion de conjuntos de preguntas de examen o autoevaluacion en asignaturas de ciencias, donde las mayores tasas por categoria son biologia (62,34 %) y psicologia (48,50 %).
- **Prototipos de cadena de pensamiento auditable**: al exponer la etiqueta think y una tasa de finalizacion del 74,9 % con `max_new_tokens=8192`, permite inspeccionar cuantos tokens consume el razonamiento y detectar truncamientos (25,1 % de items sin cerrar la etiqueta).
- **Investigacion sobre adaptadores LoRA en inferencia**: el modelo mantiene LoRA activo en `[R][W][ANS]` y en la decodificacion, por lo que es util para estudiar el coste y beneficio de adaptadores de rango bajo en tareas de razonamiento.
- **Generacion de codigo y matematicas basicas en entornos educativos**: con un 43,67 % en matemáticas de MMLU-Pro, puede emplearse como generador de ejercicios y explicaciones para estudiantes, con revision humana obligatoria.

## Benchmarks y rendimiento

Evaluacion completa sobre el split de test de `TIGER-Lab/MMLU-Pro` (12.032 preguntas, revision `b189ec765aa7ed75c8acfea42df31fdae71f97be`):

| Metrica | Valor |
|---|---|
| MMLU-Pro (12.032 preguntas, `max_new_tokens=8192`) | 36,37 % |
| Pass-1 (`4.096` cap) | 26,98 % |
| Tasa de finalizacion de la etiqueta think | 74,9 % |
| Items con etiqueta think sin cerrar (tope `8192`) | 25,1 % |
| Precision en items con etiqueta think completada | 48,53 % |
| Tokens generados de media | 4186,2 |

| Categoria (14) | Precision |
|---|---|
| biology | 62,34 % |
| psychology | 48,50 % |
| economics | 46,33 % |
| math | 43,67 % |
| physics | 39,34 % |
| computer science | 39,02 % |
| business | 38,53 % |
| chemistry | 37,54 % |
| health | 36,06 % |
| other | 30,95 % |
| history | 26,25 % |
| philosophy | 25,85 % |
| law | 17,89 % |
| engineering | 15,89 % |

No se han publicado en la informacion disponible resultados comparativos de HumanEval, GSM8K ni de otros modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ejemplo oficial usa `dtype=torch.bfloat16` y `device_map="auto"`, lo que con 753,6 M de parametros implica del orden de 1,5 GB solo en pesos en bf16 (estimacion derivada, no publicada por el autor).
- GPU recomendadas: no disponible. Al no haber cuantizaciones publicadas (GGUF, AWQ, GPTQ), solo se documenta la ruta `transformers` en bf16.
- GPU de consumo: por tamano de pesos cabe en GPUs de consumo con al menos 2 GB de VRAM libre en bf16, aunque el modelo no publica cifras de VRAM verificadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la unica via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y estos frameworks requeririan normalmente extraer el adaptador a pesos de inferencia porque el codigo es personalizado.
- Latencia y throughput: no disponibles. Como referencia indirecta, la evaluacion genero 4186,2 tokens de media por pregunta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-DiscoLoop | 753,6 M | no disponible | 36,37 % (12.032 items, `max_new_tokens=8192`) | Apache-2.0 | Hugging Face, `transformers` con codigo personalizado |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Otros modelos de 0,8 B de la misma familia | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Riesgo alto de alucinacion y razonamiento incompleto: un 25,1 % de los items de MMLU-Pro agotaron el limite de 8192 tokens sin cerrar la etiqueta think; la precision global cae al 36,37 % frente al 48,53 % en items completados.
- Debilidad marcada en dominios especificos: ingenieria (15,89 %), derecho (17,89 %), filosofia (25,85 %) e historia (26,25 %), por lo que no es adecuado para tareas legales o de ingenieria sin validacion humana.
- Requiere `trust_remote_code=True` y contiene codigo personalizado (`qwen3_5_discoloop`): hay que auditar el repositorio antes de ejecutarlo en entornos de produccion o compartidos.
- La model card no documenta la ventana de contexto real del base ni los idiomas soportados; no hay evidencia de capacidades multilingues mas alla del ingles de las evaluaciones.
- El despliegue esta limitado a la ruta `transformers`; no hay cuantizaciones oficiales ni soporte documentado en servidores de inferencia (vLLM, TGI, llama.cpp, Ollama), lo que complica escalar en produccion.
- No se han publicado datos de sesgos, composicion del dataset de entrenamiento ni de alineacion (RLHF/DPO).
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar las atribuciones del modelo base Qwen3.5-0.8B y de sus terminos asociados.
- El resultado de 36,37 % depende de configuracion (temperatura, top_p, top_k, presence_penalty y reintentos selectivos de truncado); otras configuraciones pueden dar cifras menores, como el 26,98 % del pass-1 con tope de 4096 tokens.

## Enlaces

- [Hugging Face: walter-bd/Qwen3.5-0.8B-DiscoLoop](https://huggingface.co/walter-bd/Qwen3.5-0.8B-DiscoLoop)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Dataset de evaluacion: TIGER-Lab/MMLU-Pro](https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro)
- Registro de evaluacion: `.eval_results/mmlu_pro.yaml` dentro del repositorio del modelo.
