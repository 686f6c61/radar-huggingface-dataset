# olaverse/YellowMIST-Punct-1.0-SEA

## Resumen

YellowMIST-Punct-1.0-SEA es un modelo de restauración de puntuación y truecasing (reintroducción de mayúsculas) para lenguas del sudeste asiático y el área tibetana. Lo desarrolla olaverse y se distribuye bajo licencia Apache 2.0. El problema que resuelve es concreto: tomar texto sin puntuación ni mayúsculas —típico de transcripciones de voz o mensajes rápidos de chat— y devolverle los signos propios de cada escritura. Es un modelo muy pequeño, pensado para ejecución en dispositivo (on-device) sobre CPU.

Técnicamente es un encoder a nivel de carácter de aproximadamente 15 millones de parámetros (14.984.535 pesos en safetensors), construido sobre el checkpoint base olaverse/YellowMIST-Encoder-15M-SEA, al que se le añaden dos cabezas de clasificación de tokens: una predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra indica si el carácter va en mayúscula. Al operar sobre caracteres, no sobre subpalabras, evita problemas de tokenizador con ortografías irregulares o marcas diacríticas ausentes.

Cubre siete lenguas probadas: tibetano (bod), birmano (mya), laosiano (lao), dzongkha (dzo), jemer (khm), tailandés (tha) y shan (shn). La model card destaca que ninguna de estas lenguas está cubierta por los grandes modelos multilingües de puntuación con los que se compararon. Su relevancia actual radica en el despliegue ligero: cabe en CPU y se integra vía ONNX Runtime, lo que lo hace viable para pipelines de ASR y mensajería en producción sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder a nivel de carácter (transformer) con dos cabezas de clasificación de tokens |
| Parametros totales | 14.984.535 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza (entrada de hasta 255 caracteres; el texto largo se corta por espacios) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en precisión completa |
| Idiomas soportados | blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha (7 probados: bod, mya, lao, dzo, khm, tha, shn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (pytorch, onnx) |

## Arquitectura y entrenamiento

El modelo parte de un encoder de caracteres de 15M de parámetros (YellowMIST-Encoder-15M-SEA) y añade dos cabezas pequeñas sobre la salida por carácter: una para el signo de puntuación (cinco clases: ninguno, punto, coma, interrogación, exclamación) y otra binaria para mayúscula. La entrada se normaliza a NFC y se pasa a minúsculas; cada secuencia se prefija con un token de idioma (`<|lang:...|>`) que condiciona la predicción. Al trabajar a nivel de carácter, el modelo no depende de un vocabulario de subpalabras y tolera grafías irregulares.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres, extraídos del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua), con la puntuación eliminada y el texto en minúsculas. Las lenguas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de las lenguas minoritarias. La model card indica que `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y que comillas, paréntesis y guiones se dejan intactos. No se documenta RLHF ni DPO.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado tras cada carácter según la lengua, incluyendo los signos propios de cada escritura (danda, ።, ፣, ،, ؟, etc.).
- Truecasing: reintroduce mayúsculas donde la escritura las tiene (en este grupo de escrituras, ninguna las emplea, por lo que solo se restaura puntuación).
- Procesamiento a nivel de carácter: robusto ante ortografías inusuales y marcas tonales ausentes.
- Multilingüe con condicionamiento por token de idioma: un único modelo sirve varias lenguas de la región.
- Ejecución en dispositivo: inferencia en CPU mediante ONNX Runtime, sin GPU.
- Integración con librería: API en Python, JavaScript y CLI (`yellowmist punct`).
- Clasificación de tokens (pipeline token-classification): salida por carácter apta para postprocesado propio.
- Capacidad de fine-tuning: el notebook oficial permite continuar el preentrenamiento, ajustar una tarea y exportar a ONNX.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento de voz en tailandés, laosiano o birmano, el modelo reinserta puntos, comas e interrogaciones para hacer legible la salida antes de mostrarla o almacenarla.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación, el modelo restaura signos para mejorar la presentación y el análisis posterior.
- Preparación de corpus para NLP: textos sin puntuar procedentes de web o foros se normalizan antes de tareas de parsing, traducción o resumen.
- Subtitulado automático: los subtítulos generados por ASR carecen de puntuación; el modelo la añade por segmentos de hasta 255 caracteres, cortando por espacios.
- Procesamiento en dispositivos de bajos recursos: al ejecutarse en CPU vía ONNX int8, es adecuado para aplicaciones móviles o embebidas en lenguas del sudeste asiático donde no hay GPU disponible.
- Enriquecimiento de datos para entrenamiento: corpus sin puntuar se anotan automáticamente para crear datasets de entrenamiento de otros modelos de lenguaje en estas lenguas.
- Fine-tuning por dominio: con el notebook oficial, un equipo puede ajustar el modelo a su propio texto punctuado (por ejemplo, transcripciones médicas o legales) y registrarlo en la librería.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación cuenta un signo como correcto solo si es el signo correcto en la posición correcta.

| Lengua | F1 puntuación | F1 mayúsculas | Signos en test |
|---|---|---|---|
| bod_Tibt | 92,4% | – | 1593 |
| dzo_Tibt | 93,4% | – | 1001 |
| tha_Thai | 87,7% | – | 390 |
| mya_Mymr | 77,2% | – | 1219 |
| shn_Mymr | 76,2% | – | 51 |
| lao_Laoo | 71,7% | – | 1218 |
| khm_Khmr | 55,7% | – | 988 |
| Media | 79,2% | – | – |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo int8 ocupa una fracción del repo de 0,4 GB.
- GPU recomendadas: no necesarias; el modelo está diseñado para CPU mediante ONNX Runtime. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque su uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (recomendado), librería yellowmist (Python, JavaScript, CLI), PyTorch para entrenamiento y fine-tuning.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 15M de parámetros y contexto de 256 caracteres, se espera latencia muy baja en CPU, pero no se documentan cifras.

## Comparativa con modelos similares

La model card afirma que ninguna lengua de este grupo está cubierta por los grandes modelos multilingües de puntuación con los que se compararon, por lo que no se dispone de una comparativa directa publicada.

| Modelo | Parámetros | Contexto | Idiomas SEA | Licencia | Despliegue |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-SEA | 15M | 256 caracteres | 7 probados | Apache 2.0 | CPU / ONNX |
| Modelos multilingües de puntuación de gran tamaño | no disponible | no disponible | no cubren estas lenguas según la model card | no disponible | GPU |
| Alternativas específicas por lengua | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Las escrituras de este grupo no tienen mayúsculas, por lo que solo se restaura puntuación; la cabeza de truecasing no aporta en estas lenguas.
- Los resultados se miden sobre texto web escrito; las transcripciones de voz y el chat se puntúan de forma distinta, por lo que cabe esperar cierta caída de rendimiento.
- El jemer obtiene la F1 más baja (55,7%), lo que limita su uso en producción para esa lengua sin revisión humana.
- El contexto es de 255 caracteres por pieza; textos largos deben cortarse por espacios, lo que puede perder coherencia entre fragmentos.
- `;` y `:` se aprenden como comas, y comillas, paréntesis y guiones se dejan intactos; no se restauran esos signos.
- Riesgo de alucinación: al ser un modelo de clasificación por carácter, puede insertar signos incorrectos en posiciones ambiguas, especialmente en texto ruidoso o de dominio distinto al de entrenamiento.
- Sesgos: el muestreo por tamaño de corpus elevado a 0,3 puede infrarrepresentar lenguas con pocos datos; shan solo tiene 51 signos en test, por lo que su F1 es poco fiable.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST si se redistribuyen datos derivados.
- La model card está truncada en el apartado de límites; no se dispone del texto completo de advertencias del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-SEA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-SEA
- Documentación: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Librería Dew (PyPI): https://pypi.org/project/dew-lm/
