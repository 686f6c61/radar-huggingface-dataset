# olaverse/YellowMIST-Encoder-15M-AR

## Resumen

YellowMIST-Encoder-15M-AR es un codificador de caracteres de muy pequeno tamano (15,0 M de parametros) desarrollado por olaverse, disenado como modelo base para ajuste fino en tareas de texto en dispositivo. Cubre 23 lenguas de escritura arabe (arabe estandar, urdu, persa, kurdo sorani, sindhi, uigur y variedades regionales como el arabe egipcio, marroqui o del Golfo) y trabaja a nivel de caracteres sobre puntos de codigo Unicode en forma NFC, por lo que no requiere tokenizador y tolera cualquier variante ortografica o diacritica del alfabeto arabe.

La arquitectura es un hibrido "Dew" de 6 capas con patron GGAGGA: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) y dos capas de atencion, todas con bloque feed-forward SwiGLU denso y tamano oculto de 320. Se entrena con objetivo de caracteres enmascarados y no genera texto: etiqueta, corrige o restaura texto existente.

Su relevancia actual radica en la eficiencia: 60 MB en fp32 y unos 15 MB en int8, lo que lo hace apto para moviles y navegadores. Sirve como punto de partida para deteccion de cambio de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas diacriticas y puntuacion en lenguas arabe-escriptas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder (4 capas bidireccionales Gated DeltaNet + 2 capas de atencion, patron GGAGGA), SwiGLU FFN, hidden 320 |
| Parametros totales | 14.998.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona sobre texto mas largo |
| Tipos de cuantizacion | fp32 (60 MB) e int8 (unos 15 MB, aun no exportado) |
| Idiomas soportados | 23 lenguas de escritura arabe: acm, aeb, apc, arb, ars, ary, arz, azb, bjn, brh, ckb, glk, hac, mzn, pbt, pes, pnb, sdh, skr, snd, uig, urd, uzs |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB); exportacion ONNX disponible via la libreria yellowmist |

## Arquitectura y entrenamiento

El modelo combina cuatro capas de Gated DeltaNet bidireccional, que mantienen una memoria de estado de tamano fijo leida hacia delante y hacia atras, con dos capas de atencion completa. Cada capa incorpora un bloque feed-forward SwiGLU denso. El primer token de cualquier secuencia es una etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`, lo que permite condicionar la salida a la lengua concreta. Al operar sobre caracteres NFC, el vocabulario es minimo y el modelo ve directamente marcas diacriticas y variantes ortograficas.

El entrenamiento usa enmascaramiento de caracteres: se ocultan tramos de 3 caracteres en el 15% de las posiciones. Los datos provienen del corpus YellowMIST (texto web y de chat filtrado por licencia), con 3.460 millones de caracteres unicos en este grupo de lenguas, y se realizaron 122.070 pasos de 128 x 512, lo que equivale a 8.000 millones de caracteres procesados. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de Africa Occidental, esta arquitectura supero a un encoder transformer del mismo tamano en todas las pruebas, con una mejora superior a la dispersion entre semillas.

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, util como senal de representacion para tareas posteriores.
- Deteccion de cambio de codigo (code-switching) entre lenguas arabe-escriptas y latinas.
- Segmentacion de palabras y delimitacion de fronteras lexicas.
- Autocorreccion ortografica y restauracion de marcas diacriticas o tonales (hasta 96,3% de palabras correctas en la sonda de ajuste fino).
- Restauracion de puntuacion (F1 medio de 57,7) y de mayusculas en palabras latinas incrustadas.
- Reconocimiento de entidades nombradas a pequena escala.
- Capacidad multilingue restringida a las 23 lenguas de escritura arabe listadas; no cubre generacion de texto.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking; es un encoder, no un modelo generativo.

## Casos de uso

- Deteccion de cambio de codigo en redes sociales: el modelo etiqueta cada caracter o palabra segun la lengua, lo que permite separar tramos en arabe, urdu o persa de tramos en latin dentro de un mismo mensaje, gracias a la etiqueta de idioma inicial y a la representacion por caracter.
- Segmentacion de palabras en lenguas sin delimitadores claros (urdu, persa, sindhi): se ajusta una cabeza ligera sobre las representaciones por caracter para insertar fronteras lexicas, algo que un tokenizador BPE no resuelve bien en estas escrituras.
- Restauracion de diacriticas en texto arabe: util para corpus historicos o mensajes de chat sin marcas, donde el modelo alcanza un 95-99% de palabras correctas en arabe estandar, marroqui, sindhi y egipcio tras ajuste fino.
- Autocorreccion en teclados moviles: con 15 MB en int8, se integra en el propio dispositivo para corregir errores de escritura sin enviar texto a la nube, adecuado para entornos con privacidad estricta.
- Puntuacion y mayusculas en pipelines de transcripcion o ASR: se aplica como postprocesador sobre texto sin puntuar, con F1 de 57,7 de media y valores de hasta 88,5 en arabe egipcio.
- Normalizacion de texto para busqueda y recuperacion: al leer caracteres NFC directamente, unifica variantes ortograficas y marcas antes de indexar, lo que mejora la coincidencia en motores de busqueda para lenguas de bajos recursos.
- Etiquetado de entidades a pequena escala en dispositivos: se ajusta una cabeza NER sobre las representaciones para extraer nombres, lugares y organizaciones en entornos sin GPU.

## Benchmarks y rendimiento

Resultados sobre documentos retenidos (nunca vistos en entrenamiento), con 71,3% de caracteres enmascarados rellenados correctamente.

| Lengua | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| pes_Arab | 77,0 | – | 75,9 | 88,8 | 352M |
| arb_Arab | 79,6 | 95,1 | 63,8 | 85,7 | 304M |
| urd_Arab | 79,6 | – | 36,5 | 82,1 | 334M |
| arz_Arab | 81,3 | – | 88,5 | 89,9 | 295M |
| ary_Arab | 80,0 | 96,1 | 71,8 | 82,3 | 296M |
| ckb_Arab | 75,1 | – | 62,8 | 90,9 | 296M |
| pbt_Arab | 75,7 | – | 79,7 | 86,0 | 304M |
| snd_Arab | 76,8 | 99,4 | 73,0 | 76,6 | 296M |
| uig_Arab | 80,8 | – | 78,2 | 77,0 | 318M |
| ars_Arab | 67,4 | 98,6 | 44,8 | 32,6 | 294M |
| azb_Arab | 72,6 | – | 78,5 | 30,1 | 172M |
| sdh_Arab | 64,2 | – | 43,7 | 86,2 | 72M |
| pnb_Arab | 63,8 | 96,0 | 0,0 | 33,3 | 47M |
| aeb_Arab | 63,1 | 92,7 | 48,4 | 49,6 | 16M |
| apc_Arab | 61,2 | – | 35,7 | 35,5 | 15M |
| uzs_Arab | 78,4 | – | 84,7 | 84,2 | 14M |
| hac_Arab | 57,2 | – | 52,0 | 58,1 | 15M |
| glk_Arab | 71,5 | – | 66,8 | 60,0 | 7M |
| acm_Arab | 67,0 | – | 17,2 | 36,1 | 4M |
| mzn_Arab | 68,0 | – | – | – | <1M |
| bjn_Arab | 56,0 | – | 32,4 | 78,0 | 3M |
| brh_Arab | – | – | – | – | 7M |
| skr_Arab | – | – | – | – | <1M |

Comparacion de arquitectura en un piloto de 3 semillas con el mismo tamano, datos y pasos:

| Modelo (15M) | Caracteres enmascarados | Restauracion de marcas | F1 puntuacion | F1 mayusculas |
|---|---|---|---|---|
| Dew hybrid (esta arquitectura) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 (60 MB de pesos mas activaciones); unos 15 MB en int8.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en CPU y en aceleradores de borde.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650) e incluso en Raspberry Pi o moviles con 1 GB de RAM libre.
- Opciones de despliegue: transformers con la libreria `dew` (pip install "dew-lm[hf]"), la libreria `yellowmist` (pip install yellowmist), exportacion ONNX para navegador y borde; no se menciona soporte de vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la inferencia por caracter es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Lenguas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-AR | 15,0M | 512 caracteres | 23 lenguas arabe-escriptas | Apache 2.0 | Hugging Face |
| Transformer encoder 15M (linea base del autor) | 15,0M | no disponible | mismas | no disponible | no disponible |
| Encoders multilingues tipo XLM-R base | 278M | 512 tokens | ~100 lenguas | MIT | Hugging Face |

La comparacion con XLM-R se incluye solo como referencia de categoria (encoder multilingue); no se dispone de resultados de benchmarks cruzados entre ambos en la informacion proporcionada. El transformer encoder de 15M de la tabla es la linea base interna del autor, que el modelo Dew supera en todas las pruebas del piloto.

## Limitaciones y advertencias

- No es un modelo generativo: solo etiqueta, corrige o restaura texto; no produce respuestas ni razona.
- Cobertura desigual: lenguas con menos de 1M de caracteres (mzn, skr, bjn, acm) tienen conjuntos de prueba demasiado pequenos para puntuaciones estables; los resultados de pnb en puntuacion (F1 0,0) y de acm (17,2) indican bajo rendimiento en variedades minoritarias.
- La restauracion de marcas solo se evaluo en seis lenguas con diacriticos o tonos; en el resto no hay sonda.
- La columna de mayusculas solo refleja palabras latinas mezcladas, ya que la escritura arabe no distingue mayusculas y minusculas.
- Riesgo de alucinacion en el sentido de rellenar caracteres plausibles pero incorrectos en texto ruidoso o fuera de dominio; validar siempre en produccion.
- Sesgos derivados del corpus YellowMIST (texto web y de chat filtrado por licencia); no se documentan sesgos especificos.
- Contexto de 512 caracteres en entrenamiento; aunque funciona sobre texto mas largo, la calidad puede degradarse fuera de esa ventana.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documenta evaluaciones de seguridad.
- El archivo int8 no esta exportado todavia; hay que cuantizarlo por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AR
- Documentacion de la libreria yellowmist: https://olaverse-labs.github.io/yellowmist/
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Repositorio yellowmist: https://github.com/Olaverse-Labs/yellowmist
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
