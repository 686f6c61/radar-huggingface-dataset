# wayne-SFT/Llama-3.2-1B-Instruct-SFT-ScienceWorld

## Resumen

Llama-3.2-1B-Instruct-SFT-ScienceWorld es un checkpoint de ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario wayne-SFT. El modelo se ha entrenado sobre el conjunto de datos sw_sft_v3_hash2 para resolver tareas del entorno ScienceWorld, un benchmark de agentes que requiere razonamiento cientifico y ejecucion de acciones multi-paso. Se trata de un checkpoint deliberadamente temprano: el autor lo detuvo en el paso 125 de un schedule de 489 pasos para usarlo como punto de partida de experimentos de aprendizaje por refuerzo (RL), no como un modelo SFT final.

La relevancia del modelo es metodologica: forma parte de un estudio que compara distintos puntos de arranque de SFT para RL en entornos de agentes (ALFWorld, WebShop, ScienceWorld). El checkpoint alcanza una tasa de exito en validacion del 18,49% (media de 3 semillas de muestreo sobre las 1796 variaciones del split dev de ScienceWorld), ligeramente por debajo de la banda objetivo del 20-30% fijada de antemano por los autores.

Arquitectonicamente es un transformer decoder-only de 1.235.814.400 parametros, con licencia Llama 3.2 y pesos en safetensors (F32, 147 tensores). El repositorio ocupa 6,0 GB y acumula 258 descargas en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el entrenamiento uso secuencias de 1792 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (F32, 147 tensores) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct (revision 9213176726f574b556790deb65791e0c5aa438b6) y se ajusta con fine-tuning supervisado de parametros completos (behavior cloning) sobre pares (prompt, respuesta). El entrenamiento se realizo con verl, concretamente el modulo fsdp_sft_trainer (commit 20bd331, fsdp2). El dataset sw_sft_v3_hash2 contiene 10457 filas de entrenamiento de ScienceWorld. El schedule previsto era de 3 epocas x 163 pasos = 489 pasos de optimizador, con batch global de 64 filas, micro-batch de 4 por GPU en 1 GPU y longitud maxima de secuencia de 1792 tokens. Se uso AdamW con learning rate pico de 1e-05, betas [0.9, 0.95], weight decay 0.01, gradient clipping 1 y schedule cosine con warm-up lineal del 10% (48 pasos). La semilla de entrenamiento fue 1.

Este checkpoint corresponde al paso 125 de 489 (0,77 epocas). El autor detuvo el entrenamiento de forma deliberada tras el paso 315 con la salida temprana del trainer, pero el schedule de learning rate no se acorto, de modo que todas las actualizaciones hasta el paso 125 corresponden al run completo. La seleccion del paso siguio una regla fijada antes de ver resultados: tomar el primer checkpoint que alcanzase el 25% de exito en validacion, o el anterior si estaba en la banda 20-30% y mas cerca del 25%, confirmandolo con las semillas 1 y 2. En este run se uso un scan de seleccion de pasos acortado y los autores eligieron el paso 125, cuya media de tres semillas (18,49%) queda por debajo de la banda. El template de chat fija la fecha "Today Date" al 26 de julio de 2024 (en lugar de usar strftime_now).

## Capacidades

- Generacion de texto conversacional multi-turno orientada a la resolucion de tareas en el entorno ScienceWorld.
- Razonamiento cientifico basico y ejecucion de acciones secuenciales (comandos del entorno) como agente.
- Behavior cloning de trayectorias de experto: imita la politica de acciones de los datos SFT.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: si, es su proposito principal (episodios de hasta 200 acciones en ScienceWorld).
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Punto de partida para experimentos de RL en entornos de agentes: el modelo esta pensado como politica inicial con una tasa de exito moderada (18,49%) para que el RL pueda mejorarla, en lugar de partir de un modelo saturado.
- Investigacion en behavior cloning: permite estudiar como escala la tasa de exito con el numero de pasos de SFT (el autor publica la curva de checkpoints entre los pasos 100 y 145).
- Reproduccion de experimentos de agentes en ScienceWorld: util para validar pipelines de evaluacion con el split dev (1796 variaciones) y el protocolo de 200 acciones por episodio.
- Baseline de comparacion entre entornos: el autor publica checkpoints analogos para ALFWorld y WebShop con Llama-3.2-1B, 3B, 8B y Phi-4-mini, lo que permite comparar puntos de arranque entre tareas.
- Estudio de seleccion de checkpoints: el modelo sirve para analizar la variabilidad entre semillas de muestreo (20,16%, 17,59% y 17,71% en las semillas 0, 1 y 2).
- Prototipado de agentes cientificos de bajo coste: con 1,2B parametros y pesos F32, se puede desplegar en una sola GPU para iterar rapidamente sobre prompts y plantillas de chat.
- Docencia y experimentacion con SFT: el repositorio documenta de forma exhaustiva hiperparametros, schedule y criterios de seleccion, lo que lo hace util como ejemplo reproducible.

## Benchmarks y rendimiento

Los unicos datos publicados son las tasas de exito en validacion sobre el split dev de ScienceWorld (1796 variaciones, episodios de hasta 200 acciones, muestreo con vLLM a temperatura 0,4, top-p 1, sin top-k).

| Metrica | Valor |
|---|---|
| Tasa de exito, semilla 0 | 20,16% (362/1796) |
| Tasa de exito, semilla 1 | 17,59% (316/1796) |
| Tasa de exito, semilla 2 | 17,71% (318/1796) |
| Media de 3 semillas | 18,49% |

Evolucion de la tasa de exito (semilla 0) en los checkpoints evaluados:

| Paso | Tasa de exito (semilla 0) | Media de semillas 0, 1, 2 |
|---:|---:|---:|
| 100 | 8,41% | no disponible |
| 105 | 3,84% | no disponible |
| 110 | 10,08% | no disponible |
| 115 | 6,63% | no disponible |
| 120 | 7,52% | no disponible |
| 125 (este checkpoint) | 20,16% | 18,49% |
| 130 | 18,82% | no disponible |
| 145 | 18,15% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 4,9 GB solo para pesos (1,235 mil millones de parametros x 4 bytes), mas overhead de activaciones y cache KV; el repositorio completo ocupa 6,0 GB.
- En cuantizacion de 16 bits (no publicada en el repo, pero convertible): alrededor de 2,5 GB de pesos.
- En cuantizacion de 8 bits: aproximadamente 1,2 GB de pesos.
- En cuantizacion de 4 bits: aproximadamente 0,6-0,7 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas puede alojar el modelo en F32 con margen; una RTX 3060 de 12 GB, RTX 4070, RTX 4090 o superiores son suficientes. Para entrenamiento o evaluacion con vLLM se recomienda al menos 16-24 GB.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas en F32, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM (usado por el autor para la evaluacion), llama.cpp u Ollama si se convierte a GGUF (no se publica GGUF en el repo).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

El autor publica una tabla de puntos de arranque de SFT por entorno y modelo. Para ScienceWorld solo se lista este checkpoint; para ALFWorld y WebShop hay alternativas comparables dentro del mismo estudio.

| Entorno | Modelo | Pasos SFT | Epocas | Exito en validacion (media de 3 semillas) |
|---|---|---:|---:|---:|
| ScienceWorld | Llama-3.2-1B-Instruct (este) | 125 | 0,77 | 18,49% |
| ALFWorld | Llama-3.2-1B-Instruct | 40 | 0,80 | 21,93% |
| ALFWorld | Llama-3.2-3B-Instruct | 18 | 0,36 | 13,71% |
| ALFWorld | Llama-3.1-8B-Instruct | 15 | 0,30 | 21,19% |
| ALFWorld | Phi-4-mini-instruct | 20 | 0,40 | 18,51% |
| WebShop | Llama-3.2-3B-Instruct | 25 | 0,17 | 27,17% |
| WebShop | Phi-4-mini-instruct | 30 | 0,20 | 28,87% |
| WebShop | Llama-3.1-8B-Instruct | 23 | 0,15 | 24,07% |

La comparacion directa con modelos fuera del estudio (por ejemplo, Llama-3.2-1B-Instruct sin ajustar o Phi-4-mini-instruct sin ajustar en ScienceWorld) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint deliberadamente temprano: no es un modelo SFT final; su tasa de exito (18,49%) esta por debajo de la banda objetivo del estudio (20-30%) y no debe presentarse como un modelo resuelto.
- Alta varianza entre semillas de muestreo: las tasas oscilan entre 17,59% y 20,16% segun la semilla, lo que implica que las diferencias de pocos puntos porcentuales pueden no ser significativas.
- Especializacion estrecha: entrenado exclusivamente sobre ScienceWorld y su dataset sw_sft_v3_hash2; el rendimiento fuera de ese entorno no esta caracterizado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 1,2B ajustado con behavior cloning, es esperable que genere acciones invalidas fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de contexto: la longitud de contexto nativa no se indica; el entrenamiento uso secuencias de 1792 tokens.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento se realizo presumiblemente en ingles (ScienceWorld y la model card estan en ingles).
- Licencia: llama3.2, con las restricciones de la Llama 3.2 Community License; debe revisarse antes de cualquier uso comercial.
- Fecha del template de chat fijada al 26 de julio de 2024, lo que puede afectar a tareas sensibles a la fecha.
- Pesos en F32 sin conversiones: el repositorio no incluye GGUF ni cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.2-1B-Instruct-SFT-ScienceWorld
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Checkpoint analogo en ALFWorld (Llama-3.2-1B): https://huggingface.co/wayne-SFT/Llama-3.2-1B-Instruct-SFT-ALFWorld
- Checkpoint analogo en ALFWorld (Llama-3.2-3B): https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint analogo en ALFWorld (Llama-3.1-8B): https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint analogo en ALFWorld (Phi-4-mini): https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint analogo en WebShop (Llama-3.2-3B): https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint analogo en WebShop (Phi-4-mini): https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Checkpoint analogo en WebShop (Llama-3.1-8B): https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
- Paper, blog o repositorio del estudio: no disponible en la informacion proporcionada.
- Demo: no disponible en la informacion proporcionada.
