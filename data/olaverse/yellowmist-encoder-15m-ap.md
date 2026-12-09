# olaverse/YellowMIST-Encoder-15M-AP

## Resumen

YellowMIST-Encoder-15M-AP es un encoder de caracteres de muy pequeno tamano (15.004.688 parametros) desarrollado por olaverse, pensado para ajuste fino en tareas de texto que corren en dispositivo. Forma parte de la familia YellowMIST, que divide la cobertura por escritura o region; esta variante cubre el grupo Asia-Pacifico en escritura latina, con 111 idiomas declarados. No es un modelo generativo: como BERT, procesa el texto en ambas direcciones y se emplea para etiquetar o corregir texto.

Su interes practico esta en el diseno: al leer caracteres (puntos de codigo NFC) en lugar de tokens, no necesita tokenizador y maneja cualquier ortografia o marca tonal de su escritura, lo que resulta util para idiomas con ortografia no estandarizada o de bajos recursos. La arquitectura es un hibrido Dew `dew-1-enc-hybrid` de 6 capas con 4 capas de Gated DeltaNet bidireccional y 2 capas de atencion, tamano oculto 320 y contexto de entrenamiento de 512 caracteres.

Con 60 MB en fp32 (unos 15 MB tras cuantizar a int8, aunque ese fichero aun no se ha exportado), el modelo apunta a despliegues en movil y edge. El checkpoint se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y su tamano reducido permite ajustarlo con recursos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas, patron `GGAGGA` (4 capas Gated DeltaNet bidireccional + 2 capas de atencion), FFN SwiGLU densa por capa, tamano oculto 320 |
| Parametros totales | 15.004.688 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona con textos mas largos |
| Tipos de cuantizacion | int8 mencionada en la model card (fichero aun no exportado); no se listan otras |
| Idiomas soportados | 111 idiomas del grupo Asia-Pacifico en escritura latina (ace, ami, ape, asm, ban, bbc, bcl, ben, bew, bgp, bis, bjn, bru, bts, btx, cbk, ceb, cfm, cha, chk, cmn, cnh, ctd, dtp, eng, fij, fil, gil, gom, guj, hak, haw, hif, hil, hin, hmo, hmr, hnj, hui, iba, ilo, ind, ium, jav, jpn, jra, kaa, kac, kan, kha, kos, kpg, krj, lus, mad, mah, mak, mal, mar, meo, meu, min, mjw, mni, mps, mri, mui, mww, nan, nia, njo, npi, nrm, ory, pag, pam, pan, pau, pck, pon, ppk, rar, raw, rhg, rug, san, smo, sun, szy, tah, tam, tay, tcz, tel, tet, ton, tpi, trv, tsg, tuc, uig, urd, uzn, vap, vie, war, yap, zha, zom, zsm, zyb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo usa el preset `dew-1-enc-hybrid` del framework Dew: 6 capas con patron `GGAGGA`, es decir, 4 capas de Gated DeltaNet (memoria de tamano fijo leida hacia delante y hacia atras) y 2 capas de atencion, cada una con un bloque feed-forward SwiGLU denso. El tamano oculto es 320. La capa Gated DeltaNet procede de Yang, Kautz y Hatamizadeh (paper arXiv 2412.06464) y el entrenamiento usa los kernels de flash-linear-attention en GPU. El primer token del texto es la etiqueta de idioma con formato `<|lang:xxx_Xxxx|>`. Dew tambien tiene presets de mezcla de expertos ("Nap"), pero son de investigacion y no se usan en ningun modelo YellowMIST.

El objetivo de entrenamiento es enmascarado de caracteres: se ocultan tramos de 3 caracteres en el 15% de las posiciones y el modelo los rellena. Los datos son texto web y de chat del corpus YellowMIST, filtrado por licencia, con 7.14B caracteres unicos en este grupo. Se entreno sobre 8.0B caracteres (122.070 pasos de 128 x 512). Los idiomas pequenos se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de Africa Occidental, esta arquitectura supero a un encoder transformer del mismo tamano en todas las pruebas (caracteres enmascarados 65,89 frente a 64,43; restauracion de marcas 82,89 frente a 82,44; F1 de puntuacion 36,67 frente a 34,33; F1 de mayusculas 59,07 frente a 57,07), aunque esos numeros del piloto no son comparables con los resultados finales.

## Capacidades

- Relleno de caracteres enmascarados (tarea principal, pipeline `fill-mask`).
- Restauracion de marcas tonales: 92,9% de palabras correctas de media en 12 idiomas.
- Restauracion de puntuacion: F1 de 38,9 en la evaluacion global.
- Restauracion de mayusculas: F1 de 59,1 en la evaluacion global.
- Deteccion de cambio de codigo (code-switching) y segmentacion de palabras, segun los casos de uso declarados por el autor.
- Correccion ortografica automatica y pequeno NER, como tareas de ajuste fino previstas.
- Etiquetado de idioma mediante el token inicial `<|lang:xxx_Xxxx|>`.
- Procesamiento bidireccional del texto (tipo BERT).
- No genera texto: solo etiqueta o corrige.
- No se declaran capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Restauracion de marcas tonales en vietnamita y otras lenguas con diacriticos: el modelo logra un 81,0% de palabras correctas en `vie_Latn` y hasta un 99,6% en `smo_Latn`, por lo que puede integrarse en teclados moviles o correctores que anaden tonos a texto escrito sin ellos.
- Correccion automatica en dispositivo: con 15 MB en int8 y lectura por caracteres, encaja en aplicaciones moviles que necesitan corregir ortografia sin conexion y sin tokenizador especifico por idioma.
- Segmentacion de palabras en lenguas sin separadores claros: el modelo se ajusta para insertar limites de palabra en idiomas del grupo Asia-Pacifico donde la tokenizacion por espacios no funciona.
- Deteccion de cambio de codigo: util en plataformas de chat multilingues para identificar cuando un usuario alterna entre idiomas dentro de una misma frase.
- Restauracion de puntuacion y mayusculas en transcripciones: se puede ajustar para normalizar texto ASR o de chat antes de indexarlo o mostrarlo.
- Pequeno NER en dominios de bajos recursos: al ser un encoder ligero, se ajusta con pocos datos para extraer entidades en idiomas con corpus limitados.
- Etiquetado de idioma en pipelines multilingues: el token de idioma inicial permite clasificar el texto antes de enrutarlo a otros modelos.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (nunca vistos en entrenamiento). Metrica global: 70,4% de caracteres enmascarados rellenados correctamente; en las pruebas cortas de ajuste fino, restauracion de marcas 92,9% de palabras correctas (media de 12 idiomas), F1 de puntuacion 38,9 y F1 de mayusculas 59,1.

| Idioma | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| vie_Latn | 75,2 | 81,0 | 26,0 | 64,1 | 339M |
| ind_Latn | 84,3 | – | 38,2 | 67,0 | 308M |
| zsm_Latn | 83,5 | – | 40,9 | 69,3 | 312M |
| fil_Latn | 79,6 | – | 38,8 | 72,7 | 354M |
| uzn_Latn | 79,4 | – | 52,6 | 50,5 | 325M |
| jav_Latn | 69,9 | – | 16,5 | 66,3 | 256M |
| ceb_Latn | 83,7 | – | 45,9 | 69,2 | 296M |
| bew_Latn | 70,7 | – | 28,3 | 38,8 | 294M |
| sun_Latn | 80,0 | 97,7 | 29,0 | 52,0 | 296M |
| hin_Latn | 74,9 | – | 57,2 | 48,5 | 239M |
| mww_Latn | 81,7 | – | 33,8 | 68,6 | 291M |
| mri_Latn | 79,2 | 97,5 | 42,4 | 62,7 | 288M |
| haw_Latn | 82,4 | 98,9 | 47,7 | 71,8 | 277M |
| hif_Latn | 78,0 | – | 50,7 | 58,4 | 205M |
| smo_Latn | 79,2 | 99,6 | 32,6 | 68,4 | 297M |
| lus_Latn | 72,8 | – | 53,1 | 79,1 | 252M |
| nrm_Latn | 81,6 | 95,4 | 28,8 | 67,9 | 112M |
| cnh_Latn | 75,0 | – | 57,3 | 76,8 | 103M |
| urd_Latn | 73,5 | – | 42,4 | 47,0 | 85M |
| tel_Latn | 70,6 | – | 45,3 | 43,1 | 76M |
| uig_Latn | 68,0 | 96,3 | 57,0 | 18,9 | 70M |
| tet_Latn | 78,7 | 94,9 | 45,2 | 75,7 | 46M |
| ben_Latn | 66,9 | – | 26,3 | 38,0 | 38M |
| hil_Latn | 80,3 | – | 67,9 | 73,0 | 31M |
| rhg_Latn | 98,3 | – | 24,5 | 63,0 | 206M |
| ctd_Latn | 72,1 | – | 66,6 | 80,6 | 32M |
| kha_Latn | 73,0 | – | 27,9 | 48,5 | 29M |
| ilo_Latn | 67,7 | – | 51,2 | 82,8 | 71M |
| fij_Latn | 79,1 | – | 43,1 | 74,3 | 19M |
| iba_Latn | 80,3 | – | 66,6 | 86,0 | 28M |
| ban_Latn | 73,4 | – | 27,5 | 67,0 | 32M |
| cfm_Latn | 71,3 | – | 50,1 | 77,2 | 18M |
| tam_Latn | 70,4 | – | 43,5 | 52,0 | 23M |
| bcl_Latn | – | – | – | – | 12M |
| pan_Latn | 71,5 | – | 32,5 | 73,2 | 11M |
| kac_Latn | 76,5 | – | 36,8 | 64,8 | 24M |
| bbc_Latn | 71,4 | – | 37,1 | 44,5 | 11M |
| nan_Latn | 57,6 | 57,5 | 24,6 | 61,9 | 6M |
| tcz_Latn | 64,4 | – | 56,0 | 79,3 | 5M |
| pck_Latn | 63,5 | – | 46,8 | 64,5 | 3M |
| mal_Latn | 61,5 | – | 24,3 | 38,4 | 10M |
| san_Latn | 50,0 | 100,0 | 0,0 | 0,0 | 29M |
| gom_Latn | 61,3 | – | 40,5 | 56,8 | 6M |
| ium_Latn | 66,3 | – | 0,8 | 69,9 | 9M |
| pam_Latn | 90,1 | – | 89,0 | 67,8 | 8M |
| mni_Latn | 52,8 | – | 18,9 | 61,8 | 2M |
| meu_Latn | – | – | – | – | 2M |
| ton_Latn | 74,7 | 96,1 | 44,0 | 53,6 | 10M |
| mps_Latn | – | – | – | – | 2M |

No se han publicado en la informacion disponible resultados comparativos con otros modelos de la misma categoria en la evaluacion final; la unica comparacion es el piloto interno del autor frente a un encoder transformer del mismo tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa 60 MB en fp32 y unos 15 MB en int8 (fichero aun no exportado).
- GPU recomendadas: cualquier GPU, incluida una integrada; no requiere aceleradores de datacenter.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna e incluso en CPU y en movil.
- Opciones de despliegue: libreria transformers (pipeline `fill-mask`); el autor no detalla soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible solo incluye una comparacion interna del autor frente a un encoder transformer del mismo tamano (15M) en un piloto de 3 semillas sobre datos de Africa Occidental. No se dispone de comparaciones con otros modelos publicos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YellowMIST-Encoder-15M-AP | 15.004.688 | 512 caracteres (entrenamiento) | Apache 2.0 | Hugging Face |
| Encoder transformer de referencia (piloto del autor) | 15M | no disponible | no disponible | no disponible |
| Alternativas publicas de 15M tipo BERT | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo etiqueta o corrige texto; no produce respuestas ni texto libre.
- El contexto de entrenamiento es de 512 caracteres; textos mas largos pueden degradar la calidad aunque el modelo funcione con ellos.
- El rendimiento varia mucho por idioma: desde 98,3% de caracteres enmascarados en `rhg_Latn` hasta 50,0% en `san_Latn`, con idiomas de muy pocos datos (2M caracteres) sin resultados publicados.
- Algunos idiomas muestran F1 de puntuacion o mayusculas muy bajos (por ejemplo, `san_Latn` con 0,0 en ambas, `ium_Latn` con 0,8 en puntuacion, `uig_Latn` con 18,9 en mayusculas), lo que desaconseja su uso sin ajuste fino en esos casos.
- El modelo esta limitado al grupo Asia-Pacifico en escritura latina; no cubre otras escrituras ni regiones de la familia YellowMIST.
- Riesgo de sesgo derivado del corpus web y de chat, filtrado por licencia pero no necesariamente equilibrado por dominio o registro.
- Riesgo de alucinacion en el sentido de rellenar caracteres incorrectos cuando el contexto es ambiguo o el idioma tiene pocos datos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus de origen si se redistribuyen datos derivados.
- El fichero cuantizado a int8 aun no esta exportado, por lo que el despliegue en dispositivo requiere cuantizar el modelo uno mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AP
- Framework Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
