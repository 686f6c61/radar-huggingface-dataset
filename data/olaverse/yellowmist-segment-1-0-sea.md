# olaverse/YellowMIST-Segment-1.0-SEA

## Resumen

YellowMIST-Segment-1.0-SEA es un modelo de segmentación de palabras (word segmentation) para tailandés, lao, jemer y birmano, cuatro escrituras del sudeste asiático que se escriben sin espacios entre palabras. Lo desarrolla el proyecto Olaverse Labs y se publica bajo licencia Apache-2.0. El modelo resuelve un problema previo a casi cualquier procesamiento de lenguaje natural en estos idiomas: delimitar las palabras antes de indexar, corregir ortografía, predecir la siguiente palabra o sintetizar voz.

Técnicamente es un encoder a nivel de carácter de unos 15 millones de parámetros (14.982.930 según los pesos en safetensors) afinado desde el modelo base olaverse/YellowMIST-Encoder-15M-SEA. La tarea se formula como etiquetado de tokens: el modelo marca el primer carácter de cada palabra, y un decodificador trivial reconstruye los límites. Un único modelo cubre las cuatro escrituras mediante un token de identificador de idioma (por ejemplo `tha_Thai`), y acepta texto con o sin espacios.

Su relevancia práctica está en el despliegue en dispositivo: el tamaño reducido y la exportación a ONNX con cuantización int8 permiten ejecutarlo en CPU sin GPU, integrándolo en aplicaciones móviles, navegador o servicios de baja latencia. El modelo no genera texto ni razona; es una herramienta especializada de preprocesamiento lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de carácter (base YellowMIST-Encoder-15M-SEA), cabeza de token-classification |
| Parametros totales | 14.982.930 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como cifra de contexto; la entrada se procesa en secuencias de longitud fija definida en `onnx.json` (campo `length`) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos PyTorch/safetensors en precisión original |
| Idiomas soportados | tailandés (tha), lao (lao), jemer (khm), birmano (mya) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de un encoder de caracteres de 15M de parámetros y se afina como clasificador por token: para cada carácter predice si inicia una palabra o no (la salida se interpreta con `argmax` sobre la posición 1, donde 1 indica inicio de palabra). La entrada se construye anteponiendo un token de idioma al texto normalizado en NFC, con padding y máscara de atención. El decodificado es determinista y ligero: se recorre el texto y se corta cuando el modelo marca inicio de palabra, respetando los espacios existentes.

El ajuste consistió en 4.000 pasos con lotes de 64 párrafos. Las etiquetas de jemer y birmano son oraciones segmentadas manualmente del Asian Language Treebank (ALT, Riza et al. 2016, CC BY 4.0), sin usar herramientas de segmentación para esos idiomas. Las de tailandés y lao son etiquetas plateadas (silver): texto del corpus YellowMIST segmentado con PyThaiNLP (newmm, diccionario CC0) y LaoNLP respectivamente. En la mitad de los ejemplos de lao, jemer y birmano se eliminaron los espacios, ya que buena parte del texto real carece de ellos. No se documenta uso de RLHF ni DPO, algo coherente con una tarea supervisada de etiquetado.

## Capacidades

- Segmentación de palabras en tailandés, lao, jemer y birmano a nivel de carácter.
- Manejo de texto con o sin espacios entre palabras.
- Selección de escritura mediante token de idioma (`tha_Thai`, `lao_Laoo`, `khm_Khmr`, `mya_Mymr`).
- Salida de límites de palabra reutilizable para indexación, búsqueda y corrección ortográfica.
- Ejecución en CPU mediante ONNX Runtime con pesos int8.
- Integración vía biblioteca `yellowmist` (Python, JavaScript y CLI), que descarga el modelo y selecciona la región correcta por idioma.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Búsqueda y recuperación de texto: antes de construir un índice invertido sobre documentos tailandeses, laos, jemeres o birmanos, el modelo delimita palabras para que los términos coincidan con las consultas de los usuarios.
- Corrección ortográfica: al disponer de palabras delimitadas, un corrector puede comparar cada token contra un diccionario y proponer candidatos, algo imposible sin segmentación previa en escrituras sin espacios.
- Predicción de siguiente palabra en teclados móviles: el modelo int8 en ONNX se ejecuta en CPU del dispositivo con latencia baja y permite alimentar un modelo de lenguaje de siguiente token a partir de palabras ya delimitadas.
- Síntesis de voz (TTS): la delimitación de palabras proporciona unidades para la prosodia y la pronunciación en tailandés, lao, jemer y birmano.
- Preprocesamiento de pipelines de NLP: como paso previo a etiquetado morfosintáctico, análisis de sentimiento o extracción de entidades en textos del sudeste asiático.
- Normalización y limpieza de corpus: inserción de espacios entre palabras para mejorar la legibilidad o para alimentar herramientas que esperan texto segmentado.
- Despliegue en navegador o aplicaciones de escritorio: la variante JavaScript de la biblioteca permite segmentar en cliente sin enviar texto a un servidor, útil por privacidad y coste.

## Benchmarks y rendimiento

Resultados de F1 de palabra sobre conjuntos de test públicos segmentados manualmente (una palabra cuenta solo si ambos extremos son correctos). La columna "herramienta abierta" es la opción habitual por idioma ejecutada sobre las mismas frases.

| Idioma | Conjunto de test | Este modelo | Herramienta abierta |
|---|---|---|---|
| tha_Thai | BEST 2010 (split de train, usado solo como test) | 69,0 % | 69,3 % (PyThaiNLP newmm) |
| khm_Khmr | khPOS OPEN-TEST | 67,5 % | 92,5 % (khmer-nltk) |
| mya_Mymr | myPOS 3.0 | 84,4 % | 83,1 % (pyidaungsu) |
| lao_Laoo | HVULao_NLP Datatest1k | 74,6 % | 75,1 % (LaoNLP) |
| khm_Khmr | khPOS OPEN-TEST, compuestos separados en sus partes | 74,7 % | no disponible |
| khm_Khmr | ALT held-out test | 98,1 % | no disponible |
| mya_Mymr | ALT held-out test | 95,2 % | no disponible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con ~15M de parámetros, los pesos en int8 ocupan del orden de decenas de MB y la inferencia cabe holgadamente en memoria de CPU.
- GPU recomendadas: no necesarias. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero el modelo está pensado para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en dispositivos móviles y navegador.
- Opciones de despliegue: ONNX Runtime (recomendado, variante int8), biblioteca `yellowmist` en Python, JavaScript y CLI, pesos PyTorch/safetensors para fine-tuning.
- Latencia y throughput: no se publican cifras concretas; el diseño apunta a inferencia en CPU de baja latencia por su tamaño y cuantización int8.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parámetros | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Segment-1.0-SEA | Encoder carácter + token-classification | tha, lao, khm, mya | ~15M | Apache-2.0 | Un modelo para cuatro escrituras, on-device |
| PyThaiNLP newmm | Segmentador basado en diccionario | tha | no disponible (basado en diccionario) | CC0 (diccionario) | Referencia para tailandés; F1 69,3 % en BEST 2010 |
| khmer-nltk | Segmentador para jemer | khm | no disponible | no disponible | Sigue convención khPOS; F1 92,5 % en khPOS |
| pyidaungsu | Segmentador para birmano | mya | no disponible | no disponible | F1 83,1 % en myPOS 3.0 |
| LaoNLP | Segmentador para lao | lao | no disponible | Apache-2.0 | F1 75,1 % en HVULao_NLP Datatest1k |

## Limitaciones y advertencias

- Los límites de palabra en estas escrituras son en parte convencionales: los conjuntos de test discrepan entre sí, por lo que varios puntos de F1 reflejan estilo y no error.
- El jemer sigue las fronteras de palabra de ALT, no las de khPOS: ALT segmenta más fino (3,9 caracteres por palabra frente a 4,65 en khPOS) y separa las partes de los compuestos. Por eso en khPOS el modelo queda muy por debajo de khmer-nltk, mientras que en el test de ALT alcanza el 98 %. Un modelo entrenado con etiquetas estilo khPOS muestra el patrón inverso (93 % en khPOS, 67 % en ALT). Hay que elegir la convención que espere la aplicación.
- El birmano también sigue ALT; coincide con pyidaungsu en myPOS y alcanza el 95 % en el test de ALT.
- En tailandés y lao el modelo aprendió de la salida de herramientas abiertas, por lo que hereda sus hábitos y errores.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir segmentaciones incorrectas en texto ruidoso, con errores ortográficos o mezcla de escrituras.
- Limitación de idioma: solo cubre tha, lao, khm y mya; no procesa otras escrituras.
- Licencia Apache-2.0 para código y pesos, lo que permite uso comercial; las fuentes de etiquetas (ALT CC BY 4.0, PyThaiNLP CC0, LaoNLP Apache-2.0 y diccionarios asociados) también admiten uso comercial.
- Para producción conviene validar contra el conjunto de test que refleje la convención de segmentación de la aplicación, dado que la métrica varía mucho según el corpus de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Segment-1.0-SEA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-SEA
- Documentación: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Asian Language Treebank (Riza et al., O-COCOSDA 2016): no disponible como enlace directo en la información proporcionada
