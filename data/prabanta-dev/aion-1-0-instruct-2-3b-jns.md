# prabanta-dev/Aion-1.0-Instruct-2.3B-JNS

## Resumen

Aion-1.0-Instruct-2.3B-JNS es una conversion de los pesos de `microsoft/Aion-1.0-Instruct-2.3B` (2.300 millones de parametros, version instruct) al formato JNS, propio del motor de inferencia en C Janas-LLM desarrollado por prabanta-dev. El modelo original procede de Microsoft y ha sido cuantizado previamente a GGUF Q4_K_M por Xylolabs con matriz de importancia; esta ficha no reentrena ni poda nada, solo reescribe ese GGUF en el orden que espera Janas-LLM y conserva los metadatos.

El problema que resuelve es ejecutar el modelo en CPU, GPU y NPU de equipos convencionales mediante un unico motor ligero en C, sin depender del stack de Python. La relevancia tecnica esta en la verificacion de fidelidad numerica: el autor comprueba que el token mas probable coincide con el de llama.cpp en 293 de 300 posiciones en una conversacion corta, en 2.601 de 2.787 en una conversacion mas larga que la ventana del modelo y en 251 de 256 en ejecucion por bloques de 64, tanto en CPU como en GPU (Intel Core Ultra 9 185H).

La ficha describe un artefacto de distribucion muy joven (creado el 31 de diciembre de 2026, 0 descargas y 0 likes), con un unico fichero cuantizado de 1,57 GB, sin datos publicados de idiomas ni de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con 28 capas; 20 de las 28 capas atienden solo las ultimas 2.048 posiciones (atencion efectiva de 2.048 tokens en esas capas) |
| Parametros totales | 2.300 millones (2.3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens efectivos en 20 de las 28 capas (ventana declarada del modelo); el autor prueba conversaciones de 2.787 tokens, mas largas que la ventana |
| Tipos de cuantizacion | Q4_K_M (GGUF con matriz de importancia), reescrito en formato JNS |
| Idiomas soportados | no disponible |
| Licencia | MIT (texto de Microsoft sin cambios, mas NOTICE de Xylolabs) |
| Formato de pesos | JNS (solo lectura por Janas-LLM); origen GGUF (`Aion-1.0-Instruct-2.3B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 28 capas y 2.300 millones de parametros. El dato arquitectonico destacado es que 20 de las 28 capas tienen una ventana de atencion limitada a las ultimas 2.048 posiciones, lo que mantiene el coste de atencion acotado aunque la secuencia crezca; el autor comprueba que en conversaciones de 2.787 tokens la coincidencia de tokens con llama.cpp no empeora despues de la posicion 2.048.

No se dispone de informacion sobre los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones de entrenamiento. La unica informacion de proceso disponible es de la conversion: el fichero JNS se obtiene con `gguf2jns` a partir del GGUF Q4_K_M cuantizado por Xylolabs, sin reentrenamiento ni poda, y se conservan los metadatos del GGUF original. El tokenizador reproduce los tokens de llama.cpp en 221 de 221 casos sobre una conversacion y un texto con nueve alfabetos, emoji y rachas de espacios; la plantilla de chat se renderiza como Jinja2 en 36 de 36 conversaciones y las llamadas a herramientas se emiten como JSON entre marcas propias del modelo.

## Capacidades

- Generacion de texto en modo instruct, con plantilla de chat propia renderizada de forma compatible con Jinja2.
- Llamada a herramientas: soporte de tool calling mediante llamadas JSON entre marcas propias del modelo.
- Conversaciones multi-turno; el autor valida coherencia de logits en conversaciones de 300 y 2.787 tokens, aunque la ventana efectiva es de 2.048 tokens en 20 de 28 capas.
- Inferencia en CPU, GPU y NPU mediante Janas-LLM, con modo por bloques de 64 tokens y ejecucion completa de la pasada.
- Capacidades multilingues: no disponibles; el tokenizador se prueba con un texto de nueve alfabetos y emoji, pero no hay lista de idiomas soportados.
- Modo de razonamiento, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en equipos de sobremesa sin GPU dedicada: con 2.300 millones de parametros en Q4_K_M (1,57 GB) el modelo cabe en CPU y el autor demuestra ejecucion viable en un Intel Core Ultra 9 185H, lo que permite despliegue en portatiles convencionales.
- Automatizacion con herramientas: el soporte de tool calling como JSON entre marcas permite integrar el modelo en scripts de automatizacion que consulten APIs internas, siempre que el cliente interprete esas marcas.
- Procesamiento de conversaciones largas de hasta 2.048 tokens efectivos: util para resumenes de hilos, extraccion de datos de documentos cortos o clasificacion de incidencias en JNS/Janas-LLM.
- Evaluacion de motores de inferencia: por su verificacion byte a byte de logits frente a llama.cpp, sirve como caso de prueba de paridad numerica en CPU, GPU y NPU para desarrolladores de motores en C.
- Aplicaciones de privacidad estricta: un motor C sin dependencias de Python que lee un fichero de 1,57 GB facilita despliegues air-gapped y auditoria de cadena de custodia (SHA-256 publicado).
- Prototipado academico e investigacion: licencia MIT y fichero unico simplifican la reproducibilidad de experimentos de cuantizacion y de comparacion CPU/GPU/NPU en trabajos sobre eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Solo hay metricas de paridad numerica con llama.cpp:

| Prueba | Dispositivo | Coincidencia del token mas probable |
|---|---|---|
| Conversacion de 300 tokens en formato propio | CPU, token a token | 293 de 300 |
| Conversacion de 2.787 tokens (mas que la ventana) | CPU, token a token | 2.601 de 2.787 |
| Bloques de 64 | CPU | 251 de 256 |
| Bloques de 64 | Productos GPU | 251 de 256 |
| Pasada completa | GPU | logits identicos byte a byte a los de CPU |
| Capas completas en FP16, bloques de 64 | NPU | 245 de 256 |
| Bloques de 64 | GPU y NPU conjuntamente | 245 de 256 |
| Tokenizador (conversacion y texto multiescrito) | CPU | 221 de 221 |

Perplejidad de llama.cpp para la respuesta en la conversacion corta: 2,18. La prueba se hizo el 31 de diciembre de 2026 con `llm_eval` frente a los logits de llama.cpp (commit 4ce0974e7) sobre el mismo fichero GGUF. El autor indica que no ha medido velocidad para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: 1,57 GB para el fichero Q4_K_M; la ejecucion es posible integramente en CPU, por lo que la memoria principal requerida ronda ese tamano mas los buffers de contexto.
- GPU recomendadas: no hay listado especifico; el autor prueba en la GPU Arc integrada de un Intel Core Ultra 9 185H. Por tamano, cabria en cualquier GPU consumer con 4 GB o mas de VRAM, aunque no se han publicado mediciones.
- Cabe en GPU consumer: si, por tamano de pesos, sin cifras de rendimiento que lo confirmen.
- Opciones de despliegue: Janas-LLM (motor en C de prabanta-dev/janas, rama `develop` obligatoria porque las versiones 0.2.8 y anteriores no leen la arquitectura `aion`); el GGUF de origen puede usarse con llama.cpp. vLLM, Ollama o TGI no estan mencionados en la informacion.
- Latencia y throughput: no disponibles; el autor senala explicitamente que no se midio velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| prabanta-dev/Aion-1.0-Instruct-2.3B-JNS | 2.3B | 2.048 tokens efectivos en 20 de 28 capas | JNS (solo Janas-LLM) | MIT |
| microsoft/Aion-1.0-Instruct-2.3B | 2.3B | no disponible | pesos originales de Microsoft | MIT |
| Xylolabs/Aion-1.0-Instruct-2.3B-GGUF | 2.3B | no disponible | GGUF Q4_K_M con matriz de importancia | MIT |

No se han proporcionado datos de rendimiento para ninguno de los tres, por lo que la comparativa se limita a formato, licencia y compatibilidad. No hay modelos de otra familia mencionados en la informacion disponible.

## Limitaciones y advertencias

- Compatibilidad: el fichero solo lo lee Janas-LLM, y unicamente desde la version posterior a 0.2 que soporta la arquitectura `aion`; es incompatible con Janas y Brebus en su release del 28 de diciembre de 2026 y anteriores, y exige compilar la rama `develop`.
- Ventana de contexto limitada: 20 de 28 capas solo ven las ultimas 2.048 posiciones; no hay informacion sobre el comportamiento mas alla de ese limite.
- Idiomas: no se especifica el soporte multilingue del modelo original; el tokenizador funciona con varios alfabetos, pero no garantiza calidad por idioma.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas de benchmarks, seguridad o sesgo; al ser una cuantizacion Q4_K_M cabe esperar degradacion respecto a los pesos originales de Microsoft, aunque no se cuantifica.
- Licencia: MIT para los ficheros; el motor Janas es GPL-3.0-or-later, licencia que el autor indica que no se aplica a los pesos. Hay que conservar los avisos de Microsoft y de Xylolabs.
- Repositorio sin traccion: 0 descargas y 0 likes, creado el mismo dia de la actualizacion; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Advertencia de calidad: la model card no documenta datos de entrenamiento, evaluaciones ni caracteristicas del modelo original, y el autor manifiesta no haber medido velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabanta-dev/Aion-1.0-Instruct-2.3B-JNS
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- GGUF de origen: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Motor Janas (rama develop): https://github.com/prabanta-dev/janas/tree/develop
- Repositorio Janas: https://github.com/prabanta-dev/janas
