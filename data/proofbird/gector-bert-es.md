# proofbird/gector-bert-es

## Resumen

`gector-bert-es` es un modelo de corrección gramatical del español basado en GECToR (un etiquetador de secuencias token a token) y construido sobre el encoder BETO (`dccuchile/bert-base-spanish-wwm-cased`). Lo publica el proyecto Proofbird, que lo utiliza como motor de corrección gramatical on-device dentro de su asistente de escritura; el repositorio se publica para que cualquiera pueda inspeccionar qué se ejecuta en su máquina. El modelo está exportado a ONNX en fp32 para inferencia en CPU, sin necesidad de GPU ni de clave de API.

A diferencia de un modelo generativo, GECToR no reescribe el texto: para cada token predice una etiqueta de edición (mantener, borrar, sustituir por una palabra, añadir una palabra, cambiar mayúsculas/minúsculas, cambiar forma verbal) y las ediciones se aplican y se vuelven a etiquetar hasta cinco veces. El resultado es una corrección local y trazable, con sugerencias que incluyen posición de carácter, texto original y reemplazo.

La versión actual es la 2.1.2 (run `2026-12-07-2005`), entrenada únicamente con datos sintéticos: 3,25 millones de frases procedentes de Wikipedia en español, Europarl v10 y Tatoeba, corrompidas con reglas de error escritas a mano. El autor ha anunciado un reentrenamiento porque esta versión falla en confusiones de palabras pequeñas (cuantificadores, demostrativos, `ha`/`a`, `hay`/`ahí`, `del`/`de`, `al`/`a`) y en palabras duplicadas al inicio de frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, BETO `dccuchile/bert-base-spanish-wwm-cased`) con cabeza de etiquetado GECToR de 582 etiquetas de edición y cabeza de detección de errores |
| Parametros totales | no disponible (el modelo base BETO es de ~110 M, pero la ficha no publica el recuento exacto del conjunto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportación ONNX en fp32; no se documentan otras cuantizaciones en la información disponible |
| Idiomas soportados | Español (`es`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32), con tokenizer; el repositorio ocupa 1,8 GB |

## Arquitectura y entrenamiento

El modelo es un etiquetador de secuencias estilo GECToR montado sobre el encoder BETO (BERT base en español con whole word masking y cased). Sobre el encoder se sitúan dos cabezas: una de etiquetado con 582 etiquetas de edición y otra de detección de errores. En inferencia, el modelo predice una etiqueta por token, aplica las ediciones y vuelve a etiquetar la frase resultante hasta un máximo de cinco iteraciones. No genera texto libre ni parafrasea: solo propone ediciones locales.

El entrenamiento es exclusivamente sintético y consta de 3.250.000 frases de tres fuentes: 1.500.000 de Wikipedia en español (`wikimedia/wikipedia`, `20231101.es`), 1.500.000 de los proceedings del Parlamento Europeo (Europarl v10, sesiones anteriores a mayo de 2011) y 250.000 de Tatoeba. Las frases se corrompieron con reglas de error escritas a mano, en su mayoría un error por frase independientemente de su longitud, y alrededor del 10 % se dejaron limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó contra el texto limpio y se leyó en frases reales antes de aplicarse; las listas de palabras usadas por las reglas se contaron sobre el propio texto de entrenamiento (22.473 nombres, según el fragmento disponible). No se documenta en la información proporcionada el uso de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Corrección de concordancia sujeto-verbo en presente y pasado (`Las nuevas normas garantiza` → `garantizan`, `Los niños comió` → `comieron`).
- Corrección de la persona verbal tras pronombre (`Nosotros es amigos` → `somos`).
- Concordancia de género y número en artículos, adjetivos y participios, incluso a través de una cláusula (`La casa es blanco` → `blanca`, `Las medidas necesario` → `necesarias`).
- Género de artículos (`un mesa` → `una mesa`; respeta `el agua`).
- Contracciones (`de el` → `del`, `a el` → `al`) y preposiciones duplicadas (`Vamos a al cine` → `al`).
- Tildes diacríticas y generales (`cancion` → `canción`, `el`/`él`, `tu`/`tú`, `se`/`sé`, `esta`/`está`, `¿Como` → `¿Cómo`).
- Signos de apertura de interrogación y exclamación (`Cómo estás?` → `¿Cómo estás?`).
- Palabras duplicadas, mayúscula al inicio de frase y errores de registro cotidiano en preguntas, imperativos y primera y segunda persona.
- Devuelve sugerencias con posición de carácter en el texto del usuario (`start`, `length`), texto original y reemplazo, aptas para subrayar y ofrecer la corrección.
- Respeta las grafías que la norma admite de ambas formas (`solo`/`sólo`, `este`/`éste`, `periodo`/`período`, `guion`, `video`, `futbol`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un etiquetador de secuencias, no un modelo generativo.

## Casos de uso

- Corrección en tiempo real en un editor de texto o procesador de documentos: el modelo devuelve sugerencias con posición y longitud de carácter, de modo que la interfaz puede subrayar el error y aplicar el reemplazo con un clic, sin salir del editor y sin conexión.
- Asistente de escritura on-device: al ejecutarse en ONNX Runtime sobre CPU, puede integrarse en aplicaciones de escritorio o móviles que procesan texto localmente, lo que evita enviar contenido del usuario a un servidor.
- Revisión de textos académicos y periodísticos en español: cubre concordancia, tildes, contracciones y signos de apertura, que son los errores más frecuentes en producción de textos largos, y lo hace con ediciones locales que no alteran el estilo del autor.
- Normalización previa en pipelines de NLP: antes de pasar un corpus por un modelo de clasificación o extracción, se pueden corregir errores de concordancia y tildes para reducir ruido en las características de entrada.
- Corrección de preguntas y respuestas en sistemas de atención al cliente: el modelo trata preguntas, imperativos y primera y segunda persona (registro presente en Europarl y Tatoeba), por lo que puede limpiar mensajes de usuario antes de enviarlos a un sistema de enrutamiento o a un chatbot.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detectar y sugerir correcciones en comentarios o publicaciones antes de su publicación, con la ventaja de que el modelo no reescribe ni parafrasea el mensaje original.
- Evaluación de la escritura de estudiantes de español: al devolver la lista de ediciones propuestas con su posición, permite generar informes sobre qué tipo de error comete el usuario (concordancia, tildes, contracciones) sin necesidad de un modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y está pensado para ejecutarse con ONNX Runtime sin GPU ni clave de API.
- VRAM estimada: no aplica en el caso de ejecución en CPU; no se documenta el consumo de memoria en la información disponible.
- GPU recomendadas: no se especifican; el diseño es on-device en CPU, por lo que no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier equipo con CPU moderna, incluidos portátiles y dispositivos móviles, al ser un encoder BERT base exportado a ONNX.
- Opciones de despliegue: ONNX Runtime (documentado en el `quickstart.py` del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un etiquetador ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-es` | GECToR sobre BETO, ONNX fp32 | no disponible (~110 M del base BETO) | no disponible | CC BY 4.0 | Hugging Face, on-device |
| `dccuchile/bert-base-spanish-wwm-cased` (BETO) | Encoder BERT base | ~110 M | 512 tokens (estándar BERT) | CC BY 4.0 | Hugging Face |
| Modelos generativos de corrección en español | LLM decoder | no disponible | no disponible | variable | Hugging Face / APIs |

La comparación directa con otros correctores gramaticales en español no está disponible en la información proporcionada. Frente a BETO sin ajustar, `gector-bert-es` añade las cabezas de etiquetado GECToR y detección de errores y una exportación ONNX lista para producción. Frente a un LLM generativo, la diferencia clave es que GECToR solo aplica ediciones locales y trazables, sin parafrasear, lo que reduce el riesgo de reescrituras no deseadas.

## Limitaciones y advertencias

- El propio autor advierte de que esta versión falla en confusiones de palabras pequeñas que no vio en entrenamiento: cuantificadores y demostrativos que no concuerdan con su sustantivo (`muchos`/`muchas`, `todos`/`todas`, `este`/`esta`), `nuestro`/`nuestra`, `ha`/`a`, `he`/`e`, `hay`/`ahí`, `del`/`de`, `al`/`a`.
- También maneja peor de lo debido una palabra repetida al inicio de frase (`El el`).
- Hay un reentrenamiento planificado para cubrir esos casos; hasta que se publique, esta versión permanece sin cambios.
- El entrenamiento es exclusivamente sintético: los errores provienen de reglas escritas a mano, por lo que los errores reales fuera de esas reglas pueden no detectarse.
- Solo soporta español (`es`); no hay capacidades multilingües.
- No es un modelo generativo: no parafrasea ni reescribe, y no puede corregir errores que requieran reestructurar la frase.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar los términos de atribución antes de integrarlo en un producto.
- El repositorio ocupa 1,8 GB, un tamaño considerable para un modelo on-device.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de precisión o recall en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-es
- Versión etiquetada v2.1.2: https://huggingface.co/proofbird/gector-bert-es/tree/v2.1.2
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-es/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
