# olaverse/YellowMIST-Encoder-15M-EU

## Resumen

YellowMIST-Encoder-15M-EU es un codificador (encoder) minúsculo de nivel de carácter desarrollado por olaverse, pensado para ajuste fino en tareas de texto que se ejecutan en dispositivo. Forma parte de la familia YellowMIST, donde cada miembro cubre un grupo de escritura o región; esta variante concreta cubre Europa en escritura latina y 120 idiomas. Con 14.988.368 parámetros reales (unos 60 MB en fp32), el modelo lee puntos de código Unicode NFC en lugar de tokens, por lo que no necesita tokenizador y tolera cualquier ortografía o marca diacrítica de su escritura.

El modelo no genera texto: es un encoder bidireccional al estilo BERT que etiqueta o corrige texto. Sus casos de uso declarados son detección de cambio de código (code-switching), segmentación de palabras, autocorrección, restauración de marcas diacríticas, puntuación, mayúsculas y NER ligero. La relevancia actual está en su tamaño: cabe holgadamente en cualquier dispositivo y permite tareas de preprocesado lingüístico con latencia mínima y sin dependencia de tokenizadores frágiles.

La arquitectura es el preset `dew-1-enc-hybrid` del framework Dew: 6 capas con disposición `GGAGGA`, es decir, 4 capas bidireccionales de Gated DeltaNet y 2 capas de atención, cada una con un bloque feed-forward SwiGLU denso y tamaño oculto de 320. El contexto de entrenamiento es de 512 caracteres, aunque el modelo puede procesar textos más largos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas, `GGAGGA` (4 Gated DeltaNet bidireccional + 2 atención), SwiGLU denso, hidden size 320 |
| Parametros totales | 14.988.368 (15,0 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona sobre textos mas largos |
| Tipos de cuantizacion | int8 mencionado en la model card (archivo no exportado aun); no se listan otros formatos |
| Idiomas soportados | 120 idiomas de escritura latina europea (als, ang, arb, arg, ast, azj, bar, bos, bre, cat, ces, cor, cos, crh, csb, cym, dan, deu, diq, dsb, ekk, ell, eml, eng, epo, eus, ext, fao, fin, fit, fkv, fra, fro, frp, frr, fry, fur, gag, gla, gle, glg, glv, gmh, gos, gsw, hrv, hsb, hun, ido, ile, ina, isl, ita, kiu, kmr, krl, ksh, lad, lat, lij, lim, lit, lld, lmo, ltg, ltz, lvs, mlt, mwl, nap, nds, nld, nno, nob, non, nov, oci, olo, pcd, pfl, pms, pol, por, rmc, rmn, rmy, roh, rom, ron, rup, rus, scn, sco, sgs, slk, slv, sma, sme, smj, smn, sms, spa, srd, srp, stq, swe, swg, szl, tat, tly, tuk, tur, vec, vep, vls, vol, vro, wln, xal, zea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo usa el preset `dew-1-enc-hybrid` del framework Dew. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024), y el entrenamiento emplea los kernels de flash-linear-attention en GPU. La disposición alterna capas lineales con memoria de tamaño fijo leída en ambos sentidos (bidireccional) y capas de atención, con un bloque SwiGLU denso en cada capa y tamaño oculto de 320. El primer token de un texto es su etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`.

El objetivo de entrenamiento es enmascarado de caracteres: se ocultan fragmentos de 3 caracteres en el 15 % de las posiciones y el modelo los rellena. Los datos provienen del corpus YellowMIST (texto web y de chat, con cribado de licencias), con 17,39 mil millones de caracteres únicos en este grupo. Se entrenó sobre 8,0 mil millones de caracteres (122.070 pasos de 128 × 512); los idiomas pequeños se repiten como máximo 4 veces y el inglés está limitado a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de África Occidental, esta arquitectura superó a un encoder transformer del mismo tamaño en todas las pruebas, con diferencias superiores a la dispersión entre semillas.

## Capacidades

- Relleno de caracteres enmascarados (pipeline `fill-mask`), con un 67,9 % de acierto en documentos no vistos.
- Restauración de marcas diacríticas y de tono: 92,3 % de palabras correctas de media en 94 idiomas en sondas de ajuste fino.
- Restauración de puntuación (F1 45,0) y de mayúsculas (F1 66,2) mediante ajuste fino corto.
- Detección de cambio de código (code-switching) entre idiomas de escritura latina.
- Segmentación de palabras y autocorrección.
- NER ligero tras ajuste fino.
- Procesamiento a nivel de carácter sin tokenizador: maneja cualquier ortografía o marca diacrítica de la escritura latina.
- Etiquetado de idioma mediante el token inicial `<|lang:xxx_Xxxx|>`.
- No genera texto; solo etiqueta, corrige o rellena.
- No se documentan tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Restauración de diacríticos en texto de entrada: textos escritos sin tildes o sin marcas de tono (por ejemplo, entrada de teclado rápida o SMS) se normalizan antes de indexarlos o mostrarlos; el modelo logra un 92,3 % de palabras correctas de media en 94 idiomas.
- Puntuación y mayúsculas automáticas: para transcripciones de ASR o texto de chat sin formato, el encoder restaura puntuación (F1 45,0) y mayúsculas (F1 66,2) tras un ajuste fino corto, con un coste computacional mínimo en dispositivo.
- Detección de cambio de código: en aplicaciones de mensajería o moderación, identifica tramos en distintos idiomas dentro de una misma frase, aprovechando que cubre 120 idiomas de escritura latina y etiqueta el idioma al inicio del texto.
- Segmentación de palabras y autocorrección en teclados móviles: al operar a nivel de carácter y con 15 M de parámetros (unos 15 MB en int8), puede ejecutarse en el propio dispositivo para sugerir correcciones sin enviar texto a un servidor.
- Preprocesado para pipelines de NLP: normalización de texto (diacríticos, mayúsculas, puntuación) antes de pasarlo a modelos mayores, reduciendo la varianza de la entrada con un modelo de 60 MB en fp32.
- NER ligero en dispositivo: extracción de entidades en textos cortos (notas, mensajes) tras un ajuste fino específico, adecuada para contextos con privacidad estricta donde no se puede usar un modelo en la nube.
- Etiquetado de idioma en documentos multilingües: el token inicial de idioma permite clasificar fragmentos de texto entre los 120 idiomas cubiertos como paso previo a un enrutado por idioma.

## Benchmarks y rendimiento

Resultados en documentos reservados (no vistos en entrenamiento), según la model card:

| Metrica | Resultado |
|---|---|
| Caracteres enmascarados rellenados correctamente | 67,9 % |
| Restauracion de marcas (media de 94 idiomas) | 92,3 % de palabras correctas |
| F1 de puntuacion | 45,0 |
| F1 de mayusculas | 66,2 |

Resultados por idioma (seleccion):

| Idioma | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| `deu_Latn` | 76,0 | 96,9 | 77,0 | 93,6 | 330M |
| `spa_Latn` | 75,6 | 96,6 | 68,3 | 78,2 | 344M |
| `fra_Latn` | 77,4 | 96,0 | 54,0 | 78,6 | 333M |
| `ita_Latn` | 86,0 | 98,8 | 77,8 | 94,8 | 326M |
| `por_Latn` | 76,7 | 96,4 | 34,0 | 71,5 | 342M |
| `pol_Latn` | 78,1 | 93,7 | 57,4 | 68,7 | 341M |
| `nld_Latn` | 76,4 | – | 57,0 | 70,1 | 326M |
| `tur_Latn` | 73,1 | 93,9 | 70,8 | 85,7 | 329M |
| `ces_Latn` | 69,9 | 82,8 | 62,2 | 62,6 | 347M |
| `swe_Latn` | 78,5 | 90,3 | 51,9 | 73,8 | 381M |
| `ron_Latn` | 70,6 | 82,5 | 31,4 | 68,7 | 340M |
| `nob_Latn` | 72,2 | 98,1 | 44,9 | 62,4 | 370M |
| `hun_Latn` | 68,8 | 82,1 | 55,2 | 41,0 | 308M |
| `dan_Latn` | 78,1 | 98,2 | 58,1 | 70,8 | 315M |
| `fin_Latn` | 65,7 | 96,0 | 54,0 | 65,4 | 393M |
| `slk_Latn` | 74,9 | 86,4 | 56,2 | 66,6 | 347M |
| `lit_Latn` | 73,1 | 87,9 | 51,8 | 66,3 | 322M |
| `ekk_Latn` | 67,4 | 92,9 | 56,8 | 67,9 | 346M |
| `bos_Latn` | 71,9 | 96,7 | 45,7 | 62,0 | 348M |
| `slv_Latn` | 72,0 | 97,2 | 62,0 | 64,1 | 318M |
| `cat_Latn` | 80,5 | 96,8 | 46,0 | 58,4 | 296M |
| `lvs_Latn` | 71,2 | 82,3 | 53,9 | 52,3 | 327M |
| `azj_Latn` | 76,5 | 95,9 | 50,7 | 72,2 | 298M |
| `als_Latn` | 69,9 | 94,9 | 32,6 | 57,2 | 327M |
| `hrv_Latn` | 72,6 | 97,0 | 42,7 | 58,8 | 329M |
| `isl_Latn` | 69,6 | 95,3 | 38,9 | 80,4 | 336M |
| `glg_Latn` | 76,9 | 96,7 | 40,0 | 53,9 | 306M |
| `eus_Latn` | 70,2 | – | 30,0 | 55,0 | 307M |
| `lat_Latn` | 66,4 | – | 26,9 | 53,3 | 297M |
| `cym_Latn` | 74,6 | 98,6 | 41,0 | 68,0 | 291M |
| `gle_Latn` | 73,3 | 95,3 | 35,3 | 48,6 | 302M |
| `nno_Latn` | 71,8 | 97,4 | 48,4 | 69,3 | 307M |
| `epo_Latn` | 73,0 | 96,8 | 82,0 | 91,9 | 308M |
| `mlt_Latn` | 74,7 | 98,5 | 35,7 | 66,7 | 296M |
| `fry_Latn` | 71,3 | 98,5 | 47,2 | 68,7 | 298M |
| `ltz_Latn` | 74,2 | 96,6 | 48,2 | 86,1 | 294M |
| `kmr_Latn` | 70,1 | 88,2 | 41,3 | 60,3 | 298M |
| `gla_Latn` | 74,9 | 96,7 | 42,7 | 63,4 | 295M |
| `fao_Latn` | 70,5 | 95,2 | 61,5 | 74,0 | 293M |
| `tuk_Latn` | 80,5 | 95,2 | 52,0 | 82,5 | 291M |
| `cos_Latn` | 78,6 | 96,6 | 47,2 | 69,0 | 296M |
| `srp_Latn` | 66,3 | 96,1 | 40,7 | 58,8 | 261M |
| `ell_Latn` | 74,6 | – | 45,6 | 67,1 | 176M |
| `gsw_Latn` | 68,6 | 89,7 | 42,0 | 49,8 | 152M |
| `ast_Latn` | 69,3 | 95,5 | 34,2 | 57,0 | 227M |
| `oci_Latn` | 71,9 | 93,1 | 43,3 | 76,9 | 210M |

Piloto de arquitectura (15 M, mismos datos y pasos, 3 semillas, datos de África Occidental, no comparable con la tabla anterior):

| Modelo | Caracteres enmascarados | Restauracion de marcas | F1 puntuacion | F1 mayusculas |
|---|---|---|---|---|
| Dew `dew-1-enc-hybrid` | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Encoder transformer | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

## Requisitos de hardware

- VRAM estimada: unos 60 MB en fp32; aproximadamente 15 MB en int8 (archivo aún no exportado). Cabe en cualquier GPU, CPU o dispositivo móvil.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU consumer (GTX 1060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en todas, incluidas integradas y móviles.
- Opciones de despliegue: transformers (librería nativa); el tamaño permite exportación a ONNX o ejecución directa en CPU. No se documentan integraciones con vLLM, llama.cpp u Ollama, y al ser un encoder de relleno de máscaras no encaja en el pipeline de generación de esas herramientas.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-EU | 15,0 M | 512 caracteres | Encoder hibrido caracter-level, 120 idiomas latinos | Apache 2.0 | Hugging Face |
| Encoder transformer de referencia (piloto del autor) | 15 M | no disponible | Encoder transformer caracter-level | no disponible | Solo en el piloto |
| Otros miembros de la familia YellowMIST | no disponible | no disponible | Encoders por escritura o region | Apache 2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo etiqueta, corrige o rellena caracteres enmascarados.
- Contexto de entrenamiento de 512 caracteres; aunque funciona con textos más largos, el rendimiento más allá de esa longitud no está documentado.
- Cobertura limitada a escritura latina europea; no cubre otras escrituras ni idiomas fuera de los 120 listados.
- El archivo cuantizado a int8 no está exportado todavía; solo hay pesos fp32 en safetensors.
- Riesgo de alucinación en el sentido de rellenos incorrectos en caracteres enmascarados: la tasa de acierto global es del 67,9 %, con variaciones notables por idioma (por ejemplo, 65,7 % en finés frente a 86,0 % en italiano).
- Diferencias grandes entre idiomas en restauración de puntuación (F1 desde 26,9 en latín hasta 82,0 en esperanto) y mayúsculas; conviene validar por idioma antes de producción.
- No hay datos publicados sobre sesgos; al entrenarse con texto web y de chat, es probable que herede sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte del autor.
- El modelo está pensado para ajuste fino; su uso directo sin ajuste se limita al relleno de máscaras.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-EU
- Framework Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
