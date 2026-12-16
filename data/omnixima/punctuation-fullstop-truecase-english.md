# omnixima/punctuation-fullstop-truecase-english

## Resumen

`omnixima/punctuation-fullstop-truecase-english` es un repositorio espejo (mirror) de dos ficheros del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_english`, mantenido por el autor Omnixima para su uso en Kothon, una aplicacion de dictado offline. El modelo realiza tres tareas sobre texto en ingles sin puntuar: insercion de signos de puntuacion, true-casing (restauracion de mayusculas y minusculas) y deteccion de limites de frase.

No es un modelo generativo de lenguaje, sino un modelo discriminativo secuencial de etiquetado (token classification) que se distribuye en formato ONNX junto con un modelo de SentencePiece (`spe_32k_lc_en.model`) de vocabulario de 32.000 tokens. Su relevancia practica radica en que permite reconstruir puntuacion y mayusculas en transcripciones ASR en el propio dispositivo, sin conexion a red ni dependencias de servicios en la nube.

El repositorio ocupa aproximadamente 0,2 GB y se publica bajo licencia Apache-2.0. El modelo base pertenece a 1-800-BAD-CODE y este espejo no introduce modificaciones: replica ficheros concretos de la revision `b26fd1c40e88678859048898218ea4edcc24c84a`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de etiquetado secuencial; la model card remite a la del modelo original) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`punct_cap_seg_en.onnx`) y modelo SentencePiece (`spe_32k_lc_en.model`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card del espejo remite explicitamente a la model card del modelo original `1-800-BAD-CODE/punctuation_fullstop_truecase_english` para conocer como funciona y como fue entrenado. Por los artefactos publicados se deduce que se trata de un modelo de etiquetado por token que consume texto tokenizado con SentencePiece (vocabulario de 32.000 tokens, en minusculas) y predice, para cada token, etiquetas de puntuacion, capitalizacion y limite de frase.

Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO, algo poco habitual en un modelo de estas caracteristicas. Los unicos datos verificables son los hashes SHA-256 de los dos ficheros distribuidos: `dd922d459da618cd324280889740608b76fb3e9e61d3f402291be1251f91421b` para `punct_cap_seg_en.onnx` y `9e86d0263de80b3b68327a21f5350c8cdf846e4c4400253c9baf05e3d44871c3` para `spe_32k_lc_en.model`.

## Capacidades

- Insercion de signos de puntuacion en texto en ingles sin puntuar (comas, puntos, signos de interrogacion y exclamacion, entre otros).
- True-casing: restauracion de mayusculas y minusculas, incluidas mayusculas iniciales de frase y nombres propios.
- Deteccion de limites de frase (sentence boundary detection), util para segmentar transcripciones largas.
- Ejecucion en local mediante ONNX Runtime, sin necesidad de conexion a internet.
- Integracion con SentencePiece para la tokenizacion de entrada.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Puntuacion de transcripciones ASR en aplicaciones de dictado offline: el modelo recibe la salida en minusculas y sin puntuar del reconocedor de voz y devuelve el texto con puntuacion, mayusculas y frases delimitadas, todo en el dispositivo. Es el caso de uso para el que se creo este espejo en Kothon.
- Segmentacion de subtitulos y transcripciones largas: la deteccion de limites de frase permite dividir un flujo continuo de texto en unidades oracionales para generar subtitulos o parrafos legibles.
- Preprocesado de corpus para entrenamiento de modelos de lenguaje: textos extraidos de fuentes sin formato (chats, OCR, ASR) pueden normalizarse con puntuacion y capitalizacion coherentes antes de incorporarlos a un dataset.
- Limpieza de texto para motores de busqueda o indexacion: la restauracion de mayusculas y la segmentacion en frases mejoran la calidad de indices y de fragmentos mostrados en resultados.
- Normalizacion de notas de voz transcritas en aplicaciones de productividad: el texto dictado se convierte en parrafos con puntuacion correcta antes de guardarse o enviarse por correo.
- Postprocesado en pipelines de accesibilidad: transcripciones en tiempo real para personas con discapacidad auditiva que necesitan texto legible y bien segmentado.
- Etiquetado auxiliar en tareas de NLP: la salida de limites de frase y capitalizacion puede alimentar heuristicas de extraccion de entidades o de division de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 0,2 GB, por lo que la huella en memoria es del orden de cientos de megabytes, compatible con CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de etiquetado, la inferencia en CPU es la opcion natural y no requiere GPU dedicada.
- Cabe en cualquier GPU consumer, e incluso en dispositivos moviles, dado el tamano del artefacto.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion directa en aplicaciones de escritorio o moviles; no se documentan soportes para vLLM, TGI, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `omnixima/punctuation-fullstop-truecase-english` (espejo) | Puntuacion, true-casing y limites de frase | en | ONNX + SentencePiece | Apache-2.0 | Hugging Face (espejo) |
| `1-800-BAD-CODE/punctuation_fullstop_truecase_english` (original) | Puntuacion, true-casing y limites de frase | en | no disponible en esta ficha | Apache-2.0 (segun el espejo) | Hugging Face |
| Otros modelos de restauracion de puntuacion (por ejemplo, variantes basadas en XLM-R o BERT multilingues) | Puntuacion y true-casing | multi | PyTorch / ONNX | variable | Hugging Face |

La comparativa se limita al modelo original y a la categoria generica de modelos de restauracion de puntuacion; no se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo cubre ingles: cualquier texto en otro idioma producira resultados incorrectos o sin sentido.
- Es un espejo sin modificaciones; los errores, sesgos o limitaciones del modelo original se heredan integramente.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad; no hay garantias cuantitativas de precision.
- Al ser un modelo de etiquetado, no genera texto nuevo, pero puede insertar puntuacion erronea en entradas atipicas (jerga, siglas, nombres propios, dominios tecnicos).
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribucion a 1-800-BAD-CODE y revisar la model card original para conocer condiciones y detalles de entrenamiento.
- La longitud maxima de entrada no esta documentada; en produccion conviene trocear textos largos y verificar el comportamiento en los bordes de cada fragmento.
- No se documentan variantes cuantizadas ni requisitos de version de ONNX Runtime; conviene validar la compatibilidad del runtime antes de desplegar.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/omnixima/punctuation-fullstop-truecase-english
- Modelo original: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
- Proyecto Kothon: https://github.com/Omnixima/kothon
