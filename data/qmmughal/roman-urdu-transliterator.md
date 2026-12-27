# qmmughal/roman-urdu-transliterator

## Resumen

Roman Urdu Transliterator (v3) es un modelo de transliteracion entrenado desde cero que convierte texto en roman urdu de estilo chat (por ejemplo, "mujhe kal office jana hai") a escritura urdu (اردو). Lo desarrolla Qaiser Mehmood (92 Logics) y forma parte de la coleccion Urdu Open NLP Suite publicada en Hugging Face bajo el identificador `qmmughal/roman-urdu-transliterator`.

Se trata de un transformer encoder-decoder a nivel de caracter con 16.630.356 parametros, entrenado en PyTorch sin pesos preentrenados, sobre 397.514 pares construidos a partir del dataset `qmmughal/urdu-open-lexicon` y de una lista de prestamos ingleses escrita a mano. La version v3 mantiene los pesos de v2 e incorpora dos capas de reglas en `ru_common.py`: un mapa de abreviaturas de entrada y correcciones condicionales de salida.

Es relevante porque el roman urdu es la forma dominante en que millones de hablantes escriben urdu en mensajes y redes sociales, y la transliteracion automatica a escritura nativa es un paso previo habitual para tareas de PLN en urdu. El modelo reporta un 72,1 % de exact match y un CER de 0,032 sobre el conjunto de prueba `roman_urdu_chat_test`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de caracter |
| Parametros totales | 16.630.356 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur (urdu); entrada en roman urdu de estilo chat |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder a nivel de caracter entrenado desde cero en PyTorch, sin inicializacion desde pesos preentrenados. La inferencia se realiza con decodificacion por haz (`beam_decode()`, beam 4 en la evaluacion reportada) y se expone mediante la funcion `transliterate()` de `ru_common.py`, que anade el preprocesado y las reglas de la version v3.

El entrenamiento uso 397.514 pares derivados de la revision `fd4930df` de `qmmughal/urdu-open-lexicon`: palabras, frases, prestamos, nombres y oraciones de ejemplo, junto con oraciones sinteticas y ruido de ortografia generado a partir de ellos. Se anadio una lista de prestamos ingleses escrita a mano (1.670 palabras y frases con 3.253 grafias romanas de chat, CC BY-SA 4.0) que aporta pares de palabras, marcos cortos alrededor de prestamos y prestamos insertados en oraciones sinteticas. El dataset fuente deriva de Wiktionary en ingles y urdu (CC BY-SA 4.0). Se eliminaron las filas que coincidian o contenian una oracion de `roman_urdu_chat_test` (quedaron 0). No se menciona uso de RLHF ni DPO.

La innovacion de la version v3 no esta en los pesos, que son los de v2, sino en dos capas de reglas: un mapa de abreviaturas en la entrada (titulos como *dr.*, *mr.*, *mrs*, *prof.*, *eng.*, *etc.*, y *plz*/*pls*) y unas 50 correcciones condicionales de salida para errores ortograficos frecuentes de v2. Llamando a `transliterate(..., rules=False)` se obtiene la salida plana de v2.

## Capacidades

- Transliteracion de roman urdu de estilo chat a escritura urdu a nivel de caracter.
- Procesado de lineas con varias oraciones: `predict.py` las separa, convierte cada una y une los resultados.
- Conversion por fragmentos de oraciones muy largas.
- Preservacion de numeros, horas, porcentajes y numeros de telefono tal como se escriben (los digitos occidentales se copian de la entrada, no los genera el modelo).
- Manejo de abreviaturas de titulos mediante el mapa de la capa de reglas v3.
- No se documentan capacidades de generacion libre, razonamiento, codigo, vision, tool calling ni modo de pensamiento.

## Casos de uso

- Normalizacion de mensajes de chat para PLN en urdu: convertir roman urdu a escritura nativa antes de aplicar analisis morfologico, etiquetado o busqueda, de modo que los pipelines existentes para urdu puedan procesar texto escrito informalmente.
- Moderacion de contenido en redes sociales: transliterar publicaciones en roman urdu a urdu para pasarlas por clasificadores de toxicidad o filtros entrenados en escritura nativa.
- Indexacion y busqueda: llevar a escritura urdu los comentarios y titulos en roman urdu de una base de datos para unificar la indexacion con el resto del corpus en urdu.
- Preprocesado de encuestas y formularios: convertir respuestas abiertas escritas en roman urdu a urdu antes de un analisis cualitativo o de un etiquetado automatico.
- Traduccion asistida: usar la transliteracion como paso previo a un sistema de traduccion urdu-ingles, ya que la mayoria de los modelos de traduccion para urdu esperan escritura nativa.
- Limpieza de corpus para entrenamiento: normalizar grandes volumenes de texto roman urdu recogido de foros y chats para construir datasets en urdu con ortografia consistente.
- Procesamiento local en CPU: al ser un modelo de 16,6 millones de parametros en PyTorch, puede ejecutarse en CPU sin GPU, lo que permite integrarlo en servicios ligeros o en entornos sin acelerador.

## Benchmarks y rendimiento

Evaluado sobre las 850 filas de la configuracion `roman_urdu_chat_test` de `qmmughal/urdu-open-lexicon` con el script de puntuacion del dataset (beam 4), a traves de `transliterate()` en CPU:

| Sistema | Exact match | CER | Exact match ignorando puntuacion urdu |
|---|---|---|---|
| Busqueda en diccionario | 0,0 % | 0,824 | no disponible |
| Modelo v1 | 8,2 % | 0,197 | no disponible |
| Modelo v2 | 54,2 % | 0,048 | 60,4 % |
| v3 (pesos v2 + reglas) | 72,1 % | 0,032 | 81,6 % |

Exact match por tipo de grafia (v2 frente a v3):

| Tipo de grafia | Filas | v2 | v3 |
|---|---:|---:|---:|
| canonica | 205 | 66,3 % | 86,3 % |
| grafia alternativa | 232 | 51,7 % | 71,1 % |
| mixta | 203 | 49,3 % | 68,5 % |
| omision de vocal | 165 | 58,2 % | 73,3 % |
| mayusculas o puntuacion | 21 | 0,0 % | 0,0 % (57,1 % a 71,4 % ignorando puntuacion) |
| vocal doblada | 10 | 90,0 % | 90,0 % |
| abreviatura | 8 | 0,0 % | 12,5 % |
| espaciado | 5 | 0,0 % | 20,0 % |
| numerales como palabras | 1 | 0,0 % | 0,0 % |

Otros datos reportados: las reglas de v3 corrigieron 152 filas y no rompieron ninguna en este conjunto de prueba; ignorando puntuacion urdu, el CER de v2 es 0,042 y el de v3 es 0,026; v2 produce la misma salida para todas las grafias de una misma oracion en el 39,5 % de los grupos, y acierta todas las grafias en el 30,7 % de los grupos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 16,6 millones de parametros en precision completa el modelo ocupa del orden de decenas de MB, y el repositorio completo son 0,1 GB.
- GPU recomendadas: no se especifican; el autor evalua en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el tamano del modelo.
- Opciones de despliegue: descarga con `huggingface_hub` y ejecucion con `predict.py` (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Existe una demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match en `roman_urdu_chat_test` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roman Urdu Transliterator v3 | 16,6 M | no disponible | 72,1 % (81,6 % ignorando puntuacion) | CC BY-SA 4.0 | pesos PyTorch y Space |
| Roman Urdu Transliterator v2 | 16,6 M | no disponible | 54,2 % (60,4 % ignorando puntuacion) | CC BY-SA 4.0 | mismos pesos que v3 sin reglas |
| Roman Urdu Transliterator v1 | no disponible | no disponible | 8,2 % | CC BY-SA 4.0 | version anterior |
| Busqueda en diccionario | no aplica | no aplica | 0,0 % | no disponible | baseline del dataset |

No se dispone de datos de otros modelos de transliteracion roman urdu en la informacion proporcionada.

## Limitaciones y advertencias

- La mayoria de las oraciones de entrenamiento son sinteticas y solo ligeramente gramaticales.
- Las palabras inglesas ausentes del lexico se escriben a menudo de forma incorrecta en urdu.
- Palabras roman cortas o ambiguas pueden mapearse a la palabra urdu equivocada (por ejemplo, *kam*: کم o کام).
- Las oraciones de prueba se escribieron para el benchmark y no son mensajes reales de usuarios.
- Los numeros se mantienen en digitos occidentales (3 sigue siendo 3, no تین) y se copian de la entrada, no los escribe el modelo.
- Los titulos se gestionan con el mapa de abreviaturas de v3 (*dr.*, *mr.*, *mrs*, *prof.*); un *dr* suelto antes de una palabra como *ka* se deja tal cual, porque *dar* puede significar puerta.
- La lista de prestamos escrita a mano cubre aproximadamente el 89 % de los tokens etiquetados como ingleses en `roman_urdu_chat_test`, por lo que las mejoras en vocabulario ingles de ese conjunto pueden sobrestimar el rendimiento con vocabulario nunca visto.
- Las reglas de v3 se escribieron observando los errores de v2 sobre el mismo conjunto de prueba, de modo que las cifras de v3 son optimistas y seran menores en texto nuevo. El conjunto de prueba se uso ademas para elegir entre versiones de modelo; esta previsto un conjunto de prueba congelado nuevo.
- Las divisiones de otras configuraciones del dataset fuente y `names_loanwords_test` se usaron en entrenamiento, por lo que no sirven como prueba justa.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual; conviene revisar las obligaciones antes de un uso comercial o de integrar el modelo en un producto derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmmughal/roman-urdu-transliterator
- Dataset: https://huggingface.co/datasets/qmmughal/urdu-open-lexicon
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/qmmughal/roman-urdu-transliterator
- Coleccion Urdu Open NLP Suite: https://huggingface.co/collections/qmmughal/urdu-open-nlp-suite-6b29fd1ddb19b86952673e0f
