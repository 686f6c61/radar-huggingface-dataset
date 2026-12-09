# shiboshreeroy/bongo-agi-v1.0

## Resumen

Bongo-AGI v1.0 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por Shiboshree Roy y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de 1.500 millones de parametros especializado en generacion y asistencia de codigo, entrenado mediante QLoRA supervisado (4 bits NF4, computo en fp16) sobre un conjunto de 19.299 pares instruccion-respuesta que cubre Python, PHP/Laravel, JavaScript y SQL, con explicaciones en ingles y banglish.

El modelo no pretende competir con asistentes de codigo de frontera: su proposito es empaquetar un flujo de trabajo agentico (planificar, escribir, ejecutar en sandbox, corregir y reejecutar) junto con contexto de proyecto, generacion multiarchivo y un bucle de aprendizaje a partir de correcciones del usuario. El autor lo presenta explicitamente como un asistente de codigo para uso real, no como un chatbot generalista, y advierte que su tamano lo situa en la categoria de "borrador de desarrollador junior".

La relevancia actual del modelo reside en su enfoque de bajo coste: cabe en GPUs de consumo, se distribuye en GGUF Q4_K_M (~1 GB) para llama.cpp y Ollama, y su pipeline de entrenamiento y evaluacion esta documentado con metricas concretas (perdida de validacion, precision de token, evaluacion de 20 tareas). No obstante, el autor reconoce que el export GGUF de la ejecucion "powered-up" (3 epocas, r=32) esta pendiente porque el paso de merge fallo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | ~1.500 millones (base) + adaptador LoRA r=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5, tipicamente 32.768 tokens, aunque no confirmado en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (~1 GB), GGUF Q8_0 (~1,7 GB); entrenamiento en 4 bits NF4 con computo fp16 |
| Idiomas soportados | Ingles (explicaciones) y lenguajes de programacion Python, PHP/Laravel, JavaScript y SQL; menciones a banglish |
| Licencia | Apache 2.0 (modelo base y fine-tune) |
| Formato de pesos | safetensors (adaptador LoRA y modelo fusionado); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros orientado a codigo. Sobre esa base se aplica un ajuste fino supervisado con QLoRA: cuantizacion 4 bits NF4, computo en fp16, optimizador con tasa de aprendizaje 2e-4 y programacion coseno. Se documentan dos ejecuciones: una primera con r=16, 2 epocas y 731 ejemplos de entrenamiento (184 pasos, 961 segundos, perdida de entrenamiento 0,2111, perdida de validacion 0,2238, precision media de token 93,99 %), y una segunda "powered-up" con r=32, 3 epocas y 17.369 ejemplos de entrenamiento mas 1.930 de validacion (6.516 pasos, 11 h 13 min, perdida de entrenamiento 0,4625, perdida de validacion 0,5601, precision media de token 85,30 %).

Los datos de entrenamiento se componen de 184 pares escritos a mano (Python 45, PHP/Laravel 48, JavaScript 27, SQL 25, depuracion 18, refactorizacion 13, explicacion 8), 728 pares extraidos de proyectos reales del autor (railway-eticket, ecommerce-app, fleet-rental-erp-v2, sin secretos ni ficheros .env) y 18.387 pares publicos del dataset `iamtarun/python_code_instructions_18k_alpaca` (Apache 2.0), tras eliminar duplicados y filas con patrones de secretos. La deduplicacion por SHA-256 de instruccion+salida elimino 8 duplicados adicionales. El conjunto publico presenta ruido: en una muestra aleatoria de 50 ejemplos Python, 45 compilan limpios y 32 de 34 ejecutables se ejecutaron sin errores. No se menciona RLHF ni DPO; el ajuste es exclusivamente SFT con QLoRA.

Como innovacion destacable, el autor incorpora un bucle de aprendizaje continuo: las correcciones del usuario se guardan en `data/learned/learned.jsonl` y un entrenamiento de refuerzo (`learn.py`) solo sustituye el adaptador anterior si la puntuacion en una evaluacion de 20 tareas no empeora. Hasta la fecha no existen pares aprendidos.

## Capacidades

- Generacion de codigo en Python, PHP/Laravel, JavaScript y SQL, con explicaciones en ingles.
- Depuracion y refactorizacion de codigo existente.
- Generacion multiarchivo: primero planifica una lista de ficheros y luego escribe cada uno.
- Bucle agentico de codigo (`agent.py`): planificar, escribir, ejecutar en sandbox, corregir y reejecutar hasta 5 iteraciones.
- Contexto consciente del proyecto (`repo.py`): clasifica los ficheros principales del proyecto y los inserta en el prompt en modo solo lectura.
- Aprendizaje automatico a partir de correcciones del usuario (`feedback.py` + `learn.py`), con entrenamiento de refuerzo condicionado a una evaluacion de 20 tareas.
- Interfaz Gradio (`app.py`) con backends HF, Ollama y GGUF, enlace publico mediante `--share` y retroalimentacion conectada al bucle de aprendizaje.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- **Asistencia de codigo en el editor**: el modelo puede completar funciones y explicar fragmentos en Python, PHP/Laravel, JavaScript y SQL, aprovechando el contexto de proyecto inyectado por `repo.py` para mantener coherencia con los ficheros existentes.
- **Generacion multiarchivo en prototipado**: para crear un esqueleto de aplicacion (por ejemplo, un CRUD Laravel con controladores, modelos y rutas), el modelo planifica primero la lista de ficheros y luego los escribe uno a uno, lo que reduce incoherencias entre archivos.
- **Depuracion iterativa en sandbox**: el bucle `agent.py` ejecuta el codigo generado en un entorno aislado, detecta fallos y reescribe hasta cinco veces; util para tareas de scripting y pruebas unitarias basicas.
- **Migracion y refactorizacion de SQL**: el modelo puede reescribir consultas, anadir indices o adaptar esquemas, dado que el 25 % de los pares escritos a mano cubren SQL y el autor proviene de proyectos con bases de datos reales.
- **Aprendizaje y mejora continua en equipo**: las correcciones de los desarrolladores se almacenan y se usan para reentrenar el adaptador, con una puerta de evaluacion que evita regresiones; adecuado para equipos pequenos que quieran un asistente que se adapte a su estilo.
- **Despliegue local en estaciones de trabajo**: al caber en GGUF Q4_K_M (~1 GB), el modelo se puede ejecutar en portatiles con GPU de consumo mediante Ollama o llama.cpp, sin depender de servicios en la nube.
- **Demostraciones y docencia**: la interfaz Gradio con enlace publico permite mostrar el flujo agentico en talleres o clases sin infraestructura compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de entrenamiento:

| Metrica | Primera ejecucion (r=16, 2 epocas) | Ejecucion powered-up (r=32, 3 epocas) |
|---|---|---|
| Pasos | 184 | 6.516 |
| Epocas | 2 | 3 |
| Duracion | 961 s (~16 min) | 11 h 13 min |
| Perdida de entrenamiento | 0,2111 | 0,4625 |
| Perdida de validacion | 0,2238 | 0,5601 |
| Precision media de token | 93,99 % | 85,30 % |
| Ejemplos de entrenamiento | 731 | 17.369 |
| Ejemplos de validacion | 81 | 1.930 |

La diferencia entre ambas ejecuciones sugiere que el conjunto ampliado y la mayor capacidad del adaptador (r=32) introducen mas variabilidad, aunque no se ofrece una evaluacion comparativa con el modelo base ni con alternativas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 1 GB en GGUF Q4_K_M; alrededor de 1,7 GB en Q8_0; el modelo fusionado en fp16 ronda los 3 GB.
- **GPU recomendadas**: el entrenamiento se realizo en Kaggle con 2x Tesla T4 (15,6 GB cada una). Para inferencia basta una GPU de consumo.
- **GPU de consumo**: si, cabe en tarjetas con 4-8 GB de VRAM (RTX 3050, RTX 4060, GTX 1660, entre otras). Tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- **Opciones de despliegue**: llama.cpp, Ollama, Gradio (backend HF, Ollama o GGUF). No se mencionan vLLM ni TGI en la informacion proporcionada.
- **Latencia y throughput**: no disponibles. La model card solo reporta tiempos de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bongo-AGI v1.0 | ~1,5 B + LoRA | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune de Qwen2.5-Coder-1.5B con flujo agentico y aprendizaje continuo |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face, Ollama | Modelo base; sin bucle agentico ni aprendizaje por correcciones |
| Qwen2.5-Coder-7B-Instruct | 7 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face, Ollama | Mayor capacidad, requiere mas VRAM (~4-5 GB en Q4) |

La comparativa con alternativas de la misma categoria se limita al ecosistema Qwen, ya que la model card no ofrece datos frente a otros modelos de codigo de tamano similar (CodeLlama, DeepSeek-Coder, StarCoder). No se dispone de resultados de benchmarks que permitan una comparacion objetiva de rendimiento.

## Limitaciones y advertencias

- **Riesgo de alucinacion elevado**: el propio autor advierte que, al ser un modelo de 1,5 B, cometera errores, inventara APIs y generara codigo que parece correcto pero no se ejecuta. Debe tratarse como borrador de un desarrollador junior, no como codigo revisado.
- **Verificacion obligatoria en produccion**: el codigo generado debe revisarse y probarse antes de desplegarlo.
- **Sesgos y calidad del dataset**: parte de los datos publicos (`python_code_instructions_18k_alpaca`) presentan ruido; solo se ejecuto una muestra de 50 ejemplos, por lo que la calidad del conjunto completo no esta garantizada.
- **Limitaciones de idioma**: el modelo esta orientado a ingles y banglish; no se documenta soporte para castellano ni otros idiomas naturales.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor prohibe explicitamente el uso para crear malware, atacar sistemas o evadir la ley. El modelo no es un chatbot generalista sin censura.
- **Estado incompleto del artefacto**: el export GGUF de la ejecucion powered-up (r=32) esta pendiente porque el paso de merge fallo; solo existe GGUF de la primera ejecucion. El bucle de aprendizaje continuo aun no tiene pares aprendidos.
- **Sin benchmarks publicos**: no hay evaluacion estandar (HumanEval, MMLU) que permita comparar su rendimiento con alternativas.
- **Contexto no confirmado**: la model card no especifica la longitud de contexto efectiva del modelo resultante.
- **Cero adopcion**: el modelo registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiboshreeroy/bongo-agi-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/shiboshreeroyrordev/bongo-agi-train
- Dataset de entrenamiento en Kaggle: https://www.kaggle.com/datasets/shiboshreeroyrordev/bongo-agi-training-data
- Dataset publico auxiliar: `iamtarun/python_code_instructions_18k_alpaca` (Apache 2.0)
