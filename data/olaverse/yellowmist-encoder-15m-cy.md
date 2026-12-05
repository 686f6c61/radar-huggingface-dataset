# olaverse/YellowMIST-Encoder-15M-CY

## Resumen

YellowMIST-Encoder-15M-CY es un codificador (encoder) de caracteres de muy pequeno tamano (15,0 M de parametros) desarrollado por olaverse, disenado especificamente para ajuste fino en tareas de procesamiento de texto en dispositivo (on-device). Cubre 55 lenguas escritas en alfabeto cirilico, desde el ruso y el ucraniano hasta lenguas minoritarias como el abaza, el nogayo o el evenki. A diferencia de los modelos basados en subpalabras, opera directamente sobre puntos de codigo Unicode NFC, por lo que no necesita tokenizador y maneja cualquier variante ortografica o marca diacritica de su script.

El modelo emplea una arquitectura hibrida denominada "Dew", con 6 capas organizadas en el patron GGAGGA: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambas direcciones) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. Con un tamano oculto de 320 y un contexto de entrenamiento de 512 caracteres, esta pensado para tareas de etiquetado y correccion de texto: deteccion de cambios de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas tonales, puntuacion y mayusculas, y NER de pequena escala.

Su relevancia actual radica en la combinacion de un tamano minimo (60 MB en fp32, unos 15 MB en int8) con una cobertura linguistica amplia para lenguas cirilicas de bajos recursos, un ambito tradicionalmente desatendido por los grandes modelos multilingues. El modelo se distribuye como base para ajuste fino, no como generador de texto, y se integra con la libreria `yellowmist` del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder: 6 capas, patron GGAGGA (4 capas bidireccionales Gated DeltaNet + 2 capas de atencion), feed-forward SwiGLU denso |
| Parametros totales | 15.001.168 (15,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; admite texto mas largo en inferencia |
| Tipos de cuantizacion | int8 mencionada en la model card (archivo no exportado aun); fp32 disponible |
| Idiomas soportados | 55 lenguas en alfabeto cirilico (rus, ukr, bul, srp, kaz, mkd, bel, khk, tgk, uzn, kir, tat, bak, kaa, sah, udm, che, rue, mhr, oss, uig, tyv, chv, bxr, ava, kbd, lez, myv, ady, kpv, inh, krc, kum, mrj, lbe, crh, alt, ron, abk, mdf, orv, nog, azj, abq, dar, xal, kjh, koi, yrk, tab, tuk, agx, chu, gag, rmy) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura Dew combina capas de Gated DeltaNet bidireccional, que mantienen una memoria de estado de tamano fijo leida en sentido forward y backward, con capas de atencion convencionales. El patron GGAGGA intercala cuatro capas DeltaNet y dos de atencion, cada una acompanada de un bloque feed-forward SwiGLU. El tamano oculto es de 320 y el primer token de cada texto es una etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`. En un piloto de 3 semillas sobre datos de Africa Occidental, esta arquitectura supero a un encoder transformer del mismo tamano en todas las metricas evaluadas (caracteres enmascarados 65,89 frente a 64,43; restauracion de marcas 82,89 frente a 82,44; F1 de puntuacion 36,67 frente a 34,33; F1 de mayusculas 59,07 frente a 57,07), con diferencias superiores a la dispersion entre semillas.

El entrenamiento usa un objetivo de caracteres enmascarados: se ocultan spans de 3 caracteres en el 15 % de las posiciones y el modelo los rellena. Los datos proceden del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 5.150 millones de caracteres unicos en este grupo cirilico. El modelo se entreno sobre 8.000 millones de caracteres en 122.070 pasos de 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento para evitar dominancia.

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizador.
- Deteccion de cambios de codigo (code-switching) entre lenguas cirilicas.
- Segmentacion de palabras y delimitacion de fronteras lexicas.
- Autocorreccion ortografica sobre puntos de codigo Unicode.
- Restauracion de marcas tonales y diacriticas (98,0 % de palabras correctas de media en 10 lenguas).
- Restauracion de puntuacion (F1 54,5) y mayusculas (F1 73,3).
- NER de pequena escala mediante ajuste fino.
- Etiquetado del idioma por palabra y por texto (etiqueta de idioma inicial).
- Procesamiento bidireccional del contexto, adecuado para tareas de etiquetado, no de generacion.
- No soporta tool calling, agentes ni generacion de texto: es un encoder de etiquetado.

## Casos de uso

- Normalizacion de texto cirilico en pipelines de datos: el modelo rellena caracteres corruptos y restaura marcas diacriticas en corpus web o de chat antes de indexarlos, gracias a su objetivo de caracteres enmascarados y a su cobertura de 55 lenguas.
- Autocorreccion en teclados moviles: con 15 MB en int8 cabe en el dispositivo y corrige ortografia y restaura marcas tonales sin conexion, usando el contexto de 512 caracteres para desambiguar.
- Restauracion de puntuacion y mayusculas en transcripciones ASR de lenguas cirilicas: el modelo etiqueta fronteras de frase y capitalizacion (F1 54,5 y 73,3 respectivamente) sobre texto sin formato.
- Deteccion de cambios de codigo en redes sociales: identifica el idioma de cada palabra en publicaciones que mezclan ruso, ucraniano o kazajo con otras lenguas, util para moderacion y analitica.
- Segmentacion de palabras en lenguas sin tradicion de espacios o con convenciones inconsistentes: el encoder delimita fronteras lexicas en textos de bajos recursos como el abaza o el nogayo.
- NER ligero en dispositivos para lenguas minoritarias: ajuste fino del encoder para extraer entidades en textos de lenguas como el udmurto o el komi, con un coste computacional minimo.
- Preprocesamiento para modelos mayores: usar el encoder como filtro de calidad y normalizador antes de alimentar un LLM multilingue, reduciendo errores de ortografia y puntuacion en la entrada.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (no vistos en entrenamiento). La tabla siguiente recoge una seleccion de las lenguas con mas datos; la model card incluye la tabla completa de 55 lenguas.

| Lengua | Caracteres enmascarados (%) | Restauracion de marcas (%) | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| rus_Cyrl | 78,5 | – | 82,4 | 91,4 | 374 M |
| ukr_Cyrl | 76,4 | 99,8 | 61,9 | 75,6 | 296 M |
| bul_Cyrl | 79,9 | – | 65,1 | 62,0 | 339 M |
| srp_Cyrl | 74,6 | – | 53,7 | 69,9 | 315 M |
| kaz_Cyrl | 81,6 | – | 61,0 | 77,7 | 305 M |
| mkd_Cyrl | 80,2 | – | 50,6 | 70,0 | 312 M |
| bel_Cyrl | 77,0 | – | 67,2 | 73,6 | 304 M |
| khk_Cyrl | 76,3 | – | 56,6 | 76,1 | 296 M |
| tgk_Cyrl | 77,9 | 98,9 | 74,2 | 80,0 | 295 M |
| uzn_Cyrl | 84,1 | – | 71,3 | 84,4 | 295 M |
| kir_Cyrl | 82,8 | – | 65,6 | 83,2 | 313 M |
| tat_Cyrl | 83,9 | – | 67,0 | 87,8 | 297 M |
| bak_Cyrl | 80,2 | – | 64,2 | 83,3 | 281 M |
| kaa_Cyrl | 81,6 | – | 63,8 | 70,6 | 231 M |
| sah_Cyrl | 78,9 | – | 57,0 | 75,4 | 252 M |
| udm_Cyrl | 73,2 | 99,1 | 36,9 | 51,7 | 64 M |
| che_Cyrl | 67,6 | – | 44,9 | 81,9 | 45 M |
| rue_Cyrl | 63,9 | 89,9 | 47,5 | 66,9 | 79 M |
| mhr_Cyrl | 66,4 | 97,4 | 50,2 | 58,7 | 70 M |
| oss_Cyrl | 69,9 | 99,9 | 40,3 | 69,1 | 29 M |
| uig_Cyrl | 68,2 | – | 60,4 | 65,0 | 35 M |
| tyv_Cyrl | 76,5 | – | 57,9 | 80,6 | 43 M |
| chv_Cyrl | 72,7 | – | 54,1 | 77,4 | 65 M |
| bxr_Cyrl | 69,2 | – | 44,4 | 59,7 | 26 M |
| ava_Cyrl | 74,3 | – | 55,3 | 86,7 | 18 M |
| kbd_Cyrl | 58,8 | – | 41,6 | 76,8 | 23 M |
| lez_Cyrl | 68,5 | – | 51,8 | 88,8 | 20 M |
| myv_Cyrl | 71,1 | – | 49,6 | 71,3 | 17 M |
| ady_Cyrl | 68,0 | – | 55,3 | 93,3 | 7 M |
| kpv_Cyrl | 66,9 | 99,2 | 53,8 | 76,6 | 16 M |
| inh_Cyrl | 70,0 | – | 42,3 | 80,4 | 13 M |
| krc_Cyrl | 67,2 | – | 37,8 | 66,0 | 14 M |
| kum_Cyrl | 76,6 | 100,0 | 70,3 | 89,4 | 3 M |
| mrj_Cyrl | 72,9 | 96,5 | 38,4 | 35,5 | 14 M |
| crh_Cyrl | 72,1 | – | 62,8 | 84,7 | 9 M |
| alt_Cyrl | 73,4 | 98,9 | 49,1 | 89,7 | 3 M |
| abk_Cyrl | 53,8 | – | 49,6 | 82,1 | 5 M |
| orv_Cyrl | 64,2 | – | 40,4 | 67,9 | 6 M |
| xal_Cyrl | 47,4 | – | 66,7 | 88,9 | 2 M |
| kjh_Cyrl | 66,2 | – | 37,9 | 13,0 | 1 M |
| chu_Cyrl | 71,8 | – | 49,3 | 24,8 | 1 M |

Medias globales declaradas: caracteres enmascarados 71,8 %; restauracion de marcas 98,0 % de palabras correctas (media de 10 lenguas); F1 de puntuacion 54,5; F1 de mayusculas 73,3. La restauracion de marcas solo se evalua en lenguas con diacriticos o marcas tonales; un guion indica que no hay sonda o que la lengua tiene menos de 1 M de caracteres y su conjunto de test es demasiado pequeno para una puntuacion estable.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 60 MB en fp32 y aproximadamente 15 MB en int8 (esta ultima cuantizacion aun no esta exportada).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el modelo cabe holgadamente en cualquier tarjeta.
- Cabe en GPU consumer: si, en practicamente todas; tambien en moviles y dispositivos embebidos por su tamano.
- Opciones de despliegue: transformers (libreria nativa), ONNX Runtime, llama.cpp u Ollama no aplican directamente por ser un encoder de etiquetado; la via recomendada es la libreria `yellowmist` (`pip install yellowmist`) o transformers con la pipeline `fill-mask`.
- Latencia y throughput: no se han publicado mediciones concretas; por el tamano del modelo y el contexto de 512 caracteres, la inferencia es de orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-CY | 15,0 M | 512 caracteres | Encoder hibrido character-level, 55 lenguas cirilicas | apache-2.0 | Hugging Face |
| Transformer encoder 15M (linea base del piloto) | 15 M | no disponible | Encoder transformer character-level | no disponible | no disponible |
| Encoders multilingues tipo XLM-R base | 278 M | 512 subpalabras | Encoder subword multilingue | MIT | Hugging Face |

La comparacion directa con la linea base del piloto muestra una ventaja consistente de la arquitectura Dew en las cuatro metricas evaluadas. Frente a encoders multilingues convencionales, YellowMIST-Encoder-15M-CY ofrece un tamano 18 veces menor y cobertura especifica de lenguas cirilicas de bajos recursos, a costa de no soportar generacion ni tool calling. No se han publicado comparaciones con otros encoders character-level de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Es un encoder de etiquetado, no un generador: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- El contexto de entrenamiento es de 512 caracteres; textos mas largos pueden degradar la coherencia de las etiquetas.
- El rendimiento cae notablemente en lenguas con pocos datos: abaza (53,8 % de caracteres enmascarados), kalmyk (47,4 %) o khakas (66,2 % con F1 de mayusculas de 13,0).
- Varias lenguas tienen menos de 1 M de caracteres y no cuentan con sondas estables; su calidad no esta garantizada.
- La cuantizacion int8 esta anunciada pero el archivo no esta exportado todavia.
- Riesgo de sesgo derivado del corpus web y de chat, con posible infrarrepresentacion de registros formales o de variedades dialectales.
- Aunque la licencia es apache-2.0, el modelo se distribuye como base para ajuste fino; el uso en produccion requiere entrenamiento adicional para cada tarea.
- No se han publicado evaluaciones de sesgos, toxicidad ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-CY
- Documentacion de la libreria yellowmist: https://olaverse-labs.github.io/yellowmist/
- Repositorio del autor: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
