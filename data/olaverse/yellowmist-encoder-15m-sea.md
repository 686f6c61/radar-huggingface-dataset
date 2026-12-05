# olaverse/YellowMIST-Encoder-15M-SEA

## Resumen

YellowMIST-Encoder-15M-SEA es un encoder de caracteres de muy reducido tamano (14.982.288 parametros) desarrollado por olaverse, pensado como modelo base para ajuste fino en tareas de texto sobre dispositivos. Cubre diez lenguas del sudeste asiatico y el tibetano escritas en cinco sistemas de escritura distintos: tailandes, lao, jemer, birmano y tibetano. A diferencia de los modelos basados en subpalabras, opera directamente sobre puntos de codigo Unicode en forma NFC, por lo que no necesita tokenizador y tolera cualquier variante ortografica o marcas tonales de su escritura.

La arquitectura es un encoder hibrido propietario denominado Dew, con 6 capas en patron GGAGGA: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso y tamano oculto de 320. El contexto de entrenamiento es de 512 caracteres y el primer token del texto es una etiqueta de idioma con formato de etiqueta lang.

Su relevancia practica es doble: por un lado, ocupa unos 60 MB en fp32 (y alrededor de 15 MB si se cuantiza a int8, aunque ese fichero aun no se ha exportado), lo que lo hace viable en movil y hardware embebido; por otro, el autor publica un piloto de tres semillas en el que esta arquitectura supera a un encoder transformer del mismo tamano en todas las pruebas, con una diferencia superior a la dispersion entre semillas. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder (4 capas bidireccionales Gated DeltaNet + 2 capas de atencion, patron GGAGGA, SwiGLU feed-forward denso) |
| Parametros totales | 14.982.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona sobre textos mas largos |
| Tipos de cuantizacion | int8 (aproximadamente 15 MB, fichero aun no exportado); fp32 de referencia (60 MB) |
| Idiomas soportados | blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); exportacion a ONNX disponible mediante la libreria yellowmist |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Dew, un encoder hibrido de 6 capas con tamano oculto 320. Cuatro de las capas son Gated DeltaNet bidireccionales, un mecanismo de memoria de tamano fijo que se lee hacia delante y hacia atras, y dos son capas de atencion convencionales; todas incorporan un bloque feed-forward SwiGLU denso. La entrada se normaliza a NFC y se procesa caracter a caracter, con una etiqueta de idioma como primer token. El objetivo de entrenamiento es masked characters: se ocultan fragmentos de 3 caracteres en el 15% de las posiciones y el modelo debe rellenarlos.

Los datos proceden del corpus YellowMIST, texto web y de chat con filtrado de licencias, con 1.58B caracteres unicos en este grupo de escrituras. El entrenamiento consumio 8.0B caracteres en 122.070 pasos de lotes 128 x 512; las lenguas minoritarias se repiten como maximo 4 veces y el ingles esta limitado a un cuarto del texto de entrenamiento. No se menciona RLHF ni DPO, algo coherente con un modelo base de tipo fill-mask. La innovacion destacable es el uso de Gated DeltaNet bidireccional en un encoder de caracteres de este tamano, respaldado por un piloto de 3 semillas sobre datos de Africa Occidental en el que supera a un transformer equivalente en caracteres enmascarados (65,89 frente a 64,43), restauracion de marcas (82,89 frente a 82,44), F1 de puntuacion (36,67 frente a 34,33) y F1 de mayusculas (59,07 frente a 57,07).

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizador.
- Deteccion de cambio de codigo (code-switching) entre lenguas del grupo.
- Segmentacion de palabras en escrituras sin espacios, como el tailandes, el lao, el jemer o el birmano.
- Correccion ortografica y restauracion de marcas tonales y diacriticos.
- Restauracion de puntuacion y de mayusculas (esta ultima solo aplicable a palabras latinas mezcladas en el texto).
- Reconocimiento de entidades nombradas (NER) de alcance limitado tras ajuste fino.
- Capacidad multilingue en diez lenguas de cinco escrituras, con etiqueta de idioma por texto.
- No genera texto: es un encoder bidireccional que etiqueta o corrige, no un modelo generativo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (fuera del alcance del modelo).

## Casos de uso

- Segmentacion de palabras en tailandes y lao: el modelo puede ajustarse con una cabeza de etiquetado por caracter para insertar fronteras de palabra en textos sin espacios, aprovechando que procesa caracteres nativos sin tokenizador.
- Restauracion de marcas tonales en tailandes y tibetano: util para normalizar texto introducido por usuarios o extraido de OCR que ha perdido diacriticos, mediante ajuste fino sobre pares con y sin marcas.
- Correccion ortografica en movil: con aproximadamente 15 MB en int8, encaja en aplicaciones Android o iOS para autocorreccion en tiempo real dentro del teclado.
- Deteccion de cambio de codigo en chats: clasificar cada caracter o palabra como perteneciente a una lengua u otra en conversaciones mixtas birmano-ingles o jemer-ingles, gracias a la etiqueta de idioma y a la ventana de 512 caracteres.
- Puntuacion automatica de transcripciones: el autor reporta un F1 de puntuacion de 56,4 en pruebas de ajuste fino, adecuado para preprocesar subtitulos o actas antes de pasarlas a un modelo generativo mayor.
- NER ligera en dispositivos: reconocer nombres de personas, lugares y organizaciones en birmano o jemer dentro de una app sin conexion, con una cabeza de clasificacion sobre las representaciones por caracter.
- Preprocesado en pipelines de NLP: servir como etapa de normalizacion y segmentacion previa a modelos grandes en tailandes, jemer o birmano, reduciendo coste computacional en la fase de tokenizacion.

## Benchmarks y rendimiento

Resultados en documentos reservados (nunca vistos en entrenamiento), publicados por el autor:

| Metrica | Valor |
|---|---|
| Caracteres enmascarados acertados (global) | 81,0% |
| F1 de puntuacion (sonda de ajuste fino corta) | 56,4 |

Desglose por lengua:

| Idioma | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| tha_Thai | 80,3 | – | 81,9 | 77,6 | 311M |
| mya_Mymr | 77,2 | – | 60,7 | 90,0 | 317M |
| khm_Khmr | 79,3 | – | 42,7 | 82,4 | 298M |
| lao_Laoo | 85,4 | – | 62,2 | 95,9 | 297M |
| bod_Tibt | 82,4 | – | 36,4 | 79,5 | 298M |
| dzo_Tibt | 85,4 | – | 28,6 | 89,8 | 30M |
| shn_Mymr | 76,6 | – | 82,4 | 64,7 | 20M |
| mnw_Mymr | – | – | – | – | 4M |
| ksw_Mymr | – | – | – | – | 2M |
| blk_Mymr | – | – | – | – | <1M |

Comparacion de arquitectura en el piloto de 3 semillas sobre datos de Africa Occidental (15M parametros, mismos datos y pasos):

| Modelo | Caracteres enmascarados | Restauracion de marcas | F1 puntuacion | F1 mayusculas |
|---|---|---|---|---|
| Dew hybrid (esta arquitectura) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

No se han publicado comparaciones con otros modelos publicos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 (60 MB de pesos mas activaciones para secuencias de 512 caracteres); aproximadamente 15 MB en int8.
- GPU recomendadas: cualquier GPU consumer reciente sirve; el modelo es viable incluso en CPU. Para lotes grandes de ajuste fino, una RTX 3060 o superior es mas que suficiente.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU moderna; tambien en movil y hardware embebido.
- Opciones de despliegue: transformers con el paquete dew-lm, la libreria yellowmist (con exportacion a ONNX), y presumiblemente llama.cpp u Ollama no aplican por ser un encoder no generativo.
- Latencia y throughput: no disponibles de forma explicita; por el tamano (15M parametros, contexto de 512 caracteres) se espera inferencia en el orden de milisegundos por secuencia en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-SEA | 15M | 512 caracteres | Encoder de caracteres hibrido Dew, 10 lenguas del sudeste asiatico | Apache-2.0 | Hugging Face |
| Transformer encoder de 15M (linea base del piloto) | 15M | no disponible | Encoder transformer de caracteres | no disponible | no disponible |
| BERT multilingue (referencia generica) | 110M-180M | 512 tokens | Encoder de subpalabras, 100+ idiomas | Apache-2.0 | Hugging Face |

La comparacion directa con BERT multilingue no se ha publicado en la informacion disponible; el autor solo aporta la comparacion con un transformer encoder del mismo tamano en el piloto de Africa Occidental. Para escrituras del sudeste asiatico, la ventaja diferencial de este modelo es el procesamiento a nivel de caracter, que evita los problemas de tokenizacion de lenguas sin espacios y con marcas tonales.

## Limitaciones y advertencias

- Es un modelo base, no una herramienta terminada: requiere ajuste fino para cualquier tarea concreta.
- La precision de caracteres enmascarados mide el conocimiento de las lenguas, no el rendimiento en una tarea; debe compararse dentro del mismo grupo de escrituras, no entre escrituras.
- Las lenguas con menos de 1M caracteres (mnw, ksw, blk) no tienen sondas fiables y su rendimiento es incierto.
- La restauracion de marcas solo se evaluo en lenguas con diacriticos o marcas tonales; en las demas no aplica.
- La columna de mayusculas solo refleja palabras latinas mezcladas, ya que las escrituras cubiertas no distinguen mayusculas y minusculas.
- No genera texto, por lo que no sirve para tareas de generacion, resumen o traduccion directa.
- El contexto de 512 caracteres puede ser insuficiente para documentos largos sin troceado previo.
- Riesgo de sesgo derivado del corpus web y de chat, con posibles desequilibrios entre lenguas mayoritarias y minoritarias.
- Riesgo de alucinacion en el sentido de rellenar caracteres incorrectos cuando el contexto es ambiguo o el texto esta muy degradado.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la procedencia de los datos de entrenamiento del corpus YellowMIST para usos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-SEA
- Documentacion de yellowmist: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
