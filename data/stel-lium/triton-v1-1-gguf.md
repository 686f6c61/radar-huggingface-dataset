# STEL-LIUM/Triton-V1.1-GGUF

## Resumen

Triton V1.1 es una cuantizacion GGUF de 3 bits del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con vision y aproximadamente 35.000 millones de parametros totales, de los que unos 3.000 millones se activan por token. Lo publica STEL-LIUM, un estudio independiente que lo integra en su aplicacion Triton OS (diseno CAD, simulacion y uso de herramientas). Los pesos de partida son los ficheros IQ3_S de AtomicChat/Qwen4-35B-A3B-Uncensored, derivados a su vez de Qwen/Qwen4-35B-A3B; en esta primera version se distribuyen sin cambios y el autor indica que en el futuro publicara versiones entrenadas por el mismo.

La relevancia del modelo esta en su perfil de despliegue: al ser un MoE con solo ~3B parametros activos y estar cuantizado a 3 bits, cabe en dos tarjetas graficas de 16 GB de VRAM, con una velocidad reportada por el autor de unos 97 tokens por segundo usando decodificacion con borrador. Incluye soporte de vision (pipeline image-text-to-text), tool calling, orientacion a agentes y codigo, y un proceso de "abliteration" que elimina casi por completo los rechazos integrados del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capacidad de vision |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); 35B indicados por el autor |
| Parametros activos | ~3B por token (segun el autor) |
| Longitud de contexto | 131.000 tokens (segun las pruebas del autor; no se especifica configuracion oficial) |
| Tipos de cuantizacion | GGUF IQ3_S (3 bits) |
| Idiomas soportados | Ingles (campo `language: en`; el autor reporta pruebas en 12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

Arquitectura MoE derivada de Qwen/Qwen4-35B-A3B: el modelo completo ronda los 35.000 millones de parametros (56,37 mil millones segun el metadato del Hub) con una activacion dispersa de aproximadamente 3.000 millones por token, lo que reduce el coste computacional por token respecto a un denso del mismo tamano. Incluye torre de vision, dado que el pipeline del Hub es `image-text-to-text`, y el autor atribuye al modelo capacidades de lectura de imagenes (conteo, identificacion y angulo).

Esta version es exclusivamente de cuantizacion: STEL-LIUM toma los ficheros IQ3_S publicados por AtomicChat (procedentes de Qwen4-35B-A3B) y los redistribuye sin modificar, acompaniandolos de ajustes de ejecucion (decodificacion con borrador) que igualan la velocidad de la version anterior, Triton v1, en dos GPU de 16 GB. No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) ni cambios de pesos. El modelo esta "abliterated", es decir, se le han eliminado casi todos los rechazos aprendidos; los detalles tecnicos del procedimiento no se detallan en la model card.

## Capacidades

- Generacion de texto conversacional de alto rendimiento (chat multi-turno).
- Razonamiento y resolucion de tareas de codigo como agente, segun pruebas propias del autor.
- Tool calling y uso de funciones dentro de un bucle de agente multi-paso.
- Vision: lectura y descripcion de imagenes, con tareas de conteo, identificacion de objetos y deteccion de angulos.
- Soporte multilingue: el autor reporta pruebas de comprension y respuesta en 12 idiomas, aunque el campo de idioma oficial del Hub solo incluye ingles.
- Ofertas de planificacion de tareas complejas dentro del arnes de la aplicacion Triton OS.
- Comportamiento sin rechazos integrados ("abliterated") para usos creativos o sin restricciones.

## Casos de uso

- Agentes de programacion en local: con tool calling y ventana de contexto de 131.000 tokens, puede encadenar tareas de edicion y ejecucion de codigo en entornos CI/CD o asistentes tipo IDE.
- Diseno CAD asistido (en el arnes de Triton OS): el autor muestra piezas y ensamblajes (brazo robotico de 6 ejes, caja de cambios de 5 velocidades) generados con sus herramientas y validados por su comprobador de partes.
- Vision por computador aplicada a tareas basicas: lectura de imagenes, conteo de objetos y comprobaciones de geometria o rotacion en flujos de trabajo, ya que el pipeline es image-text-to-text.
- Procesamiento de archivos y tareas de reparacion de codigo: lectura, escritura y reparacion de ficheros con planes multi-paso, gracias a la combinacion de agente y contexto largo.
- Chat conversacional en entornos con restricciones de VRAM: su perfil 3-bit y MoE de ~3B activos permiten despliegue en dos GPU de 16 GB o en una workstation.
- Prototipado de flujos creativos y sin restricciones de filtrado: contenido que otros modelos rechazan, con la advertencia correspondiente de seguridad.
- Investigacion de tecnicas de cuantizacion y decodificacion especulativa: util como referencia para comparar IQ3_S e imatrix en un MoE con vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente pruebas propias sin verificacion externa:

| Prueba | Triton V1.1 |
|---|---|
| Programacion como agente (9 tareas, ejecutadas dos veces) | 18 de 18 |
| Tareas de codigo dificiles con contexto de 131k | 15 de 15 |
| Reproduccion de prompts reales de chat (respuesta limpia o tool call valido) | 30 de 30 |
| Comprension y respuesta en 12 idiomas | 24 de 24 |
| Lectura de imagenes (conteo, identidad, angulo, sin afirmaciones falsas) | 4 de 4 |
| Velocidad en un chat con decodificacion con borrador (dos GPU de 16 GB) | ~97 tokens/s |

Los propios autores advierten de que estas cifras provienen de pruebas pequenas internas y no han sido verificadas por terceros.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 32,0 GB; el autor indica que la version IQ3_S de 3 bits cabe en dos tarjetas graficas de 16 GB (32 GB totales).
- GPU recomendadas: dos GPU de 16 GB clase RTX 4080/4060 Ti; tambien puede ejecutarse en una sola GPU de 24-32 GB o en hardware con mas VRAM.
- GPU de consumo: cabe en dos GPU consumer de 16 GB; el propio autor lo disena para ese escenario.
- Opciones de despliegue: llama.cpp (compilacion upstream con soporte `qwen4exp`); el motor propio STEL-LIUM/triton-engine todavia no es compatible con este modelo segun la model card. No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: ~97 tokens/s con decodificacion con borrador en dos GPU de 16 GB, medido por el autor.

## Comparativa con modelos similares

No se dispone de modelos comparables con datos verificables en la informacion proporcionada. Como referencia, el propio autor situa el modelo frente a su version anterior, Triton v1, indicando que estas cifras igualan su velocidad con los ajustes probados en dos GPU de 16 GB.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Triton V1.1 (GGUF) | 35B (~3B activos) | 131k | Apache 2.0 | Cuantizacion IQ3_S de Qwen4-35B-A3B abliterated |
| Triton v1 | no disponible | no disponible | no disponible | Version anterior del mismo autor |
| Qwen/Qwen4-35B-A3B | 35B (~3B activos) | no disponible | no disponible | Modelo base original |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (~3B activos) | no disponible | no disponible | Origen de los ficheros IQ3_S |

## Limitaciones y advertencias

- Modelo abliterated: casi sin rechazos integrados; puede producir contenido inapropiado. El autor recomienda leer la seccion de seguridad de la model card antes de exponerlo a terceros.
- Los benchmarks son autoinformados y no verificados externamente; las comparaciones con otros modelos no se han realizado.
- El idioma oficial del Hub es ingles; el soporte multilingue se basa en pruebas del autor y no esta documentado oficialmente.
- El contexto de 131.000 tokens se menciona en pruebas, no como una especificacion oficial del modelo base.
- Las capacidades CAD y de herramientas solo funcionan dentro del arnes de Triton OS; fuera de la aplicacion solo hay chat, vision y codigo.
- Las "validaciones" CAD del autor son comprobaciones de partes, no simulaciones fisicas; no hay ingenieria de cargas ni pruebas reales.
- La cuantizacion a 3 bits introduce perdida de calidad respecto a los pesos originales; no se documenta la degradacion medida.
- No hay soporte confirmado del motor Triton-engine ni de otros servidores (vLLM, TGI, Ollama).
- La licencia Apache 2.0 se hereda de los pesos base, pero las condiciones de uso derivadas del proceso de "uncensoring" no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/STEL-LIUM/Triton-V1.1-GGUF
- Motor Triton: https://huggingface.co/STEL-LIUM/triton-engine
- Sitio del autor: https://stellium.club/triton/
- Repositorio del autor (materiales y videos): https://github.com/STEL-LIUM/Triton-General-
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
