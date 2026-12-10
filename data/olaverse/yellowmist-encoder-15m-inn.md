# olaverse/YellowMIST-Encoder-15M-INN

## Resumen

YellowMIST-Encoder-15M-INN es un codificador de texto de caracteres de tamano muy reducido (15,0 millones de parametros) desarrollado por Olaverse Labs. Forma parte de la familia YellowMIST, un conjunto de encoders diminutos pensados para ajuste fino (fine-tuning) en tareas de procesamiento de texto que deben ejecutarse en dispositivo (on-device). Este modelo concreto cubre 24 lenguas de escrituras indicas del norte (devanagari, bengali, gujarati, gurmukhi, oriya y otras), lo que lo convierte en una pieza poco habitual por su cobertura linguistica frente a su tamano.

El modelo no genera texto: lee caracteres (puntos de codigo NFC) y los etiqueta o corrige, al estilo de BERT. Su objetivo es servir de base para tareas como deteccion de cambio de codigo (code-switching), segmentacion de palabras, autocorreccion, restauracion de marcas de tono, puntuacion y mayusculas, o reconocimiento de entidades nombradas de alcance limitado. Al operar a nivel de caracter y no necesitar tokenizador, maneja cualquier grafia o marca diacritica de su escritura.

La relevancia actual reside en su arquitectura hibrida: combina capas bidireccionales de Gated DeltaNet (memoria de tamano fijo leida en ambos sentidos) con capas de atencion, todo sobre el framework Dew. Con 60 MB en fp32 (unos 15 MB en int8, aun no exportado), esta disenado para desplegarse en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas `GGAGGA` (4 bidireccionales Gated DeltaNet + 2 de atencion), feed-forward SwiGLU denso, hidden size 320 |
| Parametros totales | 15.000.528 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona con texto mas largo |
| Tipos de cuantizacion | fp32 (60 MB); int8 (~15 MB) mencionado pero no exportado aun |
| Idiomas soportados | 24 lenguas indo-arias del norte: anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); exportacion a ONNX prevista via la libreria `yellowmist` |

## Arquitectura y entrenamiento

El modelo emplea el preset `dew-1-enc-hybrid` del framework Dew. La pila tiene 6 capas en el patron `GGAGGA`: cuatro capas Gated DeltaNet bidireccionales y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024), y el entrenamiento usa los kernels de `flash-linear-attention` sobre GPU. El primer token de cada texto es una etiqueta de idioma con formato `<|lang:xxx_Xxxx|>`.

El objetivo de entrenamiento es enmascaramiento de caracteres: se ocultan tramos de 3 caracteres en el 15 % de las posiciones y el modelo los rellena. Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 2.870 millones de caracteres unicos en este grupo linguistico. Se entrenaron 8.000 millones de caracteres en 122.070 pasos de 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de Africa Occidental, esta arquitectura supero a un encoder transformer del mismo tamano en todas las pruebas (caracteres enmascarados 65,89 frente a 64,43; restauracion de marcas 82,89 frente a 82,44; F1 de puntuacion 36,67 frente a 34,33; F1 de mayusculas 59,07 frente a 57,07).

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter, sin tokenizador.
- Deteccion de cambio de codigo (code-switching) entre lenguas del grupo.
- Segmentacion de palabras y limites de palabra.
- Autocorreccion y restauracion de marcas diacriticas o de tono (en lenguas que las usan).
- Restauracion de puntuacion y de mayusculas (esta ultima solo aplica a palabras latinas incrustadas, ya que estas escrituras no distinguen caja).
- Reconocimiento de entidades nombradas de alcance limitado (small NER).
- Etiquetado de idioma por palabra y por texto (token de idioma inicial).
- Lectura bidireccional del texto, al estilo BERT.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Puntuacion automatica de transcripciones: se ajusta el encoder para insertar signos de puntuacion en texto sin puntuar (subtitulos, ASR) en hindi, bengali o marathi; su ventana de 512 caracteres cubre frases y parrafos cortos y el modelo cabe en dispositivo.
- Restauracion de marcas diacriticas: para lenguas con marcas de tono o diacriticos, se hace fine-tuning para reponerlas en texto escrito sin ellas, con tasas de restauracion del 82,89 % en el piloto.
- Segmentacion de palabras en escrituras sin espacios consistentes: util para preprocesar texto indio antes de indexacion o busqueda.
- Deteccion de cambio de codigo: identificar en que lengua esta cada palabra en textos mixtos (por ejemplo, hindi-ingles) para enrutado o analitica linguistica.
- Correccion ortografica ligera en teclados moviles: al ser de 15 MB en int8, puede ejecutarse en el propio dispositivo para autocorreccion sin enviar texto a la nube.
- Normalizacion de mayusculas y puntuacion en pipelines de datos: limpiar corpus web multilingues antes de alimentar modelos mayores.
- Etiquetado de idioma en corpus multilingues: usar el token de idioma inicial para clasificar documentos por lengua dentro del grupo indico del norte.

## Benchmarks y rendimiento

Resultados en documentos retenidos (no vistos en entrenamiento). Media del grupo: 75,0 % de caracteres enmascarados rellenados correctamente; F1 de puntuacion 50,3 en sondas de ajuste fino.

| Lengua | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| hin_Deva | 82,4 | – | 50,4 | 70,8 | 303M |
| ben_Beng | 80,9 | – | 54,6 | 60,4 | 306M |
| mar_Deva | 78,8 | – | 71,0 | 85,7 | 296M |
| npi_Deva | 79,0 | – | 53,0 | 47,7 | 298M |
| guj_Gujr | 76,3 | – | 56,6 | 75,7 | 303M |
| pan_Guru | 76,9 | – | 52,3 | 75,0 | 297M |
| ory_Orya | 74,9 | – | 50,5 | 53,0 | 293M |
| asm_Beng | 82,3 | – | 56,1 | 44,7 | 299M |
| san_Deva | 74,1 | – | 45,8 | 83,3 | 186M |
| mai_Deva | 75,6 | – | 37,3 | 82,1 | 90M |
| new_Deva | 69,8 | – | 39,4 | 78,7 | 22M |
| bho_Deva | 74,3 | – | 63,9 | 68,7 | 59M |
| ori_Orya | 79,7 | – | 52,7 | 79,2 | 26M |
| hne_Deva | 64,3 | – | 40,7 | 31,6 | 17M |
| anp_Deva | 84,6 | – | 61,7 | 85,0 | 31M |
| gom_Deva | 61,1 | – | 58,3 | 25,0 | 8M |
| awa_Deva | 82,3 | – | 75,3 | 86,2 | 23M |
| doi_Deva | 53,4 | – | 36,4 | 0,0 | 2M |
| mni_Beng, brx_Deva, mag_Deva, snd_Deva, bpy_Beng, thl_Deva | – | – | – | – | <10M |

Un guion indica que no hubo sonda o que la lengua tiene menos de 1 millon de caracteres y su conjunto de prueba es demasiado pequeno para una puntuacion estable.

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 60 MB en fp32; unos 15 MB si se cuantiza a int8 (archivo aun no exportado).
- GPU: cualquier GPU moderna sirve; no requiere A100 ni H100. Cabe en GPU de consumo muy basicas e incluso en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650, integradas) y en dispositivos moviles.
- Despliegue: transformers (con el paquete `dew` que registra la arquitectura), libreria `yellowmist` para ajuste fino y exportacion a ONNX, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera ejecucion en milisegundos en CPU y dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| YellowMIST-Encoder-15M-INN | 15,0M | 512 caracteres | Encoder hibrido caracter, 24 lenguas indicas | apache-2.0 |
| Encoder transformer de 15M (piloto del autor) | ~15M | no disponible | Encoder transformer clasico, mismos datos | no disponible |
| Otros encoders de la familia YellowMIST (por escritura/region) | ~15M | 512 caracteres | Misma arquitectura, distinta cobertura linguistica | apache-2.0 |

No se dispone de comparativas publicas con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base para ajuste fino; sin fine-tuning no resuelve tareas completas de produccion.
- No genera texto: solo etiqueta o corrige; no sirve para generacion, chat ni agentes.
- Ventana de 512 caracteres en entrenamiento; textos mas largos requieren troceado y pueden degradar la coherencia.
- Cobertura desigual: varias lenguas (mni, brx, mag, snd, bpy, thl) tienen menos de 1 millon de caracteres y no tienen sondas fiables; doi muestra F1 de mayusculas 0,0.
- La columna de mayusculas solo refleja palabras latinas incrustadas, ya que estas escrituras no distinguen caja.
- Riesgo de alucinacion en el relleno de caracteres: el modelo puede insertar caracteres plausibles pero incorrectos.
- Sesgos derivados del corpus web y de chat, con posible sobrerrepresentacion de las lenguas mayoritarias (hindi, bengali) frente a las minoritarias.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar el filtrado de licencias del corpus de entrenamiento para usos sensibles.
- La cuantizacion int8 esta anunciada pero no exportada; el despliegue en dispositivo requiere ese paso previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INN
- Framework Dew: https://github.com/Olaverse-Labs/dew
- Libreria yellowmist (documentacion): https://olaverse-labs.github.io/yellowmist/
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
