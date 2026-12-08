# Shokou1/Qwen4-9B-SFT

## Resumen

Qwen4-9B-SFT v2 es un ajuste fino supervisado (SFT) del modelo comunitario Qwen4-9b-Preview, desarrollado por el usuario Shokou1. Se trata de un modelo de 9.000 millones de parametros especializado en la reparacion de codigo Python: recibe una funcion con un fallo y una descripcion del comportamiento esperado, y genera un parche en formato unified diff aplicable con Git. El modelo se distribuye principalmente como un unico archivo GGUF de 3,80 GB listo para ejecutarse en llama.cpp.

El entrenamiento se realizo en dos rondas sobre una unica GPU RTX 5090 Laptop. La primera ronda uso 600 demostraciones ejecutables (587 generadas por DeepSeek Flash y 13 de un dataset atribuido a Fable 5.1); la segunda incorporo 118 correcciones verificadas de errores reales del propio modelo mas 118 ejemplos de replay. El resultado es un modelo muy narrow, orientado a una tarea concreta, con un rendimiento modesto pero medible en su dominio.

Su relevancia radica en dos factores: demuestra que es posible especializar un modelo de 9B para una tarea de ingenieria de software con recursos de consumo, y publica de forma transparente los resultados negativos y las limitaciones del proceso (por ejemplo, que solo 2 de 60 parches pasan las pruebas de comportamiento en el mejor checkpoint). La licencia es Apache 2.0 para el modelo y MIT para el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen4-9b-Preview); no se detalla la variante exacta |
| Parametros totales | 8.999.835.008 (aproximadamente 9B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion) |
| Longitud de contexto | 4.096 tokens (receta de ejecucion recomendada con llama.cpp) |
| Tipos de cuantizacion | GGUF con precision mixta; las 80 proyecciones adaptadas se almacenan en FP16 tras fusionar el adaptador rank-16; el resto conserva la precision mixta original |
| Idiomas soportados | Ingles (segun la model card); la model card incluye texto en chino pero el tag de idioma declara solo `en` |
| Licencia | Apache 2.0 (modelo); MIT (adaptador) |
| Formato de pesos | GGUF (archivo unico de 3,80 GB); adaptador SFT separado en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de la base comunitaria AGofficial/Qwen4-9b-Preview, un transformer de aproximadamente 9B parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 y escala 2 sobre 80 proyecciones, que posteriormente se fusionaron en los pesos base. El proceso de exportacion desquantizo la base, sumo la actualizacion de rango 16 y almaceno la matriz resultante en FP16, preservando los 802 tensores no adaptados byte a byte. Una comprobacion independiente en float64 valido los coeficientes fusionados, y una prueba de inferencia con llama.cpp en CPU mostro que el modelo fusionado y la base con adaptador seleccionan el mismo siguiente token en 11 de 12 prefijos de texto y chat.

El entrenamiento consto de dos rondas de SFT. La primera uso 600 demostraciones ejecutables (587 de DeepSeek Flash y 13 de un dataset atribuido a Fable 5.1). La segunda uso 118 correcciones verificadas de errores reales del modelo mas 118 ejemplos de replay, con 65 actualizaciones en el checkpoint publicado. Tambien se entreno un checkpoint con DPO (paso 80), cuyos resultados fueron inferiores en la metrica principal. Todo el entrenamiento se ejecuto en una unica RTX 5090 Laptop.

## Capacidades

- Generacion de parches de codigo en formato unified diff aplicables con Git, orientados a la reparacion de funciones Python.
- Razonamiento sobre comportamiento esperado: el modelo recibe una descripcion del funcionamiento correcto y propone una modificacion coherente.
- Generacion de texto y conversacion multi-turno basica (pipeline text-generation, tag conversational).
- Capacidad de razonamiento configurable: la receta de llama.cpp usa `--reasoning off`, lo que sugiere soporte de etiquetas think en la base, aunque no se detalla su comportamiento.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Reparacion automatizada de funciones Python en pipelines de CI: dado un test fallido y la funcion original, el modelo propone un parche que un paso posterior puede aplicar y validar con la suite de pruebas. Es adecuado porque su salida esta en formato diff directamente aplicable.
- Asistente de revision de codigo en el IDE: integrado en un flujo de edicion, sugiere correcciones puntuales sobre funciones con comportamiento documentado, reduciendo el trabajo manual de parcheo.
- Generacion de candidatos de parche para triaje humano: en un flujo de mantenedor, el modelo produce varias propuestas que un revisor evalua, aprovechando que el coste de generar un diff es bajo.
- Correccion de errores en proyectos cientificos: la model card indica que 42 de las 60 tareas de desarrollo provienen de SciPy, por lo que encaja en mantenimiento de librerias numericas con funciones bien delimitadas.
- Prototipado de herramientas de auto-reparacion: sirve como componente de un sistema mayor que aplica el parche, ejecuta tests y reinyecta el error como contexto, ya que la model card reporta resultados con una ronda de feedback.
- Experimentacion educativa sobre SFT y DPO: el repositorio publica adaptador, hashes y receta de ejecucion, lo que permite reproducir el ajuste y comparar checkpoints en una GPU de consumo.
- Despliegue local en entornos con requisitos de privacidad: al ser un GGUF de 3,80 GB ejecutable con llama.cpp, puede correr en una estacion de trabajo sin enviar codigo a servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 60 tareas de desarrollo (42 de SciPy), decodificacion greedy y hasta 1.024 tokens nuevos por intento. La metrica principal es si el primer parche generado se aplica tal cual y pasa las pruebas de comportamiento.

| Checkpoint | Parches aplicados tal cual | Parches que pasan tal cual | Pasan con fallback de conteo de hunks | Respuestas que agotan 1.024 tokens |
|---|---:|---:|---:|---:|
| Base comunitaria | 0/60 | 0/60 | 0/60 | 54/60 |
| SFT, primera ronda | 4/60 | 1/60 | 2/60 | 2/60 |
| SFT, paso 65 de la segunda ronda | 10/60 | 2/60 | 3/60 | 0/60 |
| DPO, paso 80 | 6/60 | 0/60 | 3/60 | 3/60 |

Con una ronda de feedback, SFT segunda ronda y DPO obtuvieron 2/60 y 0/60 tal cual, y 3/60 cada uno con el fallback. El fallback recomputa solo los conteos de lineas de los hunks, conserva el codigo enviado y repite las comprobaciones. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 3,80 GB, por lo que cabe en GPUs de consumo con 8 GB o mas, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el GGUF; el entrenamiento se realizo en una RTX 5090 Laptop. Para la base sin cuantizar en FP16 se necesitarian aproximadamente 18 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 o RTX 5090.
- Opciones de despliegue: llama.cpp (`llama-server`) es el backend documentado y probado; tambien es compatible con Ollama y otros runners que soporten GGUF y la arquitectura Qwen4. No se documenta soporte verificado en vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo reporta la receta `llama-server -m Qwen4-9B-SFT.gguf -c 4096 --reasoning off` con una pasada por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-9B-SFT v2 (este modelo) | ~9B | 4.096 | Reparacion de codigo Python via diff | Apache 2.0 (modelo), MIT (adaptador) | GGUF en Hugging Face |
| Base comunitaria Qwen4-9b-Preview | ~9B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B | 7B | 32.768 | Generacion y reparacion de codigo general | Apache 2.0 | Multiples formatos |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2,4B activos) | 128.000 | Codigo general y razonamiento | Licencia propia permisiva | Multiples formatos |

La comparativa con modelos de codigo generalistas es aproximada: este modelo esta especializado en una unica tarea (parches diff para Python) y su rendimiento medido es bajo en terminos absolutos, mientras que los alternativos cubren generacion, explicacion y reparacion en multiples lenguajes. No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: en el mejor checkpoint solo 2 de 60 parches pasan las pruebas de comportamiento tal cual, y 3 de 60 con el fallback. No es adecuado para aplicacion automatica sin validacion.
- Sesgo de dominio: 42 de las 60 tareas de evaluacion provienen de SciPy, por lo que el comportamiento en otros proyectos o lenguajes no esta caracterizado.
- Idioma: la model card declara solo ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto corto: la receta recomendada usa 4.096 tokens, insuficiente para archivos grandes o conversaciones largas.
- Riesgo de alucinacion: al generar parches, puede producir hunks con conteos de lineas incorrectos o codigo que no corresponde al archivo original; el fallback de conteo de hunks mitiga parcialmente este problema.
- Formato de salida fragil: depende de que el modelo emita un unified diff valido; las respuestas que agotan el limite de tokens se registran como fallo independiente del resultado de las pruebas.
- Licencia: Apache 2.0 para el modelo permite uso comercial, pero el adaptador tiene licencia MIT separada y el modelo base es comunitario; conviene revisar el archivo NOTICE y las atribuciones antes de redistribuir.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse integracion con frameworks de agentes sin validacion previa.
- Entrenamiento en una sola GPU de consumo con datasets pequenos (600 y 236 ejemplos): la calidad del ajuste esta acotada por el volumen y la procedencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen4-9B-SFT
- Descarga del GGUF v2: https://huggingface.co/Shokou1/Qwen4-9B-SFT/resolve/v2/Qwen4-9B-SFT.gguf?download=true
- Adaptador SFT: https://huggingface.co/Shokou1/Qwen4-9B-SFT/tree/main/sft
- Receta de ejecucion probada: https://huggingface.co/Shokou1/looped-qwen4-35b/tree/c256ac77f3e202aeeeecb8892ef937539951adf4
- Revision de la base comunitaria: https://huggingface.co/AGofficial/Qwen4-9b-Preview/tree/d1dce3b186b28cff5f226a9dcd6fa0c3f3ee3f7a
- Dataset Fable (revision usada): https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x/tree/4904ca0c09044f447aff16e4f66b6f2f53c9f702
- Hashes de archivos: manifest.json (en el repositorio del modelo)
- Comprobacion de inferencia independiente: merge-check.json (en el repositorio del modelo)
- Licencia del modelo: LICENSE (en el repositorio del modelo)
- Licencia del adaptador: LICENSE-adapter (en el repositorio del modelo)
- Atribuciones y modificaciones: NOTICE (en el repositorio del modelo)
