# proofbird/gector-bert-it

## Resumen

`gector-bert-it` es un modelo de corrección gramatical del italiano desarrollado por Proofbird, pensado para ejecutarse en local (on-device) dentro de su asistente de escritura. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder `dbmdz/bert-base-italian-xxl-cased` y exportado a ONNX en fp32 para inferencia en CPU. En lugar de reescribir el texto, predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas o cambiar forma verbal) y aplica esas ediciones de forma iterativa hasta cinco veces.

El modelo se publica con licencia Apache 2.0 y está entrenado exclusivamente con datos sintéticos generados a partir de reglas de error escritas a mano sobre tres fuentes: Wikipedia en italiano, los proceedings del Parlamento Europeo y Tatoeba, sumando 3 250 000 frases. Su relevancia radica en que ofrece corrección gramatical italiana de baja latencia sin GPU ni conexión de red, con salida estructurada de sugerencias (posición, texto original y reemplazo) que facilita integrarla en editores.

La versión actual es la 2.1.0 (run `2026-12-04-0500`), con un recetario de noviembre de 2026 que incorpora un segundo corpus de habla junto a Wikipedia y pares de entrenamiento dirigidos, en su mayoría con un solo error por frase. El repositorio ocupa 1,4 GB y acumula 304 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (GECToR) con cabeza de etiquetado de ediciones y cabeza de detección de errores |
| Parametros totales | no disponible (base `bert-base-italian-xxl-cased`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación fp32 en ONNX; no se documentan otras |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |
| Etiquetas de edición | 1 921 |
| Modelo base | `dbmdz/bert-base-italian-xxl-cased` (MIT) |
| Librería | onnx (ONNX Runtime) |
| Pipeline | token-classification |
| Tamaño del repositorio | 1,4 GB |
| Versión | 2.1.0 (tag `v2.1.0`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema GECToR: sobre el encoder BERT italiano se montan una cabeza de etiquetado con 1 921 etiquetas de edición y una cabeza de detección de errores. La inferencia es iterativa: para cada token se predice una edición (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas o cambiar forma verbal), se aplican las ediciones y se vuelve a etiquetar la frase hasta cinco veces. El modelo solo propone ediciones locales y nunca parafrasea.

El entrenamiento usa exclusivamente datos sintéticos: 3 250 000 frases compuestas por 1 500 000 de Wikipedia italiana (`wikimedia/wikipedia`, `20231101.it`), 1 500 000 de los proceedings del Parlamento Europeo (Europarl v8, sesiones anteriores a mayo de 2011) y 250 000 de Tatoeba. Las frases se corrompen con reglas de error italianas escritas a mano, en su mayoría un error por frase independientemente de su longitud, y cerca del 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real y se ajustó cuando el "error" generado también es italiano correcto (por ejemplo, variantes como `di applicazione` y `d'applicazione` no se marcan como error). Además se añadieron frases reales con patrones necesarios (concordancia verbo-sujeto en presente y pasado, persona de `essere` y `avere`, preposiciones articuladas, elisión, acentos, `il`/`lo`) recolocando el error exactamente ahí, y 210 000 frases de plantilla. No se documenta uso de RLHF ni DPO.

## Capacidades

- Corrección de concordancia de género y número en artículos, adjetivos y participios, incluso a través de una cláusula.
- Concordancia sujeto-verbo en presente y pasado (`Gli infermieri controlla` → `controllano`, `La legge vietano` → `vieta`).
- Corrección de la persona de `essere` y `avere` (`Noi è stanchi` → `siamo`).
- Preposiciones articuladas (`di il` → `del`).
- Elisión (`lo amico` → `l'amico`, `una analisi` → `un'analisi`).
- Acentos (`perche` → `perché`, `perchè` → `perché`, `e` → `è` cuando la frase lo requiere).
- Selección de `il`/`lo` e `i`/`gli` (`il studente` → `lo studente`).
- Plurales de palabras terminadas en `-co/-go/-ca/-ga`, palabras duplicadas y mayúscula al inicio de frase.
- Errores de registro cotidiano en preguntas, imperativos y primera y segunda persona.
- Salida estructurada de sugerencias con `start`, `length`, `original` y `replacement` sobre el texto del usuario.
- Detección de errores aislados en frases largas con una tasa similar a la de frases cortas.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Asistente de escritura en local: el modelo se ejecuta en CPU con ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar el error y ofrecer la corrección en un editor sin enviar texto a un servidor.
- Corrección en aplicaciones móviles o de escritorio: al no requerir GPU ni API key, se puede empaquetar en una app on-device para revisar correos, mensajes y documentos en italiano.
- Revisión de textos académicos y periodísticos: corrige concordancias, acentos y preposiciones articuladas en frases largas, un registro que el modelo cubre gracias al corpus de Wikipedia y Europarl.
- Preprocesado de datos para NLP: limpiar corpus italianos de errores de concordancia y acentuación antes de usarlos en entrenamiento o evaluación de otros modelos.
- Herramientas de aprendizaje de italiano: mostrar al estudiante el error concreto (`original`/`replacement`) en lugar de reescribir la frase, lo que encaja con el enfoque de ediciones locales del modelo.
- Integración en pipelines de CI de documentación: ejecutar el modelo sobre ficheros Markdown o textos de producto para detectar erratas gramaticales de forma determinista y sin coste de API.
- Corrección de transcripciones o texto dictado: el corpus de Europarl aporta preguntas, primera y segunda persona y registro oral, útil para limpiar texto proveniente de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 y está diseñado para ejecutarse sin GPU con ONNX Runtime.
- VRAM: no aplica en el caso CPU; para ejecución en GPU no se documenta requisito de VRAM.
- GPU recomendadas: no disponible; el caso de uso declarado es CPU.
- GPU de consumo: no es necesario; el modelo está pensado para funcionar en el hardware del usuario sin tarjeta gráfica dedicada.
- Despliegue: ONNX Runtime (vía `quickstart.py`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Tamaño del repositorio: 1,4 GB, descargable con `huggingface_hub` fijando `revision="v2.1.0"`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros correctores gramaticales italianos en la información proporcionada. Como referencia estructural, el modelo se apoya en `dbmdz/bert-base-italian-xxl-cased` (MIT), pero no se documentan métricas comparativas frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| `proofbird/gector-bert-it` | no disponible | no disponible | Apache 2.0 | ONNX fp32 | GECToR sobre BERT italiano, on-device |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo corrige italiano; no soporta otros idiomas.
- Entrenamiento exclusivamente sintético: los errores provienen de reglas escritas a mano, por lo que patrones de error no cubiertos por esas reglas pueden pasar desapercibidos.
- Solo propone ediciones locales y no parafrasea; no corrige problemas de estilo, coherencia o estructura del discurso.
- Riesgo de falsos positivos en construcciones que el italiano admite de ambas formas; el autor documenta que se excluyeron variantes válidas, pero no se ofrecen métricas de precisión.
- Riesgo de alucinación limitado por el enfoque de etiquetado, aunque las sustituciones léxicas podrían introducir palabras incorrectas en contextos no vistos.
- No se documentan sesgos específicos ni evaluación de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `dbmdz/bert-base-italian-xxl-cased` tiene licencia MIT, que conviene verificar en despliegues derivados.
- La versión debe fijarse con `revision="v2.1.0"` para reproducir el comportamiento de la app; versiones anteriores permanecen bajo sus propias etiquetas.
- No se documentan requisitos de contexto máximo ni límites de longitud de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-it
- Versión fijada v2.1.0: https://huggingface.co/proofbird/gector-bert-it/tree/v2.1.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-it/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/dbmdz/bert-base-italian-xxl-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Sitio del autor: https://proofbird.app
