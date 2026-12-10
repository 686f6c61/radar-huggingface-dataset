# olaverse/YellowMIST-Switch-1.0-INN

## Resumen

YellowMIST-Switch-1.0-INN es un modelo de identificacion de idioma a nivel de palabra para texto con cambio de codigo (code-switching), es decir, mensajes en los que el hablante alterna entre dos o mas idiomas dentro de la misma frase. Lo desarrolla olaverse y esta especializado en el grupo de escrituras indicas del norte: cubre 24 lenguas (asames, bengali, hindi, marathi, nepali, punyabi, urdu en escritura devanagari, santali, bodo, manipuri, entre otras) mas una etiqueta `other` para numeros, puntuacion y simbolos. Es un modelo diminuto de 15 millones de parametros, pensado para ejecutarse en dispositivo (on-device) sobre CPU mediante ONNX Runtime.

Tecnicamente es un encoder de caracteres afinado desde `olaverse/YellowMIST-Encoder-15M-INN`, con una etiqueta por caracter que luego se promedia por palabra. Al operar a nivel de caracter prescinde de tokenizador, de modo que errores ortograficos, argot o marcas diacriticas ausentes no rompen la inferencia. La tarea es `token-classification` y la licencia es Apache 2.0.

Su relevancia practica esta en aplicaciones de chat y teclados multilingues: permite saber que idioma usa cada palabra de un mensaje mixto sin enviar datos a la nube, con un coste computacional minimo y una latencia apta para entornos moviles. El repositorio indica que el modelo se ha trasladado a `olaverse/YellowMIST-Switch-1.0` (carpeta `INN/`), aunque este repo se mantiene para versiones antiguas de la libreria `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de caracter (base: YellowMIST-Encoder-15M-INN) |
| Parametros totales | 15.008.553 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta ~250 caracteres por llamada (limite practico indicado en la model card) |
| Tipos de cuantizacion | INT8 (ONNX `model.int8.onnx`); pesos safetensors en el repo |
| Idiomas soportados | 24 lenguas indicas del norte: anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl, mas `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de un encoder de caracteres de 15M de parametros y se afina con una etiqueta por caracter, que despues se agrega promediando por palabra para producir la etiqueta final de cada termino. Esta disenado para trabajar sobre cualquier grafia: al leer caracteres no depende de un vocabulario de subpalabras, por lo que el argot, las faltas de ortografia o la ausencia de marcas tonal es no degradan el rendimiento como ocurriria con un tokenizador BPE convencional.

El entrenamiento consistio en 6.000 pasos con 64 ejemplos por paso, construidos a partir del corpus YellowMIST. La mitad de los ejemplos mixtos son texto en el idioma principal con islas de una o dos palabras de otro idioma (mayoritariamente hindi, el patron real mas comun); el resto alterna secuencias de palabras entre dos lenguas, y un 30% de los ejemplos son monolingues. Los idiomas se muestrean en proporcion al tamano de su texto elevado a 0,3, de modo que las lenguas minoritarias no quedan infrarrepresentadas. Se introdujo ruido de estilo chat: sin puntuacion y en minusculas donde la escritura distingue mayusculas. Todo el texto de entrenamiento procede del corpus YellowMIST; los conjuntos LinCE se usan solo como test y no se almacenan en el repo.

## Capacidades

- Identificacion del idioma de cada palabra en texto con cambio de codigo entre lenguas indicas del norte.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Etiquetado a nivel de caracter agregado por palabra, robusto ante errores ortograficos y ausencia de diacriticos.
- Capacidad de restringir el conjunto de idiomas candidatos mediante el parametro `langs`, lo que mejora notablemente la precision.
- Parametro `sensitivity` (0-1) para ajustar cuantas conmutaciones se detectan.
- Inferencia en CPU via ONNX Runtime, apta para dispositivos sin GPU.
- Soporte de ajuste fino adicional sobre texto propio mediante la libreria `yellowmist` y su cuaderno de entrenamiento.
- Capacidades multilingues limitadas al grupo indico del norte; no cubre otras familias linguisticas.

## Casos de uso

- Teclados y correctores multilingues en movil: el modelo etiqueta cada palabra del mensaje del usuario para que el teclado active el diccionario y las sugerencias del idioma correcto sin enviar texto a servidores externos, gracias a sus 15M de parametros y su ejecucion en CPU.
- Moderacion y analisis de chat en comunidades multilingues: permite segmentar por idioma mensajes que mezclan hindi con ingles o nepali con bengali, util para dirigir cada fragmento al filtro o al modelo de comprension adecuado.
- Enrutamiento en pipelines de NLP: antes de pasar un texto a un modelo mayor (traduccion, resumen, analisis de sentimiento), el sistema usa YellowMIST-Switch para saber que tramos estan en que lengua y aplicar el recurso apropiado a cada uno.
- Transcripcion y subtitulado: en grabaciones donde el hablante alterna lenguas, el modelo ayuda a etiquetar por idioma los segmentos de texto ASR para generar subtitulos con el idioma correcto por palabra.
- Investigacion sociolinguistica: permite cuantificar la frecuencia y la posicion de las conmutaciones de codigo en corpus de conversaciones, con una F1 de 0,871 en puntos de cambio sobre texto sintetico retenido.
- Procesamiento local en entornos con privacidad estricta: al ejecutarse on-device con ONNX Runtime, encaja en aplicaciones sanitarias, legales o gubernamentales donde el texto no puede salir del dispositivo.
- Preprocesamiento para busqueda y recuperacion: etiquetar por idioma cada termino de una consulta mixta permite aplicar analizadores y stemming distintos por segmento antes de indexar o buscar.

## Benchmarks y rendimiento

| Conjunto | Precision por palabra | F1 de puntos de cambio | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos retenidos) | 91,7% | 0,871 | no disponible |
| Mensajes etiquetados a mano, idiomas indicados | 98,2% | 1,000 | 90,9% |
| Mensajes etiquetados a mano, sin pista de idioma | 92,7% | 0,889 | 63,6% |

La model card advierte que el conjunto de mensajes etiquetados a mano es pequeno, por lo que variaciones de unos pocos puntos deben tratarse como ruido. No existe un conjunto publico de evaluacion de code-switching que cubra un par dentro de este grupo de lenguas.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; con cuantizacion INT8 el modelo ocupa del orden de decenas de MB en memoria.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU.
- Cabe en cualquier GPU de consumo y en dispositivos moviles; tambien en CPU sin aceleracion.
- Opciones de despliegue: ONNX Runtime (recomendado, via libreria `yellowmist` en Python, JavaScript o CLI), PyTorch para ajuste fino, exportacion a ONNX incluida en el flujo de entrenamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el limite practico es de ~250 caracteres por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-INN | 15M | ~250 caracteres/llamada | Identificacion de idioma por palabra (indico norte) | Apache 2.0 | Hugging Face, ONNX, on-device |
| YellowMIST-Encoder-15M-INN (modelo base) | 15M | no disponible | Encoder de caracteres generico | no disponible | Hugging Face |
| YellowMIST-Switch-1.0 (repo consolidado) | no disponible | no disponible | Identificacion de idioma por palabra (multiples grupos) | Apache 2.0 | Hugging Face |
| Modelos de identificacion de idioma tipo fastText / CLD3 | no disponible | nivel de documento o frase | Identificacion de idioma global | varía | Librerias locales |

La comparacion con modelos de identificacion de idioma clasicos es cualitativa: los detectores tipo fastText o CLD3 operan a nivel de frase o documento y no resuelven el etiquetado por palabra en texto mixto, que es la tarea especifica de este modelo. No se dispone de cifras de benchmarks comparativos publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada al grupo indico del norte; no reconoce lenguas de otras familias ni escrituras fuera de este conjunto.
- El limite practico de ~250 caracteres por llamada obliga a trocear textos largos.
- El conjunto de evaluacion con mensajes etiquetados a mano es muy pequeno, por lo que las cifras de precision deben tomarse con cautela.
- Sin pista de idiomas (`langs`), la precision cae de forma notable: 92,7% frente a 98,2% por palabra y 63,6% frente a 90,9% de mensaje completo correcto.
- No hay conjunto publico de evaluacion de code-switching para pares dentro de este grupo, lo que dificulta la comparacion objetiva con otros sistemas.
- El modelo se ha trasladado a otro repositorio; las versiones nuevas de la libreria cargan desde `olaverse/YellowMIST-Switch-1.0`, por lo que este repo puede quedar desactualizado.
- Riesgo de confusion entre lenguas cercanas o de escritura compartida (por ejemplo, variedades que usan devanagari), especialmente en palabras cortas o aisladas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST si se redistribuyen datos derivados.
- No se han documentado sesgos especificos; la model card no incluye analisis de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-INN
- Repositorio consolidado: https://huggingface.co/olaverse/YellowMIST-Switch-1.0
- Carpeta INN del repositorio consolidado: https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/INN
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INN
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
