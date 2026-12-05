# rwtd5150/Ornith-1.5-35B-A3B-oQ8-mtp

## Resumen

Ornith-1.5-35B-A3B-oQ8-mtp es una cuantizacion de 8 bits del modelo Ornith-1.5-35B-A3B desarrollado por ornith-ai, publicada por el usuario rwtd5150. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token, disenado para tareas multimodales de imagen-texto-a-texto. La cuantizacion emplea el formato oQ (cuantizacion afin, 8 bits, tamano de grupo 64) y conserva y cuantiza la cabeza MTP (multi-token prediction), lo que habilita decodificacion especulativa de forma nativa.

El interes de esta publicacion reside en su orientacion a Apple Silicon: los pesos ocupan unos 36 GB y estan pensados para ejecutarse en maquinas con 64 GB de memoria unificada o mas, mediante el runtime oMLX v0.7 o superior. El autor reporta mediciones de throughput en un Mac Studio M3 Ultra, lo que la convierte en una referencia practica para desplegar un MoE multimodal de ~35B en hardware de consumo profesional de Apple.

La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial. No obstante, la informacion publicada es limitada: no se detallan los datos de entrenamiento del modelo original, la composicion del dataset ni resultados de benchmarks estandar, por lo que esta ficha se limita a los datos verificables disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con cabeza MTP |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (segun model card) |
| Longitud de contexto | Hasta 131072 tokens medidos en pruebas de throughput; limite maximo no disponible |
| Tipos de cuantizacion | oQ 8 bits, grupo 64, afin y uniforme; cabeza MTP cuantizada |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint oQ para oMLX) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo qwen3_5_moe con 35.951.822.704 parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un denso del mismo tamano. Incluye una cabeza de prediccion multi-token (MTP) que, al conservarse y cuantizarse en esta version, permite decodificacion especulativa sin configuracion adicional. El pipeline declarado es image-text-to-text, y la model card confirma que se conservan los componentes de vision, aceptando entrada de texto, imagen y video.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La unica innovacion documentada en esta publicacion es la cuantizacion oQ con preservacion de la cabeza MTP, orientada a inferencia eficiente en Apple Silicon mediante oMLX.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal: acepta texto, imagen y video como entrada.
- Razonamiento y generacion de codigo (capacidades inferidas del modelo base; sin benchmarks publicados).
- Decodificacion especulativa nativa gracias a la cabeza MTP cuantizada.
- Compatibilidad con endpoints OpenAI (tag endpoints_compatible), lo que permite integrarlo con clientes estandar.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: con ~36 GB de pesos, se puede servir en un Mac con 64 GB de memoria unificada mediante oMLX, gestionando conversaciones multi-turno con contexto de hasta 131072 tokens medidos.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o paginas escaneadas en un flujo local sin depender de la nube.
- Procesamiento de video para resumenes: la retencion de componentes de vision y la ventana de contexto larga permiten describir o resumir secuencias de video en entornos con memoria suficiente.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en tareas de razonamiento multi-paso, reduciendo la latencia por token en comparacion con decodificacion autoregresiva estandar.
- Servicio compatible con OpenAI para equipos de desarrollo: al exponer una API compatible, se puede conectar a herramientas existentes (IDE, chatbots, pipelines) sin reescribir integraciones.
- Evaluacion e investigacion de cuantizacion MoE: sirve como banco de pruebas para medir el impacto de la cuantizacion 8 bits con grupo 64 sobre un MoE multimodal en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta throughput medido en Mac Studio M3 Ultra (512 GB de memoria unificada), oMLX v0.7.3, MTP activado, valores por defecto del servidor, 256 tokens generados y media de 3 ejecuciones:

| Longitud de prompt (pp) | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|
| 1024 | 2331,1 | 131,5 |
| 4096 | 3085,8 | 154,3 |
| 32768 | 2290,5 | 157,5 |
| 131072 | 1107,8 | 102,2 |

El decode aumenta con el contexto hasta pp32768 y cae en pp131072; el prefill desciende aproximadamente un 52% mas alla de pp32768.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan aproximadamente 36 GB; se recomienda un minimo de 64 GB de memoria unificada y presupuestar mas para contextos largos.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (el autor midio en Mac Studio M3 Ultra con 512 GB). No se documenta soporte para GPU NVIDIA en esta publicacion.
- GPU de consumo: cabe en equipos Apple con 64 GB o mas; no se indica compatibilidad con GPUs de consumo tipo RTX 4090 en el formato oQ.
- Despliegue: requiere oMLX v0.7 o superior, ya que el checkpoint oQ con MTP necesita un runtime que lo soporte. Otros runtimes (llama.cpp, vLLM, TGI, Ollama) no estan confirmados para este formato.
- Latencia y throughput: segun la tabla anterior, decode de 131,5 a 157,5 tok/s y prefill de 1107,8 a 3085,8 tok/s en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-oQ8-mtp | 35,95B | ~3B | hasta 131072 medidos | MIT | Hugging Face (oQ, Apple Silicon) |
| Ornith-1.5-35B-A3B (base) | 35,95B | ~3B | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos de referencia en la informacion proporcionada para establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan validar la calidad del modelo frente a alternativas; el rendimiento cualitativo es desconocido.
- La cuantizacion a 8 bits con grupo 64 puede introducir degradacion respecto al modelo base, especialmente en tareas de precision (matematicas, codigo); no se documenta la magnitud de esta perdida.
- El formato oQ exige oMLX v0.7 o superior; no es portable a runtimes habituales como llama.cpp o vLLM sin conversion.
- El modelo esta orientado a Apple Silicon; no se documenta soporte para aceleradores NVIDIA u otros.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada, aunque son inherentes a los modelos de lenguaje.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- La licencia MIT permite uso comercial, pero se recomienda revisar el repositorio del modelo base para condiciones adicionales.
- El contexto maximo real no esta confirmado; las mediciones llegan a 131072 tokens pero no se especifica el limite de entrenamiento.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/rwtd5150/Ornith-1.5-35B-A3B-oQ8-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
