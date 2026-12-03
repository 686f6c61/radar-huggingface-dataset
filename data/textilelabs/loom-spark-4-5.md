# textilelabs/Loom-Spark-4.5

## Resumen

Loom Spark 4.5 es un modelo de lenguaje de 38,8 millones de parámetros desarrollado por Textile Labs, entrenado desde cero (inicialización aleatoria, sin fine-tuning sobre checkpoints de terceros) sobre 2 GPUs T4. Se trata del miembro más pequeño de la familia Loom 4.5: es un recorte de las 8 primeras capas del modelo padre Loom Crucible 4.5 (130M), pulido de forma independiente para que conozca su propia identidad y conserve las habilidades cotidianas del progenitor. Su ventana de contexto es de 2048 tokens y está pensado para ejecutarse offline en portátiles y teléfonos (fichero Q4 de 26 MB).

El modelo no compite en conocimiento general: su diseño prioriza el uso disciplinado de herramientas (calculadora y búsqueda), la conversación multi-turno breve y la honestidad epistémica (admite lo que no puede saber sobre el usuario y no finge haber realizado búsquedas). Emplea un tokenizador y formato de chat propios basados en etiquetas `user`, `loom` y `eot`, con conmutadores `tools:on` y `tools:off`.

Es relevante para quienes necesitan un modelo de juguete verificable, desplegable en dispositivo y con licencia MIT, útil como banco de pruebas de harnesses de agentes, evaluación de tool calling y experimentos de alineación en modelos minúsculos. El autor publica métricas internas detalladas (batería de aceptación de 133 pruebas) en lugar de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (8 capas), entrenado desde cero |
| Parametros totales | 38.806.016 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF Q4 (fichero de 26 MB para telefono); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con 8 capas y 38,8 millones de parámetros, obtenido recortando las 8 primeras capas de Loom Crucible 4.5 y refinándolo posteriormente para fijar su identidad y preservar las capacidades del padre. El entrenamiento se realizó desde cero con pesos inicializados aleatoriamente sobre 2 GPUs T4, empleando el optimizador Muon (según la etiqueta del repositorio). No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

La innovación principal no es arquitectónica sino de comportamiento: el modelo está entrenado para operar dentro de un harness de agente con herramientas explícitas (calculadora y búsqueda), emitir etiquetas de herramienta como `calc` y `lookup`, citar la frase concreta que ha leído antes de responder y abstenerse de afirmar búsquedas que no ha realizado. Los prompts de test se eliminaron del conjunto de entrenamiento para que las métricas publicadas sean sobre datos limpios.

## Capacidades

- Generación de texto conversacional breve en inglés, con respuestas concisas y cierre autónomo de turno.
- Tool calling mediante etiquetas propias: invocación de calculadora (`calc`) y búsqueda (`lookup`) dentro del harness del autor.
- Razonamiento aritmético delegado a calculadora: 39/40 en sumas, porcentajes y divisiones retenidas.
- Memoria conversacional a corto plazo: mantiene el hilo durante 5 turnos (5/5 en la batería).
- Lectura extractiva de textos pegados por el usuario, citando la frase fuente antes de responder.
- Honestidad epistémica: admite lo que no puede saber sobre el usuario (8/8) y no reclama búsquedas no realizadas (16/16).
- Conmutación de modo herramientas mediante las etiquetas `tools:on` y `tools:off`; con herramientas desactivadas no filtra etiquetas de búsqueda (28/28).
- Identidad propia robusta ante escritura descuidada (12/12).
- Capacidades multilingües: no disponibles (solo inglés).
- Sin visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de escritura corta en dispositivo: redacta correos breves y mensajes a partir de una instrucción de una línea, ejecutándose offline en un teléfono con un fichero Q4 de 26 MB.
- Calculadora conversacional embebida: integrado en un harness que intercepta las etiquetas `calc`, resuelve operaciones aritméticas con alta fiabilidad (39/40) sin que el modelo tenga que calcular por sí mismo.
- Agente de búsqueda con trazabilidad: el modelo emite `lookup`, el harness recupera texto y el modelo cita la frase usada antes de responder, lo que permite auditar la respuesta en aplicaciones de consulta simple.
- Banco de pruebas de harnesses de agentes: por su tamaño y su batería de aceptación pública, sirve para validar parsers de tool calling, lógica de reintentos y detección de alucinaciones de herramienta en pipelines de CI.
- Prototipado de asistentes con privacidad estricta: al ejecutarse completamente offline, es adecuado para demos donde los datos del usuario no pueden salir del dispositivo.
- Educación e investigación en modelos pequeños: útil para estudiar comportamiento de abstención, identidad y uso de herramientas en modelos de menos de 40M de parámetros con licencia MIT.
- Filtro o enrutador previo: puede clasificar peticiones simples (saludos, identidad, operaciones aritméticas) antes de derivar a un modelo mayor, reduciendo coste en arquitecturas en cascada.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son métricas internas sobre prompts eliminados del entrenamiento, con penalización de repetición 1.0:

| Prueba | Loom Spark 4.5 | Referencia (Crucible 4.5 / Spark 3.2) |
|---|---|---|
| Batería de aceptación (total /133) | 123 | Crucible 4.5: 123; Spark 3.2: 122 |
| Calculadora vía harness (40 operaciones) | 39/40 | Crucible 4.5: 40/40 |
| Lectura de texto corto (2 frases) | 50% | Crucible 4.5: 68% |
| Lectura de texto corto (5 frases) | 32% | Crucible 4.5: 35% |
| Lectura de texto corto (12 frases) | 42% | Crucible 4.5: 45% |
| Lectura de texto corto (45 frases) | 2% | Crucible 4.5: 40% |
| Lectura de prosa natural (60 preguntas) | 8/60 | Crucible 4.5: 11/60 |
| Preferencia de contexto sobre conocimiento previo | 15/30 | Crucible 4.5: 19/30 |
| Búsqueda en vivo (20 preguntas retenidas) | 6/20 | Spark 3.2: 7/20 |
| Fichero Q4 de teléfono (batería /133) | 122 | — |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16 (unos 78 MB de pesos) y unos 26 MB en GGUF Q4; el modelo completo en safetensors ocupa 0,3 GB de repositorio.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor lo entrenó en 2 × T4, por lo que una T4, RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia.
- Cabe holgadamente en GPU consumer y en dispositivos móviles; el propio autor distribuye un fichero Q4 de 26 MB para aplicaciones de teléfono.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama vía GGUF, y text-generation-inference por compatibilidad de endpoints; el harness de agente del autor es necesario para el uso de herramientas.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia es de milisegundos en GPU y viable en tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Licencia | Enfoque |
|---|---:|---:|---:|---|---|
| Loom Spark 4.5 | 38,8M | 8 | 2048 | MIT | Herramientas, honestidad, on-device |
| Loom Weave 4.5 | 69M | 16 | no disponible | MIT | Gama media de la familia, apps de teléfono |
| Loom Tapestry 4.5 | 100M | 24 | no disponible | MIT | Gama alta de la familia, lectura multihop |
| Loom Crucible 4.5 | 130M | 32 | no disponible | MIT | Modelo padre, mejor lectura y cálculo |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Lectura de prosa natural muy débil: 8/60 aciertos; aunque cita una frase antes de responder, a menudo cita la incorrecta, por lo que la cita debe verificarse.
- Búsqueda en vivo inferior a la versión anterior (6/20 frente a 7/20): localiza el texto correcto pero con frecuencia selecciona el fragmento equivocado.
- Sin conocimiento del mundo apreciable: con herramientas desactivadas rechaza la mayoría de preguntas factuales por diseño.
- Contexto de solo 2048 tokens, insuficiente para documentos largos; el rendimiento de lectura cae al 2% con textos de 45 frases.
- Solo inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación de herramienta mitigado pero no eliminado: la batería muestra 16/16 en no reclamar búsquedas no realizadas, pero conviene validar en producción.
- Para menús de herramientas debe usarse `pick_tool()` del harness, que empareja la línea citada y no el nombre escrito por el modelo.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo se distribuye sin garantías y las métricas son internas del autor, no benchmarks independientes.
- No apto para tareas de razonamiento complejo, código, matemáticas simbólicas sin calculadora ni generación larga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Spark-4.5
- Modelo padre: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Tapestry 4.5: https://huggingface.co/textilelabs/Loom-Tapestry-4.5
- Loom Weave 4.5: https://huggingface.co/textilelabs/Loom-Weave-4.5
- Loom Spark 4.5 XL: https://huggingface.co/textilelabs/Loom-Spark-4.5-XL
