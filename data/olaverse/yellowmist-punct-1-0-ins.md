# olaverse/YellowMIST-Punct-1.0-INS

## Resumen

YellowMIST-Punct-1.0-INS es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por olaverse. Toma texto sin puntuar ni capitalizar, como la salida de un sistema de reconocimiento de voz o mensajes rápidos de chat, y le devuelve los signos de puntuación y las mayúsculas propios de cada idioma. Está especializado en scripts del sur de la India y cubre cinco idiomas: kannada, malabar (malayalam), cingalés, tamil y telugu, además de la etiqueta tcy (tulu).

El modelo se construye sobre el encoder de caracteres YellowMIST-Encoder-15M-INS, de 15 millones de parámetros, y añade dos cabezas pequeñas: una que predice el signo de puntuación que sigue a cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que determina si el carácter va en mayúscula. Al operar a nivel de carácter, no depende de un tokenizador y resiste grafías inusuales o marcas diacríticas ausentes.

Su relevancia radica en que ofrece un rendimiento competitivo con un coste computacional mínimo: en las pruebas publicadas supera a un XLM-RoBERTa unas 18 veces mayor en F1 de puntuación para los idiomas evaluados, y está pensado para ejecutarse en el dispositivo (on-device) mediante ONNX Runtime en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (base YellowMIST-Encoder-15M-INS) con dos cabezas de clasificación de tokens |
| Parametros totales | 15.007.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 255 caracteres por fragmento (el texto largo se corta en trozos por espacios) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors y pytorch disponibles |
| Idiomas soportados | kan (kannada), mal (malayalam), sin (cingalés), tam (tamil), tcy (tulu), tel (telugu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, pytorch, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder a nivel de carácter de 15 millones de parámetros sobre el que se montan dos cabezas de predicción por carácter: una de cinco clases para el signo de puntuación posterior y otra binaria para la mayúscula. Al leer caracteres en lugar de subpalabras, evita los problemas de tokenización con ortografías irregulares y marcas diacríticas ausentes, algo habitual en textos ruidosos de ASR o chat.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuación eliminada y el texto en minúsculas. Los idiomas se muestrearon en proporción al tamaño de su corpus elevado a la potencia 0,3. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, corchetes y guiones se dejan intactos. No se menciona en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado tras cada carácter (ninguno, punto, coma, interrogación, exclamación) usando los signos propios de cada escritura, como el danda (।) en hindi o ። y ፣ en amárico.
- Truecasing: determina qué caracteres deben ir en mayúscula cuando la escritura dispone de caja.
- Procesamiento a nivel de carácter: robusto ante grafías irregulares y marcas diacríticas ausentes.
- Multilingüe en scripts del sur de la India: kannada, malayalam, cingalés, tamil, tulu y telugu.
- Ejecución on-device: inferencia con ONNX Runtime en CPU, sin GPU.
- Integración con librería: disponible en Python (`pip install yellowmist`) y JavaScript (`npm install yellowmist`), además de CLI.
- No se mencionan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Post-procesado de transcripciones ASR: la salida de un sistema de reconocimiento de voz suele carecer de puntuación; el modelo la restaura en tamil, telugu o kannada antes de mostrarla al usuario, mejorando la legibilidad sin coste de GPU.
- Normalización de mensajes de chat: los mensajes rápidos escritos sin puntuar ni capitalizar se pueden pasar por el modelo para generar versiones legibles en aplicaciones de mensajería en idiomas del sur de la India.
- Preparación de corpus para entrenamiento: textos extraídos de web o de foros sin puntuación se normalizan antes de incorporarlos a datasets de entrenamiento de modelos mayores.
- Subtitulado y accesibilidad: la restauración de puntuación y mayúsculas mejora la calidad de subtítulos generados automáticamente en entornos con recursos limitados.
- Procesamiento en el dispositivo: al ejecutarse con ONNX Runtime en CPU y con un modelo de 15M de parámetros, encaja en aplicaciones móviles o de escritorio que no pueden depender de la nube.
- Enriquecimiento de datos para búsqueda y recuperación: la puntuación restaurada facilita la segmentación en frases y mejora la indexación de documentos multilingües del sur de Asia.
- Fine-tuning sobre dominio propio: el notebook de ajuste permite continuar el entrenamiento con texto propio y exportar a ONNX para integrarlo en la librería yellowmist.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación cuenta un signo como correcto solo si es el signo correcto en la posición correcta.

Frente a `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, un XLM-RoBERTa unas 18 veces mayor, en los idiomas que ambos cubren:

| Idioma | Este modelo, puntuación | XLM-R, puntuación | Este modelo, mayúsculas | XLM-R, mayúsculas |
|---|---|---|---|---|
| kan_Knda | 71,2% | 57,1% | – | – |
| mal_Mlym | 69,6% | 53,0% | – | – |
| tam_Taml | 82,5% | 63,3% | – | – |
| tel_Telu | 74,9% | 56,0% | – | – |

Resultados por idioma en el conjunto de prueba:

| Idioma | F1 puntuación | F1 mayúsculas | Signos en test |
|---|---|---|---|
| kan_Knda | 72,7% | – | 1547 |
| mal_Mlym | 64,0% | – | 1432 |
| tel_Telu | 77,6% | – | 1300 |
| sin_Sinh | 81,6% | – | 1255 |
| tam_Taml | 82,6% | – | 1212 |

F1 media de puntuación: 75,7%. F1 media de mayúsculas: no disponible (los scripts evaluados no tienen caja).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo recomendado; el modelo corre en CPU con ONNX Runtime.
- En GPU, el modelo de 15M de parámetros ocupa del orden de decenas de megabytes en fp32 e int8, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no necesarias; cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo sin problema si se desea.
- Cabe en GPU consumer: sí, en todas; también en CPU y en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), librería yellowmist (Python, JavaScript y CLI), PyTorch, y exportación a ONNX desde el notebook de fine-tuning.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 puntuación (media o por idioma) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-INS | 15M | 255 caracteres por fragmento | 75,7% media; 64,0–82,6% por idioma | apache-2.0 | Hugging Face, on-device |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (unas 18 veces mayor) | no disponible | 53,0–63,3% en los idiomas comparados | no disponible | Hugging Face |
| Modelos de restauración de puntuación basados en BERT/XLM-R de propósito general | cientos de millones | típicamente 512 tokens | no disponible | variable | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó con el corpus YellowMIST; su comportamiento en dominios muy distintos (legal, médico, literario) puede degradarse. No se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al insertar puntuación y mayúsculas puede introducir marcas incorrectas, especialmente en textos ambiguos o con estructuras poco frecuentes.
- Limitación de contexto: procesa fragmentos de hasta 255 caracteres; el texto largo debe cortarse por espacios, lo que puede romper la coherencia en los límites de fragmento.
- Limitación de idioma: cubre únicamente scripts del sur de la India (kan, mal, sin, tam, tcy, tel); no está pensado para otros idiomas.
- Tratamiento de signos: `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y comillas, corchetes y guiones se dejan intactos; esto puede no ajustarse a convenciones editoriales estrictas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento si se redistribuye el modelo.
- Caveat de producción: el repositorio ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `INS/`); este repositorio se mantiene para versiones antiguas de la librería yellowmist, por lo que las versiones nuevas cargan desde el nuevo repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-INS
- Nuevo repositorio: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta INS del nuevo repositorio: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/INS
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INS
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
