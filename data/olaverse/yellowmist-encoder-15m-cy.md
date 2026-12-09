# olaverse/YellowMIST-Encoder-15M-CY

## Resumen

YellowMIST-Encoder-15M-CY es un encoder de caracteres de tamano muy reducido (15,0 millones de parametros) desarrollado por olaverse, disenado especificamente para ajuste fino en tareas de texto que se ejecutan en dispositivo (on-device). Cubre 55 lenguas escritas en alfabeto cirilico y emplea una arquitectura hibrida bautizada como Dew, que combina capas bidireccionales de Gated DeltaNet con capas de atencion clasica. No es un modelo generativo: etiqueta, corrige y restaura texto, no lo produce.

El modelo resuelve problemas de procesamiento a nivel de caracter en lenguas cirilicas, muchas de ellas con pocos recursos digitales. Al operar sobre puntos de codigo Unicode NFC en lugar de sobre un tokenizador subword, maneja cualquier ortografia o marca diacritica de su script sin necesidad de vocabulario predefinido. Esto lo hace idoneo para tareas como deteccion de cambio de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas tonales, puntuacion y mayusculas, y reconocimiento de entidades nombradas de alcance limitado.

Su relevancia actual radica en dos factores: por un lado, la cobertura de 55 lenguas cirilicas, incluidas muchas minoritarias con menos de un millon de caracteres unicos en el corpus; por otro, su eficiencia extrema, con 60 MB en fp32 y unos 15 MB estimados tras cuantizacion a int8, lo que permite desplegarlo en entornos con recursos muy limitados. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas, patron GGAGGA (4 capas Gated DeltaNet bidireccionales + 2 capas de atencion), feed-forward SwiGLU denso por capa |
| Parametros totales | 15.001.168 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; admite textos mas largos en inferencia |
| Tipos de cuantizacion | int8 mencionada en la model card (archivo no exportado aun); fp32 disponible |
| Idiomas soportados | 55 lenguas en alfabeto cirilico (rus, ukr, bul, srp, kaz, mkd, bel, khk, tgk, uzn, kir, tat, bak, kaa, sah, udm, che, rue, mhr, oss, uig, tyv, chv, bxr, ava, kbd, lez, myv, ady, kpv, inh, krc, kum, mrj, lbe, crh, alt, ron, abk, mdf, orv, nog, azj, abq, dar, xal, kjh, koi, yrk, tab, tuk, agx, chu, gag, rmy) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Dimension oculta | 320 |
| Tag de idioma | Primer token del texto: `<|lang:xxx_Xxxx|>` |
| Pipeline | fill-mask |

## Arquitectura y entrenamiento

La arquitectura Dew `dew-1-enc-hybrid` es un encoder hibrido de 6 capas con patron GGAGGA: cuatro capas de Gated DeltaNet bidireccional (memoria de tamano fijo leida en ambos sentidos) y dos capas de atencion, todas con un bloque feed-forward SwiGLU denso. La dimension oculta es 320. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024), y el entrenamiento emplea los kernels de flash-linear-attention en GPU. Un piloto de 3 semillas sobre datos de Africa Occidental mostro que esta disposicion supera a un encoder transformer del mismo tamano en todas las pruebas, con margen superior a la dispersion entre semillas.

El objetivo de entrenamiento es masked characters: se ocultan spans de 3 caracteres en el 15% de las posiciones y el modelo los rellena. Los datos provienen de texto web y de chat del corpus YellowMIST, filtrado por licencia, con 5.150 millones de caracteres unicos en este grupo. El modelo se entreno sobre 8.000 millones de caracteres (122.070 pasos de 128 x 512). Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. La model card no menciona RLHF ni DPO, lo cual es coherente con un encoder no generativo.

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizador.
- Deteccion de cambio de codigo (code-switching) entre lenguas cirilicas.
- Segmentacion de palabras.
- Autocorreccion de texto.
- Restauracion de marcas tonales y diacriticas (hasta 98,0% de palabras correctas en la media de 10 lenguas).
- Restauracion de puntuacion (F1 de 54,5) y de mayusculas (F1 de 73,3).
- Reconocimiento de entidades nombradas de alcance limitado (small NER).
- Procesamiento bidireccional del texto, al estilo BERT.
- Etiquetado de lengua mediante el primer token del texto.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso; es un encoder, no un modelo generativo.

## Casos de uso

- Autocorreccion en teclados moviles: el modelo opera sobre caracteres Unicode y cabe en unos 15 MB tras cuantizacion a int8, por lo que puede ejecutarse localmente en el dispositivo para corregir errores tipograficos en tiempo real en cualquiera de las 55 lenguas cirilicas.
- Restauracion de marcas diacriticas y tonales: util para normalizar texto introducido sin marcas (por ejemplo, en entradas de usuario o en corpus digitalizados), con una tasa de acierto del 98,0% en la media de 10 lenguas evaluadas.
- Restauracion de puntuacion y mayusculas en transcripciones: aplicable a texto procedente de ASR o de chat informal, donde la puntuacion F1 de 54,5 y la F1 de mayusculas de 73,3 permiten mejorar la legibilidad antes de su publicacion o indexacion.
- Segmentacion de palabras en lenguas con escritura continua o con convenciones inconsistentes: el encoder puede ajustarse para delimitar palabras en textos donde los espacios no estan normalizados.
- Deteccion de cambio de codigo en entornos multilingues: util para clasificar fragmentos de conversacion que alternan entre ruso, ucraniano, kazajo y otras lenguas cirilicas, gracias a la etiqueta de lengua inicial y al procesamiento a nivel de caracter.
- NER ligero en dispositivos: ajuste fino para extraer nombres, lugares y organizaciones en aplicaciones de campo o sin conectividad, donde no es viable enviar texto a un servidor.
- Filtrado y normalizacion de corpus para investigacion: el modelo puede usarse como preprocesador para limpiar y normalizar texto cirilico de bajo recurso antes de alimentar pipelines de entrenamiento mayores.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (nunca vistos en entrenamiento):

| Metrica | Valor |
|---|---|
| Caracteres enmascarados rellenados correctamente | 71,8% |
| Restauracion de marcas (media de 10 lenguas) | 98,0% de palabras correctas |
| F1 de puntuacion | 54,5 |
| F1 de mayusculas | 73,3 |

Resultados por lengua (seleccion):

| Lengua | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| rus_Cyrl | 78,5 | – | 82,4 | 91,4 | 374M |
| ukr_Cyrl | 76,4 | 99,8 | 61,9 | 75,6 | 296M |
| bul_Cyrl | 79,9 | – | 65,1 | 62,0 | 339M |
| srp_Cyrl | 74,6 | – | 53,7 | 69,9 | 315M |
| kaz_Cyrl | 81,6 | – | 61,0 | 77,7 | 305M |
| mkd_Cyrl | 80,2 | – | 50,6 | 70,0 | 312M |
| bel_Cyrl | 77,0 | – | 67,2 | 73,6 | 304M |
| tgk_Cyrl | 77,9 | 98,9 | 74,2 | 80,0 | 295M |
| uzn_Cyrl | 84,1 | – | 71,3 | 84,4 | 295M |
| kir_Cyrl | 82,8 | – | 65,6 | 83,2 | 313M |
| tat_Cyrl | 83,9 | – | 67,0 | 87,8 | 297M |
| udm_Cyrl | 73,2 | 99,1 | 36,9 | 51,7 | 64M |
| che_Cyrl | 67,6 | – | 44,9 | 81,9 | 45M |
| oss_Cyrl | 69,9 | 99,9 | 40,3 | 69,1 | 29M |
| abk_Cyrl | 53,8 | – | 49,6 | 82,1 | 5M |
| xal_Cyrl | 47,4 | – | 66,7 | 88,9 | 2M |

Piloto comparativo (3 semillas, mismos datos y pasos, datos de Africa Occidental):

| Modelo (15M) | Caracteres enmascarados | Restauracion de marcas | F1 puntuacion | F1 mayusculas |
|---|---|---|---|---|
| Dew `dew-1-enc-hybrid` | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (60 MB de pesos mas activaciones); unos 15 MB de pesos en int8, aunque el archivo cuantizado aun no se ha exportado.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 4090, A100 o H100, y tambien en GPUs de gama baja.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), vLLM y TGI no estan orientados a encoders fill-mask; llama.cpp y Ollama no son la via natural para un encoder de este tipo. El despliegue tipico es mediante transformers en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-CY | 15,0M | 512 caracteres | 55 lenguas cirilicas | Apache 2.0 | Encoder de caracteres hibrido, orientado a on-device |
| Transformer encoder de mismo tamano (referencia del piloto) | 15M | no disponible | no disponible | no disponible | Peor en todas las metricas del piloto (65,89 vs 64,43 en caracteres enmascarados) |
| Otros encoders multilingues de caracteres | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- La cobertura por lengua es muy desigual: algunas lenguas tienen menos de un millon de caracteres unicos (abq, dar, yrk, tab, tuk, gag, rmy) y sus resultados son notablemente inferiores (por ejemplo, abk_Cyrl 53,8% en caracteres enmascarados, xal_Cyrl 47,4%).
- El contexto de entrenamiento es de solo 512 caracteres; aunque admite textos mas largos en inferencia, el rendimiento mas alla de esa longitud no esta validado.
- La cuantizacion a int8 esta mencionada pero el archivo no se ha exportado, por lo que no se puede verificar su calidad.
- Riesgo de alucinacion: al ser un encoder de relleno, puede insertar caracteres incorrectos en pasajes enmascarados; la tasa de acierto global es del 71,8%, con margen de error relevante.
- La restauracion de marcas solo se evaluo en lenguas con diacriticos o marcas tonales; en el resto no hay datos.
- El sesgo linguistico del corpus (texto web y de chat filtrado por licencia) puede infrarepresentar registros formales o tecnicos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-CY
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
