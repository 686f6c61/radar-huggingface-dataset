# olaverse/YellowMIST-Switch-1.0-INN

## Resumen

YellowMIST-Switch-1.0-INN es un modelo de identificacion de idioma a nivel de palabra para texto con cambio de codigo (code-switching), es decir, mensajes que alternan entre una lengua local y otra (tipicamente ingles o frances) a mitad de frase. Lo desarrolla olaverse y esta especializado en 24 lenguas de escrituras indicas del norte (hindi, bengali, punyabi, marathi, nepali, sánscrito, etc.), ademas de una etiqueta `other` para numeros, puntuacion y simbolos.

Tecnicamente es un encoder de caracteres de solo 15 millones de parametros, afinado desde `olaverse/YellowMIST-Encoder-15M-INN` con una etiqueta por caracter que luego se promedia por palabra. Al operar a nivel de caracter prescinde de tokenizador, de modo que errores ortograficos, argot o marcas diacriticas ausentes no rompen la inferencia. Su tamano reducido y su exportacion a ONNX int8 lo hacen apto para ejecucion en CPU y en dispositivos de consumo.

Es relevante porque la identificacion de idioma en texto mezclado es un problema practico poco cubierto para lenguas indicas: la mayoria de los detectores estan pensados para frases monolingues y fallan cuando el usuario intercala palabras. Este modelo resuelve ese caso concreto con un coste computacional minimo y una licencia permisiva (Apache 2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de caracter (base: YellowMIST-Encoder-15M-INN) |
| Parametros totales | 15.008.553 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (campo `length` en `onnx.json`) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos PyTorch/safetensors en el repo |
| Idiomas soportados | 24 lenguas indicas del norte: anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl, mas `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 15M parametros que procesa texto a nivel de caracter. La cabeza de clasificacion emite una distribucion de probabilidad por caracter sobre las 24 lenguas mas la clase `other`; en inferencia las probabilidades de los caracteres que componen cada palabra se promedian para asignar una etiqueta a la palabra completa. Esta decision de diseno elimina la dependencia de un tokenizador y hace al modelo robusto frente a variaciones ortograficas.

El afinado se realizo durante 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mezclados consisten en texto de una lengua principal con islas de una o dos palabras de otra (mayoritariamente hindi, el patron real mas frecuente); el resto alternan tramos de palabras entre dos lenguas, y un 30% de los ejemplos son monolingues. Las lenguas se muestrean en proporcion al tamano de su corpus elevado a 0,3, lo que evita que las lenguas minoritarias se predigan en exceso. El entrenamiento introduce ruido de estilo chat: sin puntuacion y en minusculas donde la escritura distingue mayusculas. Todo el texto de entrenamiento proviene del corpus YellowMIST; los conjuntos LinCE se usan solo como test.

## Capacidades

- Identificacion de idioma por palabra en texto con cambio de codigo entre lenguas indicas del norte.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Clasificacion de numeros, puntuacion y simbolos bajo la etiqueta `other`.
- Funcionamiento sin tokenizador: tolera errores ortograficos, argot y diacriticos ausentes.
- Restriccion opcional a un subconjunto de lenguas mediante el parametro `langs`, que mejora la precision.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- Ejecucion en CPU y en dispositivo mediante ONNX Runtime.
- No soporta tool calling, agentes, vision ni generacion de texto; es exclusivamente clasificacion de tokens.

## Casos de uso

- Normalizacion de texto en aplicaciones de chat multilingue: antes de enviar un mensaje a traduccion o a un TTS, el modelo etiqueta cada palabra para enrutarla al motor de la lengua correcta, aprovechando que funciona sobre texto coloquial sin puntuacion.
- Analitica de conversaciones de atencion al cliente: permite medir que proporcion de cada mensaje esta en hindi, bengali o ingles, lo que ayuda a dimensionar equipos y a evaluar la calidad del soporte por idioma.
- Moderacion de contenido: al conocer la lengua de cada palabra se pueden aplicar filtros lexicos especificos de la lengua correcta en lugar de un filtro generico que genere falsos positivos entre lenguas emparentadas.
- Busqueda y recuperacion de informacion: indexar documentos por segmentos linguisticos para que un motor de busqueda devuelva resultados en la lengua realmente usada en cada fragmento.
- Preprocesamiento para modelos mayores: limpiar y separar por idioma el texto de entrada antes de pasarlo a un LLM, reduciendo confusiones en modelos que rinden peor con mezcla de lenguas.
- Aplicaciones moviles sin conectividad: al pesar 0,3 GB y ejecutarse con ONNX int8 en CPU, puede integrarse en apps de mensajeria que necesitan identificar idioma en el propio dispositivo sin enviar texto a un servidor.
- Investigacion en linguistica computacional: sirve como etiquetador ligero para anotar corpus de code-switching indico, un recurso escaso segun la propia model card.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Conjunto | Precision por palabra | F1 de puntos de cambio | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos reservados) | 91,7% | 0,871 | no disponible |
| Mensajes etiquetados a mano, lenguas indicadas | 98,2% | 1,000 | 90,9% |
| Mensajes etiquetados a mano, sin pista de lengua | 92,7% | 0,889 | 63,6% |

El conjunto de mensajes manuales consta de 11 mensajes cortos, por lo que el autor advierte que variaciones de pocos puntos son ruido. No existe un conjunto publico de test de code-switching para pares dentro de este grupo de lenguas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo int8 ocupa unos pocos cientos de MB y puede ejecutarse en RAM de CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta con 2 GB o mas (GTX 1050, RTX 3050, etc.) es mas que suficiente.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y de borde.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor, con la libreria `yellowmist` en Python, JavaScript o CLI), PyTorch para reentrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera del orden de milisegundos por llamada en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-INN | 15M | ~250 caracteres | Identificacion de idioma por palabra, lenguas indicas | Apache 2.0 | Especializado en code-switching indico, ONNX int8 |
| fastText lid.176 | no disponible | no aplica | Identificacion de idioma por linea | MIT | Muy rapido, pero no segmenta por palabra ni esta especializado en code-switching indico |
| GlotLID | no disponible | no disponible | Identificacion de idioma de documento | Apache 2.0 | Cobertura amplia de lenguas, sin foco en mezcla intra-frase |
| LinCE (referencia de evaluacion) | no disponible | no disponible | Benchmark de code-switching | no disponible | No es un modelo desplegable, sino un conjunto de evaluacion |

No se dispone de resultados comparativos directos entre estos modelos y YellowMIST-Switch en la informacion proporcionada.

## Limitaciones y advertencias

- Cubre exclusivamente 24 lenguas indicas del norte; no detecta lenguas de otras familias ni el ingles o el frances como etiquetas propias, solo como parte del texto a clasificar frente a la lengua local.
- La ventana de contexto es de aproximadamente 250 caracteres por llamada, lo que obliga a trocear textos largos.
- El conjunto de evaluacion manual tiene solo 11 mensajes; las metricas deben tomarse con cautela.
- No hay conjunto publico de test de code-switching para pares dentro del grupo, por lo que la generalizacion a pares no vistos no esta verificada.
- Riesgo de confusion entre lenguas emparentadas y de escrituras similares (por ejemplo, devanagari compartido por hindi, marathi, nepali y sánscrito).
- El entrenamiento usa texto sin puntuacion y en minusculas; el rendimiento puede degradarse con texto muy formal o con puntuacion abundante.
- Es un modelo de clasificacion, no generativo: no produce texto ni razona; no debe usarse para tareas distintas de la identificacion de idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST subyacente si se redistribuye.
- Solo 4 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-INN
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INN
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Libreria Dew (entrenamiento): https://pypi.org/project/dew-lm/
- Playground: no disponible (la URL aparece truncada en la model card)
