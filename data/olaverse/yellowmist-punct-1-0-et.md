# olaverse/YellowMIST-Punct-1.0-ET

## Resumen

YellowMIST-Punct-1.0-ET es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por Olaverse Labs, diseñado específicamente para lenguas que emplean la escritura etíope (Ge'ez). El modelo parte de un codificador de caracteres de 15M de parámetros (`olaverse/YellowMIST-Encoder-15M-ET`) al que se añaden dos cabezas de clasificación: una que predice el signo de puntuación tras cada carácter y otra que determina si el carácter debe ir en mayúscula. Su propósito es reconstruir la puntuación y las mayúsculas en textos que carecen de ellas, como salidas de reconocimiento automático del habla o mensajes de chat informales.

La relevancia de este modelo reside en su enfoque carácter a carácter y su tamaño reducido (14.979.735 parámetros), que lo hacen apto para inferencia en dispositivo (on-device) mediante ONNX Runtime sobre CPU. Cubre dos lenguas probadas: amárico (`amh_Ethi`) y tigriña (`tir_Ethi`), y emplea los signos propios de la escritura etíope (። y ፣) en lugar de los signos latinos convencionales. Está publicado bajo licencia Apache 2.0.

El modelo se distribuye como parte del ecosistema `yellowmist`, una librería que descarga automáticamente el modelo adecuado según el idioma, selecciona la región correcta y ejecuta la inferencia con ONNX Runtime. Existe una versión reubicada en `olaverse/YellowMIST-Punct-1.0` (carpeta `ET/`), mientras que este repositorio se mantiene para versiones antiguas de la librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de caracteres (character-level encoder) con dos cabezas de clasificación de tokens |
| Parametros totales | 14.979.735 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por fragmento (hasta 255 caracteres de texto más el token de idioma) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos en safetensors |
| Idiomas soportados | amárico (`amh_Ethi`), tigriña (`tir_Ethi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo se construye sobre `olaverse/YellowMIST-Encoder-15M-ET`, un codificador de caracteres de 15M de parámetros. Sobre él se añaden dos cabezas pequeñas: una predice el signo de puntuación que sigue a cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra determina si el carácter es mayúscula. Al operar a nivel de carácter, el modelo es robusto frente a grafías inusuales y signos diacríticos ausentes, ya que no depende de un tokenizador subword.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20M de caracteres por idioma), con la puntuación eliminada y el texto en minúsculas. Los idiomas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), mientras que comillas, paréntesis y guiones se dejan intactos. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado tras cada carácter (punto, coma, interrogación, exclamación) empleando los signos propios de la escritura etíope (። y ፣).
- Truecasing: determina qué caracteres deben ir en mayúscula, aunque para escrituras sin distinción de caja (como la etíope) esta cabeza no aplica.
- Procesamiento a nivel de carácter: tolera grafías irregulares y ausencia de marcas diacríticas sin romper la tokenización.
- Soporte multilingüe limitado a amárico y tigriña dentro de la escritura Ge'ez.
- Inferencia en dispositivo: ejecutable con ONNX Runtime sobre CPU, sin necesidad de GPU.
- Integración con la librería `yellowmist` (Python, JavaScript y CLI) y uso directo mediante ONNX Runtime.
- Capacidad de fine-tuning sobre texto propio mediante la API de entrenamiento de `yellowmist`.

## Casos de uso

- Post-procesado de reconocimiento automático del habla (ASR): las transcripciones de amárico y tigriña suelen carecer de puntuación; el modelo la restaura y aplica los signos etíopes correctos, mejorando la legibilidad de subtítulos y actas.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación ni mayúsculas, el modelo puede reformatear el texto antes de mostrarlo o archivarlo.
- Preprocesado para pipelines de PLN: antes de aplicar análisis sintáctico, traducción automática o resumen, el modelo inserta puntuación que facilita la segmentación de oraciones en lenguas etíopes.
- Transcripción de reuniones y notas de voz: integrado en herramientas de dictado para amárico y tigriña, convierte la salida cruda del ASR en texto puntuado listo para su distribución.
- Indexación y búsqueda de documentos: al restaurar la puntuación en corpus no puntuados, mejora la segmentación y la recuperación de información en motores de búsqueda para estas lenguas.
- Despliegue en dispositivos de bajos recursos: gracias a sus ~15M de parámetros y a la cuantización int8, puede ejecutarse en teléfonos móviles o sistemas embebidos para puntuar texto localmente sin conexión.
- Fine-tuning para dominios específicos: organizaciones que dispongan de texto puntuado propio (por ejemplo, corpus legales o médicos en amárico) pueden reentrenar el modelo con la API de `yellowmist` para adaptarlo a su registro.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación solo cuenta un signo como correcto si es el signo adecuado en la posición adecuada.

| Idioma | F1 puntuación (este modelo) | F1 puntuación (XLM-R) | F1 mayúsculas (este modelo) | F1 mayúsculas (XLM-R) | Marcas en test |
|---|---|---|---|---|---|
| `tir_Ethi` | 83,1% | no disponible | – | no disponible | 1398 |
| `amh_Ethi` | 57,9% | 55,1% | – | no disponible | 1369 |

F1 medio de puntuación: 70,5%. La comparación se realizó contra `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, un modelo XLM-RoBERTa aproximadamente 18 veces mayor. En amárico, este modelo supera al XLM-R (62,0% frente a 55,1% en la comparativa directa reportada). No se dispone de F1 de mayúsculas porque la escritura etíope no distingue caja.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantización int8; el modelo pesa aproximadamente 15M de parámetros, por lo que el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU mediante ONNX Runtime. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo, pero es innecesaria.
- Cabe en cualquier GPU consumer y en dispositivos móviles o embebidos gracias a su tamaño reducido y a la cuantización int8.
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), librería `yellowmist` (Python, JavaScript, CLI), PyTorch para fine-tuning.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; el diseño on-device y la cuantización int8 sugieren latencias de milisegundos por fragmento de 256 caracteres en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | F1 puntuación (amárico) |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-ET | 14,98M | 256 caracteres | amh, tir | Apache 2.0 | 57,9%–62,0% |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (18× mayor) | no disponible | multilingüe | no disponible | 55,1% |
| YellowMIST-Encoder-15M-ET (modelo base) | ~15M | no disponible | multilingüe | no disponible | no aplica (sin cabezas de puntuación) |

La comparativa principal disponible es frente al modelo XLM-RoBERTa de puntuación, que es aproximadamente 18 veces mayor. YellowMIST-Punct-1.0-ET logra resultados superiores en amárico con una fracción del tamaño, lo que lo hace más adecuado para despliegue en dispositivo. No se dispone de datos de otros modelos comparables específicos para escritura etíope en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística limitada: solo se han probado amárico y tigriña; no se garantiza su funcionamiento en otras lenguas de la escritura Ge'ez.
- Ventana de contexto corta: 256 caracteres por fragmento; textos más largos deben dividirse en trozos de como máximo 255 caracteres cortando por espacios, lo que puede afectar a la coherencia en los límites.
- Puntuación simplificada: `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), por lo que no distingue esos signos.
- Sin truecasing efectivo en escrituras sin caja: la cabeza de mayúsculas no aporta valor en etíope, ya que la escritura no distingue mayúsculas y minúsculas.
- Riesgo de alucinación de puntuación: al ser un modelo generativo de etiquetas, puede insertar signos incorrectos en textos ambiguos o con estructuras atípicas.
- Sesgos del corpus: entrenado sobre documentos web del corpus YellowMIST, puede reflejar sesgos de dominio y estilo de ese material; el rendimiento en registros muy distintos (legal, técnico, literario) puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones de los datos de entrenamiento subyacentes del corpus YellowMIST, no detalladas en la información disponible.
- Repositorio reubicado: este repositorio se mantiene por compatibilidad con versiones antiguas de la librería; las versiones nuevas cargan desde `olaverse/YellowMIST-Punct-1.0` (carpeta `ET/`).
- Sin datos publicados de latencia, throughput ni consumo energético en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-ET
- Repositorio reubicado: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta ET del repositorio reubicado: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/ET
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ET
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Documentación de YellowMIST: https://olaverse-labs.github.io/yellowmist/
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Librería Dew en PyPI: https://pypi.org/project/dew-lm/
