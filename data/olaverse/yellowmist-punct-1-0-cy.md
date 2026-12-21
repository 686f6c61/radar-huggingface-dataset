# olaverse/YellowMIST-Punct-1.0-CY

## Resumen

YellowMIST-Punct-1.0-CY es un modelo de restauracion de puntuacion y truecasing (recuperacion de mayusculas y minusculas) desarrollado por olaverse. Se trata de un encoder a nivel de caracter de 15 millones de parametros, afinado sobre el modelo base `olaverse/YellowMIST-Encoder-15M-CY`, con dos cabezas de clasificacion de tokens: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que determina si el caracter debe ir en mayuscula.

El modelo esta especializado en el grupo de lenguas de escritura cirilica: cubre 42 idiomas, entre ellos ruso, ucraniano, bulgaro, kazajo, kirguis, serbio, macedonio, belaruso y numerosas lenguas minoritarias de Rusia y Asia Central. Su proposito es reinsertar la puntuacion y las mayusculas en texto que carece de ellas, como salidas de reconocimiento automatico del habla o mensajes rapidos de chat.

La relevancia actual del modelo radica en su enfoque de eficiencia: al operar a nivel de caracter y contar con solo 15M de parametros, puede ejecutarse en dispositivo (on-device) mediante ONNX Runtime en CPU, lo que lo hace adecuado para escenarios con recursos limitados y para lenguas de bajos recursos donde los modelos multilingues grandes no rinden bien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder a nivel de caracter (base: YellowMIST-Encoder-15M-CY) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.003.415 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con piezas de hasta 256 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 42 lenguas de escritura cirilica (rus, ukr, bul, kaz, kir, srp, mkd, bel, tgk, tat, etc.) |
| Licencia | Apache-2.0 |
| Formato de pesos | pytorch, onnx, safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre un encoder de caracteres de 15M de parametros (`olaverse/YellowMIST-Encoder-15M-CY`) y anade dos cabezas pequenas de prediccion: una para el signo de puntuacion posterior a cada caracter y otra para determinar si el caracter es mayuscula. Al leer caracteres en lugar de subpalabras, el modelo evita problemas de tokenizacion en lenguas con ortografias inusuales o marcas diacriticas ausentes.

El entrenamiento consistio en 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres procedentes del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua), con la puntuacion eliminada y el texto convertido a minusculas. Las lenguas se muestrearon en proporcion al tamano de su texto elevado a la potencia 0,3. El modelo aprende `;` y `:` como comas (excepto el signo de interrogacion griego), mientras que las comillas, los corchetes y los guiones se dejan intactos.

## Capacidades

- Restauracion de puntuacion: inserta el signo adecuado (punto, coma, interrogacion, exclamacion) tras cada caracter.
- Truecasing: recupera las mayusculas donde el sistema de escritura las utiliza.
- Puntuacion especifica por lengua: emplea marcas propias de cada idioma, como el danda (।) en hindi, ። y ፣ en amharico, o ، y ؟ en escritura arabe.
- Procesamiento a nivel de caracter: tolera ortografias inusuales y marcas diacriticas ausentes sin depender de un tokenizador.
- Multilingue: cubre 42 lenguas de escritura cirilica.
- Ejecucion en dispositivo (on-device): disenado para correr en CPU con ONNX Runtime.
- Integracion con libreria: disponible mediante la libreria `yellowmist` (Python, JavaScript y CLI).

## Casos de uso

- Postprocesado de salidas de ASR: las transcripciones de reconocimiento automatico del habla suelen carecer de puntuacion y mayusculas; el modelo las restaura antes de mostrar el texto al usuario o de almacenarlo. Su ejecucion en CPU y su tamano reducido permiten integrarlo en el propio dispositivo.
- Normalizacion de mensajes de chat: los mensajes rapidos suelen venir sin puntuacion; el modelo reinserta comas, puntos y mayusculas para mejorar la legibilidad en visores, correos o sistemas de ticketing.
- Preparacion de datos para entrenamiento: textos crudos de corpora web pueden normalizarse con puntuacion y mayusculas coherentes antes de alimentar otros modelos o pipelines de anotacion.
- Accesibilidad y lectura asistida: textos sin puntuacion son dificiles de leer para personas con dislexia o para sintetizadores de voz; el modelo mejora la segmentacion y la entonacion percibida.
- Indexacion y busqueda: la restauracion de puntuacion y mayusculas mejora la calidad de indices y de la recuperacion de informacion en corpus de lenguas cirilicas de bajos recursos.
- Aplicaciones en lenguas minoritarias: al cubrir 42 lenguas cirilicas, resulta util para proyectos de preservacion linguistica y para herramientas de escritura en lenguas como kazajo, kirguis, macedonio o belaruso, donde los modelos grandes multilingues tienen cobertura limitada.

## Benchmarks y rendimiento

El autor reporta resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minusculas y sin puntuacion; el modelo debe restaurar ambos. La F1 de puntuacion cuenta un signo como correcto solo si es el signo correcto en la posicion correcta.

- F1 media de puntuacion: **67,0 %**
- F1 media de mayusculas: **76,1 %**

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, aproximadamente 18 veces mas grande) sobre el mismo subconjunto (primeros 200 fragmentos por lengua):

| Lengua | Este modelo, puntuacion | XLM-R, puntuacion | Este modelo, mayusculas | XLM-R, mayusculas | Marcas comparadas |
|---|---|---|---|---|---|
| `bul_Cyrl` | **80,7 %** | 73,4 % | 72,7 % | 67,2 % | 705 |
| `kaz_Cyrl` | **85,0 %** | 74,1 % | 73,7 % | 69,3 % | 767 |
| `kir_Cyrl` | **74,0 %** | 67,1 % | 87,1 % | 80,3 % | 649 |
| `mkd_Cyrl` | **73,1 %** | 67,5 % | 70,1 % | 74,6 % | 426 |
| `rus_Cyrl` | **86,2 %** | 84,1 % | 89,7 % | 89,7 % | 435 |
| `srp_Cyrl` | **63,4 %** | 63,5 % | 82,3 % | 82,4 % | 655 |
| `ukr_Cyrl` | **81,5 %** | 81,1 % | 88,9 % | 85,1 % | 546 |

En el conjunto completo de prueba, algunos idiomas muestran rendimientos mas bajos, como `chu_Cyrl` (9,1 % de puntuacion) o `kjh_Cyrl` (8,4 % de mayusculas), lo que refleja la escasez de datos de esas lenguas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 15M de parametros, la huella en memoria es muy reducida (del orden de decenas de MB en punto flotante de 32 bits), aunque el dato exacto no esta disponible.
- GPU recomendadas: no requiere GPU; esta disenado para ejecutarse en CPU con ONNX Runtime. Cualquier GPU consumer (por ejemplo RTX 4090) puede ejecutarlo, pero no es necesario.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria `yellowmist` (Python, JavaScript, CLI), PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| YellowMIST-Punct-1.0-CY | 15M | no disponible (piezas de 256 caracteres) | Apache-2.0 | Caracter, cirilico, on-device |
| `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` | ~18x mayor (XLM-RoBERTa) | no disponible | no disponible | Subpalabras, multilingue general |
| YellowMIST-Punct-1.0 | no disponible | no disponible | Apache-2.0 | Repositorio unificado con carpetas por grupo de escritura |

El modelo destaca frente al XLM-RoBERTa en varias lenguas cirilicas pese a ser unas 18 veces mas pequeno, con F1 de puntuacion superior en bulgaro, kazajo, kirguis, macedonio, ruso y ucraniano, y resultados similares en serbio. La ventaja principal es la eficiencia y la capacidad de ejecucion en dispositivo.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo de clasificacion por caracter, el riesgo se manifiesta como insercion de puntuacion o mayusculas incorrectas, no como generacion de texto inventado.
- Limitaciones de contexto o idioma: el modelo esta limitado a lenguas de escritura cirilica (42 idiomas). El rendimiento es bajo en lenguas con pocos datos, como `chu_Cyrl` o `kjh_Cyrl`. Las piezas de entrenamiento son de hasta 256 caracteres.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y sin garantias.
- Caveats para produccion: `;` y `:` se aprenden como comas; las comillas, corchetes y guiones no se modifican. El repositorio ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `CY/`); las versiones nuevas de la libreria cargan desde el nuevo repositorio, aunque este sigue activo para versiones antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-CY
- Repositorio unificado: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta CY: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/CY
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-CY
- Modelo de comparacion: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
