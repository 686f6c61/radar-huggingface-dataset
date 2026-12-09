# olaverse/YellowMIST-Encoder-15M-INS

## Resumen

YellowMIST-Encoder-15M-INS es un codificador de caracteres de pequeno tamano (15.005.648 parametros) desarrollado por olaverse, pensado como modelo base para ajuste fino en tareas de procesamiento de texto en dispositivo. Cubre seis lenguas de escrituras indicas meridionales (tamil, malabar, telugu, kannada, cingales y tcy) y esta disenado para tareas como deteccion de cambio de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas diacriticas, puntuacion y mayusculas, y reconocimiento de entidades de pequeno alcance.

La arquitectura es un hibrido Dew `dew-1-enc-hybrid`: seis capas que combinan cuatro capas bidireccionales de Gated DeltaNet con dos capas de atencion, cada una con un bloque SwiGLU denso y tamano oculto de 320. Al operar a nivel de caracter (puntos de codigo NFC), no requiere tokenizador y maneja cualquier grafia o marca de tono de su escritura. Entrena con objetivo de caracteres enmascarados y ve el texto en ambas direcciones, por lo que etiqueta o corrige texto en lugar de generarlo.

Su relevancia actual reside en la eficiencia: 60 MB en fp32 (unos 15 MB tras cuantizar a int8) y una ventana de 512 caracteres en entrenamiento, lo que lo hace apto para despliegue en dispositivo y para tareas de etiquetado por caracter donde un modelo grande seria sobredimensionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 4 capas bidireccionales Gated DeltaNet + 2 capas de atencion, SwiGLU denso por capa |
| Parametros totales | 15.005.648 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona sobre texto mas largo |
| Tipos de cuantizacion | int8 mencionado en la model card (archivo no exportado aun); fp32 disponible |
| Idiomas soportados | kan, mal, sin, tam, tcy, tel |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB); exportacion ONNX via libreria yellowmist |

## Arquitectura y entrenamiento

El modelo emplea el preset `dew-1-enc-hybrid` de la familia Dew: seis capas, con cuatro capas bidireccionales Gated DeltaNet (memoria de tamano fijo leida hacia delante y hacia atras) y dos capas de atencion, cada una acompanada de un bloque feed-forward SwiGLU denso. El tamano oculto es de 320. La capa Gated DeltaNet procede de Yang, Kautz y Hatamizadeh (2024) y el entrenamiento usa los kernels de flash-linear-attention en GPU. El primer token de un texto es su etiqueta de idioma (`<|lang:xxx_Xxxx|>`).

El objetivo de entrenamiento es de caracteres enmascarados: se ocultan tramos de 3 caracteres en el 15% de las posiciones y el modelo los rellena. Los datos proceden de texto web y de chat del corpus YellowMIST, filtrado por licencia, con 1.560 millones de caracteres unicos en este grupo. Se entreno sobre 8.000 millones de caracteres (122.070 pasos de 128 x 512). Las lenguas pequenas se repiten como maximo 4 veces y el ingles esta limitado a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de Africa Occidental, esta arquitectura supero a un codificador transformer del mismo tamano en todas las pruebas (por ejemplo, 65,89 frente a 64,43 en caracteres enmascarados y 36,67 frente a 34,33 de F1 en puntuacion).

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizador.
- Lectura bidireccional del texto, apta para etiquetado y correccion.
- Deteccion de cambio de codigo y segmentacion de palabras (tareas de ajuste fino).
- Autocorreccion y restauracion de marcas diacriticas o de tono.
- Restauracion de puntuacion y de mayusculas.
- Reconocimiento de entidades de pequeno alcance (NER ligero).
- Manejo de cualquier grafia o marca de tono de su escritura al operar sobre puntos de codigo NFC.
- Soporte multilingue para seis lenguas indicas meridionales.
- No genera texto: es un codificador para etiquetar o corregir.

## Casos de uso

- Deteccion de cambio de codigo en chat multilingue: el modelo etiqueta cada caracter o palabra con su lengua, util para enrutar o analizar conversaciones que mezclan tamil, telugu o ingles.
- Segmentacion de palabras en lenguas indicas sin separadores claros: se anade una cabeza sobre las representaciones por caracter para delimitar palabras en texto continuo.
- Restauracion de puntuacion en transcripciones o texto sin formato: ajuste fino con `finetune_punct` para insertar signos y mayusculas en parrafos de entrada.
- Autocorreccion en teclados moviles: con 15 MB en int8, el modelo cabe en dispositivo y puede corregir grafias o marcas de tono en tiempo real sin conexion.
- Restauracion de marcas diacriticas en texto plano: recuperar tonos o marcas eliminados en tamil, malabar o telugu antes de indexar o mostrar el texto.
- NER ligero en documentos: etiquetado por caracter para extraer nombres, lugares o entidades en flujos de procesamiento por lotes con recursos limitados.
- Preprocesamiento en pipelines de NLP: normalizacion de texto (puntuacion, mayusculas, limites de palabra) antes de alimentar modelos mayores.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (nunca vistos en entrenamiento). Global: 80,5% de caracteres enmascarados rellenados correctamente y F1 de puntuacion de 69,5 en sondas de ajuste fino cortas.

| Idioma | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| tam_Taml | 82,5 | – | 73,3 | 85,5 | 326M |
| mal_Mlym | 84,4 | – | 57,2 | 92,3 | 301M |
| tel_Telu | 81,9 | – | 73,4 | 91,2 | 291M |
| kan_Knda | 75,4 | – | 70,9 | 68,0 | 303M |
| sin_Sinh | 78,2 | – | 72,9 | 64,3 | 332M |
| tcy_Knda | – | – | – | – | 3M |

Un guion indica que no se realizo la sonda o que la lengua tiene menos de 1 millon de caracteres y su conjunto de prueba es demasiado pequeno para una puntuacion estable. La restauracion de marcas solo se ejecuta en lenguas con diacriticos o marcas de tono. Esta escritura no distingue mayusculas, por lo que la columna de mayusculas solo refleja palabras latinas mezcladas en el texto.

## Requisitos de hardware

- VRAM para inferencia: unos 60 MB en fp32; aproximadamente 15 MB en int8 (archivo aun no exportado).
- GPU recomendadas: cualquier GPU moderna; el modelo es lo bastante pequeno para ejecutarse en CPU y en GPU de gama baja.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: transformers con la libreria `dew` (`pip install "dew-lm[hf]"`), libreria `yellowmist` con exportacion a ONNX, y despliegue en dispositivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| YellowMIST-Encoder-15M-INS | 15,0M | 512 caracteres | Codificador hibrido a nivel de caracter, 6 lenguas indicas | apache-2.0 |
| Codificador transformer de 15M (piloto del autor) | 15M | no disponible | Codificador transformer a nivel de caracter | no disponible |
| Otros codificadores multilingues pequenos | no disponible | no disponible | no disponible | no disponible |

En el piloto de 3 semillas del autor, la arquitectura Dew supero al codificador transformer del mismo tamano en caracteres enmascarados (65,89 frente a 64,43), restauracion de marcas (82,89 frente a 82,44), F1 de puntuacion (36,67 frente a 34,33) y F1 de mayusculas (59,07 frente a 57,07). No se dispone de comparativas con otros modelos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base para ajuste fino: sin una cabeza de tarea no produce etiquetas utiles de forma directa.
- No genera texto; solo etiqueta o corrige.
- Contexto de 512 caracteres en entrenamiento; el rendimiento sobre textos mucho mas largos no esta garantizado.
- La cobertura de tcy_Knda es minima (3M de caracteres) y su conjunto de prueba es demasiado pequeno para puntuaciones estables.
- La restauracion de marcas solo aplica a lenguas con diacriticos o marcas de tono.
- Riesgo de alucinacion en el relleno de caracteres enmascarados: puede insertar caracteres plausibles pero incorrectos.
- Posibles sesgos derivados del corpus web y de chat, filtrado por licencia pero no necesariamente equilibrado.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del corpus de origen.
- La exportacion a int8 y ONNX no esta disponible aun en el repo del modelo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INS)
- [Documentacion de yellowmist](https://olaverse-labs.github.io/yellowmist/)
- [Repositorio GitHub de yellowmist](https://github.com/Olaverse-Labs/yellowmist)
- [Repositorio GitHub de Dew](https://github.com/Olaverse-Labs/dew)
- [Notebook de ajuste fino](https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb)
- [Notebook en Colab](https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb)
- [Paper Gated Delta Networks](https://arxiv.org/abs/2412.06464)
- [Kernels flash-linear-attention](https://github.com/fla-org/flash-linear-attention)
- [Playground en Hugging Face Spaces](https://huggingface.co/spaces/olaverse/yellow)
