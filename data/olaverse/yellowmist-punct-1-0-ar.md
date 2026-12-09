# olaverse/YellowMIST-Punct-1.0-AR

## Resumen

YellowMIST-Punct-1.0-AR es un modelo de restauración de puntuación y uso de mayúsculas (truecasing) desarrollado por olaverse, diseñado para procesar texto que carece de ambas, como la salida de sistemas de reconocimiento automático del habla o mensajes de chat informales. El modelo se especializa en lenguas de escritura árabe, cubriendo 21 idiomas, y emplea un enfoque a nivel de carácter que lo hace robusto frente a ortografías irregulares y diacríticos ausentes. Con solo 15 millones de parámetros, está pensado para inferencia en dispositivo (on-device) mediante ONNX Runtime sobre CPU.

El modelo se construye sobre el encoder de caracteres YellowMIST-Encoder-15M-AR y añade dos cabezas de clasificación: una que predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que determina si el carácter debe ir en mayúscula. Esta arquitectura ligera permite su despliegue en entornos con recursos limitados, manteniendo un rendimiento competitivo frente a modelos multilingües mucho mayores, como XLM-RoBERTa.

La relevancia actual del modelo radica en su eficiencia: ofrece una solución práctica para pipelines de transcripción y normalización de texto en lenguas de escritura árabe, con una licencia Apache 2.0 permisiva y un formato ONNX int8 que facilita su integración en aplicaciones de producción sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres transformer (YellowMIST-Encoder-15M-AR) con dos cabezas de clasificación (puntuación y mayúsculas) |
| Parametros totales | 15.000.855 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza (hasta 255 caracteres de entrada más token de idioma) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en formato original |
| Idiomas soportados | acm, aeb, apc, arb, ars, ary, arz, azb, bjn, brh, ckb, glk, hac, mzn, pbt, pes, pnb, sdh, skr, snd, uig, urd, uzs (21 idiomas de escritura árabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo se basa en un encoder de caracteres de 15 millones de parámetros, YellowMIST-Encoder-15M-AR, sobre el que se añaden dos cabezas lineales: una para predecir la puntuación tras cada carácter (5 clases: ninguna, punto, coma, interrogación, exclamación) y otra para determinar el uso de mayúsculas (clasificación binaria). Al operar a nivel de carácter, evita los problemas de tokenización en lenguas con ortografía variable y no requiere normalización compleja. El contexto máximo por pieza es de 256 caracteres, por lo que textos más largos deben segmentarse en fragmentos de hasta 255 caracteres cortando por espacios.

El entrenamiento se realizó durante 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres extraídas del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma). Los idiomas se muestrearon proporcionalmente al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con menos datos. La entrada se lowercased y se le eliminó la puntuación, de modo que el modelo aprende a restaurar ambos aspectos. Los signos `;` y `:` se aprenden como comas (excepto el signo de interrogación griego), y las comillas, corchetes y guiones se dejan intactos. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado (punto, coma, interrogación, exclamación) tras cada carácter, respetando los signos propios de cada escritura (danda para hindi, ። y ፣ para amharic, ، y ؟ para árabe, etc.).
- Truecasing: determina y aplica mayúsculas cuando la escritura las posee (no aplica a escrituras sin caja, como la árabe).
- Procesamiento a nivel de carácter: robusto ante ortografías irregulares, errores tipográficos y ausencia de diacríticos.
- Multilingüe: cubre 21 idiomas de escritura árabe, incluyendo árabe estándar (arb), árabe egipcio (arz), árabe levantino (apc), árabe del Golfo (acm), árabe norteafricano (ary), urdu (urd), persa (pes), pastún (pbt), kurdo sorani (ckb), uigur (uig), sindhi (snd), entre otros.
- Inferencia en dispositivo: optimizado para ejecutarse en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración con la librería yellowmist: disponible en Python, JavaScript y CLI, con descarga automática del modelo y selección de la región adecuada por idioma.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo especializado en una tarea de clasificación de tokens.

## Casos de uso

- Post-procesamiento de transcripciones ASR: tras un sistema de reconocimiento de voz que produce texto sin puntuación ni mayúsculas, el modelo restaura ambos elementos en lenguas de escritura árabe, mejorando la legibilidad de subtítulos y actas.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación, el modelo puede añadir signos y mayúsculas antes de mostrar el texto en informes o resúmenes.
- Preparación de corpus para NLP: textos extraídos de fuentes informales pueden normalizarse con puntuación y mayúsculas antes de alimentar modelos de análisis de sentimiento o extracción de información.
- Subtitulado automático: integrado en pipelines de generación de subtítulos para vídeo, restaura la puntuación en la salida de ASR para cumplir estándares de accesibilidad.
- Digitalización de documentos históricos o manuscritos: textos transcritos sin puntuación pueden recibir signos y mayúsculas para facilitar su lectura y archivado.
- Sistemas de respuesta de voz interactiva (IVR): las transcripciones de llamadas pueden normalizarse en tiempo real para su registro o análisis posterior, gracias a la baja latencia de un modelo de 15M en CPU.
- Herramientas de escritura asistida: integración en editores de texto para lenguas de escritura árabe que sugieran puntuación y mayúsculas en tiempo real sin conexión a servidores.

## Benchmarks y rendimiento

Los resultados publicados en la model card se basan en documentos web de retención del corpus YellowMIST, no usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación cuenta un signo como correcto solo si es el signo correcto en la posición correcta.

| Idioma | F1 puntuación (este modelo) | F1 puntuación (XLM-R) | F1 mayúsculas (este modelo) | F1 mayúsculas (XLM-R) |
|---|---|---|---|---|
| arb_Arab | 70.1% | 49.6% | – | – |
| pbt_Arab | 63.7% | 44.2% | – | – |
| pes_Arab | 65.5% | 55.4% | – | – |

Media de F1 de puntuación en todos los idiomas: 54.5%. La F1 media de mayúsculas no se reporta (guion) porque las escrituras árabes no tienen caja. El modelo supera a XLM-RoBERTa (aproximadamente 18 veces mayor) en los tres idiomas comparados.

Resultados por idioma (F1 de puntuación, número de signos en test):

| Idioma | F1 puntuación | Signos en test |
|---|---|---|
| arz_Arab | 83.8% | 623 |
| uzs_Arab | 75.1% | 902 |
| ary_Arab | 68.5% | 1321 |
| arb_Arab | 66.7% | 1079 |
| pes_Arab | 64.7% | 959 |
| uig_Arab | 64.1% | 1091 |
| urd_Arab | 63.4% | 1158 |
| snd_Arab | 58.6% | 1134 |
| pbt_Arab | 57.8% | 1228 |
| mzn_Arab | 57.1% | 21 |
| pnb_Arab | 56.8% | 140 |
| ckb_Arab | 54.1% | 1049 |
| hac_Arab | 51.3% | 1141 |
| azb_Arab | 50.5% | 1031 |
| sdh_Arab | 46.5% | 1218 |
| glk_Arab | 46.5% | 362 |
| acm_Arab | 42.9% | 700 |
| bjn_Arab | 40.8% | 847 |
| ars_Arab | 34.5% | 744 |
| apc_Arab | 31.3% | 979 |
| aeb_Arab | 29.7% | 1119 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX int8 ocupa aproximadamente 15-20 MB en disco y puede ejecutarse en CPU con menos de 100 MB de RAM.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no es necesario.
- Cabe en cualquier dispositivo consumer: móviles, Raspberry Pi, navegadores (vía ONNX Runtime Web) y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (recomendado), librería yellowmist (Python, JavaScript, CLI), integración manual con los archivos ONNX, vocab.json, punct.json y onnx.json.
- Latencia y throughput: no se han publicado mediciones específicas; para un modelo de 15M en CPU, se espera latencia de milisegundos por pieza de 255 caracteres, adecuada para procesamiento en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 puntuación (arb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AR | 15M | 255 caracteres | 70.1% | Apache 2.0 | Hugging Face, ONNX |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (XLM-R base) | 512 tokens | 49.6% | No disponible | Hugging Face |
| Modelos de puntuación multilingües basados en XLM-R large | ~560M | 512 tokens | No disponible | No disponible | Hugging Face |

El modelo de olaverse es aproximadamente 18 veces más pequeño que XLM-RoBERTa base y supera su F1 en los idiomas comparados, con la ventaja de ejecutarse en CPU y con una licencia permisiva. No se dispone de comparación con otros modelos especializados en escritura árabe en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre lenguas de escritura árabe; no soporta otras escrituras ni idiomas fuera de la lista de 21.
- La longitud de contexto es de 255 caracteres por pieza; textos más largos deben segmentarse manualmente, lo que puede introducir errores en los límites.
- Los signos `;` y `:` se aprenden como comas, lo que puede ser inadecuado en contextos que requieran esos signos.
- Las comillas, corchetes y guiones no se restauran; se dejan como están.
- El rendimiento es variable según el idioma: desde 83.8% en arz hasta 29.7% en aeb, lo que refleja diferencias en la cantidad y calidad de los datos de entrenamiento.
- No se reportan sesgos específicos, pero al entrenarse con corpus web, puede heredar sesgos de los textos de origen.
- Riesgo de alucinación: bajo en cuanto a contenido, pero puede insertar puntuación incorrecta en casos ambiguos.
- Licencia Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de copyright.
- El repositorio original ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `AR/`); este repositorio se mantiene por compatibilidad con versiones antiguas de la librería yellowmist.
- No soporta tool calling ni agentes; es una herramienta de post-procesamiento, no un modelo generativo general.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AR
- Nuevo repositorio: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta AR en el nuevo repositorio: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/AR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AR
- Modelo de comparación XLM-R: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Repositorio GitHub de yellowmist: https://github.com/Olaverse-Labs/yellowmist
