# olaverse/YellowMIST-Punct-1.0-AMR

## Resumen

YellowMIST-Punct-1.0-AMR es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por olaverse. Se trata de un fine-tuning del encoder de caracteres YellowMIST-Encoder-15M-AMR, con 15.023.895 parámetros totales, orientado a texto en escritura latina de lenguas de América. Su función es tomar texto sin puntuación ni mayúsculas —típico de salidas de reconocimiento automático del habla o de mensajes de chat rápidos— y devolver la puntuación y las mayúsculas correspondientes a cada idioma.

El modelo se distribuye como un clasificador de tokens (token-classification) con dos cabezas: una que predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que decide si el carácter va en mayúscula. Al operar a nivel de carácter, no depende de un tokenizador, de modo que grafías inusuales o la ausencia de marcas diacríticas no rompen el procesamiento. Cubre 22 lenguas de América en escritura latina, entre ellas inglés, náhuatl, quechua, guaraní, criollo haitiano, papiamento y toki pona.

Su relevancia actual radica en su tamaño reducido (15M de parámetros, repo de 0,4 GB) y su orientación a ejecución en dispositivo (on-device) mediante ONNX Runtime en CPU, lo que lo hace adecuado para integrarse en aplicaciones de transcripción y chat sin depender de infraestructura de GPU. La model card reporta un F1 medio de puntuación del 53,9 % y de mayúsculas del 68,1 % sobre documentos web reservados, y supera a un XLM-RoBERTa unas 18 veces mayor en inglés (75,7 % frente a 48,2 % en puntuación).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificación de tokens: puntuación y mayúsculas |
| Parámetros totales | 15.023.895 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 255 caracteres por fragmento (el texto más largo se corta por espacios) |
| Tipos de cuantización | ONNX int8 (model.int8.onnx); no se detallan otras variantes |
| Idiomas soportados | 22 lenguas de América en escritura latina: agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (model.int8.onnx) |

## Arquitectura y entrenamiento

El modelo parte de YellowMIST-Encoder-15M-AMR, un encoder de caracteres de 15M de parámetros, al que se añaden dos cabezas pequeñas de clasificación: una predice el signo de puntuación que sigue a cada carácter entre cinco clases (ninguno, punto, coma, interrogación, exclamación) y otra determina si el carácter es mayúscula. Al leer caracteres en lugar de subpalabras, evita los problemas de tokenización con grafías no estándar y funciona con lenguas de pocos recursos.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20M de caracteres por lengua), con la puntuación eliminada y el texto en minúsculas como entrada. Las lenguas se muestrearon en proporción al tamaño de su texto elevado a la potencia 0,3, lo que equilibra la representación de lenguas minoritarias frente a las mayoritarias. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, corchetes y guiones se dejan intactos. La model card no detalla el uso de RLHF ni DPO.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado tras cada carácter (punto, coma, interrogación, exclamación) según la lengua.
- Restauración de mayúsculas (truecasing): decide qué caracteres van en mayúscula cuando la escritura lo permite.
- Procesamiento a nivel de carácter: robusto ante grafías inusuales y ausencia de marcas diacríticas.
- Soporte multilingüe para 22 lenguas de América en escritura latina.
- Uso de signos propios de cada lengua mediante el fichero punct.json (glifos por idioma).
- Ejecución en dispositivo con ONNX Runtime en CPU.
- Integración mediante la librería yellowmist (Python, JavaScript y CLI).
- No soporta tool calling, agentes, visión ni audio; es un modelo especializado en etiquetado de tokens.

## Casos de uso

- Postprocesado de transcripciones de voz: tras un sistema de reconocimiento automático del habla que devuelve texto sin puntuar, el modelo restaura puntos, comas y mayúsculas en lenguas como inglés, náhuatl o quechua, mejorando la legibilidad sin coste de GPU.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben en minúsculas y sin puntuación, el modelo añade la puntuación y mayúsculas propias de la lengua antes de mostrar o archivar el texto.
- Preparación de corpus para entrenamiento: al limpiar y normalizar texto de lenguas minoritarias de América, el modelo devuelve una versión puntuada y con mayúsculas que puede servir como dato de referencia.
- Accesibilidad y lectura fácil: para usuarios que requieren texto bien segmentado, el modelo mejora la legibilidad de subtítulos y notas generadas automáticamente.
- Aplicaciones móviles y de borde: gracias a sus 15M de parámetros y su ejecución en CPU vía ONNX Runtime, puede integrarse en apps sin conexión para puntuar texto localmente.
- Enriquecimiento de datos lingüísticos: para proyectos de documentación de lenguas indígenas americanas, el modelo aporta puntuación y mayúsculas coherentes con la lengua tratada.
- Integración en pipelines de NLP: como paso previo a análisis sintáctico o traducción, restaura la puntuación que los modelos posteriores esperan encontrar.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (entrada en minúsculas y sin puntuación; F1 de puntuación cuenta un signo como correcto solo si es el signo correcto en la posición correcta). Medias globales: F1 de puntuación 53,9 % y F1 de mayúsculas 68,1 %.

Comparativa con XLM-RoBERTa (1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase), unas 18 veces mayor, en las lenguas cubiertas por ambos:

| Lengua | Puntuación (este modelo) | Puntuación (XLM-R) | Mayúsculas (este modelo) | Mayúsculas (XLM-R) |
|---|---|---|---|---|
| eng_Latn | 75,7 % | 48,2 % | 92,3 % | 74,8 % |

Resultados por lengua (F1 de puntuación / F1 de mayúsculas / marcas en test):

| Lengua | Puntuación F1 | Mayúsculas F1 | Marcas en test |
|---|---|---|---|
| gcf_Latn | 34,1 % | 48,0 % | 2136 |
| quy_Latn | 53,1 % | 43,0 % | 1833 |
| gug_Latn | 25,5 % | 54,2 % | 1818 |
| eng_Latn | 72,3 % | 92,2 % | 1663 |
| hat_Latn | 46,8 % | 65,2 % | 1440 |
| pap_Latn | 59,4 % | 82,1 % | 1316 |
| kal_Latn | 65,9 % | 82,4 % | 859 |
| tok_Latn | 80,9 % | 84,5 % | 760 |
| tlh_Latn | 47,8 % | 94,4 % | 617 |
| tzh_Latn | 37,5 % | 46,4 % | 416 |
| arn_Latn | 44,3 % | 69,3 % | 408 |
| quz_Latn | 43,8 % | 44,0 % | 252 |
| yua_Latn | 61,4 % | 73,7 % | 192 |
| lfn_Latn | 82,6 % | 80,9 % | 142 |
| nah_Latn | 34,9 % | 66,7 % | 95 |
| srn_Latn | 25,2 % | 42,9 % | 92 |
| ayr_Latn | 53,0 % | 53,9 % | 66 |
| qup_Latn | 45,9 % | 81,2 % | 64 |
| guc_Latn | 39,3 % | 67,6 % | 28 |
| avk_Latn | 91,9 % | 95,0 % | 18 |
| jbo_Latn | 87,5 % | no disponible | 17 |
| atj_Latn | 53,3 % | 63,2 % | 9 |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula en GPU; pensado para CPU. El modelo int8 ONNX ocupa una fracción de los 0,4 GB del repo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer sirve si se desea acelerar, pero no es el objetivo del modelo.
- Cabe en cualquier GPU consumer y en dispositivos de borde (móviles, Raspberry Pi) dado su tamaño de 15M de parámetros.
- Opciones de despliegue: ONNX Runtime (recomendado, con model.int8.onnx), librería yellowmist (Python, JavaScript y CLI), y pesos PyTorch/safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación eng | Mayúsculas eng | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AMR | 15M | 255 caracteres | 75,7 % | 92,3 % | apache-2.0 | Hugging Face, ONNX, on-device |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (XLM-R, ~18x mayor) | no disponible | 48,2 % | 74,8 % | no disponible | Hugging Face |
| YellowMIST-Punct-1.0 (repo principal) | 15M | 255 caracteres | mismos ficheros | mismos ficheros | apache-2.0 | Hugging Face (carpeta AMR/) |

## Limitaciones y advertencias

- El modelo se ha trasladado al repo olaverse/YellowMIST-Punct-1.0 (carpeta AMR/); este repo se mantiene solo para versiones antiguas de la librería yellowmist.
- Ventana de contexto muy corta: máximo 255 caracteres por fragmento; el texto más largo debe cortarse por espacios.
- Rendimiento desigual entre lenguas: F1 de puntuación desde el 25,2 % (srn_Latn) hasta el 91,9 % (avk_Latn); las lenguas con pocas marcas en test ofrecen métricas poco fiables.
- Solo cubre escritura latina y lenguas de América; no soporta otras escrituras ni regiones.
- Los signos `;` y `:` se aprenden como comas; comillas, corchetes y guiones se dejan intactos, lo que puede no ajustarse a convenciones editoriales estrictas.
- No es un modelo generativo: no produce texto nuevo ni razona; solo etiqueta caracteres.
- Riesgo de errores en mayúsculas y puntuación en textos ambiguos o con nombres propios; conviene validar en producción.
- Licencia apache-2.0, que permite uso comercial, pero no se detallan sesgos específicos ni garantías del autor.
- No se han publicado datos de latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AMR
- Repo principal: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta AMR: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/AMR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AMR
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
