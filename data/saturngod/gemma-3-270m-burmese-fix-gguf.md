# saturngod/gemma-3-270m-burmese-fix-GGUF

## Resumen

`saturngod/gemma-3-270m-burmese-fix-GGUF` es un ajuste fino del modelo instructivo `google/gemma-3-270m-it` de Google, publicado por el desarrollador saturngod. Su proposito es limpiar transcripciones de dictado en birmano antes de que se escriban en pantalla: aplica correcciones habladas del usuario, elimina muletillas, tartamudeos y ordenes de borrado, convierte listas dictadas en lineas numeradas, normaliza nombres de marcas y aplicaciones en ingles y restituye espacios y puntuacion en texto birmano sin segmentar.

El modelo se distribuye en formato GGUF para ejecutarse en local con llama.cpp, y es el componente de limpieza de SagarTan, una aplicacion de dictado para macOS. Con 268 millones de parametros, esta pensado para inferencia en CPU o GPU de gama baja, con una huella de memoria muy reducida y sin dependencia de red.

Su relevancia radica en que resuelve un problema muy concreto de los sistemas de reconocimiento de voz en birmano: la salida del ASR llega sin espacios entre palabras y con ruido conversacional, y este modelo la transforma en texto limpio y legible mediante un ajuste fino supervisado sobre 100.000 pares sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 270M) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la informacion disponible) |
| Idiomas soportados | Birmano (my), ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only denso de 268 millones de parametros. El ajuste fino se realizo con `mlx-lm` partiendo de los pesos en bf16 de `mlx-community/gemma-3-270m-it-bf16`, con enmascaramiento de los tokens del prompt para entrenar solo sobre la respuesta.

El conjunto de entrenamiento consta de 100.000 pares generados de texto escuchado y texto escrito, mayoritariamente en birmano con algo de ingles. La mitad de las frases birmanas son reales, procedentes del dataset FLEURS de Google (licencia CC BY 4.0) y reescritas en estilo hablado con Gemini. El generador de datos esta disponible en la carpeta `Gemma/` del repositorio SagarTan. No se indica en la informacion disponible si se aplico RLHF, DPO u otra fase de alineamiento adicional.

El formato de prompt esperado es el de turnos de Gemma (`start_of_turn` con rol `user` y rol `model`), con el texto escuchado como unico turno de usuario. Se recomienda decodificacion greedy.

## Capacidades

- Limpieza de transcripciones de dictado en birmano: aplica correcciones habladas del tipo "no son las 5, son las 6" y sustituye el texto previo por el corregido.
- Eliminacion de muletillas, tartamudeos y ordenes de borrado dictadas en voz alta.
- Conversion de listas habladas en lineas numeradas.
- Normalizacion de nombres de aplicaciones y marcas conocidas escribiendolos en ingles (por ejemplo, la marca KBZPay).
- Restitucion de espacios en texto birmano sin segmentar y anadicion de puntuacion.
- No modifica digitos: los numeros se conservan tal como se dictaron.
- Procesamiento de texto en birmano e ingles dentro de la misma frase.
- Inferencia local y offline mediante llama.cpp.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Dictado en macOS con SagarTan: el modelo actua como paso de postprocesado entre el reconocimiento de voz y la escritura en el campo de texto, limpiando la transcripcion antes de pegarla.
- Aplicaciones de notas por voz en birmano: permite convertir una nota hablada desordenada en texto con puntuacion y espacios correctos, sin requerir conexion a internet.
- Limpieza de listas dictadas: el modelo transforma enumeraciones habladas en listas numeradas, util para tareas, compras o apuntes.
- Normalizacion de entidades y marcas: al dictar nombres de aplicaciones o servicios de pago, el modelo los escribe en su forma en ingles reconocible.
- Correccion interactiva por voz: cuando el usuario dice una correccion inmediatamente despues de un termino, el modelo sustituye el texto erroneo por el corregido en la misma pasada.
- Integracion en pipelines de ASR: puede encadenarse detras de cualquier reconocedor que emita birmano sin segmentar, como paso ligero de formateo en CPU.
- Prototipado y evaluacion de tecnicas de ajuste fino de modelos pequenos: el repositorio documenta el generador de datos y el esquema de entrenamiento con mlx-lm, lo que sirve de referencia reproducible.

## Benchmarks y rendimiento

El autor publica dos conjuntos de evaluacion propios sobre la tarea de limpieza de dictado:

| Conjunto | Exacto | Mismas palabras |
|---|---|---|
| 51 comprobaciones escritas a mano | 70–75% | 82–86% |
| 300 frases de test no vistas | 55–58% | 78–83% |

La metrica "exacto" exige que todos los espacios y la puntuacion coincidan, lo cual es exigente porque la entrada suele llegar sin espacios. La metrica "mismas palabras" ignora espacios y puntuacion; la mayoria de los fallos restantes son una coma birmana (၊) o un espacio colocado en otra posicion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja por el tamano del modelo (268 millones de parametros); en GGUF cuantizado cabe holgadamente en menos de 1 GB de memoria, aunque no se detallan las cuantizaciones concretas publicadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo esta pensado para ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, y tambien en CPU.
- Opciones de despliegue: llama.cpp (motor principal documentado), y por el formato GGUF es compatible con servidores basados en llama.cpp; no se documentan otras opciones como vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Decodificacion recomendada: greedy, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saturngod/gemma-3-270m-burmese-fix-GGUF | 268 M | No disponible | Limpieza de dictado en birmano | Gemma Terms of Use | GGUF en Hugging Face |
| google/gemma-3-270m-it | 270 M | No disponible | Instrucciones generales multilingues | Gemma Terms of Use | Pesos originales en Hugging Face |
| Modelos de limpieza de dictado en otros idiomas | No disponible | No disponible | Postprocesado de ASR | No disponible | No disponible |

La comparativa mas directa es con el modelo base `google/gemma-3-270m-it`, del que este ajuste hereda arquitectura, tamano y licencia, pero especializa el comportamiento en la limpieza de dictado birmano. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es pequeno y, segun la model card, a veces repite un elemento de lista o entra en bucles; SagarTan solo pega la respuesta si todas las silabas birmanas y cada palabra fueron escuchadas y no se repiten mas de lo escuchado, y en caso contrario pega la transcripcion original.
- La tasa de acierto exacto en frases no vistas es del 55–58%, por lo que no es fiable como unico mecanismo de formateo sin validacion posterior.
- Esta especializado en birmano con algo de ingles; su comportamiento fuera de esos idiomas no esta documentado.
- No modifica digitos por diseno, lo que puede ser una limitacion si se espera normalizacion numerica.
- La licencia Gemma Terms of Use y la Gemma Prohibited Use Policy restringen ciertos usos; es necesario revisarlas antes de un despliegue comercial.
- El modelo base es instructivo y conversacional, pero este ajuste espera un formato de prompt concreto de un solo turno de usuario; usarlo con otros formatos puede degradar el resultado.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de entradas largas.
- Riesgo de alucinacion y de alterar contenido no presente en la transcripcion: la model card advierte que solo se debe aceptar la salida si cada palabra emitida fue efectivamente escuchada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/gemma-3-270m-burmese-fix-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Repositorio SagarTan: https://github.com/saturngod/SagarTan
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
