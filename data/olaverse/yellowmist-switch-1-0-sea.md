# olaverse/YellowMIST-Switch-1.0-SEA

## Resumen

YellowMIST-Switch-1.0-SEA es un modelo de identificacion de idioma a nivel de palabra disenado para texto con cambio de codigo (code-switching) en lenguas del sudeste asiatico y tibeticas. Lo desarrolla olaverse y se presenta como un fine-tuning del encoder de caracteres YellowMIST-Encoder-15M-SEA, con 14.985.819 parametros y una licencia Apache 2.0. Su proposito es determinar el idioma de cada palabra en mensajes que mezclan una lengua local con ingles o frances a mitad de frase, un fenomeno muy comun en conversaciones reales y que los tokenizadores tradicionales manejan mal.

La innovacion clave es que opera a nivel de caracter en lugar de subpalabras: cada caracter recibe una etiqueta y las predicciones se promedian por palabra. Esto lo hace robusto ante errores ortograficos, argot, ausencia de marcas tonales y variaciones de escritura que romperian un tokenizador convencional. Cubre 10 idiomas (blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha) mas una clase `other` para numeros, puntuacion y simbolos.

Es relevante por su enfoque de despliegue en dispositivo (on-device): el modelo se ejecuta con ONNX Runtime en CPU, pesa apenas 0,3 GB y esta pensado para integrarse en aplicaciones moviles mediante la libreria `yellowmist`. Su tamano reducido y su especializacion regional lo convierten en una pieza practica para preprocesamiento multilingue en produccion, no en un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer), fine-tuning de YellowMIST-Encoder-15M-SEA |
| Parametros totales | 14.985.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (llamadas de hasta ~250 caracteres por invocacion segun el ejemplo de uso) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos PyTorch y safetensors completos |
| Idiomas soportados | blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha, mas clase `other` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15M de parametros construido sobre YellowMIST-Encoder-15M-SEA. La tarea se plantea como token classification a nivel de caracter: cada caracter recibe una etiqueta de idioma y la prediccion final por palabra se obtiene promediando las probabilidades de sus caracteres. Esta decision de diseno elimina la dependencia de un vocabulario de subpalabras y permite procesar cualquier grafia, incluyendo texto sin marcas tonales o con errores tipograficos.

El entrenamiento consistio en 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La mitad de los ejemplos mezclados son texto en un idioma principal con islas de una o dos palabras de otra lengua del grupo (el patron real mas comun); el resto alterna secuencias de palabras entre dos idiomas, y un 30% de los ejemplos son monolingues. Los idiomas se muestrean en proporcion al tamano de su corpus elevado a 0,3, lo que evita que las lenguas minoritarias se predigan con la misma frecuencia que las mayoritarias. Se anade ruido de estilo chat (sin puntuacion y en minusculas donde la escritura lo permite). Los conjuntos LinCE se usan solo como test y no se almacenan en el repositorio.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo.
- Deteccion de puntos de cambio de idioma (switch-point F1).
- Manejo de 10 idiomas del sudeste asiatico y tibeticos mas una clase `other`.
- Robustez ante errores ortograficos, argot y ausencia de marcas tonales gracias al procesamiento por caracteres.
- Funcionamiento en dispositivo con ONNX Runtime en CPU.
- Restriccion opcional del conjunto de idiomas candidatos (`langs`) para mejorar la precision.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios de idioma se detectan.
- Integracion con librerias Python, JavaScript y CLI mediante `yellowmist`.
- Capacidad de fine-tuning adicional sobre texto propio y exportacion a ONNX.
- No soporta generacion de texto, razonamiento, codigo ni vision; es exclusivamente un modelo de etiquetado.

## Casos de uso

- Preprocesamiento de mensajes de chat multilingue: antes de enviar texto a un modelo mayor o a un sistema de moderacion, YellowMIST etiqueta cada palabra por idioma para enrutar el contenido al pipeline adecuado, aprovechando su ejecucion en CPU y su bajo coste.
- Atencion al cliente en el sudeste asiatico: en paises como Tailandia, Laos o Camboya es habitual mezclar la lengua local con ingles; el modelo permite segmentar la conversacion por idioma para aplicar traduccion o respuestas localizadas por palabra.
- Analitica de conversaciones: medir la proporcion de cambio de codigo en un corpus de mensajes de usuarios, identificando que palabras se escriben en ingles dentro de mensajes en tailandes o birmano.
- Moderacion de contenido: detectar que fragmentos de un mensaje estan en un idioma concreto para aplicar filtros o lexicos especificos por lengua, algo que un detector de idioma a nivel de documento no resuelve.
- Normalizacion para TTS/ASR: en sistemas de sintesis o reconocimiento de voz que necesitan saber que palabras pronunciar con que modelo fonetico cuando el usuario mezcla idiomas en una misma frase.
- Aplicaciones moviles offline: al ejecutarse con ONNX Runtime en CPU y pesar 0,3 GB, puede integrarse en apps de mensajeria o teclados predictivos que funcionan sin conexion y necesitan identificar el idioma de cada palabra en tiempo real.
- Investigacion linguistica: anotacion automatica de corpus de code-switching en lenguas con pocos recursos, donde no existen conjuntos de test publicos para pares dentro del grupo.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Texto mixto sintetico (documentos no vistos) | Precision por palabra | 95,8% |
| Texto mixto sintetico (documentos no vistos) | F1 de punto de cambio | 0,967 |
| Mensajes etiquetados a mano, idiomas indicados | Precision por palabra | 100,0% |
| Mensajes etiquetados a mano, idiomas indicados | F1 de punto de cambio | 1,000 |
| Mensajes etiquetados a mano, idiomas indicados | Mensaje completo correcto | 100,0% |
| Mensajes etiquetados a mano, sin pista de idiomas | Precision por palabra | 100,0% |
| Mensajes etiquetados a mano, sin pista de idiomas | F1 de punto de cambio | 1,000 |
| Mensajes etiquetados a mano, sin pista de idiomas | Mensaje completo correcto | 100,0% |

El autor advierte que el conjunto de mensajes etiquetados a mano es pequeno y que variaciones de unos pocos puntos deben tratarse como ruido. No existe un conjunto de test publico de code-switching que cubra un par dentro de este grupo de idiomas.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo int8 ONNX ocupa una fraccion del repositorio de 0,3 GB y puede ejecutarse en RAM convencional.
- GPU recomendadas: no necesarias; el diseno esta orientado a CPU mediante ONNX Runtime.
- Cabe en cualquier GPU consumer, e incluso en dispositivos moviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria `yellowmist` en Python, JavaScript o CLI; pesos PyTorch y safetensors para fine-tuning.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo procesa llamadas de hasta ~250 caracteres por invocacion segun el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-SEA | 14,98M | no disponible (~250 caracteres por llamada) | Identificacion de idioma por palabra, code-switching SEA | Apache 2.0 | Hugging Face, libreria yellowmist |
| YellowMIST-Encoder-15M-SEA (modelo base) | ~15M | no disponible | Encoder de caracteres base | no disponible | Hugging Face |
| Detectores de idioma a nivel de documento (p. ej. fastText lid) | variable | documento completo | Identificacion de idioma global | variable | ampliamente disponible |

La comparacion directa con detectores de idioma convencionales es limitada: estos operan a nivel de documento o frase y no resuelven el etiquetado por palabra en texto con cambio de codigo. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluacion con mensajes etiquetados a mano es muy pequeno; los resultados del 100% deben interpretarse con cautela y no como garantia de generalizacion.
- No existe un conjunto de test publico de code-switching para pares dentro de este grupo de idiomas, lo que limita la validacion externa.
- El modelo esta especializado en 10 idiomas concretos del sudeste asiatico y tibeticos; no cubre otras lenguas ni pares fuera de ese grupo.
- La entrada se procesa en llamadas de hasta aproximadamente 250 caracteres; textos mas largos requieren segmentacion manual.
- Al ser un modelo de etiquetado por caracteres, puede confundir lenguas con escrituras o vocabularios muy proximos (por ejemplo, tailandes y lao) en palabras cortas o aisladas.
- El rendimiento mejora notablemente cuando se especifican los idiomas candidatos (`langs`); sin esa restriccion la precision puede degradarse en grupos linguisticos amplios.
- El entrenamiento incluye ruido de estilo chat (sin puntuacion, minusculas), lo que puede afectar al comportamiento sobre texto formal con mayusculas y puntuacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del corpus YellowMIST si se redistribuye.
- No debe usarse para generacion de texto, razonamiento ni tareas fuera del etiquetado de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-SEA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-SEA
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Playground en Hugging Face Spaces: https://huggingface.co/spaces/olavers
- Libreria en PyPI: https://pypi.org/project/dew-lm/ (dependencia de entrenamiento Dew)
