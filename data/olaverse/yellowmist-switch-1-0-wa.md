# olaverse/YellowMIST-Switch-1.0-WA

## Resumen

YellowMIST-Switch-1.0-WA es un modelo de identificacion de idioma a nivel de palabra disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes en los que el hablante alterna entre dos o mas lenguas dentro de una misma frase. Lo desarrolla el laboratorio Olaverse Labs y esta especializado en 25 lenguas de Africa Occidental en escritura latina (yoruba, hausa, ibo, wolof, twi, fon, ewe, entre otras) mas ingles, con una etiqueta adicional `other` para numeros, puntuacion y simbolos.

El modelo se construye sobre YellowMIST-Encoder-15M-WA, un encoder de caracteres de 15 millones de parametros, y se afina con una etiqueta por caracter que luego se promedia por palabra. Al operar a nivel de caracter prescinde de tokenizador, de modo que erratas, ausencia de marcas de tono, jerga o grafias no estandar no rompen el analisis. Es un modelo diminuto pensado para ejecucion en dispositivo (on-device) mediante ONNX Runtime en CPU.

Su relevancia actual reside en cubrir un nicho practico poco atendido: la identificacion de lengua en contexto multilingue africano real, donde los hablantes mezclan lenguas locales con ingles o frances de forma habitual. Con 15 millones de parametros y licencia Apache 2.0, es viable integrarlo en aplicaciones moviles o de escritorio sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-WA) |
| Parametros totales | 15.025.514 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | INT8 (model.int8.onnx); pesos en safetensors y ONNX |
| Idiomas soportados | bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor, mas `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluye variante INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15 millones de parametros que procesa la secuencia de entrada a nivel de caracter y emite una etiqueta de lengua por caracter; la prediccion final por palabra se obtiene promediando los logits de los caracteres que la componen. Esta decision de diseno elimina la dependencia de un tokenizador y hace el modelo robusto ante grafias irregulares, ausencia de diacriticos y ruido tipico de chat.

El afinado se realizo durante 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mezclados consisten en texto en una lengua principal con islas de una o dos palabras de otra lengua (mayoritariamente ingles), que es el patron real mas frecuente; el resto alterna tramos de palabras entre dos lenguas y un 30% de los ejemplos son monolingues. Las palabras inglesas incrustadas en parrafos de otras lenguas se etiquetan como ingles comparando su frecuencia relativa en ambos idiomas en lugar de asignarles la lengua del parrafo. Las lenguas se muestrean proporcionalmente al tamano de su corpus elevado a 0,3 para no infrarepresentar las lenguas pequenas. Se anadio ruido estilo chat: minusculas, ausencia de puntuacion y, en grupos de escritura latina, omision de marcas de tono. Los conjuntos LinCE se usaron solo como test y no se almacenan en el repositorio.

## Capacidades

- Identificacion de lengua a nivel de palabra en texto con cambio de codigo.
- Deteccion de puntos de cambio de lengua (switch points) dentro de una frase.
- Funcionamiento sin tokenizador: tolera erratas, jerga y grafias no estandar.
- Robustez ante ausencia de marcas de tono y texto en minusculas sin puntuacion.
- Restriccion opcional al conjunto de lenguas que escribe el usuario mediante el parametro `langs`, lo que mejora la precision.
- Parametro `sensitivity` (0-1) para ajustar cuantos cambios de lengua se detectan.
- Etiqueta `other` para numeros, puntuacion y simbolos.
- Ejecucion en CPU via ONNX Runtime, apta para dispositivo.
- No soporta tool calling, agentes, vision ni audio: es un modelo de clasificacion de tokens.

## Casos de uso

- Normalizacion linguistica en aplicaciones de chat multilingue: antes de enviar un mensaje a un traductor o a un motor de busqueda, el modelo etiqueta cada palabra con su lengua para enrutar cada tramo al recurso adecuado (por ejemplo, traducir solo las islas en ingles y dejar intacto el yoruba).
- Moderacion de contenido en redes sociales de Africa Occidental: permite separar las lenguas presentes en un comentario para aplicar filtros o modelos de toxicidad especificos por idioma, algo imposible con detectores de lengua a nivel de frase.
- Analitica de uso linguistico: agregar estadisticas de que lenguas se mezclan y con que frecuencia en un corpus de mensajes, gracias a la deteccion de switch points y a la etiqueta por palabra.
- Preprocesado para TTS y ASR: marcar que palabras de una transcripcion estan en una lengua local y cuales en ingles para seleccionar el modelo de sintesis o pronunciacion correcto por segmento.
- Busqueda y recuperacion de informacion multilingue: indexar documentos por lengua de cada termino para mejorar la recuperacion cuando el usuario consulta mezclando lenguas.
- Correccion ortografica y normalizacion: identificar la lengua de cada palabra para aplicar el diccionario o las reglas de normalizacion (por ejemplo, restauracion de tonos) adecuadas.
- Aplicaciones moviles offline: al pesar unos 0,3 GB en el repositorio y ejecutarse en CPU con ONNX Runtime INT8, puede integrarse en apps sin conexion ni GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Conjunto | Precision por palabra | F1 de switch points | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos reservados) | 94,6% | 0,849 | no disponible |
| Mensajes etiquetados a mano, lenguas indicadas | 88,2% | 0,667 | 56,2% |
| Mensajes etiquetados a mano, sin pista de lengua | 76,3% | 0,698 | 43,8% |

El conjunto de mensajes etiquetados a mano consta de 16 mensajes cortos, por lo que el autor advierte que variaciones de pocos puntos son ruido. No existe un conjunto publico de test de code-switching que cubra un par de lenguas dentro de este grupo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo INT8 ocupa del orden de decenas de MB en memoria y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU solo tendria sentido para lotes masivos.
- Cabe en cualquier dispositivo consumer, incluidos moviles y Raspberry Pi.
- Despliegue: ONNX Runtime (recomendado), libreria `yellowmist` (Python, npm o CLI), y exportacion a ONNX para integracion propia.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; al ser un encoder de 15M sobre secuencias de unos 250 caracteres, la inferencia es de orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-WA | 15M | ~250 caracteres | Identificacion de lengua por caracter/palabra, 25 lenguas de Africa Occidental | Apache 2.0 | Hugging Face, ONNX |
| YellowMIST-Switch-1.0 (repo agregado) | 15M por variante regional | ~250 caracteres | Version consolidada con subcarpetas por region | Apache 2.0 | Hugging Face |
| Detectores de lengua a nivel de frase (p. ej. fastText lid.176, CLD3) | del orden de millones | variable | Clasificacion por frase, no por palabra | variable | ampliamente disponibles |

No se dispone de datos de benchmarks comparativos directos con estos detectores en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion manual es muy pequeno (16 mensajes), por lo que las metricas tienen alta varianza.
- No hay conjunto publico de test de code-switching para pares de lenguas de este grupo, lo que limita la validacion externa.
- La ventana es de aproximadamente 250 caracteres por llamada; textos mas largos deben trocearse.
- La precision cae notablemente sin pista de lenguas (76,3% frente a 88,2%): en produccion conviene indicar siempre las lenguas del usuario.
- Solo cubre lenguas de Africa Occidental en escritura latina; no sirve para otras regiones ni escrituras.
- Riesgo de confusion entre lenguas cercanas o poco representadas, mitigado parcialmente por el muestreo ponderado pero no eliminado.
- El modelo esta marcado como movido al repositorio `olaverse/YellowMIST-Switch-1.0` (carpeta `WA/`); este repositorio se mantiene solo para versiones antiguas de la libreria.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en dominios no representados en el corpus YellowMIST.
- No es un modelo generativo: no produce texto, solo etiquetas de lengua; no debe usarse para tareas de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-WA
- Repositorio consolidado: https://huggingface.co/olaverse/YellowMIST-Switch-1.0 (carpeta `WA/`: https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/WA)
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-WA
- Repositorio de la libreria y notebooks: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
