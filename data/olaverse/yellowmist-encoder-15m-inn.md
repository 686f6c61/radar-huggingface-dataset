# olaverse/YellowMIST-Encoder-15M-INN

## Resumen

YellowMIST-Encoder-15M-INN es un encoder de caracteres de pequeno tamano (15,0 M de parametros) desarrollado por olaverse para tareas de texto en dispositivo (on-device). Forma parte de la familia YellowMIST, un conjunto de encoders diminutos especializados por script o region; esta variante cubre 24 lenguas de los scripts indicos del norte (devanagari, bengali, gujarati, gurmukhi, oriya, etc.). No es un modelo generativo: es un modelo de tipo masked language modeling (fill-mask) pensado para fine-tuning en tareas como deteccion de code-switching, segmentacion de palabras, autocorreccion, restauracion de marcas diacriticas, puntuacion, mayusculas y NER ligero.

La arquitectura es un hibrido "Dew" con 6 capas en patron GGAGGA: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida hacia delante y hacia atras) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. Tiene tamano oculto 320 y se entreno con contexto de 512 caracteres. Al operar sobre puntos de codigo Unicode normalizados en NFC, no necesita tokenizador y maneja cualquier ortografia o marca tonal del script.

Su relevancia actual reside en la eficiencia: 60 MB en fp32 (unos 15 MB en int8, aunque ese archivo no esta exportado todavia), lo que lo hace apto para movil y edge. Ademas, el autor publica una comparacion piloto de 3 semillas en datos de Africa Occidental donde el hibrido supera a un transformer encoder del mismo tamano en todas las pruebas. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder: 6 capas en patron GGAGGA (4 Gated DeltaNet bidireccional + 2 atencion), feed-forward SwiGLU denso, hidden size 320 |
| Parametros totales | 15.000.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento (ejecuta textos mas largos) |
| Tipos de cuantizacion | fp32 (60 MB); int8 mencionado (aprox. 15 MB) pero no exportado aun |
| Idiomas soportados | 24 lenguas indicas del norte: anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB); exportacion a ONNX disponible via la libreria yellowmist |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida denominada Dew, con 6 capas organizadas en el patron GGAGGA: cuatro capas de Gated DeltaNet (un mecanismo de memoria de tamano fijo que se lee en ambas direcciones, aportando el caracter bidireccional propio de BERT) y dos capas de atencion convencional, cada una seguida de un bloque SwiGLU denso. El tamano oculto es 320. La entrada son caracteres (puntos de codigo NFC), y el primer token de cada texto es una etiqueta de idioma con formato de etiqueta lang. El modelo produce un vector por caracter, sobre el que se puede anadir una cabeza ligera para clasificacion por caracter o por palabra.

El entrenamiento usa el objetivo de masked characters: se ocultan spans de 3 caracteres en el 15% de las posiciones y el modelo los rellena. Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 2.870 millones de caracteres unicos en este grupo. Se entreno sobre 8.000 millones de caracteres en 122.070 pasos de 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. El autor justifica el diseno con un piloto de 3 semillas sobre datos de Africa Occidental en el que el hibrido supera al transformer encoder del mismo tamano en caracteres enmascarados (65,89 frente a 64,43), restauracion de marcas (82,89 frente a 82,44), F1 de puntuacion (36,67 frente a 34,33) y F1 de mayusculas (59,07 frente a 57,07).

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, con un 75,0% de acierto en documentos no vistos.
- Restauracion de marcas diacriticas y tonales en lenguas que las emplean.
- Prediccion de puntuacion (F1 de 50,3 en sondas cortas de fine-tuning).
- Restauracion de mayusculas en palabras latinas mezcladas en el texto.
- Deteccion de code-switching (cambio de idioma entre palabras).
- Segmentacion de palabras (word boundaries).
- NER ligero y otras tareas de etiquetado por caracter o por palabra tras fine-tuning.
- Soporte multilingue para 24 lenguas indicas del norte, con etiqueta de idioma explicita al inicio del texto.
- No genera texto: es un encoder de etiquetado y correccion.

## Casos de uso

- Autocorreccion en teclados moviles: el modelo puede ejecutarse en el dispositivo (15 MB en int8) para corregir caracteres y restaurar marcas diacriticas en hindi, bengali o marathi sin enviar texto a la nube.
- Puntuacion automatica de transcripciones: tras un fine-tuning con `finetune_punct`, se insertan signos de puntuacion en texto ASR sin puntuar, util para subtitulos y actas.
- Segmentacion de palabras en lenguas sin espacios: para marathi, nepali o sánscrito, el modelo aprende limites de palabra a nivel de caracter y alimenta pipelines de indexacion o busqueda.
- Deteccion de code-switching: identificar que palabras de una frase estan en ingles dentro de un texto hindi o tamil, para normalizacion o analitica linguistica.
- Restauracion de marcas tonales y diacriticos: recuperar texto escrito sin marcas (por ejemplo, de entradas de usuario o SMS) antes de almacenarlo o analizarlo.
- NER ligero en dispositivo: etiquetar entidades nombradas en textos cortos de chat o formularios en lenguas indicas con un modelo de 15 M de parametros, apto para entornos con recursos limitados.
- Preprocesado en pipelines de NLP: servir como encoder base para tareas posteriores (clasificacion, etiquetado) en 24 lenguas indicas con un unico checkpoint.

## Benchmarks y rendimiento

Resultados en documentos reservados (nunca vistos en entrenamiento):

| Metrica | Valor |
|---|---|
| Caracteres enmascarados correctos | 75,0% |
| F1 de puntuacion (sonda corta) | 50,3 |

Resultados por lengua (caracteres enmascarados %, F1 puntuacion, F1 mayusculas):

| Lengua | Masked chars % | Puntuacion F1 | Mayusculas F1 | Caracteres unicos |
|---|---|---|---|---|
| hin_Deva | 82,4 | 50,4 | 70,8 | 303M |
| ben_Beng | 80,9 | 54,6 | 60,4 | 306M |
| mar_Deva | 78,8 | 71,0 | 85,7 | 296M |
| npi_Deva | 79,0 | 53,0 | 47,7 | 298M |
| guj_Gujr | 76,3 | 56,6 | 75,7 | 303M |
| pan_Guru | 76,9 | 52,3 | 75,0 | 297M |
| ory_Orya | 74,9 | 50,5 | 53,0 | 293M |
| asm_Beng | 82,3 | 56,1 | 44,7 | 299M |
| san_Deva | 74,1 | 45,8 | 83,3 | 186M |
| mai_Deva | 75,6 | 37,3 | 82,1 | 90M |
| new_Deva | 69,8 | 39,4 | 78,7 | 22M |
| bho_Deva | 74,3 | 63,9 | 68,7 | 59M |
| ori_Orya | 79,7 | 52,7 | 79,2 | 26M |
| hne_Deva | 64,3 | 40,7 | 31,6 | 17M |
| anp_Deva | 84,6 | 61,7 | 85,0 | 31M |
| gom_Deva | 61,1 | 58,3 | 25,0 | 8M |
| awa_Deva | 82,3 | 75,3 | 86,2 | 23M |
| doi_Deva | 53,4 | 36,4 | 0,0 | 2M |

Comparacion piloto de arquitectura (3 semillas, datos de Africa Occidental, mismo tamano y pasos):

| Modelo (15M) | Masked chars | Restauracion de marcas | Puntuacion F1 | Mayusculas F1 |
|---|---|---|---|---|
| Dew hybrid (esta arquitectura) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (60 MB de pesos mas activaciones); unos 15 MB en int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en movil o edge tras cuantizacion int8.
- Opciones de despliegue: libreria `yellowmist` (recomendada, con exportacion a ONNX), `transformers` con `AutoModelForMaskedLM` y el paquete `dew-lm[hf]` para registrar la arquitectura Dew; el modelo es compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-INN | 15,0M | 512 caracteres | Encoder de caracteres hibrido, 24 lenguas indicas | Apache 2.0 | Hugging Face |
| Transformer encoder 15M (piloto del autor) | 15M | no disponible | Encoder transformer de caracteres | no disponible | no disponible |
| Otros encoders multilingues de caracteres | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks frente a alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo etiqueta, corrige o rellena; no produce texto libre.
- Contexto de entrenamiento de 512 caracteres; aunque ejecuta textos mas largos, el rendimiento fuera de esa ventana no esta validado.
- Idiomas con menos de 1 millon de caracteres (mni_Beng, brx_Deva, mag_Deva, snd_Deva, bpy_Beng, thl_Deva) no tienen sondas fiables y su rendimiento es incierto.
- El rendimiento es muy desigual entre lenguas: doi_Deva obtiene 53,4% en caracteres enmascarados y 0,0 en mayusculas; gom_Deva baja a 61,1%.
- La columna de mayusculas solo refleja palabras latinas mezcladas, ya que los scripts indicos no distinguen mayusculas y minusculas.
- La restauracion de marcas solo se evalua en lenguas con diacriticos o marcas tonales; en el resto aparece como no disponible.
- Riesgo de alucinacion en el relleno de caracteres: el modelo puede insertar caracteres plausibles pero incorrectos en spans enmascarados.
- Es un modelo base para fine-tuning; su uso directo en produccion sin ajuste dara resultados limitados.
- La cuantizacion int8 esta mencionada pero el archivo no esta exportado todavia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INN
- Documentacion de la libreria yellowmist: https://olaverse-labs.github.io/yellowmist/
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Repositorio yellowmist: https://github.com/Olaverse-Labs/yellowmist
