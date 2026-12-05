# olaverse/YellowMIST-Encoder-15M-ET

## Resumen

YellowMIST-Encoder-15M-ET es un encoder de caracteres de 15 millones de parametros desarrollado por Olaverse, pensado para ajuste fino en tareas de procesamiento de texto en dispositivo (on-device). Cubre el alfabeto etiope (Ge'ez) y dos idiomas: amharico (amh) y tigriña (tir). No es un modelo generativo: se usa como base para tareas de etiquetado y correccion de texto, como deteccion de cambios de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas tonales, puntuacion, mayusculas y NER de pequeno tamano.

La arquitectura es un encoder hibrido Dew de 6 capas con patron GGAGGA: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambas direcciones) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. El modelo lee caracteres (puntos de codigo Unicode en NFC), por lo que no necesita tokenizador y maneja cualquier ortografia o marca tonal de su alfabeto. El primer token de cada texto es una etiqueta de idioma.

Su relevancia radica en el tamano reducido (60 MB en fp32, unos 15 MB en int8) y en su enfoque character-level, que lo hace adecuado para entornos con recursos limitados y para idiomas con ortografias ricas en diacriticos. Es un modelo base: requiere ajuste fino para cada tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder: 6 capas, patron GGAGGA (4 Gated DeltaNet bidireccionales + 2 capas de atencion), feed-forward SwiGLU denso |
| Parametros totales | 14.977.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; puede procesar textos mas largos en inferencia |
| Tipos de cuantizacion | int8 mencionada en la model card (archivo no exportado aun); fp32 disponible |
| Idiomas soportados | amharico (amh), tigriña (tir) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Dew, un encoder hibrido que combina capas de Gated DeltaNet (un mecanismo de memoria de tamano fijo que se lee en ambas direcciones) con capas de atencion convencional. La configuracion es de 6 capas con patron GGAGGA, tamano oculto 320 y un bloque SwiGLU denso en cada capa. La entrada es character-level: cada caracter se mapea a un ID de un vocabulario propio, con un token especial de etiqueta de idioma al inicio. El objetivo de preentrenamiento es masked characters: se ocultan spans de 3 caracteres en el 15 % de las posiciones y el modelo los rellena.

El entrenamiento uso el corpus YellowMIST, con 0,46 mil millones de caracteres unicos en este grupo (alfabeto etiope). Se entrenaron 4,0 mil millones de caracteres en total (61.035 pasos de 128 x 512). Los idiomas pequenos se repiten como maximo 4 veces, y el ingles se limita a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de Africa Occidental, la arquitectura Dew supero a un encoder transformer del mismo tamano en todas las pruebas, con margenes superiores a la variacion entre semillas.

## Capacidades

- Relleno de caracteres enmascarados (masked character prediction): objetivo principal de preentrenamiento.
- Deteccion de cambios de codigo (code-switching) tras ajuste fino.
- Segmentacion de palabras (word boundaries) tras ajuste fino.
- Autocorreccion y restauracion de marcas tonales o diacriticos.
- Restauracion de puntuacion y mayusculas.
- NER de pequeno tamano tras ajuste fino.
- Procesamiento character-level sin tokenizador: maneja cualquier ortografia o marca tonal dentro del alfabeto etiope.
- Etiquetado por caracter o por palabra mediante cabezas ligeras sobre las representaciones ocultas.
- Soporte multilingue limitado a amharico y tigriña.
- No genera texto: es un encoder bidireccional de etiquetado y correccion.

## Casos de uso

- Deteccion de cambios de codigo en textos amharicos y tigriña: tras ajuste fino con `finetune_switch`, el modelo etiqueta cada palabra con su idioma, util para normalizar corpus mixtos en pipelines de datos.
- Segmentacion de palabras en amharico: el modelo character-level aprende fronteras de palabra sobre texto sin espacios consistentes, adecuado para preprocesar corpus antes de indexacion o busqueda.
- Restauracion de puntuacion y mayusculas en transcripciones: tras ajuste fino con `finetune_punct`, se aplica a salidas de ASR o texto de chat para mejorar legibilidad; la F1 de puntuacion reportada es 54,8 en pruebas cortas.
- Autocorreccion en teclados moviles: con 15 MB en int8, cabe en dispositivos moviles y puede corregir errores ortograficos en tiempo real sin conexion.
- NER ligero en dispositivo: una cabeza de clasificacion por token sobre las representaciones ocultas permite extraer entidades en aplicaciones de mensajeria o asistentes locales.
- Preprocesamiento de corpus para modelos mayores: normalizar, puntuar y segmentar texto etiope antes de alimentar un LLM o un sistema de recuperacion.
- Restauracion de marcas tonales en textos donde se han perdido: aplicable a la normalizacion de documentos historicos o digitalizaciones.

## Benchmarks y rendimiento

Resultados en documentos retenidos (no vistos en entrenamiento):

| Metrica | Valor |
|---|---|
| Caracteres enmascarados rellenados correctamente | 73,7 % |
| F1 de puntuacion (prueba corta de ajuste fino) | 54,8 |

Desglose por idioma:

| Idioma | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| amh_Ethi | 76,3 | – | 55,9 | 81,9 | 300M |
| tir_Ethi | 71,2 | – | 53,7 | 59,4 | 155M |

Comparacion de arquitectura en piloto (15M, mismos datos y pasos, 3 semillas, datos de Africa Occidental):

| Modelo | Caracteres enmascarados | Restauracion de marcas | F1 puntuacion | F1 mayusculas |
|---|---|---|---|---|
| Dew hybrid (esta arquitectura) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

Nota: la restauracion de marcas solo se evalua en idiomas con diacriticos o marcas tonales; el alfabeto etiope no tiene mayusculas, por lo que la columna de mayusculas solo refleja palabras latinas mezcladas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (60 MB de pesos mas activaciones); unos 15 MB en int8 (archivo no exportado aun).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia; el modelo es muy pequeno.
- Cabe en GPU consumer y en dispositivos moviles en cuantizacion int8.
- Opciones de despliegue: transformers con la libreria `dew` (`pip install "dew-lm[hf]"`), libreria `yellowmist` (recomendada, exporta a ONNX), y despliegue on-device via ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en milisegundos en CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-ET | 15M | 512 caracteres | Character-level, hibrido Dew, etiope | Apache-2.0 | Hugging Face |
| Transformer encoder 15M (referencia del piloto) | 15M | no disponible | Transformer encoder | no disponible | no disponible |
| Otros encoders de la familia YellowMIST | 15M (por grupo de alfabeto) | 512 caracteres | Character-level, hibrido Dew | Apache-2.0 | Hugging Face (familia Olaverse) |

No se dispone de comparativas publicas con modelos de terceros para el alfabeto etiope en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no una herramienta terminada: requiere ajuste fino para cada tarea.
- La precision de caracteres enmascarados mide el conocimiento del idioma, no el rendimiento en una tarea concreta; debe compararse dentro del mismo grupo de alfabeto, no entre alfabetos.
- Cobertura limitada a amharico y tigriña; no soporta otros idiomas fuera de su grupo.
- Contexto de 512 caracteres en entrenamiento; textos mas largos pueden degradar la calidad aunque el modelo los procese.
- El alfabeto etiope no tiene mayusculas: la metrica de mayusculas solo aplica a palabras latinas mezcladas.
- Riesgo de alucinacion en el relleno de caracteres: puede generar caracteres plausibles pero incorrectos en spans ambiguos.
- La cuantizacion int8 esta mencionada pero el archivo no esta exportado aun.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no incluye garantias de calidad para produccion sin ajuste y evaluacion previos.
- Sesgos: no se documentan sesgos especificos; al entrenarse con texto web y de chat, puede heredar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ET
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
