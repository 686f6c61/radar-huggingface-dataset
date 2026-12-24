# OddBitLab/type

## Resumen

Type es un modelo pequeno de correccion ortografica y de tecleo para teclados moviles en ingles y frances, desarrollado por The OddBit Lab y disenado para funcionar en el dispositivo (on-device), sin conexion. Su tarea no es generar texto, sino puntuar una lista corta de hasta 12 palabras candidatas para decidir si conviene sustituir una palabra ya escrita por otra. Se integra en el teclado Hox, que se encarga de proponer los candidatos y de aplicar reglas de seguridad.

El modelo tiene 40,7 millones de parametros, se distribuye en formato ONNX de 8 bits (opset 17) y ocupa aproximadamente 50 MB en total entre los dos componentes (`encoder_step_int8.onnx` y `decision_head_int8.onnx`) mas el tokenizador. Es una primera version, por lo que el propio autor advierte de que cabe esperar errores.

Su relevancia radica en que apunta a un caso de uso infravalorado: la correccion local con estado a nivel de palabra en dispositivos con recursos limitados. En pruebas simuladas mejora la tasa de palabras mal escritas que se corrigen correctamente del 75,9 % al 82,6 % en ingles y del 65,2 % al 77,9 % en frances frente al teclado sin el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder con estado (procesa token a token y mantiene estado entre palabras) mas cabeza de decision que puntua candidatos; no disponible el detalle de capas ni dimensiones |
| Parametros totales | 40,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; opera con la palabra escrita, las palabras anteriores y la siguiente |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, int8) y tokenizador en TSV |
| Vocabulario | 16.000 piezas, SentencePiece unigram |
| Tamano de artefactos | encoder_step_int8.onnx 34,5 MB; decision_head_int8.onnx 15,1 MB; tokenizer.tsv 0,5 MB |
| Tamano total del repositorio | 0,0 GB en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo se divide en dos piezas ONNX de 8 bits. `encoder_step_int8.onnx` lee el texto token a token y conserva su estado de una palabra a otra, de modo que la puntuacion de un candidato depende del contexto previo y de la palabra siguiente. `decision_head_int8.onnx` asigna una puntuacion a cada uno de hasta 12 candidatos, donde el primero es siempre la palabra tal como se tecleo. El vocabulario usa SentencePiece unigram con 16.000 piezas almacenadas en `tokenizer.tsv` con lineas de la forma `score, kind, piece`.

El entrenamiento se hizo desde cero por The OddBit Lab sin utilizar mensajes ni grabaciones de usuarios de Hox. Las fuentes de texto incluyen FineWeb, FineWeb-2, Tatoeba, OpenAssistant Conversations 2, everyday-conversations-llama3.1-2k (generado con Llama 3.1), transcripciones de Common Voice, VoxPopuli, Multilingual LibriSpeech, YODAS, AMI y People's Speech, ademas de frases sinteticas generadas con modelos Mistral y DeepSeek. Los errores de tecleo se simulan, no se recopilan de usuarios reales. El modelo no es de chat y no genera texto libre: la propuesta de candidatos recae en el teclado y el modelo solo puntua y ordena.

## Capacidades

- Puntuacion y seleccion de palabra corregida entre hasta 12 candidatos propuestos por el teclado.
- Uso de contexto local: palabra tecleada, palabras anteriores y palabra siguiente.
- Correccion condicionada a reglas de seguridad externas (Hox solo cambia si el mejor candidato supera a la palabra tecleada por un margen claro).
- Funcionamiento offline y en el dispositivo mediante ONNX int8.
- Soporte de dos idiomas: ingles y frances.
- No genera texto, no mantiene conversaciones y no dispone de tool calling ni vision.
- No es un modelo de razonamiento ni dispone de modo de pensamiento.

## Casos de uso

- Autocorreccion en teclados moviles offline: integrar los dos ONNX en un IME que proponga candidatos y use la cabeza de decision para reordenarlos, reduciendo la tasa de palabras mal escritas sin depender de la red.
- Teclados de mensajeria privada: al ejecutarse en el dispositivo con 50 MB de artefactos, no requiere enviar el texto del usuario a un servidor, lo que encaja en aplicaciones de mensajeria con requisitos de privacidad estrictos.
- Aplicaciones de notas y formularios en el propio dispositivo: corregir campos de texto, comentarios o entradas cortas en apps que ya manejan un vocabulario controlado de candidatos.
- Teclados accesibles o para usuarios con dislexia o temblor: ofrecer correccion automatica inmediata tras escribir la palabra siguiente, siempre condicionada a un margen de seguridad que evite cambios no deseados.
- Investigacion en correccion ortografica ligera: usar el par encoder-cabeza y el conjunto de simulacion de errores (3.000 mensajes fuera de entrenamiento) como linea base para comparar con modelos de correccion mas grandes.
- Sistemas empotrados y entornos con memoria muy limitada: el tamano int8 (34,5 MB + 15,1 MB) permite ejecutarlo en telefonos de gama media y dispositivos con aceleradores de inferencia modestos que no pueden albergar un LLM.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre 3.000 mensajes simulados con errores de tecleo, fuera de entrenamiento y con los candidatos y reglas de seguridad de Hox. El autor indica que el conjunto se uso para elegir entre versiones del modelo, por lo que un test nuevo podria dar valores ligeramente inferiores.

| Metrica | Teclado solo | Con Type |
|---|---|---|
| Palabras mal escritas corregidas correctamente (ingles) | 75,9 % | 82,6 % |
| Palabras mal escritas corregidas correctamente (frances) | 65,2 % | 77,9 % |
| Palabras correctas cambiadas por error, sobre ~16.000 (ingles) | 35 | 36 |
| Palabras correctas cambiadas por error, sobre ~16.000 (frances) | 56 | 62 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco se han medido resultados con usuarios reales en telefonos reales; todos los datos son simulados en ordenador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 50 MB para los pesos int8 mas el estado y el vocabulario; apenas 0,05 GB.
- GPU recomendadas: no necesita GPU dedicada; puede ejecutarse en CPU, DSP o NPU de moviles. Cualquier A100, H100 o RTX 4090 lo ejecutaria con holgura, pero no es su objetivo.
- Cabe en cualquier GPU de consumo e incluso en telefonos de gama baja, dado el formato ONNX int8 y el reducido tamano.
- Opciones de despliegue: ONNX Runtime (CPU, Android/iOS, EP de movil); el formato ONNX no es compatible directamente con llama.cpp, Ollama, vLLM o TGI, que se orientan a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Type (OddBitLab) | 40,7 M | Contexto local por palabras | Correccion de tecleo en dispositivo | Apache 2.0 | ONNX int8 en Hugging Face |
| Modelos de correccion de Gboard/Google | No disponible | No disponible | Correccion on-device propietaria | Propietaria | No publica |
| Correccion con LLM (p. ej. modelos pequenos tipo 1-3 B) | 1-3 000 M | 4k-32k tokens | Generacion de texto corregido | Variables | Requiere mas recursos y red |
| SymSpell / correctores de diccionario | Reglas, sin parametros | N/A | Distancia ortografica | Variables | Librerias locales |

No se dispone de comparativas detalladas con alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Primera version: el autor advierte explicitamente de que cabe esperar errores.
- No es un modelo de chat ni genera texto; no debe usarse para tareas generativas.
- Solo ingles y frances; no hay soporte para espanol ni otros idiomas.
- Los resultados provenen de 3.000 mensajes simulados y con candidatos de Hox; el rendimiento real con usuarios y dispositivos no esta medido.
- Riesgo de cambios erroneos: en frances, con Type se incrementaron las palabras correctas modificadas por error de 56 a 62 sobre unas 16.000, y en ingles de 35 a 36.
- Requiere integrarse con un teclado que proponga los candidatos y aplique reglas de seguridad; por si solo no decide cuando cambiar.
- Licencia Apache 2.0 permite uso comercial, siempre que se cumplan las obligaciones de atribucion y los avisos de NOTICE y LICENSE.
- Sesgos: no disponibles; el entrenamiento usa datos web y sinteticos, con posible sesgo hacia vocabulario y contenidos de esos conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/OddBitLab/type
- Web de Hox (OddBitLab): https://oddbitlab.com
- Contacto: hello@oddbitlab.com
