# shiboshreeroy/bongo-agi-v1.0

## Resumen

Bongo-AGI v1.0 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por Shiboshree Roy y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de 1.500 millones de parámetros orientado exclusivamente a tareas de programación, entrenado mediante QLoRA supervisado (4 bits NF4, precisión fp16) sobre un conjunto de 19.299 pares de instrucciones que cubren Python, PHP/Laravel, JavaScript y SQL, con explicaciones en inglés y banglish.

El modelo se distribuye en formato GGUF cuantizado Q4_K_M (aproximadamente 1 GB) para su uso con llama.cpp y Ollama, además de los pesos en safetensors. Su propuesta diferencial no es la capacidad bruta del modelo base, sino el conjunto de herramientas que lo acompaña: un bucle agéntico de programación con ejecución en sandbox, contexto consciente del repositorio, generación multiarchivo y un mecanismo de aprendizaje a partir de correcciones del usuario con entrenamiento adicional condicionado a una evaluación.

Es relevante ahora porque demuestra un flujo de trabajo completo de ajuste fino reproducible en hardware de consumo (GPU T4 en Kaggle) y porque ejemplifica el patrón de "asistente de código pequeño con herramientas agénticas", una alternativa de bajo coste frente a modelos frontera para tareas acotadas de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA r=32 |
| Parametros totales | Aproximadamente 1.500 millones (base) más adaptador LoRA r=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 1 GB), Q8_0 opcional (aproximadamente 1,7 GB); entrenamiento en 4 bits NF4 |
| Idiomas soportados | Inglés y banglish para explicaciones; lenguajes de programación Python, PHP/Laravel, JavaScript y SQL |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros, y se ajusta mediante QLoRA con cuantización de 4 bits NF4 y cómputo en fp16. El adaptador LoRA tiene rango r=32 (la primera ejecución utilizó r=16). El entrenamiento se realizó en dos ejecuciones sobre GPU Tesla T4 x2 en Kaggle: la primera con 731 ejemplos de entrenamiento y 81 de validación, 2 épocas y 184 pasos en 961 segundos (loss de entrenamiento 0,211111, loss de validación 0,223795, precisión media por token del 93,99 %); la segunda con 17.369 ejemplos de entrenamiento y 1.930 de validación, 3 épocas y 6.516 pasos en 11 horas y 13 minutos (loss de entrenamiento 0,4625, loss de validación 0,5601, precisión media por token del 85,30 %).

Los datos de entrenamiento suman 19.299 pares de instrucciones con partición 90/10 y semilla 42: 184 pares semilla escritos a mano (Python 45, PHP/Laravel 48, JavaScript 27, SQL 25, depuración 18, refactorización 13, explicación 8), 728 pares extraídos de proyectos reales del autor (railway-eticket, ecommerce-app, fleet-rental-erp-v2) y 18.387 pares públicos del dataset `iamtarun/python_code_instructions_18k_alpaca` (Apache 2.0), tras eliminar 50 instrucciones duplicadas y 105 filas con patrones de secretos. La deduplicación por SHA-256 de instrucción más salida eliminó 8 duplicados adicionales. Un muestreo aleatorio de 50 ejemplos de Python mostró 45 que compilan, 32 de 34 ejecutables que corren sin error, 2 fallos y 16 omitidos por dependencias pesadas, red, ficheros o código de la era Python 2.

La innovación técnica no está en la arquitectura, sino en el ecosistema que rodea al modelo: un bucle agéntico (`agent.py`) que planifica, escribe, ejecuta en sandbox, corrige y vuelve a ejecutar hasta 5 iteraciones; contexto de proyecto (`repo.py`) que ordena los ficheros principales del repositorio dentro del prompt en modo solo lectura; generación multiarchivo con planificación previa de la lista de ficheros; y aprendizaje automático (`feedback.py` y `learn.py`) donde las correcciones del usuario se convierten en nuevos pares de entrenamiento y el ajuste adicional solo sustituye al adaptador anterior si la puntuación en una evaluación de 20 tareas no empeora.

## Capacidades

- Generación de código en Python, PHP/Laravel, JavaScript y SQL, con explicaciones en inglés y banglish.
- Depuración, refactorización y explicación de código existente.
- Generación multiarchivo con planificación previa de la estructura de ficheros.
- Bucle agéntico de programación con ejecución en sandbox y hasta 5 iteraciones de corrección.
- Contexto consciente del repositorio: los ficheros principales del proyecto se ordenan e inyectan en el prompt en modo solo lectura.
- Aprendizaje a partir de correcciones del usuario con entrenamiento adicional condicionado a evaluación.
- Interfaz de demostración con Gradio (`app.py`) con backends de Hugging Face, Ollama y GGUF, y enlace público opcional mediante `--share`.
- Compatibilidad con endpoints de Hugging Face.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Asistente de programación en Python para tareas acotadas: el modelo escribe, explica y depura funciones y scripts, y su bucle agéntico ejecuta el código en sandbox para detectar errores antes de devolver la respuesta.
- Desarrollo de aplicaciones Laravel/PHP: el modelo se entrenó con 48 pares semilla y 728 pares extraídos de proyectos reales con rutas y métodos de Laravel, por lo que es adecuado para generar controladores, modelos y consultas Eloquent.
- Generación de consultas SQL: con 25 pares semilla específicos de SQL, el modelo puede traducir requisitos en lenguaje natural a consultas y explicar su funcionamiento.
- Refactorización y explicación de código heredado: el modo de contexto de repositorio permite inyectar ficheros del proyecto en solo lectura para que el modelo explique o reescriba métodos concretos sin exponer secretos ni ficheros `.env`.
- Generación multiarchivo para prototipos: el modelo planifica primero una lista de ficheros y después escribe cada uno, lo que resulta útil para esqueletos de proyectos pequeños.
- Aprendizaje continuo en un equipo pequeño: las correcciones de los desarrolladores se guardan como pares de entrenamiento y el ajuste adicional solo se aplica si la evaluación de 20 tareas no empeora, lo que permite adaptar el modelo al estilo del equipo sin degradar el rendimiento.
- Demostración interactiva en entornos educativos: la aplicación Gradio con backend Ollama permite ejecutar el modelo GGUF Q4_K_M en una máquina de consumo y compartir un enlace público para pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos medidos son las métricas de entrenamiento: primera ejecución con loss de entrenamiento 0,211111, loss de validación 0,223795 y precisión media por token del 93,99 % (2 épocas, r=16, 731 ejemplos); segunda ejecución con loss de entrenamiento 0,4625, loss de validación 0,5601 y precisión media por token del 85,30 % (3 épocas, r=32, 17.369 ejemplos). No se reportan resultados de MMLU, HumanEval, GSM8K ni de la evaluación de 20 tareas mencionada en el mecanismo de aprendizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para la cuantización GGUF Q4_K_M y aproximadamente 1,7 GB para Q8_0, más el overhead del runtime.
- GPU recomendadas: el entrenamiento se realizó en Tesla T4 de 15,6 GB (configuración T4 x2 en Kaggle); para inferencia basta una GPU de consumo con 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM; también es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, backend GGUF de la aplicación Gradio incluida, y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. El entrenamiento de 6.516 pasos en 3 épocas tardó 11 horas y 13 minutos en T4 x2, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bongo-AGI v1.0 | Aproximadamente 1,5B más LoRA r=32 | No disponible | Programación (Python, PHP/Laravel, JavaScript, SQL) con herramientas agénticas | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible en la información proporcionada | Programación general multilingüe | Apache 2.0 | Hugging Face |
| Modelos de código de 1-2B (por ejemplo, variantes de StarCoder2 o CodeLlama) | No disponible en la información proporcionada | No disponible | Programación general | No disponible | No disponible |

La comparación directa con el modelo base es la más informativa: Bongo-AGI añade un adaptador LoRA entrenado sobre 19.299 pares con énfasis en PHP/Laravel y SQL, y un conjunto de herramientas agénticas que el modelo base no incluye. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Es un modelo de 1,5B parámetros: comete errores, alucina APIs y puede generar código que parece correcto pero no se ejecuta. El autor recomienda tratarlo como un borrador de un desarrollador junior, no como código revisado.
- El conjunto de datos público utilizado (18.387 pares de `python_code_instructions_18k_alpaca`) es ruidoso en algunas partes; solo se ejecutó una muestra aleatoria de 50 filas de Python.
- Las explicaciones generadas a partir de los proyectos reales del autor son plantillas generadas a partir de firmas y modelos referenciados: precisas en estructura pero genéricas en redacción.
- El modelo está orientado exclusivamente a programación; no es un chatbot de propósito general.
- No se documenta la longitud de contexto soportada.
- Los idiomas de explicación son inglés y banglish; no se documenta soporte de español.
- El aprendizaje continuo no tiene pares aprendidos todavía: el primer ajuste adicional requiere acumular correcciones del usuario.
- La licencia del modelo base es Apache 2.0 y el autor libera el fine-tune para uso real de programación, pero no se detallan restricciones adicionales específicas del fine-tune.
- El modelo no debe usarse para crear malware, atacar sistemas, eludir la ley ni producir contenido no permitido; el entrenamiento no incluyó datos dañinos ni de jailbreak.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/shiboshreeroy/bongo-agi-v1.0)
- [Notebook de entrenamiento en Kaggle](https://www.kaggle.com/code/shiboshreeroyrordev/bongo-agi-train)
- [Dataset de entrenamiento en Kaggle](https://www.kaggle.com/datasets/shiboshreeroyrordev/bongo-agi-training-data)
- [Dataset público base: iamtarun/python_code_instructions_18k_alpaca](https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca)
- [Modelo base: Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct)
