# nvikou/Llama-Nova-1B-Chat-GGUF

## Resumen

Llama-Nova-1B-Chat-GGUF es la conversion a formato GGUF del modelo Llama-Nova-1B-Chat, un modelo de lenguaje de aproximadamente 969 millones de parametros entrenado desde cero por el autor Anindya (repositorio Rover1218/nova-1b). El presente repositorio, publicado por el usuario nvikou, no entrena el modelo: se limita a cuantizarlo y empaquetarlo para su ejecucion local con llama.cpp y wllama.

La relevancia de esta version radica en la reduccion de tamano: pasa de 1,94 GB en F16 a 0,60 GB en cuantizacion Q4_K_M, un factor de compresion de aproximadamente 3x, lo que permite ejecutar el modelo en CPU, en el navegador mediante WebAssembly y en telefonos moviles con aplicaciones como PocketPal AI o SmolChat, sin GPU ni servidor.

Se trata de un proyecto de aprendizaje con alcance limitado: conversacion en ingles, funciones cortas de Python y un contexto de trabajo reducido, con calidad factual y matematica debil. Los propios autores advierten de que las respuestas deben verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no disponible el detalle de capas y dimensiones) |
| Parametros totales | 968.968.192 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (este repositorio); la model card menciona ademas Q8_0 y Q5_K_M en la comparativa de resultados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Llama-Nova-1B-Chat es un transformer de aproximadamente 1.000 millones de parametros (968.968.192 exactos segun los metadatos del Hub), entrenado desde cero por Anindya con un coste declarado de 0 dolares. La model card indica que parte de los datos de entrenamiento conversacional se generaron con Llama 3.1, por lo que el modelo lleva la marca "Built with Llama". No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset, la longitud de contexto nativa ni si se aplicaron tecnicas como RLHF o DPO.

La innovacion de esta publicacion no esta en la arquitectura, sino en la cuantizacion: nvikou convierte el modelo base a GGUF con cuantizacion Q4_K_M y publica el archivo `nova-1b-chat-q4_k_m.gguf`, compatible con llama.cpp, wllama (ejecucion en navegador) y aplicaciones moviles de inferencia local. El autor declara que la cuantizacion no se tradujo en una perdida apreciable en la prueba realizada, si bien reconoce que la muestra es pequena y no se han ejecutado benchmarks estandar sobre este archivo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Escritura de funciones cortas de Python, area en la que el autor indica que el modelo rinde mejor.
- Ejecucion totalmente local y offline una vez descargado el archivo GGUF.
- Despliegue en CPU sin GPU, en el navegador via wllama y en telefonos moviles via PocketPal AI (iOS y Android) o SmolChat (Android).
- Compatibilidad con endpoints en formato OpenAI (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Asistente conversacional offline en el portatil: el archivo Q4_K_M de 0,60 GB se carga con `llama-cli -hf nvikou/Llama-Nova-1B-Chat-GGUF` y funciona sin conexion ni GPU, adecuado para pruebas de concepto y prototipos de chat.
- Generacion de funciones cortas de Python: el autor senala que es el punto fuerte del modelo, por lo que encaja como ayuda puntual para escribir utilidades pequenas, siempre con revision humana del codigo.
- Aplicacion web con IA integrada en el navegador: mediante wllama y `loadModelFromHF`, el modelo se ejecuta en el cliente sin backend, util para demos, entornos con requisitos de privacidad o paginas donde la peticion no debe salir del dispositivo.
- Aplicacion movil privada: descargando el GGUF en PocketPal AI o SmolChat y activando el modo avion, se obtiene un chat que mantiene las preguntas en el dispositivo, apropiado para uso personal con datos sensibles.
- Educacion y aprendizaje sobre cuantizacion: el repositorio sirve como ejemplo practico de como convertir un modelo de 1B a GGUF y comparar tamanos (1,94 GB F16 frente a 0,60 GB Q4_K_M) en una maquina sin GPU.
- Evaluacion de infraestructura de IA embebida: permite medir latencia, consumo de memoria y comportamiento en CPU o movil antes de comprometerse con modelos mas grandes, gracias a su tamano reducido y a la ausencia de dependencias de servidor.

## Benchmarks y rendimiento

La model card solo publica una prueba propia: 30 sumas y restas de dos cifras, con las mismas preguntas para cada version, ejecutadas en una CPU gratuita de Colab.

| Version | Tamano | Aciertos |
|---|---|---|
| Original (F16) | 1,94 GB | 18 de 30 |
| Q8_0 | 1,03 GB | 20 de 30 |
| Q5_K_M | 0,69 GB | 16 de 30 |
| Q4_K_M (este archivo) | 0,60 GB | 19 de 30 |

El propio autor advierte de que las diferencias estan dentro del margen aleatorio y de que HumanEval, MBPP y GSM8K no se han ejecutado sobre este archivo. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se requiere GPU; el archivo Q4_K_M ocupa 0,60 GB en disco y puede cargarse integramente en memoria RAM de CPU.
- GPU recomendadas: ninguna; la model card indica explicitamente que no se necesita tarjeta grafica.
- Cabe en GPU de consumo: si, pero es innecesario; cualquier GPU consumer podria ejecutarlo, aunque el caso de uso declarado es CPU, navegador y movil.
- Opciones de despliegue: llama.cpp (`llama-cli -hf nvikou/Llama-Nova-1B-Chat-GGUF`), wllama en navegador (`loadModelFromHF` con el archivo `nova-1b-chat-q4_k_m.gguf`), PocketPal AI (iOS/Android) y SmolChat (Android).
- Latencia y throughput: no disponibles. La unica referencia es que la prueba de 30 operaciones aritmeticas se ejecuto en una CPU gratuita de Colab, sin cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Nova-1B-Chat-GGUF (Q4_K_M) | 968.968.192 | No disponible | 19/30 en la prueba aritmetica propia; sin benchmarks estandar | Apache 2.0 | GGUF en Hugging Face |
| Llama-Nova-1B-Chat (F16) | 968.968.192 | No disponible | 18/30 en la misma prueba | Apache 2.0 | Modelo base en Hugging Face |
| Alternativas de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se proporcionan en la informacion datos sobre modelos comparables de la misma categoria, por lo que la comparativa se limita al modelo base y a sus variantes de cuantizacion.

## Limitaciones y advertencias

- Calidad factual y matematica debil: el autor indica que el modelo se equivoca con frecuencia en datos y calculos, y recomienda verificar las respuestas.
- Solo ingles: el unico idioma declarado es en; no hay soporte multilingue documentado.
- Longitud de contexto no disponible: limita el uso en conversaciones largas o documentos extensos.
- Proyecto de aprendizaje: no es un modelo de produccion; su entrenamiento desde cero con coste cero implica capacidades muy acotadas.
- Riesgo de alucinacion alto por el tamano reducido (1B) y la ausencia de benchmarks de fiabilidad.
- Evaluacion insuficiente: sin resultados en HumanEval, MBPP ni GSM8K para este archivo GGUF.
- Marca "Built with Llama": parte de los datos de chat se generaron con Llama 3.1, por lo que conviene revisar las condiciones de uso de Llama que hereda el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones de Llama señaladas arriba deben considerarse antes de desplegarlo.
- Sin garantias de rendimiento: no hay datos de latencia, throughput ni consumo de memoria publicados.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/nvikou/Llama-Nova-1B-Chat-GGUF
- Modelo base: https://huggingface.co/Anindya121/Llama-Nova-1B-Chat
- Codigo y historia del proyecto Nova: https://github.com/Rover1218/nova-1b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- wllama: https://github.com/ngxson/wllama
