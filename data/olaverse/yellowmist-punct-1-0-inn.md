# olaverse/YellowMIST-Punct-1.0-INN

## Resumen

YellowMIST-Punct-1.0-INN es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse. Su tarea es insertar los signos de puntuacion y las mayusculas en texto que carece de ellos, como la salida de un sistema de reconocimiento automatico del habla (ASR) o mensajes de chat escritos de forma rapida. El modelo emplea los signos propios de cada escritura: danda (।) para hindi, ። y ፣ para amharico, o los signos de escritura arabe, entre otros.

Se trata de un modelo muy pequeno de 15.002.775 parametros, derivado por fine-tuning de `olaverse/YellowMIST-Encoder-15M-INN`, un codificador de caracteres de 15 millones de parametros. Es un modelo especializado por script o region; esta version cubre las escrituras indicas del norte, con 18 idiomas evaluados (hindi, marati, guyarati, bengali, punyabi, oriya, asamés, nepalí, sánscrito, bhoshpuri, maithili, avadhi, entre otros). Al operar a nivel de caracter, no depende de un tokenizador y tolera grafias inusuales o signos diacriticos ausentes.

Su relevancia radica en que ofrece una alternativa de ejecucion en dispositivo (on-device) en CPU mediante ONNX Runtime, con un tamano de repositorio de 0,4 GB y licencia Apache 2.0, superando en F1 de puntuacion a un XLM-RoBERTa unas 18 veces mayor en las lenguas comparadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de caracteres (encoder) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.002.775 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por fragmento en entrenamiento; uso recomendado de hasta 255 caracteres |
| Tipos de cuantizacion | ONNX int8 (fichero `model.int8.onnx`); no se detallan otras cuantizaciones |
| Idiomas soportados | 18 idiomas evaluados en escrituras indicas del norte: anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `olaverse/YellowMIST-Encoder-15M-INN`, un codificador de caracteres de 15 millones de parametros, al que se anaden dos cabezas pequenas: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que determina si el caracter es mayuscula. Al leer caracteres directamente, evita problemas de tokenizacion con grafias irregulares o marcas tonales ausentes.

El entrenamiento consistio en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres procedentes del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuacion eliminada y el texto pasado a minusculas como entrada. Los idiomas se muestrean en proporcion al tamano de su texto elevado a la potencia 0,3. Como detalle de diseno, `;` y `:` se aprenden como comas (salvo el signo de interrogacion griego), y las comillas, parentesis y guiones se dejan intactos. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Restauracion de puntuacion: inserta punto, coma, interrogacion y exclamacion tras cada caracter, usando los signos propios de cada escritura (danda, signos etiopes, signos arabes, etc.).
- Truecasing: restaura las mayusculas donde la escritura las contempla.
- Procesamiento a nivel de caracter: robusto frente a grafias inusuales y marcas tonales ausentes.
- Multilingue: 18 idiomas de escrituras indicas del norte, con modelos especializados por script o region.
- Ejecucion en dispositivo: inferencia en CPU con ONNX Runtime, pensada para entornos sin GPU.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Postprocesado de ASR: la salida de un sistema de reconocimiento del habla suele carecer de puntuacion y mayusculas; el modelo restaura ambos antes de mostrar el texto al usuario, mejorando la legibilidad con un coste de inferencia minimo en CPU.
- Normalizacion de mensajes de chat: mensajes rapidos sin puntuacion ni mayusculas pueden pasar por el modelo para producir texto legible antes de almacenarse o reenviarse.
- Subtitulado y transcripcion: al generar subtitulos a partir de audio, el modelo anade los signos propios de la escritura (por ejemplo, danda en hindi) para cumplir convenciones tipograficas locales.
- Limpieza de corpus para entrenamiento: textos de web o redes sociales sin puntuacion pueden normalizarse antes de usarse como datos de entrenamiento de otros modelos.
- Indexacion y busqueda de texto: la restauracion de mayusculas y puntuacion mejora la segmentacion en frases y la calidad de indices invertidos en buscadores multilingues.
- Accesibilidad y lectura en pantalla: un texto sin puntuacion resulta dificil de leer para sintetizadores de voz; el modelo permite generar pausas y entonacion adecuadas antes de la locucion.
- Despliegue en dispositivos sin GPU: gracias a su tamano de 15 millones de parametros y al formato ONNX int8, puede ejecutarse en moviles o navegadores mediante CPU, sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

Los resultados se evaluaron sobre documentos web reservados del corpus YellowMIST, nunca vistos en entrenamiento. La entrada es el texto en minusculas y sin puntuacion, y el modelo debe restaurar ambos. El F1 de puntuacion solo cuenta un signo como correcto si es el signo adecuado en la posicion adecuada.

- F1 medio de puntuacion: 68,7 %.
- F1 medio de mayusculas (escrituras sin mayusculas): no disponible.

Comparativa frente a `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces mayor) sobre el mismo subconjunto (primeros 200 fragmentos por idioma):

| Idioma | Este modelo, puntuacion | XLM-R, puntuacion | Este modelo, mayusculas | XLM-R, mayusculas | Marcas comparadas |
|---|---|---|---|---|---|
| `ben_Beng` | 76,0 % | 63,7 % | – | – | 576 |
| `guj_Gujr` | 70,1 % | 52,1 % | – | – | 535 |
| `hin_Deva` | 74,4 % | 68,9 % | – | – | 631 |
| `mar_Deva` | 79,2 % | 69,2 % | – | – | 499 |
| `ory_Orya` | 64,2 % | 31,4 % | – | – | 486 |
| `pan_Guru` | 74,5 % | 51,3 % | – | – | 691 |

Resultados por idioma en el conjunto de test completo:

| Idioma | F1 puntuacion | F1 mayusculas | Marcas en test |
|---|---|---|---|
| `san_Deva` | 28,2 % | – | 2187 |
| `hne_Deva` | 52,4 % | – | 1671 |
| `mai_Deva` | 63,1 % | – | 1663 |
| `pan_Guru` | 78,5 % | – | 1661 |
| `bho_Deva` | 65,5 % | – | 1594 |
| `hin_Deva` | 75,0 % | – | 1508 |
| `npi_Deva` | 72,4 % | – | 1318 |
| `ori_Orya` | 50,8 % | – | 1287 |
| `ory_Orya` | 59,3 % | – | 1265 |
| `guj_Gujr` | 69,0 % | – | 1191 |
| `mar_Deva` | 80,2 % | – | 1180 |
| `awa_Deva` | 82,3 % | – | 1121 |
| `asm_Beng` | 69,5 % | – | 1109 |
| `anp_Deva` | 81,4 % | – | 1097 |
| `ben_Beng` | 78,7 % | – | 1069 |
| `new_Deva` | 77,0 % | – | 526 |
| `gom_Deva` | 60,6 % | – | 133 |
| `doi_Deva` | 92,3 % | – | 12 |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en GPU; con 15 millones de parametros, el modelo en int8 ocupa del orden de decenas de MB, por lo que cabe en memoria de CPU y en GPU de gama baja.
- GPU recomendadas: no requiere GPU; la ejecucion prevista es en CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo, aunque no es su escenario principal.
- Opciones de despliegue: libreria `yellowmist` (Python y JavaScript), ONNX Runtime (con `model.int8.onnx`), PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion (media comparada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-INN | 15,0 M | 256 caracteres | 68,7 % F1 medio (18 idiomas) | Apache 2.0 | Hugging Face, libreria yellowmist |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~270 M (unas 18 veces mayor) | no disponible | Inferior en los 6 idiomas comparados (31,4 %–69,2 %) | no disponible en la informacion | Hugging Face |
| Olaverse YellowMIST-Punct-1.0 (repositorio nuevo) | 15,0 M (mismos ficheros) | 256 caracteres | Igual | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el rendimiento es muy desigual entre idiomas (desde 28,2 % en `san_Deva` hasta 92,3 % en `doi_Deva`).
- Riesgo de alucinacion: el modelo puede insertar signos incorrectos o en posiciones erroneas; el F1 medio de 68,7 % implica un margen de error considerable.
- Limitaciones de contexto: la ventana es de 255–256 caracteres por fragmento, por lo que textos largos deben trocearse.
- Limitaciones de idioma: solo cubre 18 idiomas de escrituras indicas del norte; no esta pensado para otros idiomas ni escrituras.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso.
- Caveat de produccion: `;` y `:` se aprenden como comas, y comillas, parentesis y guiones no se modifican; el modelo no restaura mayusculas en escrituras sin distincion de caja.
- Repositorio movido: el modelo se ha trasladado a `olaverse/YellowMIST-Punct-1.0` (carpeta `INN/`); este repositorio se mantiene solo para versiones antiguas de la libreria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-INN
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta INN del repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/INN
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INN
- Modelo comparado: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
