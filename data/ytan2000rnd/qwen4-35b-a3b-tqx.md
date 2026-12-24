# YTan2000RnD/Qwen4-35B-A3B-TQX

## Resumen

YTan2000RnD/Qwen4-35B-A3B-TQX es una cuantizacion de tipo "TQX_M" del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario YTan2000RnD en formato GGUF y orientada a ejecutarse en tarjetas graficas de 16 GB de VRAM mediante el motor tqLLM (TurboQuant). El paquete pesa 15,88 GiB en tarjeta (sin contar la cabeza MTP ni la tabla n-gram) con una media de 3,89 bits por peso, lo que permite cargar en una GPU de consumo un modelo cuyo repositorio completo ocupa 39,3 GB.

El modelo mantiene los pesos completos de 56.376.690.560 parametros del checkpoint base (segun los metadatos del Hub) y anade la cabeza MTP de Qwen (version 1207) para decodificacion especulativa, a cambio de renunciar a la vision. Frente al BF16 original, el autor mide una fidelidad del 95,00 % (KL 0,0513) sobre 70 textos publicos de QuantMark, con un protocolo propio que no es una entrada oficial del tablero.

Es relevante ahora porque ilustra una tendencia de 2026: cuantizaciones agresivas por debajo de 4 bits combinadas con entrenamiento breve de recuperacion contra las salidas del original y con tablas n-gram en memoria de sistema (Q8_0), que desplazan la capacidad del modelo a hardware domestico. Su principal caveat es la dependencia de un runtime propietario: los tipos de tensor no son legibles por llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, con cabeza MTP integrada (version 1207 de Qwen) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre comercial del checkpoint base es 35B-A3B) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (valor de ejemplo en el comando `tqserve --context 65536`) |
| Tipos de cuantizacion | TQX_M (TurboQuant), media de 3,89 bits por peso; tabla n-gram en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos partes (`Qwen4-35B-A3B-TQX_M-00001-of-00002.gguf` y `-00002-of-00002`), con tipos de tensor propios de tqLLM |

## Arquitectura y entrenamiento

Se trata de un checkpoint base con arquitectura MoE, cuantizado con TurboQuant a un esquema de precision mixta con media de 3,89 bits por peso. El proceso no es solo redondeo: tras la cuantizacion, partes del modelo recibieron un entrenamiento corto contra las propias salidas del modelo original, manteniendo fijos los codigos cuantizados de los expertos. El autor indica que no se uso texto de QuantMark ni para el entrenamiento ni para la calibracion.

La segunda parte del repositorio (21,76 GB) contiene la tabla n-gram en Q8_0, heredada sin cambios de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (Apache 2.0); esa tabla reside en memoria de sistema, no en la GPU. Se incluye la cabeza MTP para decodificacion especulativa (`--mtp`). No se ha incluido vision: el modelo es exclusivamente de texto. No se han publicado detalles sobre corpus de entrenamiento del base, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en multiples turnos (tag `conversational`).
- Razonamiento con modo "thinking" desactivable: el autor desactiva el razonamiento (`thinking off`) en sus pruebas de velocidad, lo que implica soporte de etiquetas think.
- Generacion de codigo y resolucion de problemas matematicos (tareas medidas por el autor: Code, Math, Story, JSON corto y resumen).
- Resumen y procesamiento de entradas largas: prueba sobre un texto de 5.112 tokens leida a 2.511-2.550 tok/s.
- Salidas estructuradas de tipo JSON corto (198-199 tok/s en la medicion del autor).
- Decodificacion especulativa mediante la cabeza MTP integrada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Vision: no incluida.
- Tool calling, function calling, agentes y capacidades multilingues: no disponibles como datos confirmados en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local en estaciones de trabajo con GPU de 16 GB: el modelo genera codigo a 167-169 tok/s en una RTX 5060 Ti 16 GB con `--mtp`, por lo que puede integrarse en un editor o en tareas de autocompletado sin enviar el codigo a la nube.
- Resumen de documentos largos: con 65.536 tokens de contexto y una lectura de prompt at 2.511-2.550 tok/s, puede resumir informes de miles de tokens (el autor demuestra un resumen de un texto de 5.112 tokens a 118 tok/s).
- Generacion de JSON para integraciones internas: la prueba de "short JSON answer" a 198-199 tok/s lo hace adecuado para rellenar respuestas estructuradas en pipelines que no requieran tool calling nativo.
- Laboratorio de cuantizacion e investigacion reproducible: el paquete incluye el protocolo de evaluacion (puntuacion 95,00 %, KL 0,0513 sobre 70 textos de QuantMark, 72.743 tokens) y esto lo convierte en una referencia practica para estudiar degradacion por debajo de 4 bits.
- Despliegue de modelos Mixture-of-Experts en hardware domestico: la combinacion de pesos TQX_M en tarjeta y tabla n-gram en RAM del sistema (32 GB en la prueba del autor) permite servir un modelo de 56,4 mil millones de parametros totales en un equipo personal.
- Analisis de codigo o tareas de matematica con tolerancia a razonamiento desactivado: util cuando se prioriza latencia (177-178 tok/s en Math) sobre profundidad de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta una metrica de fidelidad frente al original BF16 (medida con su propia herramienta, sobre el vocabulario completo y 70 textos publicos de QuantMark):

| Metrica | Valor |
|---|---|
| Puntuacion frente al BF16 original | 95,00 % (100 x exp(-KL)) |
| KL sobre 72.743 tokens | 0,0513 |
| Tamano en tarjeta (sin MTP ni tabla n-gram) | 15,88 GiB |
| Media de bits por peso | 3,89 |
| Tamano total de descarga | 39,3 GB |

Rendimiento medido en una RTX 5060 Ti 16 GB con tqLLM 3.7.0, un solo usuario, modo greedy, thinking desactivado, `--mtp --context 65536`, 15.157 MiB de VRAM ocupada y 32 GB de RAM del sistema:

| Tarea | Velocidad de escritura |
|---|---|
| Codigo | 167 a 169 tok/s |
| Matematicas | 177 a 178 tok/s |
| Relato | 119 a 120 tok/s |
| Respuesta JSON corta | 198 a 199 tok/s |
| Resumen de texto de 5.112 tokens | 118 tok/s (lectura de prompt a 2.511-2.550 tok/s) |

## Requisitos de hardware

- VRAM estimada: 15,88 GiB para la parte de pesos TQX_M con la cabeza MTP y la tabla n-gram excluidas (el autor indica 15.157 MiB medidos). El modelo esta disenado explicitamente para tarjetas de 16 GB.
- Memoria de sistema: necesaria para la segunda parte del repositorio, la tabla n-gram en Q8_0 (21,76 GB), que se queda en RAM. El autor usó 32 GB de RAM.
- GPU recomendadas: RTX 5060 Ti 16 GB es la tarjeta medida por el autor; en general, cualquier GPU con 16 GB o mas (p. ej., RTX 4080/4090 en el caso de 24 GB, o aceleradores de datacenter) deberia poder alojar los pesos, siempre que tqLLM tenga soporte.
- Cabe en GPU de consumo: si, en el rango de 16 GB por el diseno del paquete.
- Opciones de despliegue: exclusivamente tqLLM (`tqserve`), instalado via `https://tqllm.com/install.sh`. llama.cpp, Ollama y LM Studio no pueden leer sus tipos de tensor.
- Latencia y throughput: ver la tabla de rendimiento del autor; no se han publicado mediciones con mas de un usuario ni con thinking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Runtime | Estado |
|---|---|---|---|---|---|---|
| YTan2000RnD/Qwen4-35B-A3B-TQX | 56,4 B totales (MoE, activos no disponibles) | 65.536 (valor de ejemplo) | GGUF, TQX_M a 3,89 bits/peso | Apache 2.0 | tqLLM (exclusivo) | 0 descargas, 0 likes; upload de investigacion |
| Qwen/Qwen4-35B-A3B | 35B-A3B (denominacion comercial) | No disponible | Original (BF16, presumiblemente) | Apache 2.0 | Frameworks estandar | Referencia base de este trabajo |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | Mismo base | No disponible | GGUF con su esquema GSQ-RCO | Apache 2.0 | Formatos GGUF compatibles | Fuente de la tabla n-gram reutilizada |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a disponibilidad, formato y licencia.

## Limitaciones y advertencias

- Es un "research upload": el propio autor advierte de que el archivo puede ser reemplazado por una version mejor.
- Dependencia total de tqLLM: llama.cpp, Ollama y LM Studio no soportan los tipos de tensor de este GGUF, lo que rompe la portabilidad habitual del ecosistema GGUF.
- La puntuacion del 95,00 % es una medicion propia del autor con su herramienta y no ha sido validada por el tablero QuantMark; no es comparable directamente con cifras de terceros.
- La cuantizacion puede degradar el comportamiento de llamada a herramientas, el razonamiento en cadena largo y el multilingue; no hay datos que lo confirmen o descarten.
- Sin vision: el autor indica explicitamente que la capacidad visual no esta incluida.
- Los idiomas soportados no estan documentados en la ficha del Hub ni en la model card.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero persiste la incertidumbre sobre el corpus del base original, cuya composicion no se detalla.
- El modelo base es un prefijo posterior al Qwen de referencia; el archivo tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.
- El paquete requiere descargar 39,3 GB, aunque solo 15,88 GiB vayan a GPU: hay que prever espacio en disco y RAM suficiente para la tabla n-gram.
- Las mediciones de velocidad corresponden a un unico usuario, modo greedy y thinking desactivado; el throughput en concurrencia y con razonamiento activado no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000RnD/Qwen4-35B-A3B-TQX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram original: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Instalador de tqLLM: https://tqllm.com/install.sh
- Sitio de tqLLM: https://tqllm.com
