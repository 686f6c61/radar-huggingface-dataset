# olaverse/YellowMIST-Encoder-15M-AMR

## Resumen

YellowMIST-Encoder-15M-AMR es un encoder de caracteres de tamano muy reducido (15,02 millones de parametros) desarrollado por olaverse como parte de la familia YellowMIST. Su proposito no es generar texto, sino servir como modelo base para tareas de etiquetado y correccion a nivel de caracter: deteccion de cambios de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas de tono, puntuacion y mayusculas, y reconocimiento de entidades nombradas de alcance limitado. Esta variante cubre el grupo regional de las Americas en escritura latina, con 42 idiomas, muchos de ellos de bajos recursos.

La arquitectura es un hibrido denso de 6 capas denominado `dew-1-enc-hybrid`, con un patron `GGAGGA`: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso y tamano oculto de 320. El modelo lee puntos de codigo Unicode NFC, por lo que prescinde de tokenizador y maneja cualquier ortografia o marca de tono de su escritura. El contexto de entrenamiento es de 512 caracteres, aunque puede procesar textos mas largos en inferencia.

Su relevancia actual reside en dos factores: por un lado, la cobertura de decenas de lenguas americanas con muy pocos datos disponibles (varias por debajo del millon de caracteres), y por otro, su huella minima (60 MB en fp32, unos 15 MB en int8), que lo hace apto para despliegue en dispositivo. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas (4 Gated DeltaNet bidireccionales + 2 de atencion), patron `GGAGGA`, SwiGLU denso por capa, tamano oculto 320 |
| Parametros totales | 15.021.648 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; admite textos mas largos en inferencia |
| Tipos de cuantizacion | int8 mencionada en la model card (archivo no exportado aun); fp32 disponible en safetensors |
| Idiomas soportados | 42 lenguas de las Americas en escritura latina (agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea un encoder hibrido bidireccional de 6 capas con patron `GGAGGA`, donde las capas Gated DeltaNet implementan una memoria de tamano fijo que se lee en sentido directo e inverso, y las capas de atencion aportan interaccion global entre posiciones. Cada capa incorpora un bloque feed-forward SwiGLU denso con tamano oculto de 320. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, *Gated Delta Networks: Improving Mamba2 with Delta Rule* (2024), y el entrenamiento utiliza los kernels de flash-linear-attention sobre GPU. El primer token de cada texto es una etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`.

El objetivo de entrenamiento es enmascaramiento de caracteres: se ocultan tramos de 3 caracteres en el 15% de las posiciones y el modelo los rellena. Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 2.050 millones de caracteres unicos en este grupo regional, y el modelo se entreno sobre 4.000 millones de caracteres en 61.035 pasos de lotes 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de Africa Occidental, esta arquitectura supero a un encoder transformer del mismo tamano en todas las pruebas (caracteres enmascarados 65,89 frente a 64,43; restauracion de marcas 82,89 frente a 82,44; F1 de puntuacion 36,67 frente a 34,33; F1 de mayusculas 59,07 frente a 57,07), con diferencias superiores a la dispersion entre semillas.

## Capacidades

- Relleno de caracteres enmascarados (tarea `fill-mask`), con un 68,1% de acierto en documentos no vistos.
- Restauracion de marcas de tono y diacriticos: 95,6% de palabras correctas de media en 7 lenguas.
- Restauracion de puntuacion (F1 41,1) y de mayusculas (F1 65,3) mediante ajuste fino corto.
- Segmentacion de palabras y deteccion de limites lexicos.
- Deteccion de cambios de codigo (code-switching) entre lenguas del grupo.
- Reconocimiento de entidades nombradas de alcance limitado.
- Autocorreccion ortografica a nivel de caracter, sin dependencia de tokenizador.
- Procesamiento bidireccional del texto (tipo BERT): etiqueta y corrige, no genera.
- Manejo de cualquier ortografia o marca de tono dentro de la escritura latina gracias a la lectura por puntos de codigo NFC.
- Capacidad multilingue restringida a las 42 lenguas del grupo americano.

## Casos de uso

- Normalizacion de texto para corpus de lenguas americanas: el modelo restaura diacriticos y mayusculas en transcripciones de campo (por ejemplo, en nahuatl o quechua) antes de indexarlas, aprovechando su entrenamiento especifico en marcas de tono.
- Corrector ortografico en aplicaciones de mensajeria para lenguas de bajos recursos: con 15 MB en int8 y lectura por caracteres, puede ejecutarse en el propio dispositivo y corregir palabras sin conexion.
- Segmentacion de palabras en lenguas sin separadores claros o con convenciones inconsistentes, como paso previo a la tokenizacion en pipelines de PLN.
- Puntuacion automatica de transcripciones de audio (ASR) en lenguas como el guarani o el haitiano criollo: el modelo inserta signos de puntuacion y mayusculas sobre texto sin formato.
- Deteccion de cambios de codigo en comunidades bilingues (por ejemplo, espanol-ingles o espanol-guarani) para estudios sociolinguisticos o para enrutar contenido en sistemas de moderacion.
- Etiquetado de entidades en documentos historicos o etnograficos digitalizados, donde el modelo actua como base afinable con pocos datos etiquetados.
- Preprocesamiento en pipelines de traduccion automatica de lenguas minoritarias: normalizar el texto de entrada antes de pasarlo a un modelo generativo mayor.

## Benchmarks y rendimiento

Resultados sobre documentos no vistos (held-out) publicados en la model card:

| Metrica | Resultado |
|---|---|
| Caracteres enmascarados acertados | 68,1% |
| Restauracion de marcas (media 7 lenguas) | 95,6% de palabras correctas |
| F1 de puntuacion | 41,1 |
| F1 de mayusculas | 65,3 |

Resultados por lengua (seleccion):

| Lengua | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| `eng_Latn` | 83,1 | – | 51,6 | 83,0 | 1.160M |
| `pap_Latn` | 84,0 | 99,9 | 46,6 | 75,1 | 289M |
| `hat_Latn` | 81,0 | 97,8 | 38,9 | 61,7 | 296M |
| `kal_Latn` | 80,4 | – | 49,7 | 76,8 | 127M |
| `gug_Latn` | 78,7 | 91,6 | 31,6 | 45,9 | 79M |
| `yua_Latn` | 77,3 | 98,4 | 36,9 | 73,8 | 20M |
| `lfn_Latn` | 76,5 | – | 74,5 | 79,5 | 6M |
| `avk_Latn` | 42,5 | – | 94,1 | 95,0 | 2M |
| `arn_Latn` | 61,5 | 92,5 | 34,1 | 69,2 | 2M |
| `nah_Latn` | 60,2 | – | 23,0 | 48,5 | 2M |

Las celdas con `–` indican que no se ejecuto la prueba o que la lengua tiene menos de un millon de caracteres y su conjunto de test es demasiado pequeno para una puntuacion estable.

## Requisitos de hardware

- VRAM estimada: unos 60 MB en fp32 y aproximadamente 15 MB en int8 (esta ultima aun no exportada).
- GPU recomendadas: cualquier GPU moderna, incluidas integradas; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 lo ejecutan con holgura.
- Cabe en cualquier GPU de consumo y en CPU; tambien en dispositivos moviles y embebidos por su tamano.
- Opciones de despliegue: transformers (libreria nativa), libreria `yellowmist` (`pip install yellowmist`, con extra `[train]` para ajuste fino), y exportacion a otros runtimes no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-AMR | 15,0M | 512 caracteres | Encoder hibrido caracter-level, 42 lenguas americanas | Apache 2.0 | Hugging Face |
| Encoder transformer de 15M (referencia del piloto) | 15M | no disponible | Transformer encoder caracter-level | no disponible | no disponible |
| Modelos BERT multilingues pequenos | decenas de millones | 512 tokens | Tokenizador subword, lenguas mayoritarias | variable | Hugging Face |

La comparacion directa con alternativas publicas es limitada: no se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa cuantitativa homogenea.

## Limitaciones y advertencias

- Es un modelo base para ajuste fino, no un generador: no produce texto libre.
- Contexto de entrenamiento de solo 512 caracteres; textos mas largos pueden degradar la coherencia de las predicciones.
- Cobertura desigual: varias lenguas tienen menos de un millon de caracteres y sus resultados no son estables (marcadas con `–` en la tabla).
- Riesgo de alucinacion en el sentido de rellenar caracteres incorrectos, especialmente en lenguas con pocos datos o en textos con ortografia no vista.
- Sesgos derivados del corpus web y de chat: posible sobrerrepresentacion de registros informales y de ingles (limitado a un cuarto del entrenamiento).
- La cuantizacion int8 esta mencionada pero el archivo no se ha exportado todavia.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias del corpus de origen si se redistribuyen derivados.
- No se han publicado datos de latencia ni throughput, por lo que las estimaciones de produccion deben validarse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AMR
- Repositorio de la arquitectura Dew: https://github.com/Olaverse-Labs/dew
- Documentacion de la libreria yellowmist: https://olaverse-labs.github.io/yellowmist/
- Paper de Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
