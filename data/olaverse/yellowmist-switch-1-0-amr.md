# olaverse/YellowMIST-Switch-1.0-AMR

## Resumen

YellowMIST-Switch-1.0-AMR es un modelo de identificacion de idioma a nivel de palabra disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes en los que el hablante alterna entre dos o mas idiomas dentro de la misma frase. Lo desarrolla el laboratorio Olaverse Labs y esta afinado sobre el encoder de caracteres YellowMIST-Encoder-15M-AMR, un transformer de 15 millones de parametros que procesa caracteres en lugar de subpalabras. Esta variante cubre 42 lenguas de escritura latina de la region de las Americas, incluido el ingles, y anade una etiqueta `other` para numeros, puntuacion y simbolos.

El modelo resuelve un problema concreto: los tokenizadores BPE o WordPiece habituales fallan con ortografias informales, faltas de tildes o prestamos lexicos, mientras que un encoder a nivel de caracter tolera esas variaciones sin romperse. La salida es una etiqueta de idioma por caracter que se promedia por palabra, lo que permite localizar con precision los puntos de cambio de idioma. Esta pensado para ejecucion en dispositivo (on-device) mediante ONNX Runtime en CPU, con un peso de repositorio de 0,3 GB y cuantizacion int8 disponible.

Es relevante ahora porque la mayoria de los datasets y modelos de identificacion de idioma se centran en lenguas de altos recursos y en texto monolingue limpio, mientras que las comunidades bilingues de America Latina y el Caribe producen de forma natural texto mezclado que las herramientas convencionales etiquetan mal. La licencia Apache 2.0 y el tamano reducido facilitan su integracion en aplicaciones moviles y web sin infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder a nivel de caracter (base: YellowMIST-Encoder-15M-AMR) |
| Parametros totales | 15.035.451 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (campo `length` en `onnx.json`) |
| Tipos de cuantizacion | int8 (archivo `model.int8.onnx`); pesos originales en safetensors |
| Idiomas soportados | 42 lenguas latinas de las Americas mas `other` (agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |
| Tarea | token-classification (etiquetado por caracter, agregado por palabra) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | olaverse/YellowMIST-Encoder-15M-AMR |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de 15 millones de parametros que opera sobre caracteres individuales en lugar de tokens subword. Cada caracter recibe una etiqueta de idioma y la prediccion final por palabra se obtiene promediando los logits de los caracteres que la componen. Este diseno elimina la dependencia de un vocabulario BPE y hace que el modelo sea robusto ante errores ortograficos, ausencia de tildes, abreviaturas de chat y prestamos lexicos, que son precisamente los fenomenos que rompen los tokenizadores convencionales en texto code-switched.

El ajuste fino consistio en 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La composicion del entrenamiento es deliberada: la mitad de los ejemplos mezclados son texto en un idioma principal con islas de una o dos palabras de otro idioma (mayoritariamente ingles, el patron real mas comun), el resto alterna secuencias de palabras entre dos lenguas y un 30 por ciento de los ejemplos son monolingues. Las lenguas se muestrean proporcionalmente al tamano de su corpus elevado a la potencia 0,3, lo que evita que las lenguas minoritarias queden infrarrepresentadas frente a las mayoritarias. Ademas, las palabras inglesas incrustadas en parrafos de otras lenguas se etiquetan como ingles comparando su frecuencia relativa en ambos idiomas, en lugar de heredar la etiqueta del parrafo. Se introdujo ruido de estilo chat (minusculas, sin puntuacion, sin tildes) para aproximar la distribucion de uso real. Los conjuntos LinCE se emplean exclusivamente como test y no se almacenan en el repositorio.

## Capacidades

- Identificacion de idioma por palabra en texto con cambio de codigo intraoracional.
- Deteccion de puntos de cambio de idioma (switch points) con puntuacion F1 reportada.
- Etiquetado de numeros, puntuacion y simbolos bajo la clase `other`.
- Funcionamiento sobre ortografias informales: slang, ausencia de tildes, errores tipograficos y abreviaturas de chat.
- Ejecucion en dispositivo (on-device) en CPU mediante ONNX Runtime, sin GPU.
- Soporte de restriccion de candidatos: el parametro `langs` limita el conjunto de etiquetas posibles y mejora notablemente la precision.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- API disponible en Python, JavaScript y linea de comandos a traves de la libreria `yellowmist`.
- No es un modelo generativo: no produce texto, solo etiquetas.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al grupo regional de las Americas en escritura latina.

## Casos de uso

- Moderacion y analisis de conversaciones multilingues: el modelo permite segmentar por idioma cada palabra de un chat para aplicar filtros o politicas especificas por lengua, algo que un detector a nivel de frase no resuelve cuando el usuario mezcla espanol e ingles en la misma linea.
- Normalizacion de texto para pipelines de TTS o traduccion: al conocer el idioma de cada palabra, un sistema de sintesis de voz puede seleccionar el modelo acustico y la pronunciacion correctos en mensajes que alternan lenguas, mejorando la naturalidad frente a un unico idioma forzado.
- Analitica de uso linguistico en aplicaciones comunitarias: permite medir que proporcion de cada mensaje esta en lengua indigena frente a la dominante, informacion util para equipos de producto que quieren priorizar traducciones o interfaces en lenguas minoritarias.
- Enrutamiento de consultas en asistentes conversacionales: si el usuario escribe en nahuatl con prestamos de ingles, el modelo identifica las palabras en cada lengua y permite dirigir cada segmento al recurso adecuado (diccionario, motor de traduccion o base de conocimiento).
- Preprocesado para corpus de investigacion en linguistica de contacto: facilita el etiquetado automatico de grandes volumenes de texto recogido en campo, reduciendo el trabajo manual de anotacion en estudios sobre bilinguismo y prestamos lexicos.
- Correccion y mejora de subtitulos automaticos: al detectar cambios de idioma dentro de una misma frase, un pipeline de subtitulado puede marcar el idioma de cada fragmento y evitar que el reconocedor de voz aplique un modelo de lenguaje incorrecto a la parte mezclada.
- Filtrado de datos para entrenamiento de modelos mayores: permite separar por idioma el contenido de un corpus web mezclado antes de alimentar un modelo multilingue, evitando contaminacion cruzada entre lenguas de bajos recursos.
- Aplicaciones moviles sin conectividad: con 0,3 GB de repositorio y ejecucion en CPU via ONNX int8, puede integrarse en apps de campo o educativas que operan sin acceso a servidores.

## Benchmarks y rendimiento

Los resultados publicados por el autor se refieren a tareas de identificacion de idioma y deteccion de cambios de codigo, no a benchmarks generativos como MMLU o GSM8K, que no aplican a este modelo.

| Conjunto de evaluacion | Precision por palabra | F1 de puntos de cambio | Mensaje completo correcto |
|---|---|---|---|
| Texto mixto sintetico (documentos no vistos) | 95,6% | 0,868 | no disponible |
| Mensajes etiquetados a mano, idiomas indicados | 100,0% | 1,000 | 100,0% |
| Mensajes etiquetados a mano, sin pista de idioma | 82,9% | 1,000 | 75,0% |

El autor advierte que el conjunto de mensajes etiquetados a mano es pequeno y que variaciones de pocos puntos deben tratarse como ruido. No existe un conjunto de test publico de code-switching que cubra un par de lenguas dentro de este grupo, segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo int8 ocupa del orden de decenas de megabytes en memoria y el repositorio completo pesa 0,3 GB.
- GPU recomendadas: no aplica; el diseno es para CPU mediante ONNX Runtime.
- Cabe en cualquier GPU de consumo y en dispositivos moviles o embebidos; no necesita aceleracion dedicada.
- Opciones de despliegue: ONNX Runtime (via Python, JavaScript o CLI de la libreria `yellowmist`), exportacion a ONNX para integracion en aplicaciones nativas, y pesos PyTorch/safetensors para reentrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada; el procesamiento es por llamadas de hasta aproximadamente 250 caracteres.
- El modelo se descarga automaticamente la primera vez que la libreria `yellowmist` lo necesita y selecciona la region adecuada segun los idiomas indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-AMR | 15 M | Caracter, code-switching, Americas latinas | 42 + other | Apache 2.0 | On-device, ONNX CPU |
| fastText lid.176 | no disponible | n-gramas de caracteres, frases | 176 | MIT | CPU, muy ligero |
| GlotLID | no disponible | Clasificador neuronal a nivel de documento | mas de 1.600 | Apache 2.0 | CPU/GPU |
| Modelos de la familia LinCE | no disponible | Benchmarks de code-switching (es-en, etc.) | pares concretos | varía | investigacion |

La comparativa directa es limitada: fastText y GlotLID operan a nivel de frase o documento, mientras que YellowMIST-Switch esta disenado para etiquetar palabra a palabra dentro de texto mezclado, una tarea distinta. Los conjuntos LinCE se usan como test en este proyecto, pero cubren pares como espanol-ingles y no las 42 lenguas americanas que aborda este modelo. No se dispone de resultados comparativos publicados frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo etiqueta; no genera texto ni razona, por lo que no debe confundirse con un LLM.
- La cobertura linguistica se limita a 42 lenguas latinas de las Americas; lenguas de otros grupos regionales o escrituras no estan soportadas en esta variante.
- La ventana de procesamiento es de aproximadamente 250 caracteres por llamada, lo que obliga a trocear textos largos.
- Sin indicar los idiomas del usuario (`langs`), la precision cae del 100 por ciento al 82,9 por ciento en el conjunto de mensajes etiquetados a mano; el uso recomendado es siempre con pista de idiomas.
- El conjunto de evaluacion manual es muy pequeno, segun el propio autor, y no existe un test publico de code-switching para pares dentro del grupo.
- Riesgo de confusion entre lenguas cercanas o de bajos recursos, especialmente cuando el texto carece de tildes o marcas diacriticas.
- Posibles sesgos derivados del corpus YellowMIST: la distribucion de lenguas y la proporcion de prestamos del ingles pueden no reflejar todos los contextos reales.
- El modelo ha sido movido al repositorio `olaverse/YellowMIST-Switch-1.0` (carpeta `AMR/`); este repositorio se mantiene solo por compatibilidad con versiones antiguas de la libreria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento original para usos derivados.
- No se han publicado datos de latencia ni throughput, por lo que el rendimiento en produccion debe medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-AMR
- Repositorio consolidado: https://huggingface.co/olaverse/YellowMIST-Switch-1.0
- Carpeta AMR en el repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/AMR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AMR
- Repositorio de la libreria en GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
