# olaverse/YellowMIST-Encoder-15M-AMR

## Resumen

YellowMIST-Encoder-15M-AMR es un encoder minúsculo de nivel de carácter (15,0 millones de parámetros) desarrollado por olaverse para tareas de etiquetado y corrección de texto sobre lenguas de las Américas escritas en alfabeto latino. Cubre 42 idiomas, entre ellos inglés, haitiano, papiamento, groenlandés, náhuatl, quechua, guaraní, mapudungun y varias lenguas criollas y planificadas. No es un modelo generativo: lee texto en ambas direcciones (bidireccional, estilo BERT) y devuelve etiquetas o texto corregido.

Su interés práctico está en el despliegue en dispositivo (on-device): al operar a nivel de punto de código Unicode NFC, prescinde de tokenizador y maneja cualquier ortografía o marca tonal de su script. Con 60 MB en fp32 y unos 15 MB en int8, encaja en móviles y sistemas embebidos donde un modelo de subpalabras no cabría.

La arquitectura es un encoder híbrido "Dew" con 4 capas Gated DeltaNet bidireccionales y 2 capas de atención, tamaño oculto 320 y contexto de entrenamiento de 512 caracteres. Se distribuye como modelo base para fine-tuning, con utilidades específicas en la librería `yellowmist` para puntuación, segmentación y restauración de marcas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder: 6 capas (4 Gated DeltaNet bidireccionales + 2 de atención), FFN SwiGLU densa, hidden size 320 |
| Parametros totales | 15.021.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; admite texto más largo en inferencia |
| Tipos de cuantizacion | int8 mencionada (≈15 MB); el archivo cuantizado no está exportado todavía |
| Idiomas soportados | 42 lenguas latinas de las Américas (agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportación ONNX vía la librería `yellowmist` |

## Arquitectura y entrenamiento

El modelo emplea un encoder híbrido denominado Dew con patrón de capas `GGAGGA`: cuatro capas Gated DeltaNet (memoria de tamaño fijo leída en sentido directo e inverso) y dos capas de atención, cada una seguida de un bloque feed-forward SwiGLU denso. El tamaño oculto es 320 y la entrada son caracteres Unicode en forma NFC, con el primer token del texto reservado como etiqueta de idioma (`<|lang:xxx_Xxxx|>`). Esta disposición se eligió tras un piloto de 3 semillas sobre datos de África Occidental, donde superó a un encoder transformer del mismo tamaño en todas las pruebas y por más que la dispersión entre semillas.

El objetivo de entrenamiento es enmascarado de caracteres: se ocultan tramos de 3 caracteres en el 15 % de las posiciones y el modelo los rellena. Los datos proceden del corpus YellowMIST (texto web y de chat filtrado por licencia), con 2.050 millones de caracteres únicos en este grupo. Se entrenó sobre 4.000 millones de caracteres en 61.035 pasos de 128 × 512; las lenguas pequeñas se repiten como máximo 4 veces y el inglés se limita a un cuarto del texto de entrenamiento. No se menciona RLHF ni DPO.

## Capacidades

- Relleno de caracteres enmascarados (tarea `fill-mask`) a nivel de punto de código.
- Detección de cambio de código (code-switching) entre lenguas del grupo.
- Segmentación de palabras y restauración de límites.
- Autocorrección de texto.
- Restauración de marcas tonales y diacríticos en lenguas que los usan.
- Restauración de puntuación y mayúsculas.
- Reconocimiento de entidades nombradas (NER) de pequeño tamaño.
- Etiquetado del idioma por palabra.
- Multilingüe dentro del grupo latinoamericano; sin generación de texto.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un encoder de etiquetado.

## Casos de uso

- Autocorrección en teclados móviles: al operar por carácter y pesar 15 MB en int8, puede ejecutarse en el propio dispositivo para corregir erratas y restaurar diacríticos sin conexión.
- Restauración de tonos y marcas en lenguas como náhuatl, quechua o yucateco: un fine-tune sobre el encoder recupera las marcas que el usuario omite al escribir en chat.
- Puntuación y mayúsculas automáticas en transcripciones de voz: el modelo base se ajusta con `finetune_punct` para insertar puntuación en texto sin formato.
- Segmentación de palabras en lenguas sin separadores claros o con convenciones inconsistentes, útil en pipelines de indexación y búsqueda.
- Detección de cambio de código en conversaciones bilingües (por ejemplo, español-inglés o guaraní-español) para enrutar consultas a módulos lingüísticos adecuados.
- NER ligero en dispositivos para extraer nombres propios y topónimos en lenguas minoritarias donde no existen modelos preentrenados.
- Etiquetado del idioma por palabra en corpus multilingües para limpieza y análisis previo a otros modelos.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (no vistos en entrenamiento). Media del grupo: caracteres enmascarados 68,1 %; restauración de marcas 95,6 % de palabras correctas (media de 7 lenguas); F1 de puntuación 41,1; F1 de mayúsculas 65,3.

| Lengua | Caracteres enmascarados % | Restauración de marcas % | F1 puntuación | F1 mayúsculas | Caracteres únicos |
|---|---|---|---|---|---|
| hat_Latn | 81,0 | 97,8 | 38,9 | 61,7 | 296M |
| pap_Latn | 84,0 | 99,9 | 46,6 | 75,1 | 289M |
| kal_Latn | 80,4 | – | 49,7 | 76,8 | 127M |
| gug_Latn | 78,7 | 91,6 | 31,6 | 45,9 | 79M |
| yua_Latn | 77,3 | 98,4 | 36,9 | 73,8 | 20M |
| tlh_Latn | 66,9 | – | 31,8 | 92,6 | 9M |
| ayr_Latn | 65,8 | 96,1 | 29,8 | 60,8 | 9M |
| lfn_Latn | 76,5 | – | 74,5 | 79,5 | 6M |
| gcf_Latn | 62,0 | 93,2 | 25,7 | 50,1 | 3M |
| arn_Latn | 61,5 | 92,5 | 34,1 | 69,2 | 2M |
| avk_Latn | 42,5 | – | 94,1 | 95,0 | 2M |
| quy_Latn | 70,2 | – | 36,5 | 54,6 | 16M |
| nah_Latn | 60,2 | – | 23,0 | 48,5 | 2M |
| jbo_Latn | 65,3 | – | 63,4 | 0,0 | 3M |
| quz_Latn | 68,7 | – | 36,7 | 65,7 | 2M |
| tok_Latn | 80,3 | – | 69,3 | 75,8 | 5M |
| srn_Latn | 50,8 | – | – | – | <1M |
| tzh_Latn | 61,1 | – | 24,4 | 51,4 | 2M |
| guc_Latn | 53,3 | – | – | – | <1M |
| qup_Latn | 74,5 | – | – | – | <1M |
| atj_Latn | 54,6 | – | – | – | <1M |
| eng_Latn | 83,1 | – | 51,6 | 83,0 | 1.160M |

Comparación de arquitectura en el piloto de África Occidental (15M, mismos datos y pasos, 3 semillas):

| Modelo | Caracteres enmascarados | Restauración de marcas | F1 puntuación | F1 mayúsculas |
|---|---|---|---|---|
| Dew hybrid | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

## Requisitos de hardware

- VRAM en fp32: unos 60 MB de pesos; en int8, unos 15 MB (archivo no exportado todavía).
- Cabe holgadamente en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) y en CPU.
- Diseñado para inferencia en dispositivo: móviles, Raspberry Pi y sistemas embebidos.
- Despliegue con `transformers` (PyTorch) o exportación ONNX mediante la librería `yellowmist`; no requiere vLLM ni TGI por su tamaño.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-AMR | 15,0M | 512 caracteres | Encoder carácter bidireccional, 42 lenguas americanas | Apache 2.0 | Hugging Face |
| mBERT (bert-base-multilingual) | 178M | 512 tokens | Transformer de subpalabras, 104 lenguas | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | 278M | 512 tokens | Transformer de subpalabras, 100 lenguas | MIT | Hugging Face |
| DistilBERT multilingüe | 135M | 512 tokens | Transformer destilado de subpalabras | Apache 2.0 | Hugging Face |

No se dispone de comparativas directas de rendimiento frente a estos modelos en la información proporcionada; la ventaja diferencial de YellowMIST es su tamaño (unas 10 veces menor) y su cobertura de lenguas americanas de bajos recursos.

## Limitaciones y advertencias

- No es un modelo generativo: solo etiqueta o corrige texto; no produce respuestas ni razonamiento.
- Sesgos derivados del corpus web y de chat: sobrerrepresentación del inglés (limitado a un cuarto del entrenamiento) y posible infrarrepresentación de lenguas con menos de 1M de caracteres.
- Riesgo de alucinación bajo en tareas de relleno, pero puede producir correcciones incorrectas en lenguas con pocos datos (por ejemplo, quc, zap, qub, gym, emp, con menos de 1M de caracteres).
- Contexto de 512 caracteres: textos largos requieren troceado o ventanas deslizantes.
- Algunas lenguas no tienen sondas de evaluación (marcadas con "–"), por lo que su calidad real es desconocida.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento para usos regulados.
- El archivo int8 no está exportado; el despliegue ligero requiere conversión propia.
- Requiere la etiqueta de idioma al inicio del texto; sin ella el comportamiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AMR
- Documentación de la librería yellowmist: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
