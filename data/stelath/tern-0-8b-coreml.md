# Stelath/tern-0.8b-coreml

## Resumen

Tern 0.8B es un modelo de lenguaje de 0,8 mil millones de parametros desarrollado por Stelath, obtenido mediante ajuste fino completo del modelo base Qwen/Qwen3.5-0.8B. Su tarea no es conversacional ni generativa en sentido amplio: convierte una transcripcion de dictado en bruto en el texto que el hablante quiso escribir, eliminando muletillas, repeticiones y arranques abandonados, aplicando correcciones habladas y arreglando puntuacion, mayusculas y numeros. No responde preguntas ni ejecuta peticiones contenidas en el texto.

El modelo esta empaquetado en formato Core ML para ejecutarse integramente en dispositivo sobre Apple silicon (macOS 15 o posterior), con capas cuantizadas a 8 bits para el Neural Engine y una cabeza de salida a 16 bits para la GPU. Forma parte de Glide, una aplicacion de dictado de codigo abierto para Mac. Su relevancia radica en que resuelve una tarea de limpieza de texto muy concreta con un modelo pequeno y de baja latencia (unos 0,15 s por frase tipica en un M1 Pro), con una ventana de contexto de solo 512 tokens.

La evaluacion publicada por el autor sobre un conjunto de 425 dictados sinteticos reporta un 88 % de acierto global, frente al 48 % del modelo base sin ajustar y el 36 % de la version anterior del modelo de Glide. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B, ajuste fino completo) |
| Parametros totales | 0,8 mil millones (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (aproximadamente 95 palabras incluyendo la respuesta) |
| Tipos de cuantizacion | 8 bits en las capas del cuerpo (Neural Engine); 16 bits en la cabeza de salida y en la tabla de embeddings |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`body0.mlpackage`, `body1.mlpackage`, `head.mlpackage`, `embed.bin`); incluye `train.safetensors` y `train.json` para ajuste fino en dispositivo |
| Tamano del repositorio | 1,6 GB (1,5 GB segun la model card) |
| Libreria | coreml |
| Hardware objetivo | Apple silicon, macOS 15 o superior |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ha sometido a un ajuste fino completo (no se especifica si con LoRA u otra tecnica intermedia). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovacion principal es el empaquetado para inferencia en dispositivo: las 24 capas se dividen en dos mitades (`body0.mlpackage` y `body1.mlpackage`) cuantizadas a 8 bits para el Neural Engine, mientras que la cabeza de salida y la tabla de embeddings se mantienen a 16 bits. El repositorio incluye ademas artefactos (`train.json`, `train.safetensors`) que permiten a la aplicacion Glide ajustar el modelo localmente en el dispositivo.

El prompt de sistema es fijo y define la tarea de limpieza; el mensaje de usuario contiene la transcripcion y, de forma opcional, contexto antepuesto con etiquetas ``, `<words>` y `<nearby>`. La model card indica que se desactive el modo de razonamiento (etiquetas think) en la plantilla de chat.

## Capacidades

- Limpieza de dictado: eliminacion de muletillas ("um", "uh", "you know"), repeticiones de palabras y palabras cortadas a medias.
- Aplicacion de correcciones habladas, tanto con palabra clave ("no sorry", "scratch that") como reinicios sin marca explicita.
- Correccion de puntuacion, mayusculas, numeros y formato.
- Division de frases: detecta pausas del hablante y coloca puntos donde corresponde.
- Estilos de salida seleccionables mediante la etiqueta ``: `casual`, `formal` o `prompt` (este ultimo experimental).
- Contexto de nombres conocidos mediante `<words>`, para corregir nombres mal transcritos.
- Contexto de texto cercano en pantalla mediante `<nearby>`, sin copiarlo en la salida.
- Preservacion del texto: cuando no hay nada que corregir, devuelve todas las palabras sin cambios.
- No realiza tool calling, no ejecuta peticiones ni responde preguntas; su funcion es exclusivamente de reescritura.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Dictado en escritorio Mac: integrado en la aplicacion Glide, limpia en tiempo real la transcripcion de voz del usuario antes de insertarla en cualquier campo de texto, con una latencia de unos 0,15 s por frase en un M1 Pro.
- Correos y mensajes profesionales: con `style="formal"`, convierte un dictado informal en texto con puntuacion y registro adecuados, util para redactar respuestas rapidas sin editar manualmente.
- Notas rapidas y mensajeria: con `style="casual"`, mantiene un tono relajado mientras elimina muletillas y repeticiones, adecuado para chats y notas personales.
- Transcripcion de reuniones: al procesar segmentos de 512 tokens, normaliza las intervenciones dictadas o transcritas y elimina arranques fallidos, aunque requiere trocear grabaciones largas por la ventana de contexto.
- Correccion de nombres propios en contextos conocidos: pasando una lista de nombres en `<words>`, el modelo puede sustituir transcripciones erroneas de contactos o terminos frecuentes (con la limitacion de que su rendimiento en este apartado es bajo: 30 %).
- Procesamiento local con privacidad: al ejecutarse integramente en el Neural Engine sin conexion, es adecuado para entornos donde el audio y el texto no pueden salir del dispositivo, como sanidad, legal o banca.
- Normalizacion de texto previa a pipelines de datos: como paso de limpieza de transcripciones en bruto antes de alimentar otro sistema, siempre que el texto sea en ingles y de longitud corta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test de 425 dictados sinteticos. Un caso cuenta como correcto solo si se corrige el problema sin perder, anadir ni alterar el significado.

| Categoria | Casos | Qwen3.5-0.8B | Modelo de Glide 2.4 | Tern 0.8B |
|---|---|---|---|---|
| Muletillas | 40 | 70 % | 35 % | 95 % |
| Palabras repetidas | 25 | 88 % | 40 % | 92 % |
| Palabras cortadas | 25 | 72 % | 0 % | 100 % |
| Correcciones habladas | 27 | 11 % | 22 % | 93 % |
| Reinicios sin marca | 52 | 21 % | 2 % | 73 % |
| Frases divididas por pausa | 10 | 30 % | 0 % | 90 % |
| Nombres mal oidos | 20 | 60 % | 0 % | 30 % |
| Texto sin correcciones | 146 | 64 % | 84 % | 99 % |
| Texto cercano en pantalla | 25 | 24 % | 0 % | 100 % |
| Estilo casual | 15 | 33 % | 0 % | 100 % |
| Estilo formal | 20 | 10 % | 5 % | 90 % |
| Estilo prompt (lista) | 20 | 5 % | 5 % | 40 % |
| **Global** | **425** | **48 %** | **36 %** | **88 %** |

Notas del autor: Tern y el modelo de Glide 2.4 se ejecutaron en el Neural Engine; Qwen3.5-0.8B se ejecuto en MLX a 16 bits con el mismo prompt. El modelo de Glide 2.4 no fue entrenado con estilos, texto cercano ni nombres conocidos. Tern se selecciono entre varias ejecuciones de entrenamiento evaluadas con el mismo test, por lo que cabe esperar puntuaciones ligeramente inferiores en texto nuevo. La mayoria de grupos tiene entre 10 y 50 casos, de modo que diferencias de pocos puntos son ruido.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 1,6 GB; el modelo empaquetado mide 1,5 GB. No se publica un desglose de memoria en tiempo de ejecucion.
- Hardware objetivo: Apple silicon con Neural Engine y macOS 15 o posterior. No se indican modelos concretos soportados.
- GPU de referencia: la model card reporta unos 0,15 s por frase tipica en un M1 Pro.
- No esta pensado para GPU de servidor (A100, H100) ni para tarjetas consumer de NVIDIA; el formato Core ML lo limita a Apple silicon.
- Despliegue: mediante Core ML y la aplicacion Glide (repositorio GitHub con commit e0374e5). Requiere Xcode para el compilador de Core ML. La primera carga tarda aproximadamente un minuto mientras macOS prepara el modelo para el Neural Engine.
- No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se publica la latencia por frase en M1 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto en el test de 425 casos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tern 0.8B | 0,8 B | 512 tokens | 88 % | Apache 2.0 | Core ML, Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible en la informacion | 48 % | no disponible en la informacion | Hugging Face |
| Modelo de Glide 2.4 (`glide-cleanup-qwen3.5-0.8b-coreml`) | 0,8 B | no disponible en la informacion | 36 % | no disponible en la informacion | Core ML, Hugging Face |

Los tres modelos comparten la misma tarea y un tamano comparable; la comparativa se limita a los datos del test del autor. No se dispone de comparaciones con otros modelos de limpieza de dictado.

## Limitaciones y advertencias

- Reinicios sin marca: aproximadamente una cuarta parte de los reinicios sin palabra clave se mantienen tal como se dijeron (73 % de acierto en esa categoria).
- Dictados largos y divagantes: puede eliminar secuencias de palabras. La model card recomienda comparar la longitud y el texto de la salida con la transcripcion y conservar la transcripcion original si faltan muchas palabras seguidas.
- Nombres mal oidos: inserta el nombre correcto con menos frecuencia que el modelo base (30 % frente a 60 %).
- Estilo `prompt`: experimental; puede anadir requisitos que el hablante no menciono (40 % de acierto).
- Idioma: solo ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto muy corto (512 tokens, unas 95 palabras incluyendo la respuesta), lo que obliga a trocear entradas largas.
- Sesgos: la model card no documenta sesgos conocidos; al ser un ajuste sobre Qwen3.5-0.8B, hereda los del modelo base, que no se detallan.
- Riesgo de alucinacion: el modelo esta disenado para no responder ni expandir el texto, pero puede omitir o anadir palabras en dictados largos, como se indica arriba.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se indican restricciones adicionales.
- Requisito de plataforma: depende de Apple silicon y macOS 15 o posterior, y de Xcode para compilar el modelo; no es portable a otros entornos sin reconversion.
- La evaluacion procede de un conjunto sintetico de 425 casos con grupos pequenos, por lo que las cifras pueden variar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stelath/tern-0.8b-coreml
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de Glide 2.4: https://huggingface.co/Stelath/glide-cleanup-qwen3.5-0.8b-coreml
- Repositorio de Glide: https://github.com/GhentiLabs/glide
- Conjunto de test: https://github.com/GhentiLabs/glide/blob/e0374e5/training/cleanup/testset.jsonl
- Paper referenciado en los tags (arxiv:2605.12242): https://arxiv.org/abs/2605.12242
