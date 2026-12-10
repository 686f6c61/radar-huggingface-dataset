# olaverse/YellowMIST-Encoder-15M-AR

## Resumen

YellowMIST-Encoder-15M-AR es un encoder de caracteres de muy pequeno tamano (15,0 millones de parametros) desarrollado por olaverse, pensado como modelo base para ajuste fino en tareas de procesamiento de texto en dispositivo. Cubre 23 lenguas escritas en alfabeto arabe (persa, arabe estandar, urdu, azeri meridional, kurdo sorani, sindhi, uigur y variedades regionales como el arabe egipcio, marroqui o golfo, entre otras). En lugar de tokenizar, lee directamente puntos de codigo Unicode en forma NFC, lo que le permite manejar cualquier grafia, signo diacritico o marca de tono de su script sin vocabulario cerrado.

El modelo emplea la arquitectura Dew en su preset `dew-1-enc-hybrid`: seis capas con un patron `GGAGGA`, es decir, cuatro capas bidireccionales Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso y tamano oculto de 320. La ventana de entrenamiento es de 512 caracteres, aunque el modelo puede procesar textos mas largos. El primer token de cada secuencia es una etiqueta de idioma.

Su relevancia practica esta en el nicho: es un encoder minusculo (60 MB en fp32, unos 15 MB en int8) que sirve para tareas de etiquetado y correccion sobre texto, no de generacion. Resulta util para deteccion de cambio de codigo, segmentacion de palabras, autocorreccion, restauracion de diacriticos, puntuacion y mayusculas, y NER ligero, en escenarios de despliegue en dispositivo o entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas `GGAGGA` (4 Gated DeltaNet bidireccionales + 2 de atencion), SwiGLU denso, hidden size 320 |
| Parametros totales | 14.998.608 (15,0 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona con textos mas largos |
| Tipos de cuantizacion | int8 mencionado en la model card (archivo aun no exportado); fp32 disponible |
| Idiomas soportados | 23 lenguas en alfabeto arabe: acm, aeb, apc, arb, ars, ary, arz, azb, bjn, brh, ckb, glk, hac, mzn, pbt, pes, pnb, sdh, skr, snd, uig, urd, uzs |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportacion a ONNX prevista via libreria `yellowmist` |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de caracteres construido sobre Dew. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024), y el entrenamiento usa los kernels de flash-linear-attention en GPU. La combinacion de capas de memoria lineal con atencion clasica busca capturar dependencias de largo alcance a bajo coste computacional manteniendo capacidad de atencion local. La eleccion del layout se justifica con un piloto de 3 semillas sobre datos de Africa Occidental, donde supero a un transformer encoder del mismo tamano en todas las pruebas (caracteres enmascarados 65,89 frente a 64,43; restauracion de marcas 82,89 frente a 82,44; F1 de puntuacion 36,67 frente a 34,33; F1 de mayusculas 59,07 frente a 57,07).

El objetivo de entrenamiento es masked characters: se ocultan tramos de 3 caracteres en el 15 % de las posiciones y el modelo los rellena. Los datos provienen de texto web y de chat del corpus YellowMIST, filtrado por licencia, con 3.460 millones de caracteres unicos en este grupo linguistico. Se entrenaron 8.000 millones de caracteres en 122.070 pasos de 128 × 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. No se menciona RLHF ni DPO; es un modelo base para ajuste fino supervisado.

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizador.
- Restauracion de diacriticos y marcas de tono (96,3 % de palabras correctas de media en 6 lenguas en sondas de ajuste fino).
- Puntuacion (F1 57,7 de media) y mayusculas sobre palabras latinas mezcladas en el texto.
- Segmentacion de palabras y deteccion de limites.
- Deteccion de cambio de codigo (code-switching) entre lenguas del mismo script.
- Etiquetado ligero tipo NER en ajuste fino.
- Etiquetado de idioma por token mediante la etiqueta `<|lang:xxx_Xxxx|>` al inicio de la secuencia.
- No genera texto: es un encoder de etiquetado y correccion.
- No soporta tool calling, agentes ni razonamiento multi-paso (fuera de su diseno).
- Capacidades multilingues limitadas a las 23 lenguas en alfabeto arabe listadas.

## Casos de uso

- Autocorreccion y restauracion de diacriticos en teclados moviles: el modelo rellena marcas omitidas por el usuario en arabe, persa o urdu con un coste de 15 MB en int8, adecuado para ejecucion en el propio dispositivo.
- Puntuacion automatica de transcripciones de voz: ajustando el encoder para insertar signos de puntuacion, se puede limpiar texto ASR en lenguas como `pes_Arab` (F1 75,9) o `arz_Arab` (F1 88,5) antes de mostrarlo al usuario.
- Segmentacion de palabras en lenguas sin delimitadores claros: util en pipelines de busqueda o indexacion para lenguas como `uig_Arab` o `ckb_Arab`, donde los espacios no separan palabras de forma fiable.
- Deteccion de cambio de codigo en redes sociales: clasificar por caracter o por palabra que tramos estan en arabe, persa o urdu dentro de un mismo mensaje, aprovechando que el modelo lee caracteres sin tokenizador.
- Normalizacion de texto para pipelines NLP: corregir mayusculas en palabras latinas incrustadas y unificar grafias antes de alimentar un modelo mayor, reduciendo ruido en etapas posteriores.
- NER ligero en dispositivo: etiquetar entidades en notas o mensajes locales sin enviar datos a la nube, con un modelo de 60 MB en fp32 que cabe en cualquier movil.
- Preprocesado para modelos mayores: usar el encoder como capa de limpieza y etiquetado previa a un LLM, mejorando la calidad de la entrada en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (nunca vistos en entrenamiento), segun la model card. La columna de restauracion de marcas solo se evalua en lenguas con diacriticos; un guion indica que no se hizo sonda o que la lengua tiene menos de 1 M de caracteres y su conjunto de test es demasiado pequeno.

| Lengua | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| `pes_Arab` | 77,0 | – | 75,9 | 88,8 | 352 M |
| `arb_Arab` | 79,6 | 95,1 | 63,8 | 85,7 | 304 M |
| `urd_Arab` | 79,6 | – | 36,5 | 82,1 | 334 M |
| `arz_Arab` | 81,3 | – | 88,5 | 89,9 | 295 M |
| `ary_Arab` | 80,0 | 96,1 | 71,8 | 82,3 | 296 M |
| `ckb_Arab` | 75,1 | – | 62,8 | 90,9 | 296 M |
| `pbt_Arab` | 75,7 | – | 79,7 | 86,0 | 304 M |
| `snd_Arab` | 76,8 | 99,4 | 73,0 | 76,6 | 296 M |
| `uig_Arab` | 80,8 | – | 78,2 | 77,0 | 318 M |
| `ars_Arab` | 67,4 | 98,6 | 44,8 | 32,6 | 294 M |
| `azb_Arab` | 72,6 | – | 78,5 | 30,1 | 172 M |
| `sdh_Arab` | 64,2 | – | 43,7 | 86,2 | 72 M |
| `pnb_Arab` | 63,8 | 96,0 | 0,0 | 33,3 | 47 M |
| `aeb_Arab` | 63,1 | 92,7 | 48,4 | 49,6 | 16 M |
| `apc_Arab` | 61,2 | – | 35,7 | 35,5 | 15 M |
| `uzs_Arab` | 78,4 | – | 84,7 | 84,2 | 14 M |
| `hac_Arab` | 57,2 | – | 52,0 | 58,1 | 15 M |
| `brh_Arab` | – | – | – | – | 7 M |
| `glk_Arab` | 71,5 | – | 66,8 | 60,0 | 7 M |
| `acm_Arab` | 67,0 | – | 17,2 | 36,1 | 4 M |
| `mzn_Arab` | 68,0 | – | – | – | <1 M |
| `bjn_Arab` | 56,0 | – | 32,4 | 78,0 | 3 M |
| `skr_Arab` | – | – | – | – | <1 M |

Medias globales reportadas: 71,3 % de caracteres enmascarados rellenados correctamente; 96,3 % de palabras con marcas restauradas correctamente (media de 6 lenguas); F1 de puntuacion 57,7.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB en fp32 (60 MB de pesos mas activaciones minimas); unos 15 MB en int8 segun la model card, aunque el archivo cuantizado aun no se ha exportado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el modelo es lo bastante pequeno para ejecutarse en integradas.
- Cabe en GPU consumer: si, en todas; tambien en moviles y dispositivos embebidos tras cuantizacion.
- Opciones de despliegue: `transformers` con el paquete `dew-lm[hf]` para registrar la arquitectura; libreria `yellowmist` (con extra `[train]`) para ajuste fino y exportacion a ONNX; llama.cpp, vLLM u Ollama no estan documentados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-AR | 15,0 M | 512 caracteres | Encoder hibrido de caracteres | Apache 2.0 | Especifico para 23 lenguas en alfabeto arabe |
| Transformer encoder de 15 M (referencia del piloto) | 15 M | no disponible | Encoder transformer | no disponible | Peor en todas las pruebas del piloto (65,89 vs 64,43 en caracteres enmascarados) |
| Otros encoders de caracteres multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativa publica en la informacion |

No se han identificado en la informacion proporcionada otros encoders de caracteres especificos para alfabeto arabe con los que comparar de forma directa.

## Limitaciones y advertencias

- Es un modelo base para ajuste fino, no un modelo listo para produccion: las tareas finales (puntuacion, limites de palabra, idioma por palabra) se distribuyen en la libreria `yellowmist`.
- No genera texto; cualquier uso generativo esta fuera de su diseno.
- La ventana de entrenamiento es de 512 caracteres: textos mas largos pueden degradar la coherencia de las predicciones.
- Cobertura desigual: lenguas con menos de 1 M de caracteres (`mzn_Arab`, `skr_Arab`, `bjn_Arab`) tienen conjuntos de test demasiado pequenos para resultados estables; `brh_Arab` y `skr_Arab` no tienen metricas.
- Rendimiento bajo en algunas lenguas: F1 de puntuacion 0,0 en `pnb_Arab`, 17,2 en `acm_Arab`; mayusculas 30,1 en `azb_Arab`.
- La columna de mayusculas solo refleja palabras latinas mezcladas, ya que el alfabeto arabe no distingue mayusculas y minusculas.
- Riesgo de alucinacion en el sentido de rellenar caracteres incorrectos en contextos ambiguos; validar en produccion.
- Sesgos: no se documentan sesgos especificos, pero el corpus web y de chat puede introducir sesgos dialectales o de registro.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia del corpus YellowMIST (filtrado por licencia, segun la model card).
- El archivo cuantizado a int8 no esta exportado todavia; el despliegue en dispositivo requiere generarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AR
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Documentacion de yellowmist: https://olaverse-labs.github.io/yellowmist/
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
