# olaverse/YellowMIST-Switch-1.0-ET

## Resumen

YellowMIST-Switch-1.0-ET es un modelo de identificacion de idioma a nivel de palabra (token-classification) disenado especificamente para texto con cambio de codigo (code-switching) en el que las lenguas alternan dentro de una misma frase. Lo desarrolla olaverse (Olaverse Labs) y cubre el grupo de escritura etiopica (Ge'ez): amharico (amh) y tigrina (tir), mas una etiqueta `other` para numeros, puntuacion y simbolos. Es, por tanto, una pieza de infraestructura linguistica mas que un modelo generativo: su funcion es etiquetar que lengua corresponde a cada palabra de un texto mixto.

Tecnicamente es un encoder de caracteres de aproximadamente 15 millones de parametros (14.978.451 segun los pesos en safetensors), afinado desde `olaverse/YellowMIST-Encoder-15M-ET` con una etiqueta por caracter que luego se promedia por palabra. Al operar a nivel de caracter prescinde del tokenizador, de modo que jerga, faltas de ortografia o marcas diacriticas ausentes no rompen la segmentacion. Esta pensado para ejecucion en dispositivo (on-device) mediante ONNX Runtime en CPU, con una version cuantizada int8 incluida en el repositorio.

Su relevancia practica esta en que los modelos multilingues convencionales asumen un idioma dominante por documento o por frase, y fallan cuando el hablante mezcla lenguas a media frase, algo comun en contextos bilingues de Etiopia y Eritrea. El modelo resuelve ese caso con un coste computacional minimo y bajo licencia Apache 2.0. Nota importante: el autor ha trasladado el modelo al repositorio `olaverse/YellowMIST-Switch-1.0`, carpeta `ET/`, con los mismos archivos; este repositorio se mantiene por compatibilidad con versiones antiguas de la libreria `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de caracter (token-classification), base `YellowMIST-Encoder-15M-ET` |
| Parametros totales | 14.978.451 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (campo `length` de `onnx.json`); valor exacto no disponible |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); otras cuantizaciones no disponibles |
| Idiomas soportados | amharico (amh), tigrina (tir), mas etiqueta `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |
| Grupo de escritura | Etiopico (Ge'ez) |
| Tarea (pipeline) | token-classification (identificacion de idioma por palabra) |
| Etiquetas de salida | una por idioma del grupo mas `other` |
| Tamano del repositorio | 0.2 GB |
| Descargas | 34 |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de unos 15 millones de parametros que recibe una secuencia de identificadores de caracter y devuelve logits por caracter; la etiqueta de cada palabra se obtiene promediando los logits de sus caracteres y aplicando una mascara que restringe las clases a los idiomas declarados por el usuario mas `other`. Esta restriccion por `langs` es clave para la precision: elegir entre las lenguas que el usuario escribe es mucho mas fiable que elegir entre todas las del grupo o region. La inferencia se hace con ONNX Runtime en CPU, y la libreria selecciona automaticamente la region adecuada para cada idioma.

El afinado consistio en 6.000 pasos con lotes de 64 ejemplos. Cada ejemplo empalma tramos de palabras de dos idiomas del grupo en fronteras de palabra, con el idioma principal aportando alrededor del 65% de las palabras y el secundario siendo normalmente una lengua franca (ingles, frances, espanol, portugues, arabe, ruso, hindi o suajili cuando el grupo la incluye). Un 30% de los ejemplos son monolingues, para que el modelo aprenda a no detectar cambios inexistentes. Todo el texto de entrenamiento procede del corpus YellowMIST; los conjuntos LinCE se usan solo como test y no se almacenan en el repositorio. El entrenamiento se realiza con PyTorch y la libreria Dew.

## Capacidades

- Identificacion del idioma de cada palabra en texto con mezcla de lenguas dentro de una misma frase (code-switching).
- Deteccion de puntos de cambio de idioma (switch points) en el texto.
- Robustez ante variaciones de escritura: al leer caracteres, tolera jerga, erratas y ausencia de marcas tonales o diacriticas.
- Etiquetado de numeros, puntuacion y simbolos como `other`.
- Restriccion configurable de clases mediante el parametro `langs`, que mejora la precision al limitar el espacio de etiquetas.
- Parametro `sensitivity` (0-1) para ajustar cuantos cambios de idioma se detectan.
- Ejecucion en dispositivo (on-device) en CPU con ONNX Runtime, sin GPU.
- Uso desde Python, JavaScript y CLI a traves de la libreria `yellowmist`.
- Capacidad de reentrenamiento y afinado con texto propio mediante el cuaderno de fine-tuning del proyecto.
- No es un modelo generativo: no produce texto, no razona, no escribe codigo y no soporta tool calling ni agentes.

## Casos de uso

- Preprocesado para pipelines de PLN en contextos bilingues etiopes: antes de aplicar un modelo de traduccion, resumen o analisis de sentimiento, se etiqueta cada palabra por idioma para enrutar o normalizar el texto y evitar que el modelo trate la mezcla como ruido.
- Moderacion de contenido en plataformas de mensajeria: identificar en que lengua esta escrito cada fragmento de un mensaje mixto amharico-tigrina para aplicar filtros o politicas por idioma de forma correcta.
- Analitica linguistica y sociolinguistica: medir la proporcion de cambio de codigo y localizar los puntos de alternancia en corpus de conversaciones, con bajo coste y ejecucion local.
- Busqueda y recuperacion multilingue: indexar documentos por idioma a nivel de palabra para mejorar la recuperacion cuando un mismo documento mezcla lenguas.
- Correccion y normalizacion ortografica: al operar a nivel de caracter, sirve como paso previo para decidir que corrector o diccionario aplicar a cada palabra segun su lengua detectada.
- Aplicaciones moviles y de borde sin conectividad: al ejecutarse en CPU con ONNX Runtime y un modelo de 15M de parametros, cabe en dispositivos con recursos limitados y no requiere enviar texto a un servidor, lo que ayuda con la privacidad.
- Etiquetado asistido de corpus: generar etiquetas preliminares de idioma por palabra que luego se revisan manualmente, reduciendo el esfuerzo de anotacion en la construccion de conjuntos de datos bilingues.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden a una prueba sintetica sobre documentos no vistos en entrenamiento, construida empalmando tramos de palabras de dos parrafos reales en fronteras de palabra.

| Prueba | Metrica | Resultado |
|---|---|---|
| Texto mixto sintetico (documentos reservados) | Precision por palabra | 95.5% |
| Texto mixto sintetico (documentos reservados) | F1 de puntos de cambio | 0.870 |

El autor indica que no existe ningun conjunto de test publico de code-switching que cubra un par dentro de este grupo, por lo que la prueba sintetica es la unica disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no procede compararlos con modelos generativos porque la tarea es distinta.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU mediante ONNX Runtime. Con 15M de parametros, la huella de memoria es del orden de decenas de MB en int8.
- GPU recomendadas: no son necesarias. Cualquier GPU moderna podria ejecutarlo, pero el diseno apunta a CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo, aunque no es el escenario previsto; tambien en CPU de movil y de portatil.
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), la libreria `yellowmist` (Python, JavaScript y CLI) y PyTorch para entrenamiento o afinado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La ventana de aproximadamente 250 caracteres por llamada condiciona el procesamiento de textos largos, que deben trocearse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-ET | 14.978.451 | aprox. 250 caracteres | Identificacion de idioma por palabra (caracter) | amh, tir, other | Apache 2.0 | Hugging Face, ONNX, libreria `yellowmist` |
| YellowMIST-Switch-1.0 (repositorio principal) | no disponible por region | no disponible | Identificacion de idioma por palabra | multiples grupos de escritura | Apache 2.0 | Hugging Face (carpeta `ET/`) |
| Modelos de identificacion de idioma de LinCE | no disponible | no disponible | Identificacion de idioma en code-switching | varios pares | no disponible | conjuntos de evaluacion publicos |
| Identificadores de idioma genericos (p. ej. fastText lid) | no disponible | nivel de frase o documento | Identificacion de idioma global | cientos de idiomas | no disponible | multiples |

La comparacion con identificadores genericos es limitada: estos operan a nivel de frase o documento y no resuelven la alternancia intra-frase, mientras que YellowMIST-Switch esta especializado en ese caso y en un unico grupo de escritura. No se dispone de cifras comparables de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El code-switching real es mas desordenado que el texto sintetico de evaluacion: cambios dentro de una palabra, prestamos lexicos y lenguas ajenas al grupo reducen la precision por debajo del 95.5% reportado.
- Ambiguedad intrinseca: una palabra escrita igual en dos lenguas del grupo no puede resolverse de forma fiable sin contexto, y el contexto no siempre basta.
- Cobertura limitada: solo amharico y tigrina (escritura etiopica); no cubre otras lenguas ni otros grupos de escritura.
- Ventana corta de aproximadamente 250 caracteres por llamada, lo que obliga a trocear textos largos y puede degradar la coherencia en las fronteras de los fragmentos.
- No es un modelo generativo: no produce texto, no razona, no escribe codigo y no soporta tool calling, agentes ni modo de razonamiento.
- Riesgo de alucinacion en sentido generativo no aplica; el riesgo equivalente es la asignacion erronea de etiqueta de idioma, especialmente en palabras ambiguas o prestamos.
- Sesgos: pueden aparecer sesgos derivados de la composicion del corpus YellowMIST y del predominio de lenguas francas concretas en el entrenamiento; no se detallan analisis de sesgo en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del corpus de origen si se redistribuyen datos derivados.
- Repositorio en transicion: el autor traslada el modelo a `olaverse/YellowMIST-Switch-1.0` (carpeta `ET/`); este repositorio se mantiene solo por compatibilidad con versiones antiguas de la libreria.
- Para produccion, conviene declarar siempre el parametro `langs` con las lenguas reales del usuario y calibrar `sensitivity`; omitirlo reduce la precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-ET
- Repositorio principal (carpeta `ET/`): https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/ET
- Encoder base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ET
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Libreria Dew (entrenamiento): https://pypi.org/project/dew-lm/
