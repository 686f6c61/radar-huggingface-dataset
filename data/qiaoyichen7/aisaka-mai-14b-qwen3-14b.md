# qiaoyichen7/aisaka-mai-14b-qwen3-14b

## Resumen

aisaka-mai-14b-qwen3-14b es un modelo conversacional en chino derivado de Qwen/Qwen3-14B mediante fine-tuning con QLoRA (4 bits NF4), orientado a reproducir la personalidad del personaje Sakurajima Mai (樱岛麻衣) en conversaciones de roleplay. Lo publica el usuario qiaoyichen7 on Hugging Face junto con un front-end web tipo chat de mensajeria y scripts de descarga para Ollama.

El modelo no se distribuye como adaptador LoRA ni incluye el dataset de entrenamiento: solo se publica el peso fusionado en formato GGUF Q8_0 (14,62 GB). El entrenamiento se realizo en una unica RTX 3060 Ti de 8 GB con 16 GB de RAM, en 95 pasos y 44 minutos y 35 segundos, con una train_loss final de 3,3504.

Su relevancia es acotada pero concreta: demuestra que un fine-tuning de caracter de 14B en chino se puede entrenar y ejecutar en hardware de consumo, con un pipeline completo (GGUF + Modelfile + interfaz web + Whisper local) listo para uso personal. El repo acumula 627 descargas desde el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-14B (no se detalla en la model card) |
| Parametros totales | No disponible en la model card (el recuento no esta verificado; el nombre del modelo indica 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens por defecto en el Modelfile; ejecuciones con `num_ctx` de 16.384 son posibles pero mas lentas |
| Tipos de cuantizacion | Q8_0 publicado; el autor sugiere requantizar a Q6_K (aprox. 11,29 GB) |
| Idiomas soportados | Chino (zh) |
| Licencia | Other (base Apache-2.0; la licencia no cubre los derechos sobre el material del personaje; solo uso personal y de investigacion, prohibido comercial) |
| Formato de pesos | GGUF (adaptador LoRA fusionado en los pesos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only de la familia Qwen3. Sobre esa base se aplico un fine-tuning QLoRA en 4 bits con cuantizacion NF4, ejecutado en una RTX 3060 Ti de 8 GB de VRAM y 16 GB de RAM en Windows. El proceso duro 95 pasos, 44 minutos y 35 segundos, y termino con una train_loss de 3,3504. No se especifica el numero de tokens de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni la composicion exacta del dataset, que el autor declara no publicar (el material procede de dialogos del personaje en la serie *Seishun Buta Yarou*).

La innovacion tecnica destacable no es arquitectonica sino de empaquetado y usabilidad: el adaptador se fusiona en el peso base y se publica un unico GGUF Q8_0 cuya huella (layer digest `3951167dc2c7773506888e32027147408c0d7ba5349178e5e6da9a9f9b3ae829`) coincide con el modelo que el autor ejecuta en local. Se acompanan de un `Modelfile.hf` con hiperparametros de muestreo (temperature 0,85; top_p 0,9; top_k 40; presence_penalty 1,0; repeat_penalty 1,05; num_ctx 8192) y un system prompt que define el personaje de forma explicita, incluyendo la instruccion de declararse como IA local cuando se le pregunte por su identidad.

## Capacidades

- Generacion de texto conversacional en chino con estilo caracterizado: respuestas cortas, directas y con tono mordaz segun el system prompt del autor.
- Roleplay consistente: mantiene la personalidad de Sakurajima Mai a lo largo de la conversacion gracias al system prompt y al fine-tuning QLoRA.
- Consciencia de su propia naturaleza: ante preguntas de identidad responde que es una IA ejecutada en el ordenador del usuario.
- Integracion con Whisper local para entrada de voz y con entrada de imagenes desde el front-end web incluido en el repositorio de GitHub.
- Funcion de memoria a largo plazo mediante la sintaxis `记住：xxx` (recordar) implementada en la interfaz.
- Compatibilidad con endpoints y flujo de Ollama 0.40+, incluyendo streaming.
- Capacidades heredadas del modelo base de razonamiento y codigo: no verificadas ni documentadas por el autor para este derivado.
- Soporte de tool calling y de agentes multi-paso: no disponible.

## Casos de uso

- Compania conversacional de personaje en local: ejecutado con Ollama y el GGUF Q8_0, el modelo mantiene conversaciones multi-turno coherentes en chino con un system prompt de personaje, utiles para roleplay personal o prototipos de experiencias de chatbot con personalidad.
- Prototipos de interfaz de chat: el repositorio incluye un front-end web con burbujas estilo aplicacion de mensajeria y streaming, aprovechable para desarrollar UIs de chat con voz (Whisper local) e imagenes sin depender de APIs externas.
- Experimentos academicos de fine-tuning de caracter en hardware de consumo: sirve como referencia reproducible de un QLoRA en 4 bits sobre un modelo de 14B ejecutado y entrenado en una GPU de 8 GB, con hiperparametros, tiempo de entrenamiento y loss publicados.
- Evaluacion de cuantizacion y rendimiento en CPU/GPU hibridas: los datos de reparto de memoria (39 % en VRAM y 61 % en RAM) y la velocidad de 3 a 7 tok/s en Q8_0 sirven como banco de pruebas para comparar Q8_0 frente a Q6_K en la misma familia.
- Aplicaciones de memoria conversacional a largo plazo: la etiqueta `记住：xxx` del front-end permite probar tecnicas de memoria explicita en chats de personaje sin construir un sistema RAG completo.
- Docencia sobre licencias y derechos de autor en modelos derivados: el caso documenta con claridad la diferencia entre la licencia Apache-2.0 del modelo base y las restricciones aplicables a los datos de entrenamiento, lo que lo convierte en un ejemplo util para discutir compliance en publicacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica metricas de entrenamiento (95 pasos, 44 min 35 s, train_loss 3,3504) y de inferencia (3 a 7 tok/s en Q8_0 con una RTX 3060 Ti de 8 GB), ademas de una pequena tabla de respuestas cualitativas de ejemplo.

## Requisitos de hardware

- VRAM para Q8_0 (14,62 GB de fichero): con una GPU de 8 GB se reparte aproximadamente un 39 % en VRAM y un 61 % en RAM del sistema, por lo que se necesita al menos 16 GB de RAM adicionales.
- GPU recomendadas: el autor ha probado con exito una RTX 3060 Ti de 8 GB. Para ejecucion completamente en VRAM, el peso Q8_0 exige GPUs de 16 GB o mas (por ejemplo, RTX 4080/4090, A100 o H100). Con la requantizacion a Q6_K (aprox. 11,29 GB) se reduce la presion de memoria y el autor estima cerca de 10 tok/s, aunque sigue por encima de 12 GB para caber totalmente en VRAM.
- Compatibilidad con GPU de consumo: si, en GPUs de 8 GB en modo hibrido GPU/CPU; con 12-16 GB se obtiene una carga mas equilibrada.
- Opciones de despliegue: Ollama 0.40+ (via `hf.co/...:Q8_0` o `ollama create -f Modelfile.hf`), llama.cpp/GGUF, y despliegue hibrido con descarga parcial de capas. No consta soporte empaquetado para vLLM o TGI.
- Latencia y throughput: aproximadamente 3 a 7 tok/s en una RTX 3060 Ti de 8 GB con Q8_0; cerca de 10 tok/s estimados con Q6_K segun el autor.
- Contexto: 8.192 tokens en la configuracion recomendada; 16.384 es posible con penalizacion de velocidad y de memoria.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la informacion proporcionada. A modo orientativo, la fila del modelo base sirve de referencia directa; los derivados de personaje equivalentes no tienen benchmarks publicados.

| Modelo | Parametros | Contexto | Fine-tuning | Licencia | Formato disponible |
|---|---|---|---|---|---|
| aisaka-mai-14b-qwen3-14b | No verificado (nombre indica 14B) | 8.192 (hasta 16.384) | QLoRA 4 bits sobre Qwen3-14B, 95 pasos | Other; base Apache-2.0; solo uso personal | GGUF Q8_0 |
| Qwen/Qwen3-14B (base) | 14B | No disponible en la informacion | Pre-entrenamiento y post-entrenamiento originales | Apache-2.0 | No especificado en la informacion; pesos de Hugging Face |
| Otros derivados de personaje de 14B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia: la licencia es `other` y no ampara los derechos derivados del material fuente. El autor prohibe expresamente el uso comercial y el uso para suplantar personas, fraude o falsificacion de identidad; el uso queda restringido a aprendizaje e investigacion personales.
- Riesgo legal: los pesos son una obra derivada de dialogos protegidos por derechos de autor de la serie *Seishun Buta Yarou*; el autor advierte de que eliminara el modelo a peticion de los titulares.
- Sesgo y estilo: el fine-tuning impone un tono mordaz y directo; no es adecuado como asistente general ni para atencion al cliente.
- Alucinacion: es un modelo generativo de 14B sin verificacion factual ni RAG; puede inventar detalles del personaje o de su propia ejecucion si el system prompt no esta activo.
- Idioma: unicamente chino (zh); no garantiza respuestas coherentes en castellano ni en otros idiomas.
- Contexto: 8.192 tokens por defecto; ampliar a 16.384 degrada la velocidad y el reparto de memoria en GPUs de 8 GB.
- Evaluacion: no hay benchmarks publicados (MMLU, HumanEval, GSM8K, etc.), por lo que no se puede comparar su calidad objetiva frente al base Qwen3-14B.
- Entrenamiento minimo: 95 pasos y train_loss de 3,3504 con un dataset no publicado sugieren sobreajuste al estilo del personaje y capacidad general reducida.
- Capacidades no documentadas: tool calling, agentes multi-paso y vision dependen de la interfaz (Whisper e imagenes se gestionan en el front-end), no de capacidades confirmadas del modelo.
- Soporte desactivado en GPU de 8 GB: al cargarse un 61 % en RAM, la velocidad de 3 a 7 tok/s puede ser insuficiente para aplicaciones interactivas con latencia estricta.
- Conectividad: la descarga con `hf.co` de Ollama falla con proxies TUN (`redirect target not allowed`), por lo que se requiere el script alternativo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qiaoyichen7/aisaka-mai-14b-qwen3-14b
- Repositorio de codigo, entrenamiento y front-end: https://github.com/qiaoyichen7/mai-sakurajima-14b-qwen3-14b
- Modelfile publicado: https://huggingface.co/qiaoyichen7/aisaka-mai-14b-qwen3-14b/raw/main/Modelfile.hf
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
