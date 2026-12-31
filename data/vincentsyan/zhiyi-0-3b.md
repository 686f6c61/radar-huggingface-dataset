# vincentsyan/Zhiyi-0.3B

## Resumen

Zhiyi-0.3B (知意) es un modelo de lenguaje pequeno de 302.830.976 parametros desarrollado por el usuario vincentsyan y afinado a partir del modelo base taobao-mnn/MNN-Pocket-0.3B, de arquitectura Qwen3. Su tarea no es la generacion de texto generica, sino la prediccion de la siguiente frase del usuario en una conversacion en chino: a partir de las ultimas una a tres rondas de dialogo, propone una frase completa si el campo de entrada esta vacio o solo el sufijo si el usuario ya ha escrito algo.

El modelo esta disenado para inferencia local y sin conexion, con especial enfasis en dispositivos moviles Android (aplicacion de teclado) y en despliegue mediante llama.cpp con pesos GGUF. Se ha entrenado mediante destilacion de secuencias de texto usando como profesor una version cuantizada a Q4_0 de Gemma 4 E2B IT, sobre contextos extraidos de WildChat-4.8M.

Su relevancia actual reside en el nicho de modelos ultracompactos para autocompletado conversacional en el dispositivo: con un archivo de pesos GGUF de 308,8 MB y una mediana de 257,5 ms por sugerencia en un Xiaomi 14 Pro, demuestra que es viable ofrecer asistencia de escritura predictiva sin salir del terminal. La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (28 capas, weights compartidos entre entrada y salida) |
| Parametros totales | 302.830.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en la configuracion de inferencia del autor (llama.cpp) |
| Tipos de cuantizacion | BF16 (safetensors) y GGUF, con mezcla interna Q6_K/Q8_0 (168 de 197 matrices en Q8_0) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint MNN-Pocket-0.3B de Taobao, que implementa una arquitectura Qwen3 de 28 capas con vocabulario de 65.536 tokens y pesos de embedding y head compartidos. La ventana indicada por el autor para uso real con llama.cpp es de 1.024 tokens. La inferencia requiere un formato de prompt propio: cada turno se etiqueta alternando "yo" y "asistente", la ultima entrada del historial debe ser una respuesta del asistente, y el borrador actual se tokeniza y se anade de forma independiente despues del ultimo "yo:", sin BOS y sin plantilla generica de chat. El token de fin de secuencia es 65512.

El entrenamiento se realizo por destilacion de secuencias de texto desde un profesor local (Gemma 4 E2B IT en Q4_0): se generaron 15.195 candidatos a partir de 5.065 contextos, que tras limpieza, deduplicacion y reordenacion quedaron en 5.000 objetivos distintos. La distribucion por profundidad fue de 2.100 de una ronda, 1.600 de dos rondas y 1.300 de tres rondas; 4.396 contenian mensajes largos abreviados. Los contextos y las continuaciones reales de validacion y test provienen de los seis primeros shards de AllenAI WildChat-4.8M (base de datos con licencia ODC-By 1.0), filtrados a conversaciones en chino y separados por sesion para evitar fugas entre particiones.

El ajuste fue de parametros completos en MLX sobre Apple M4 Pro, dos epochs con batch 16, AdamW y pico de learning rate de 0,000012. Cerca de una cuarta parte de las muestras recibian 1 a 8 caracteres iniciales, supervisando solo el resto del objetivo y el token de fin. Se selecciono el paso 313 (pesos del primer epoch) sobre una validacion de 200 continuaciones humanas; el segundo epoch empeoro la perdida de validacion de 5,30 a 5,99. No se menciona uso de RLHF, DPO ni preferencias humanas en el entrenamiento.

## Capacidades

- Prediccion de la siguiente frase en conversaciones de chat en chino, tanto una frase completa cuando el campo esta vacio como un sufijo cuando el usuario ya ha escrito un borrador.
- Generacion de texto corto orientada a continuacion natural, con longitud tipica de candidato en torno a 13 caracteres.
- Inferencia local sin conexion en Android (ARM64 con FP16 y dotprod) y en CPU mediante llama.cpp.
- Ejecucion en Transformers 4.57.1 con `demo.py` incluido y con dependencia de formato de prompt propio.
- No dispone de tool calling, function calling ni agentes multi-paso.
- No soporta vision, audio ni multimodal.
- No es un modelo de chat generalista ni razonamiento largo; su uso previsto es acotado a sugerir la continuacion del usuario.
- Capacidad multilingue limitada al chino.

## Casos de uso

- Autocompletado en teclados moviles: la aplicacion "知意输入" muestra la sugerencia en gris sobre el campo de texto; el usuario la acepta o la edita. Encaja porque el modelo cabe en ~309 MB y responde en ~258 ms de mediana en un Xiaomi 14 Pro.
- Asistente de redaccion en aplicaciones de mensajeria para chino: dado el historial de las ultimas 1 a 3 rondas, el modelo propone la siguiente frase que el usuario escribiria, util para acelerar respuestas en conversaciones repetitivas.
- Sugerencias de seguimiento en herramientas de atencion al cliente: con un historial corto de respuestas del asistente y del cliente, el modelo puede proponer la siguiente peticion tipica del cliente para prellenar el campo de respuesta del agente.
- Generacion de borradores de prompts en interfaces conversacionales: cuando el usuario no sabe que escribir, el modelo produce una primera frase editable que despues se envia al modelo grande real.
- Herramienta de investigacion sobre modelos destilados ultra-pequenos: el repositorio incluye `demo.py`, prompt y pesos GGUF, lo que permite reproducir los resultados y estudiar destilacion desde modelos mas grandes.
- Pruebas de inferencia en el dispositivo con llama.cpp: con 1.024 tokens de contexto y cuatro hilos de CPU, sirve como banco de pruebas de latencia de modelos sub-1B en movil.
- Prototipos de teclados personalizados en Android: la aplicacion acompañante integra un modelo grande propio para el chat y deja Zhiyi solo como capa de autocompletado, un patron reutilizable.

## Benchmarks y rendimiento

Los unicos datos publicados son internos del autor: tiempos de inferencia en Android y una evaluacion cualitativa sobre 200 dialogos de WildChat en Mac local, con generacion codiciosa y sin filtrado de la app.

| Metricas Android (Xiaomi 14 Pro, Android 16, CPU 4 hilos, 12 dialogos x 3 ejecuciones) | Zhiyi 0.3B | Gemma 4 E2B IT |
|---|---:|---:|
| Tamano de pesos GGUF (MB) | 308,8 (mixto Q6_K) | 2.841,5 (Q4_0) |
| Mediana total (36 ejecuciones) | 257,5 ms | 764 ms |
| P90 | 383 ms | 1.461 ms |
| Mediana con campo vacio (27) | 275 ms | 826 ms |
| Mediana con texto previo (9) | 187 ms | 617 ms |
| Reintentos | 0 | 3 |
| Longitud mediana del candidato | 13 caracteres | 11 caracteres |

| Evaluacion cualitativa (200 dialogos, generacion codiciosa) | Zhiyi 0.3B | Gemma 4 E2B |
|---|---:|---:|
| Acierta las dos primeras letras de la siguiente frase con campo vacio | 3/200 | 1/200 |
| Acierta tras darle dos letras iniciales | 32/200 | 41/200 |
| Sugerencia usable sin cambios (30 muestras) | 14/30 | 19/30 |
| Requiere modificacion | 14/30 | 6/30 |
| Inadecuada para mostrar | 2/30 | 5/30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los resultados anteriores son comparaciones internas entre un modelo de 0,3B y uno de 2B con cuantizacion Q4_0, y el autor reconoce que la tasa de acierto literal y las evaluaciones subjetivas no equivalen a tasa real de adopcion por humanos.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo GGUF mixto Q6_K/Q8_0 ocupa 308,8 MB; en BF16 (safetensors) aproximadamente 0,6 GB solo en pesos, mas el overhead de KV cache para 1.024 tokens.
- GPU recomendadas: no aplica en el flujo del autor, que usa CPU; cualquier GPU consumer con 2 GB o mas puede ejecutarlo en Transformers, pero es un modelo orientado a CPU y movil.
- Cabe en GPU consumer: si, es viable en cualquier tarjeta actual, en Apple Silicon (fue entrenado en M4 Pro con MLX) y en CPU movil ARM64 con dotprod.
- Opciones de despliegue: llama.cpp (version fijada e805ea6e del repositorio), Transformers 4.57.1, y la aplicacion Android incluida. La model card menciona `text-generation-inference` en los tags, sin datos adicionales.
- Latencia y throughput: mediana de 257,5 ms y P90 de 383 ms por sugerencia en Xiaomi 14 Pro con CPU de 4 hilos; cada generacion se limita a 44 tokens. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Zhiyi-0.3B | 302,8 M | 1.024 tokens | Mediana 257,5 ms; 3/200 de acierto literal en campo vacio | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Gemma 4 E2B IT | ~2 B (sin dato oficial en el repo) | no disponible | Mediana 764 ms; 1/200 de acierto literal en campo vacio; 19/30 usables sin cambios | terminos de Gemma | Hugging Face, GGUF Q4_0 |
| MNN-Pocket-0.3B (modelo base) | 302,8 M | no disponible | no disponible | no disponible | Hugging Face |

Gemma 4 E2B es aproximadamente nueve veces mayor en peso y casi tres veces mas lento en el benchmark movil, pero obtiene mejores resultados en la evaluacion subjetiva de utilidad. MNN-Pocket-0.3B comparte bloque arquitectonico y tamano, pero no esta especializado en prediccion de la siguiente frase.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo puede inventar experiencias, preferencias o hechos del usuario que no figuran en el historial; el autor recomienda mostrarlo siempre como texto en gris editable y nunca enviarlo automaticamente.
- Estilo sesgado: tendencia a empezar las sugerencias con "那" o "请".
- Fidelidad al contexto: ocasionalmente ignora negaciones expresadas antes en la conversacion.
- Contexto corto efectivo: 1.024 tokens; historiales mas largos requieren compresion, como hace la aplicacion del autor.
- Idiomas: solo chino; no hay soporte multilingue.
- Formato de prompt rigido: requiere la plantilla propia, sin BOS adicional y con la ultima entrada como respuesta del asistente; saltarse esto produce salidas incorrectas.
- Calidad de la destilacion: los objetivos se generaron con un profesor cuantizado en Q4_0 y pasaron por filtros automaticos, sin garantizar la exactitud de cada ejemplo; la validacion empeoro en el segundo epoch.
- Uso comercial: la licencia del modelo es Apache 2.0, pero el dataset base WildChat-4.8M exige cumplir ODC-By 1.0 (atribucion) y la aplicacion incluye el termino de licencia de Gemma para el modelo grande integrado.
- La aplicacion Android no solicita permiso de red, pero las conversaciones se guardan sin cifrado en el directorio privado y se borran al desinstalar o limpiar datos.
- No existe informacion sobre sesgos demograficos o de contenido medidos; el uso en produccion deberia combinarse con un filtro de seguridad.
- El repositorio no tiene descargas ni valoraciones publicas en el momento de la consulta y la unica validacion procede del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vincentsyan/Zhiyi-0.3B
- Demo en Spaces: https://huggingface.co/spaces/vincentsyan/Zhiyi-0.3B
- Documentacion de la API de la demo: https://huggingface.co/spaces/vincentsyan/Zhiyi-0.3B/blob/main/API.md
- Definicion OpenAPI: https://vincentsyan-zhiyi-0-3b.hf.space/gradio_api/openapi.json
- Pesos GGUF Q6_K: https://huggingface.co/vincentsyan/Zhiyi-0.3B/blob/main/Zhiyi-0.3B-Q6_K.gguf
- Demo en video: https://huggingface.co/vincentsyan/Zhiyi-0.3B/blob/main/zhiyi-demo.mp4
- Comparativa de 12 dialogos: https://huggingface.co/vincentsyan/Zhiyi-0.3B/blob/main/benchmark/comparison.md
- Triales de latencia Android: https://huggingface.co/vincentsyan/Zhiyi-0.3B/blob/main/benchmark/android-trials.jsonl
- Resumen de benchmarks: https://huggingface.co/vincentsyan/Zhiyi-0.3B/blob/main/benchmark/summary.json
- APK Android 1.4.1: https://huggingface.co/vincentsyan/Zhiyi-0.3B/resolve/main/Zhiyi-1.4.1-arm64-v8a.apk
- Gemma 4 E2B GGUF Q4_0: https://huggingface.co/ggml-org/gemma-4-E2B-it-GGUF/resolve/2a8538c2e2d4687953a86c422c7c623cfd022880/gemma-4-E2B-it-Q4_0.gguf
- Modelo base MNN-Pocket-0.3B: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Dataset WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Repositorio llama.cpp (version usada): https://github.com/ggml-org/llama.cpp/tree/e805ea6e42950253a1e01e3eb66f7fb147d5648b
- Licencia ODC-By 1.0: https://opendatacommons.org/licenses/by/1-0/
- Documentacion de Spaces API: https://huggingface.co/docs/hub/spaces-api-endpoints
