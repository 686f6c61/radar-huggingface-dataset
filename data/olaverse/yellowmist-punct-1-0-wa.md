# olaverse/YellowMIST-Punct-1.0-WA

## Resumen

YellowMIST-Punct-1.0-WA es un modelo de restauración de puntuación y uso de mayúsculas (punctuation restoration y truecasing) desarrollado por olaverse. Su función es tomar texto que carece de puntuación y mayúsculas, como la salida de un sistema de reconocimiento de voz o mensajes de chat rápidos, y devolver las marcas de puntuación y las capitalizaciones correctas. Es un modelo orientado a ejecución en dispositivo (on-device) y está especializado en 18 idiomas de África Occidental con escritura latina.

El modelo se construye sobre el encoder de caracteres YellowMIST-Encoder-15M-WA, de aproximadamente 15 millones de parámetros, y añade dos cabezas de clasificación de tokens: una que predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que indica si el carácter debe ir en mayúscula. Al operar a nivel de carácter, es robusto frente a ortografías irregulares y ausencia de marcas tonales, ya que no depende de un tokenizador subword.

Su relevancia radica en que cubre lenguas de bajos recursos para las que apenas existen herramientas de este tipo, con un tamaño de 15M de parámetros (0,4 GB de repositorio) que permite ejecución en CPU mediante ONNX Runtime. La licencia Apache 2.0 facilita su integración tanto en investigación como en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (base: YellowMIST-Encoder-15M-WA) con dos cabezas de clasificación de tokens |
| Parámetros totales | 15.019.415 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 255 caracteres por fragmento (se recomienda trocear textos largos por espacios) |
| Tipos de cuantización | int8 (model.int8.onnx); pesos safetensors en el repo |
| Idiomas soportados | bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor (18 idiomas probados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de un encoder de caracteres de 15M de parámetros y añade dos cabezas pequeñas sobre la representación de cada carácter: una de puntuación con cinco clases (ninguna, punto, coma, interrogación, exclamación) y otra binaria de capitalización. El procesamiento es a nivel de carácter, con un identificador de idioma como token inicial (`<|lang:yor_Latn|>` en el ejemplo de uso), lo que permite que un mismo modelo cubra varios idiomas sin tokenizador subword.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres procedentes del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuación eliminada y el texto en minúsculas. Los idiomas se muestrearon en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con menos datos. El modelo aprende `;` y `:` como comas (salvo el signo de interrogación griego), y deja comillas, corchetes y guiones sin modificar. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Restauración de puntuación: inserta punto, coma, interrogación y exclamación tras cada carácter según el idioma.
- Truecasing: decide si cada carácter debe ir en mayúscula, con resolución a nivel de palabra en la librería.
- Soporte multilingüe para 18 idiomas de África Occidental en escritura latina (bambara, bereber, dagbani, dioula, inglés, ewe, fon, fuf, fuv, hausa, igbo, cabilio, kbp, criollo caboverdiano, kri, mossi, nzi, pcm, shi, susu, tiv, twi, wolof, yal, yoruba).
- Uso de marcas de puntuación propias de cada idioma cuando corresponda (el modelo base cubre otros sistemas de escritura con sus propios signos).
- Ejecución en dispositivo mediante ONNX Runtime en CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Postprocesado de transcripciones de voz a texto: tras un sistema ASR que devuelve texto sin puntuar ni capitalizar, el modelo restaura ambos aspectos para mejorar la legibilidad antes de mostrarlo o archivarlo.
- Normalización de mensajes de chat y SMS: convierte texto rápido en minúsculas y sin puntuación en texto presentable, útil en aplicaciones de mensajería o atención al cliente.
- Preparación de corpus para NLP: añadir puntuación y mayúsculas a textos de lenguas de bajos recursos para entrenar o evaluar otros modelos posteriores.
- Subtitulado automático: mejorar la legibilidad de subtítulos generados por ASR en lenguas de África Occidental antes de su publicación.
- Indexación y búsqueda de texto: la puntuación y capitalización restauradas mejoran la segmentación en frases para motores de búsqueda o sistemas de recuperación.
- Procesamiento en el dispositivo en aplicaciones móviles: al ejecutarse con ONNX Runtime en CPU y ocupar un repositorio de 0,4 GB, puede integrarse en apps sin depender de la nube.
- Edición y corrección de textos digitalizados: restaurar puntuación perdida en documentos OCR o digitalizaciones de bajo calidad.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación solo cuenta un acierto si la marca es la correcta en la posición correcta.

| Métrica | Valor |
|---|---|
| F1 media de puntuación | 55,9% |
| F1 media de mayúsculas | 70,1% |

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces más grande) en los idiomas que ambos cubren:

| Idioma | Puntuación (este modelo) | Puntuación (XLM-R) | Mayúsculas (este modelo) | Mayúsculas (XLM-R) |
|---|---|---|---|---|
| eng_Latn | 79,3% | 48,2% | 92,9% | 74,8% |

Resultados por idioma (F1 de puntuación / F1 de mayúsculas / marcas en test):

| Idioma | Puntuación F1 | Mayúsculas F1 | Marcas en test |
|---|---|---|---|
| kea_Latn | 49,3% | 61,8% | 1895 |
| fuv_Latn | 32,2% | 45,5% | 1725 |
| eng_Latn | 73,9% | 92,6% | 1663 |
| bam_Latn | 59,0% | 77,7% | 1598 |
| ibo_Latn | 62,1% | 80,2% | 1470 |
| hau_Latn | 60,3% | 86,7% | 1376 |
| fuf_Latn | 37,7% | 66,2% | 1317 |
| yor_Latn | 66,0% | 71,5% | 1214 |
| pcm_Latn | 65,0% | 87,8% | 977 |
| twi_Latn | 37,5% | 63,0% | 865 |
| kab_Latn | 80,1% | 94,9% | 644 |
| wol_Latn | 40,4% | 55,0% | 610 |
| ber_Latn | 87,8% | 94,3% | 549 |
| shi_Latn | 37,9% | 46,0% | 413 |
| dyu_Latn | 46,6% | 58,4% | 372 |
| mos_Latn | 34,7% | 53,9% | 300 |
| ewe_Latn | 48,5% | 55,5% | 191 |
| tiv_Latn | 86,7% | no disponible | 15 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con ONNX Runtime (versión int8 disponible).
- GPU recomendadas: no necesarias; puede ejecutarse en CPU. No se documentan requisitos de GPU para este modelo.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0,4 GB y el modelo tiene 15M de parámetros.
- Opciones de despliegue: ONNX Runtime (recomendado en la model card), librería `yellowmist` (Python, JavaScript, CLI), PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 puntuación (eng) | F1 mayúsculas (eng) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-WA | 15M | 255 caracteres | 79,3% | 92,9% | Apache 2.0 | Hugging Face |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (unas 18 veces mayor) | no disponible | 48,2% | 74,8% | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a 18 idiomas de África Occidental en escritura latina; fuera de ese conjunto el rendimiento no está garantizado.
- Ventana de 255 caracteres por fragmento; los textos largos deben trocearse por espacios, lo que puede producir inconsistencias en los límites.
- F1 media de puntuación del 55,9%, con idiomas por debajo del 40% (fuv, twi, shi, mos, fuf); la calidad varía mucho según la lengua.
- El modelo no restaura comillas, corchetes ni guiones, y trata `;` y `:` como comas.
- Riesgo de alucinación en el sentido de insertar puntuación incorrecta o capitalizar erróneamente, especialmente en idiomas con pocos datos de entrenamiento.
- No se documentan sesgos específicos, pero al entrenarse sobre documentos web puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del corpus de entrenamiento si se redistribuye el modelo.
- La model card indica que el modelo se ha movido al repositorio `olaverse/YellowMIST-Punct-1.0`, carpeta `WA/`; las versiones nuevas de la librería cargan desde allí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-WA
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0 (carpeta `WA/`)
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-WA
- Modelo de comparación: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
