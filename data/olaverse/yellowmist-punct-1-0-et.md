# olaverse/YellowMIST-Punct-1.0-ET

## Resumen

YellowMIST-Punct-1.0-ET es un modelo de restauración de puntuación y truecasing (reconstrucción de mayúsculas) desarrollado por Olaverse Labs. Se trata de un modelo de clasificación de tokens a nivel de carácter, construido sobre el encoder `olaverse/YellowMIST-Encoder-15M-ET` de aproximadamente 15 millones de parámetros, al que se le añaden dos cabezas de predicción: una que decide el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que indica si el carácter debe ir en mayúscula. Resuelve el problema de reinsertar puntuación y mayúsculas en texto que carece de ellas, como la salida de sistemas de reconocimiento automático del habla o mensajes de chat informales.

Este modelo concreto cubre el grupo de escritura etíope (Ge'ez) y está entrenado y evaluado para dos lenguas: amhárico (`amh_Ethi`) y tigriña (`tir_Ethi`). Es un modelo diseñado para ejecutarse en dispositivo (on-device) mediante ONNX Runtime sobre CPU, con un tamaño de repositorio de 0,4 GB y pesos cuantizados a int8. Su relevancia radica en que ofrece una alternativa ligera y multilingüe a modelos mucho más grandes, con un rendimiento competitivo en su dominio y una licencia Apache 2.0 permisiva para uso comercial.

La arquitectura es un encoder a nivel de carácter, lo que evita problemas de tokenización con ortografías irregulares o marcas diacríticas ausentes. El modelo se distribuye con la librería `yellowmist` (Python y JavaScript) y también puede usarse directamente con ONNX Runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder a nivel de carácter (transformer) con dos cabezas de clasificación de tokens |
| Parámetros totales | 14.979.735 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 255 caracteres por fragmento (segmentación en espacios para textos más largos) |
| Tipos de cuantización | int8 (ONNX); pesos safetensors en precisión original |
| Idiomas soportados | amhárico (`amh_Ethi`), tigriña (`tir_Ethi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.int8.onnx) |

## Arquitectura y entrenamiento

El modelo parte de `olaverse/YellowMIST-Encoder-15M-ET`, un encoder de 15 millones de parámetros que opera a nivel de carácter. Sobre él se añaden dos cabezas: una de clasificación de puntuación (cinco clases: ninguna, punto, coma, interrogación, exclamación) y otra de truecasing (mayúscula o no). Al leer caracteres en lugar de subpalabras, el modelo es robusto frente a ortografías inusuales y marcas diacríticas ausentes, y no depende de un tokenizador específico.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua), con la puntuación eliminada y el texto en minúsculas como entrada. Las lenguas se muestrearon en proporción al tamaño de su corpus elevado a la potencia 0,3. El modelo aprende `;` y `:` como comas (excepto el signo de interrogación griego); las comillas, paréntesis y guiones se dejan intactos. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado tras cada carácter (punto, coma, interrogación, exclamación) según el contexto.
- Truecasing: reconstruye mayúsculas donde la escritura las admite (en escrituras sin mayúsculas como la etíope, esta capacidad no aplica).
- Puntuación específica por lengua: emplea los signos propios de cada escritura (por ejemplo, ። y ፣ para amhárico).
- Procesamiento a nivel de carácter: no requiere tokenizador y tolera ortografías irregulares.
- Multilingüe dentro del grupo etíope: cubre amhárico y tigriña.
- Ejecución en dispositivo (on-device) mediante ONNX Runtime sobre CPU.
- Integración con la librería `yellowmist` (Python, JavaScript y CLI).
- No se mencionan en la información disponible capacidades de tool calling, agentes, visión o audio.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla que produce texto sin puntuar ni capitalizar, el modelo reinserta puntos, comas e interrogaciones, mejorando la legibilidad de subtítulos y actas en amhárico y tigriña.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación, el modelo puede restaurar el formato antes de mostrarlo o archivarlo, con inferencia en CPU y baja latencia.
- Preparación de corpus para entrenamiento: textos históricos o digitalizados sin puntuación pueden normalizarse antes de usarse en el entrenamiento de modelos mayores, gracias a su licencia Apache 2.0 y su bajo coste computacional.
- Accesibilidad y lectura fácil: la restauración de puntuación y mayúsculas facilita la lectura a personas con dificultades o a sistemas de texto a voz que dependen de la puntuación para la prosodia.
- Procesamiento en el borde (edge): al ejecutarse con ONNX Runtime en CPU y con pesos int8, puede desplegarse en dispositivos con recursos limitados, como móviles o sistemas embebidos, sin conexión a la nube.
- Enriquecimiento de datos en pipelines de NLP: inserción de puntuación como paso previo a análisis sintáctico, traducción automática o resumen, donde la puntuación mejora la calidad de las etapas posteriores.
- Fine-tuning sobre dominio propio: el cuaderno de ajuste fino permite adaptar el modelo a textos específicos (por ejemplo, legales o médicos) en las lenguas cubiertas.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación solo cuenta un signo como correcto si es el signo adecuado en la posición adecuada.

| Lengua | F1 puntuación | F1 mayúsculas | Marcas en test |
|---|---|---|---|
| `tir_Ethi` | 83,1% | – | 1398 |
| `amh_Ethi` | 57,9% | – | 1369 |

Media de F1 de puntuación: 70,5%. La media de F1 de mayúsculas no aplica porque las escrituras de este grupo no tienen mayúsculas.

Comparativa con un modelo multilingüe grande (`1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, aproximadamente 18 veces mayor) en las lenguas que ambos cubren:

| Lengua | Este modelo (puntuación) | XLM-R (puntuación) | Este modelo (mayúsculas) | XLM-R (mayúsculas) |
|---|---|---|---|---|
| `amh_Ethi` | **62,0%** | 55,1% | – | – |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; con pesos int8 el modelo ocupa del orden de decenas de MB, adecuado para CPU.
- GPU recomendadas: no son necesarias; el modelo está pensado para ONNX Runtime en CPU.
- ¿Cabe en GPU de consumo? Sí, con enorme holgura, aunque su diseño es para CPU.
- Opciones de despliegue: ONNX Runtime (recomendado), librería `yellowmist` (Python, JavaScript, CLI).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 15M de parámetros sobre fragmentos de hasta 255 caracteres, se espera una latencia baja en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 puntuación (amh_Ethi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-ET | 14,98M | 255 caracteres | 62,0% | Apache 2.0 | Hugging Face, librería `yellowmist` |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~18 veces mayor (no disponible el dato exacto) | No disponible | 55,1% | No disponible | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables específicos para escritura etíope.

## Limitaciones y advertencias

- Las escrituras de este grupo (Ge'ez) no tienen mayúsculas, por lo que la cabeza de truecasing no aporta resultados en estas lenguas.
- El rendimiento en amhárico (57,9% de F1) es notablemente inferior al de tigriña (83,1%), lo que puede reflejar mayor dificultad o menor calidad de datos para esa lengua.
- El modelo procesa fragmentos de hasta 255 caracteres; los textos más largos deben cortarse en espacios, lo que puede afectar a la coherencia en los límites.
- Aprende `;` y `:` como comas (excepto el signo de interrogación griego), por lo que no distingue esos signos.
- Las comillas, paréntesis y guiones se dejan intactos; no se restauran ni se insertan.
- Riesgo de alucinación de puntuación en contextos ambiguos, especialmente en textos muy cortos o con estructura atípica.
- Solo cubre amhárico y tigriña dentro del grupo etíope; no es un modelo multilingüe general.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento del corpus YellowMIST para producción.
- No se han publicado datos sobre sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-ET
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ET
- Modelo comparativo XLM-R: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Documentación: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Librería Dew: https://pypi.org/project/dew-lm/
