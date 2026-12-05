# olaverse/YellowMIST-Encoder-15M-AP

## Resumen

YellowMIST-Encoder-15M-AP es un codificador (encoder) de texto de caracteres de muy pequeno tamano (15,0 M de parametros) desarrollado por olaverse dentro de la familia YellowMIST. Cubre el grupo linguistico de Asia-Pacifico en escritura latina, con 111 idiomas etiquetados, y esta disenado para ajuste fino en tareas de texto en dispositivo (on-device): deteccion de cambio de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas de tono, puntuacion y mayusculas, y NER de pequena escala. No genera texto: etiqueta o corrige texto, como BERT.

Su relevancia radica en el enfoque character-level (sin tokenizador) y en su arquitectura hibrida Dew, que combina capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) con capas de atencion. Con 60 MB en fp32 y unos 15 MB tras cuantizacion a int8, es un candidato realista para despliegue en movil y dispositivos de borde en idiomas con pocos recursos y ortografias ricas en diacriticos.

La model card reporta que en un piloto de 3 semillas sobre datos de Africa Occidental supero a un encoder transformer del mismo tamano en todas las pruebas, con margenes superiores a la dispersion entre semillas. El modelo se distribuye con licencia Apache 2.0 y formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder: 6 capas con patron GGAGGA (4 capas bidireccionales Gated DeltaNet + 2 capas de atencion), bloque feed-forward SwiGLU denso por capa |
| Parametros totales | 15.004.688 (15,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona sobre texto mas largo |
| Tipos de cuantizacion | fp32 (60 MB); int8 (~15 MB) mencionado pero no exportado aun |
| Idiomas soportados | 111 idiomas de Asia-Pacifico en escritura latina (ace, ami, ape, asm, ban, bbc, bcl, ben, bew, bgp, bis, bjn, bru, bts, btx, cbk, ceb, cfm, cha, chk, cmn, cnh, ctd, dtp, eng, fij, fil, gil, gom, guj, hak, haw, hif, hil, hin, hmo, hmr, hnj, hui, iba, ilo, ind, ium, jav, jpn, jra, kaa, kac, kan, kha, kos, kpg, krj, lus, mad, mah, mak, mal, mar, meo, meu, min, mjw, mni, mps, mri, mui, mww, nan, nia, njo, npi, nrm, ory, pag, pam, pan, pau, pck, pon, ppk, rar, raw, rhg, rug, san, smo, sun, szy, tah, tam, tay, tcz, tel, tet, ton, tpi, trv, tsg, tuc, uig, urd, uzn, vap, vie, war, yap, zha, zom, zsm, zyb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida denominada Dew: 6 capas con patron `GGAGGA`, es decir, cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo que se lee hacia delante y hacia atras) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. La dimension oculta es 320. Al operar sobre caracteres (puntos de codigo NFC), prescinde de tokenizador y puede manejar cualquier grafia o marca de tono de su escritura. El primer token de un texto es la etiqueta de idioma con formato `lang:xxx_Xxxx`. La ventana de entrenamiento es de 512 caracteres, aunque el modelo puede procesar textos mas largos.

El entrenamiento usa un objetivo de caracteres enmascarados: se ocultan spans de 3 caracteres en el 15 % de las posiciones y el modelo los rellena. Los datos proceden de texto web y de chat del corpus YellowMIST, filtrado por licencia, con 7.14B caracteres unicos en este grupo linguistico; se entrenaron 8.0B caracteres en 122.070 pasos de 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. La model card no menciona RLHF ni DPO.

## Capacidades

- Relleno de caracteres enmascarados (pipeline fill-mask) sobre texto en 111 idiomas de Asia-Pacifico en escritura latina.
- Restauracion de marcas de tono y diacriticos en lenguas que las emplean (por ejemplo, vietnamita, maori, hawaiano, tongano).
- Restauracion de puntuacion y mayusculas como tarea de etiquetado por caracter.
- Segmentacion de palabras y deteccion de cambio de codigo (code-switching) entre lenguas del grupo.
- NER de pequena escala y otras tareas de etiquetado de secuencias tras ajuste fino.
- Manejo de texto sin tokenizador: cualquier grafia o marca de tono de su escritura es representable.
- Etiquetado de idioma explicito mediante el token inicial `lang:xxx_Xxxx`.
- No genera texto de forma libre; es un encoder para tareas de etiquetado y correccion.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo generativo).

## Casos de uso

- Autocorreccion y restauracion de tonos en teclados moviles: el modelo recibe texto sin diacriticos y devuelve la forma con marcas de tono restauradas; en las pruebas alcanza un 92,9 % de palabras correctas de media en 12 idiomas, lo que lo hace viable para correccion en tiempo real en dispositivo.
- Puntuacion y mayusculas automaticas en transcripciones de voz: al ser un encoder character-level de 15 M de parametros, puede ejecutarse en el propio dispositivo para insertar puntos, comas y mayusculas en texto ASR sin enviar datos a la nube.
- Segmentacion de palabras en lenguas sin separadores claros o con convenciones ortograficas inconsistentes: el etiquetado por caracter permite insertar limites de palabra en texto web ruidoso de idiomas como javanes, cebuano o ilocano.
- Deteccion de cambio de codigo en redes sociales: el modelo puede marcar que tramos de un mensaje estan en una lengua y cuales en otra, util para moderacion, analitica linguistica y sistemas de traduccion selectiva.
- Preprocesado para pipelines de NLP de bajo recurso: al no necesitar tokenizador, se puede usar como extractor de caracteres para alimentar clasificadores, NER o modelos mayores en idiomas con pocos recursos y ortografias variables.
- Normalizacion de texto para busqueda y recuperacion: restaurar diacriticos y puntuacion mejora la coincidencia en indices de busqueda sobre corpus de Asia-Pacifico con grafias inconsistentes.
- Etiquetado de idioma y control de calidad de corpus: la etiqueta inicial de idioma y el etiquetado por caracter permiten auditar y limpiar datasets multilingues de forma barata en CPU.

## Benchmarks y rendimiento

Resultados en documentos reservados (nunca vistos en entrenamiento), segun la model card:

| Metrica | Resultado |
|---|---|
| Caracteres enmascarados rellenados correctamente | 70,4 % |
| Restauracion de marcas (media de 12 idiomas) | 92,9 % de palabras correctas |
| Puntuacion F1 | 38,9 |
| Mayusculas F1 | 59,1 |

Comparacion de arquitectura en un piloto de 3 semillas sobre datos de Africa Occidental (mismo tamano, datos y pasos):

| Modelo (15M, 3 semillas) | Caracteres enmascarados | Restauracion de marcas | Puntuacion F1 | Mayusculas F1 |
|---|---|---|---|---|
| Dew hybrid (esta arquitectura) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

Resultados por idioma destacados (caracteres enmascarados / restauracion de marcas / puntuacion F1 / mayusculas F1): vie_Latn 75,2 / 81,0 / 26,0 / 64,1; ind_Latn 84,3 / – / 38,2 / 67,0; zsm_Latn 83,5 / – / 40,9 / 69,3; fil_Latn 79,6 / – / 38,8 / 72,7; ceb_Latn 83,7 / – / 45,9 / 69,2; sun_Latn 80,0 / 97,7 / 29,0 / 52,0; mri_Latn 79,2 / 97,5 / 42,4 / 62,7; haw_Latn 82,4 / 98,9 / 47,7 / 71,8; smo_Latn 79,2 / 99,6 / 32,6 / 68,4; rhg_Latn 98,3 / – / 24,5 / 63,0; pam_Latn 90,1 / – / 89,0 / 67,8; san_Latn 50,0 / 100,0 / 0,0 / 0,0.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 60 MB en fp32; aproximadamente 15 MB en int8 (esta ultima version no esta exportada aun).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4090 o incluso en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer y en dispositivos moviles: el tamano de 15 M de parametros y su naturaleza character-level lo hacen apto para despliegue en telefono y edge.
- Opciones de despliegue: transformers (libreria declarada), y por su formato safetensors es convertible a ONNX o a otros runtimes ligeros para movil; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-AP | 15,0 M | 512 caracteres | Encoder hibrido character-level, 111 idiomas Asia-Pacifico | Apache 2.0 | Hugging Face |
| Transformer encoder de referencia (mismo tamano, datos y pasos) | 15 M | no disponible | Encoder transformer clasico | no disponible | solo resultados del piloto |
| Otros encoders multilingues de proposito general | no disponible | no disponible | Tokenizador subword | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada; la unica comparacion publicada es contra el transformer encoder de referencia del piloto interno.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto libre, responder preguntas ni mantener conversaciones; solo etiqueta o corrige.
- La ventana de entrenamiento es de 512 caracteres; textos mas largos requieren troceado y pueden degradar la coherencia entre fragmentos.
- Cobertura desigual por idioma: el rendimiento cae en lenguas con pocos datos (por ejemplo, san_Latn con 50,0 % de caracteres enmascarados y 0,0 de F1 en puntuacion y mayusculas, o nan_Latn con 57,6 %). Varios idiomas no tienen resultados publicados.
- El ingles se limita a un cuarto del texto de entrenamiento, por lo que no es un modelo equilibrado para ingles frente a las lenguas del grupo.
- Riesgo de alucinacion en el sentido de relleno incorrecto de caracteres o diacriticos en contextos ambiguos; la tasa de acierto en caracteres enmascarados es del 70,4 %, no del 100 %.
- La version int8 (~15 MB) esta anunciada pero no exportada; el despliegue cuantizado requiere conversion propia.
- Sesgos conocidos: no se documentan en la model card; al entrenarse con texto web y de chat, puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del corpus YellowMIST para usos sensibles.
- Requiere ajuste fino para la mayoria de tareas practicas; los resultados de la model card son de sondas cortas, no de un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AP
- Model card (README): incluida en la pagina de Hugging Face
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
