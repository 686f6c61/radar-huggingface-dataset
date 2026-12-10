# olaverse/YellowMIST-Punct-1.0-SEA

## Resumen

YellowMIST-Punct-1.0-SEA es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) para lenguas del sudeste asiático y el Himalaya. Lo desarrolla olaverse y se distribuye bajo licencia Apache 2.0. El modelo recibe texto sin puntuación ni mayúsculas —típico de transcripciones de voz a texto o de mensajes rápidos de chat— y devuelve el texto con los signos de puntuación propios de cada escritura y con las mayúsculas restituidas donde el sistema de escritura las contempla.

Técnicamente es un modelo minúsculo: 14.984.535 parámetros totales, construido sobre el encoder carácter a carácter YellowMIST-Encoder-15M-SEA, al que se añaden dos cabezas de clasificación de tokens. Una predice el signo de puntuación que sigue a cada carácter (ninguno, punto, coma, interrogación, exclamación) y la otra decide si el carácter va en mayúscula. Al operar a nivel de carácter, es robusto frente a ortografías irregulares y diacríticos ausentes que romperían un tokenizador convencional.

Su relevancia actual radica en dos factores. Primero, cubre siete lenguas (tailandés, laosiano, jemer, birmano y tibetano, entre otras) que, según el autor, no están cubiertas por los grandes modelos multilingües de puntuación con los que se comparó. Segundo, está diseñado para ejecución en dispositivo (on-device) con ONNX Runtime sobre CPU, lo que lo hace apto para entornos con recursos muy limitados. El repositorio original ha sido trasladado a `olaverse/YellowMIST-Punct-1.0`, carpeta `SEA/`, con los mismos ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder carácter a carácter (YellowMIST-Encoder-15M-SEA) con dos cabezas de token classification |
| Parámetros totales | 14.984.535 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza (255 caracteres de texto más token de idioma) |
| Tipos de cuantización | int8 (ONNX, `model.int8.onnx`); pesos PyTorch y safetensors en precisión original |
| Idiomas soportados | blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha (siete probados: bod_Tibt, mya_Mymr, lao_Laoo, dzo_Tibt, khm_Khmr, tha_Thai, shn_Mymr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo parte del encoder YellowMIST-Encoder-15M-SEA, un encoder de caracteres de unos 15 millones de parámetros. Sobre él se montan dos cabezas pequeñas: una de clasificación del signo de puntuación posterior a cada carácter (cinco clases: ninguno, punto, coma, interrogación, exclamación) y otra binaria que indica si el carácter es mayúscula. La entrada se procesa a nivel de carácter, con un token especial de idioma al inicio de la secuencia, lo que permite servir varias lenguas con un único conjunto de pesos.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua). La entrada se construye eliminando la puntuación y pasando el texto a minúsculas, de modo que el modelo aprende a reconstruir ambas. Las lenguas se muestrean en proporción al tamaño de su texto elevado a la potencia 0,3, lo que compensa el desequilibrio entre lenguas con muchos y pocos datos. Como detalle de diseño, los caracteres `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, paréntesis y guiones se dejan intactos.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado tras cada carácter, usando los signos propios de cada escritura (por ejemplo, el danda en hindi, ። y ፣ en amárico, ، y ؟ en escritura árabe, y los equivalentes en las lenguas cubiertas).
- Truecasing: restituye mayúsculas donde el sistema de escritura las contempla; en las escrituras sin caja (tibetano, birmano, jemer, tailandés, laosiano) esta cabeza no aplica y el F1 de mayúsculas se reporta como no disponible.
- Robustez a nivel de carácter: tolera ortografías inusuales y diacríticos ausentes sin depender de un tokenizador.
- Multilingüe dentro del grupo: un solo modelo sirve las diez lenguas declaradas, con token de idioma explícito.
- Ejecución en dispositivo: inferencia con ONNX Runtime sobre CPU, sin GPU.
- Integración con librería: disponible vía `yellowmist` en Python, JavaScript y CLI.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de etiquetado de tokens, no generativo.

## Casos de uso

- Post-procesado de transcripciones de voz a texto: tras un ASR que devuelve texto sin puntuar ni capitalizar, el modelo inserta puntos, comas e interrogaciones en tailandés, birmano o jemer, mejorando la legibilidad sin coste de GPU.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación, el modelo restituye los signos antes de mostrar o almacenar el texto, con latencia mínima por su tamaño de 15M de parámetros.
- Preprocesado para pipelines de NLP: antes de alimentar un modelo mayor (traducción, resumen), se restaura la puntuación para que el tokenizador del modelo grande reciba texto bien segmentado.
- Subtitulado y accesibilidad: generación de subtítulos legibles a partir de transcripciones crudas en lenguas del sudeste asiático, ejecutándose en el propio dispositivo del usuario.
- Digitalización de archivos: reconstrucción de puntuación en textos históricos o digitalizados que perdieron signos durante el OCR, con la ventaja de operar a nivel de carácter frente a errores de reconocimiento.
- Aplicaciones móviles offline: al ejecutarse con ONNX Runtime en CPU y ocupar unos 0,4 GB de repositorio (con variante int8), puede integrarse en apps sin conexión para lenguas de la región.
- Etiquetado asistido de corpus: preanotación de puntuación y mayúsculas para acelerar la creación de corpus anotados en lenguas con pocos recursos.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. El F1 de puntuación cuenta un signo como correcto solo si es el signo correcto en la posición correcta.

| Lengua | F1 puntuación | F1 mayúsculas | Signos en test |
|---|---|---|---|
| bod_Tibt | 92,4% | – | 1593 |
| mya_Mymr | 77,2% | – | 1219 |
| lao_Laoo | 71,7% | – | 1218 |
| dzo_Tibt | 93,4% | – | 1001 |
| khm_Khmr | 55,7% | – | 988 |
| tha_Thai | 87,7% | – | 390 |
| shn_Mymr | 76,2% | – | 51 |

Media de F1 de puntuación: 79,2%. El autor indica que ninguna lengua de este grupo está cubierta por los grandes modelos multilingües de puntuación con los que se comparó, por lo que no se ofrecen cifras comparativas directas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo corre en CPU. Con 15M de parámetros, la variante int8 ocupa del orden de decenas de megabytes en memoria.
- GPU recomendadas: no aplica; el diseño es on-device sobre CPU.
- ¿Cabe en GPU de consumo? Sí, con holgura, pero no es el escenario previsto.
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), librería `yellowmist` (Python, JavaScript, CLI), exportación a ONNX desde PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la ejecución en CPU se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. El autor afirma que los grandes modelos multilingües de puntuación evaluados no cubren ninguna de las lenguas de este grupo. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Lenguas del grupo SEA | Licencia |
|---|---|---|---|---|
| YellowMIST-Punct-1.0-SEA | 14,98M | 256 caracteres | Sí (7 probadas) | Apache 2.0 |
| Grandes modelos multilingües de puntuación | no disponible | no disponible | No cubiertas según el autor | no disponible |

## Limitaciones y advertencias

- Cobertura de lenguas desigual: el F1 varía entre el 93,4% del tibetano dzongkha y el 55,7% del jemer, lo que refleja un rendimiento claramente inferior en esta última.
- Contexto corto: 256 caracteres por pieza; los textos largos deben cortarse por espacios en fragmentos de hasta 255 caracteres, lo que puede introducir errores en las fronteras.
- Sin mayúsculas en escrituras sin caja: el F1 de mayúsculas no aplica en tibetano, birmano, jemer, tailandés y laosiano.
- Simplificación de signos: `;` y `:` se aprenden como comas; comillas, paréntesis y guiones se dejan intactos, lo que limita la restauración de estructuras complejas.
- Riesgo de inserción errónea: al ser un clasificador por carácter, puede colocar signos en posiciones incorrectas, especialmente en jemer y en textos con pocos signos en el conjunto de test (shn_Mymr con solo 51).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST si se redistribuyen datos derivados.
- Repositorio trasladado: el repo original queda por compatibilidad con versiones antiguas de la librería; las nuevas versiones cargan desde `olaverse/YellowMIST-Punct-1.0`.
- Sin datos de sesgos: la model card no documenta sesgos conocidos ni evaluación de alucinación (no aplica en sentido generativo, pero sí posibles errores de etiquetado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-SEA
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0 (carpeta `SEA/`)
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-SEA
- Documentación: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-pla
