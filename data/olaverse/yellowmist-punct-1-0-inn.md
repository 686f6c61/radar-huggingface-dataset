# olaverse/YellowMIST-Punct-1.0-INN

## Resumen

YellowMIST-Punct-1.0-INN es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por olaverse. Su función es tomar texto que carece de puntuación y mayúsculas —como la salida de un sistema de reconocimiento de voz o mensajes rápidos de chat— y devolverle los signos propios de cada idioma: el danda (।) en hindi, ። y ፣ en amreo, ، y ؟ en escrituras arábigas, etc. Está diseñado como un modelo minúsculo para ejecución en dispositivo (on-device), con una instancia por grupo de escritura o región.

Esta versión concreta cubre las escrituras del norte de la India, con 18 idiomas evaluados. Se construye sobre el encoder de caracteres YellowMIST-Encoder-15M-INN, de 15 millones de parámetros, y añade dos cabezas pequeñas: una que predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que determina si el carácter va en mayúscula. Al operar a nivel de carácter, no depende de un tokenizador y resiste grafías inusuales o marcas diacríticas ausentes.

El modelo es relevante por su relación entre tamaño y rendimiento: con unos 15 millones de parámetros supera en F1 de puntuación a un XLM-RoBERTa aproximadamente 18 veces mayor en varios idiomas del subcontinente indio, y está pensado para desplegarse en CPU mediante ONNX Runtime. Su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificación de tokens |
| Parametros totales | 15.002.775 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza (hasta 255 caracteres de texto más token de idioma) |
| Tipos de cuantizacion | Int8 (archivo `model.int8.onnx`); pesos originales en safetensors |
| Idiomas soportados | anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo parte de YellowMIST-Encoder-15M-INN, un encoder de caracteres de 15 millones de parámetros, y le añade dos cabezas ligeras: una de clasificación de puntuación con cinco clases (ninguna, punto, coma, interrogación, exclamación) y otra binaria de capitalización. La entrada se procesa a nivel de carácter, con un token especial de idioma (`<|lang:...|>`) que condiciona la salida según la lengua. La arquitectura es de tipo transformer encoder, sin mecanismos MoE ni SSM.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma). El texto de entrada se presenta sin puntuación y en minúsculas, y el modelo debe restaurar ambos. Los idiomas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con menos datos. Como detalle de diseño, los caracteres `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, paréntesis y guiones se dejan intactos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado tras cada carácter según el idioma (punto, coma, interrogación, exclamación), incluyendo signos propios como el danda hindi.
- Truecasing: determina si un carácter debe ir en mayúscula, en aquellos sistemas de escritura que distinguen mayúsculas y minúsculas.
- Procesamiento a nivel de carácter: no depende de tokenizador, por lo que tolera grafías irregulares y diacríticos ausentes.
- Soporte multilingüe: 18 idiomas del norte de la India, con marcas de puntuación específicas por escritura.
- Ejecución en dispositivo: pensado para CPU mediante ONNX Runtime, con un modelo por grupo de escritura o región.
- Integración mediante biblioteca: disponible en Python, JavaScript y CLI a través del paquete `yellowmist`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Postprocesado de reconocimiento de voz: tras transcribir audio a texto sin puntuación, el modelo inserta puntos, comas e interrogaciones y aplica mayúsculas, mejorando la legibilidad de subtítulos y transcripciones en hindi, bengalí, tamil y otras lenguas del norte de la India.
- Normalización de mensajes de chat: los mensajes rápidos suelen carecer de puntuación y mayúsculas; el modelo los restaura antes de mostrarlos en interfaces de atención al cliente o en registros.
- Preparación de corpus para entrenamiento: textos sin puntuar procedentes de fuentes web o redes sociales se normalizan para alimentar otros modelos de lenguaje o sistemas de traducción.
- Accesibilidad: la salida de lectores de pantalla o de sistemas de dictado se vuelve más clara al recuperar la puntuación, lo que facilita la comprensión a usuarios con discapacidad visual.
- Procesamiento en el borde (edge computing): al ser un modelo de 15 millones de parámetros y ejecutarse en CPU con ONNX Runtime, puede integrarse en aplicaciones móviles o dispositivos con recursos limitados sin depender de la nube.
- Enriquecimiento de datos para análisis: en pipelines de análisis de sentimiento o extracción de información, la puntuación restaurada mejora la segmentación de frases y la precisión de las herramientas posteriores.
- Herramientas de escritura asistida: integración en editores de texto para sugerir puntuación y mayúsculas en lenguas indias, especialmente en entornos con recursos limitados.

## Benchmarks y rendimiento

Los resultados se midieron sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación cuenta un signo como correcto solo si es el signo correcto en la posición correcta.

- F1 medio de puntuación: 68,7 %
- F1 medio de mayúsculas: no disponible (los sistemas de escritura evaluados no distinguen mayúsculas)

Comparación con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, aproximadamente 18 veces mayor) en los idiomas que ambos cubren:

| Idioma | Este modelo, puntuación | XLM-R, puntuación | Este modelo, mayúsculas | XLM-R, mayúsculas |
|---|---|---|---|---|
| ben_Beng | 76,0 % | 63,7 % | – | – |
| guj_Gujr | 70,1 % | 52,1 % | – | – |
| hin_Deva | 74,4 % | 68,9 % | – | – |
| mar_Deva | 79,2 % | 69,2 % | – | – |
| ory_Orya | 64,2 % | 31,4 % | – | – |
| pan_Guru | 74,5 % | 51,3 % | – | – |

Resultados por idioma en el conjunto de prueba completo (F1 de puntuación, número de signos en test):

| Idioma | F1 puntuación | Signos en test |
|---|---|---|
| san_Deva | 28,2 % | 2187 |
| hne_Deva | 52,4 % | 1671 |
| mai_Deva | 63,1 % | 1663 |
| pan_Guru | 78,5 % | 1661 |
| bho_Deva | 65,5 % | 1594 |
| hin_Deva | 75,0 % | 1508 |
| npi_Deva | 72,4 % | 1318 |
| ori_Orya | 50,8 % | 1287 |
| ory_Orya | 59,3 % | 1265 |
| guj_Gujr | 69,0 % | 1191 |
| mar_Deva | 80,2 % | 1180 |
| awa_Deva | 82,3 % | 1121 |
| asm_Beng | 69,5 % | 1109 |
| anp_Deva | 81,4 % | 1097 |
| ben_Beng | 78,7 % | 1069 |
| new_Deva | 77,0 % | 526 |
| gom_Deva | 60,6 % | 133 |
| doi_Deva | 92,3 % | 12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está diseñado para ejecutarse en CPU. El archivo ONNX int8 ocupa una fracción de los 0,4 GB del repositorio completo.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU mediante ONNX Runtime. Cualquier GPU moderna puede ejecutarlo, pero no es su objetivo.
- Cabe en GPU de consumo: sí, con un consumo de memoria mínimo (del orden de decenas de MB en int8), aunque su despliegue típico es en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado), biblioteca `yellowmist` (Python, JavaScript, CLI). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 puntuación (hin_Deva) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-INN | 15 M | 256 caracteres | 74,4 % | Apache 2.0 | Hugging Face |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278 M (18× mayor) | 512 tokens | 68,9 % | No disponible | Hugging Face |
| Otros modelos de restauración de puntuación para lenguas indias | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con XLM-RoBERTa muestra que este modelo supera al modelo grande en los seis idiomas comparados, con una diferencia especialmente notable en oriya (64,2 % frente a 31,4 %) y guyaratí (70,1 % frente a 52,1 %). No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El F1 medio de puntuación es del 68,7 %, lo que implica que aproximadamente un tercio de los signos no se restauran correctamente; en idiomas como sánscrito (28,2 %) el rendimiento es bajo.
- El modelo solo cubre 18 idiomas del norte de la India; no soporta otras lenguas ni escrituras fuera de ese grupo.
- La longitud de contexto está limitada a 256 caracteres por pieza; textos más largos deben dividirse en fragmentos, lo que puede romper la coherencia entre segmentos.
- Los caracteres `;` y `:` se aprenden como comas, lo que puede ser incorrecto en contextos que requieran esos signos.
- Las comillas, paréntesis y guiones no se restauran; se dejan como están.
- No se documentan sesgos específicos, pero al entrenarse sobre corpus web, puede heredar sesgos de esos datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede insertar puntuación incorrecta en textos ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento (corpus YellowMIST) para cumplir con posibles restricciones.
- Para producción, es necesario validar el rendimiento en el dominio específico, ya que los benchmarks provienen de documentos web y pueden no reflejar otros tipos de texto.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-INN
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INN
- Modelo de comparación: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
