# prabanta-dev/Spark-X2.6-4B-JNS

## Resumen
Spark-X2.6-4B-JNS es un modelo de generacion de texto de 4B parametros convertido al formato JNS, propietario del motor de inferencia Janas-LLM (escrito en C). Lo desarrolla el usuario de Hugging Face prabanta-dev a partir del modelo base XHToken/Spark-X2.6-4B, concretamente reescribiendo el GGUF Q4_K_M publicado por XHToken (`Spark-X2.6-4B-Q4_K_M.gguf`). El objetivo es ofrecer los mismos pesos cuantizados en un formato legible por Janas-LLM para inferencia local en CPU, GPU (Arc) y NPU de Intel, orientado a equipos de sobremesa sin dependencias de Python.

La relevancia practica es acotada: los ficheros solo los lee Janas-LLM, y la arquitectura (`spark2_5`) no es compatible con las versiones estables de Janas y Brebus publicadas hasta el 2026-12-28; requiere una compilacion de la rama `develop`. El repositorio (3,5 GB) contiene un unico fichero `spark-x2.6-4b-q4km.jns` y no se ha publicado informacion sobre entrenamiento, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `spark2_5` (detalles internos no disponibles) |
| Parametros totales | 4B (segun nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 posiciones (ventana del modelo) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen), convertido a JNS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato de Janas-LLM; no compatible con llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura identificada en la model card es `spark2_5`, leida por Janas-LLM a partir de la version siguiente del motor (no en la version estable del 2026-12-28). No se publican detalles sobre tipo de atencion, capas, cabezas, tokenizador ni si es Transformer convencional o hibrido. El modelo presume de soporte de modo de razonamiento activable y desactivable, y de tool calling en la notacion propia del modelo, gestionado a traves de su chat template.

No hubo reentrenamiento ni poda: el fichero JNS es el GGUF Q4_K_M de XHToken reescrito por la herramienta `gguf2jns` en el orden que lee Janas-LLM, con los metadatos del GGUF trasladados. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. Tampoco se informa de tecnicas como decodificacion especulativa ni de optimizaciones de atencion.

## Capacidades
- Generacion de texto autoregresiva en modo conversacional con chat template propio.
- Modo de razonamiento (`thinking`) activable y desactivable.
- Llamadas a herramientas (tool calling) en la notacion propia del modelo.
- Ejecucion en CPU, GPU (Arc de Intel) y NPU (AI Boost) via Janas-LLM.
- Consistencia verificada frente a llama.cpp: mismo token mas probable en 299 de 300 posiciones en un contexto de 300 tokens (token a token en CPU) y 256 de 256 en bloques de 64 tokens (CPU y GPU); 255 de 256 con NPU (33 de 36 capas en FP16) y con GPU+NPU.
- Tokenizer compatible con llama.cpp en la conversacion y en un texto de nueve escrituras, emoji y espacios repetidos (258 de 258 tokens).
- Soporte multilingue: no disponible.
- Vision o audio: no disponible.

## Casos de uso
- Inferencia local en portatiles Intel Core Ultra: ejecutar el modelo en CPU, GPU Arc y NPU AI Boost sin dependencias de Python, pensado para escenarios de prototipado en equipos de sobremesa con Janas-LLM.
- Aplicaciones de escritorio con razonamiento paso a paso: activar y desactivar el modo thinking segun el tipo de consulta, con un limite efectivo de 512 tokens de contexto.
- Asistentes con tool calling en local: el modelo genera llamadas en su notacion propia que el entorno del usuario puede interpretar sin salir del equipo.
- Evaluacion y reproducibilidad: comparar logits y tokens frente a llama.cpp sobre el mismo GGUF (Q4_K_M), util para validar conversiones JNS.
- Despliegue en entornos sin GPU dedicada: al ser una cuantizacion Q4_K_M de aproximadamente 3,5 GB, cabe en memoria de un portatil convencional y funciona solo con CPU.
- Investigacion de formatos de inferencia: caso de referencia para estudiar el rendimiento y comportamiento de JNS frente a GGUF en el mismo modelo.
- Chat conversacional corto: interacciones acotadas a 512 posiciones, adecuadas para tareas puntuales (resumen de parrafos, clasificacion, respuestas breves).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta coincidencia de logits y tokens frente a llama.cpp, sin cifras de velocidad ni de calidad:

| Prueba | Resultado |
|---|---|
| Contexto de 300 tokens, CPU token a token | 299 de 300 posiciones coinciden |
| Bloques de 64 tokens, CPU | 256 de 256 |
| Bloques de 64 tokens, GPU (Arc) | 256 de 256 |
| Pasada completa en GPU | Logits identicos byte a byte a los de CPU |
| Bloques de 64 tokens, NPU (33 de 36 capas FP16) | 255 de 256 |
| Bloques de 64 tokens, GPU+NPU | 255 de 256 |
| Contexto de 1.524 tokens (mas alla de la ventana de 512) | 1.476 posiciones coinciden |
| Tokenizador (conversacion + texto de nueve escrituras, emoji y espacios) | 258 de 258 |
| Chat template (via interprete Jinja2 de Janas) | 36 de 36 conversaciones |

## Requisitos de hardware
- VRAM/RAM estimada: alrededor de 3,5 GB por los pesos Q4_K_M en JNS; con overhead de inferencia, ~4-5 GB de memoria libre es un minimo practico.
- GPU recomendadas: la model card cita GPU Arc de Intel (en un Core Ultra 9 185H); no se menciona soporte verificado en NVIDIA/AMD.
- NPU: AI Boost de Intel, con capacidad para 33 de las 36 capas en FP16 (las tres restantes en CPU).
- Cabe en hardware consumer: si, en portatiles Intel Core Ultra con CPU, iGPU Arc y NPU.
- Motores de despliegue: solo Janas-LLM (rama `develop`); no es compatible con llama.cpp, vLLM, Ollama ni TGI en este formato, aunque el GGUF de origen si lo es con llama.cpp.
- Latencia y throughput: no medidos («no speed figures were measured for this model yet»).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| prabanta-dev/Spark-X2.6-4B-JNS | 4B | 512 | JNS | Apache 2.0 | Solo Janas-LLM; requiere rama develop |
| XHToken/Spark-X2.6-4B | 4B | 512 (segun ventana del modelo) | safetensors/GGUF | Apache 2.0 | Modelo base original |
| XHToken/Spark-X2.6-4B-GGUF | 4B | 512 | GGUF | Apache 2.0 | Cuantizacion Q4_K_M, usable en llama.cpp |

Otros modelos comparables de 4B (por ejemplo Llama 3.2 3B, Qwen2.5-3B o Phi-3.5-mini): no disponibles como comparativa dentro de la informacion proporcionada.

## Limitaciones y advertencias
- Compatibilidad: no funciona con las versiones estables de Janas y Brebus hasta el 2026-12-28; requiere compilar la rama `develop`.
- Formato propietario: los ficheros solo los lee Janas-LLM. No cargan en llama.cpp, Ollama, vLLM ni TGI.
- Contexto corto: ventana de 512 posiciones; conversaciones mas largas degradan la fidelidad respecto a llama.cpp (a 1.524 tokens, 1.476 coincidencias frente a 300 de 300 en 300 tokens).
- Idiomas y sesgos: no disponibles; no hay informacion sobre sesgos, alucinaciones o idiomas.
- Benchmarks: no hay datos de calidad; solo se verifica consistencia numerica frente a llama.cpp.
- Rendimiento no medido: no hay cifras de latencia, throughput ni consumo de memoria en produccion.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el motor Janas-LLM se distribuye bajo GPL-3.0-or-later (la licencia del motor no afecta a los pesos).
- Trazabilidad: modelo con 0 descargas y 0 likes; conversion verificada solo en una maquina concreta (Core Ultra 9 185H) y con la revision `0a9d1b45` del GGUF.

## Enlaces
- Hugging Face (modelo JNS): https://huggingface.co/prabanta-dev/Spark-X2.6-4B-JNS
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- GGUF de origen: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Repositorio del motor Janas (rama develop): https://github.com/prabanta-dev/janas/tree/develop
- Repositorio principal de Janas: https://github.com/prabanta-dev/janas
