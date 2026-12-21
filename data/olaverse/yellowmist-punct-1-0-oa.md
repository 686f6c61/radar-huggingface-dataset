# olaverse/YellowMIST-Punct-1.0-OA

## Resumen

YellowMIST-Punct-1.0-OA es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por Olaverse. Se trata de un modelo de etiquetado de tokens de nivel de carácter, de aproximadamente 15 millones de parámetros, construido sobre el encoder `olaverse/YellowMIST-Encoder-15M-OA` y afinado para insertar signos de puntuación y capitalización en texto que carece de ellos, como salidas de reconocimiento automático del habla o mensajes rápidos de chat.

Este checkpoint cubre un grupo regional concreto: griego, hebreo, georgiano, armenio y thaana, con 14 lenguas evaluadas. Su relevancia radica en su tamaño reducido (pensado para ejecución en dispositivo con ONNX Runtime sobre CPU) y en que opera a nivel de carácter, lo que evita problemas de tokenización con ortografías poco habituales o marcas ausentes. Usa los signos propios de cada escritura, como el danda, los signos etiópicos o los signos árabes.

El modelo se ha movido al repositorio `olaverse/YellowMIST-Punct-1.0`, carpeta `OA/`, con los mismos archivos; este repositorio se mantiene por compatibilidad con versiones antiguas de la librería `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificación de tokens |
| Parametros totales | 15.017.175 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 255 caracteres por pieza (el texto largo se corta en espacios en fragmentos de hasta 255 caracteres) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos en safetensors y ONNX |
| Idiomas soportados | aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd (14 lenguas evaluadas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `olaverse/YellowMIST-Encoder-15M-OA`, un encoder de caracteres de 15 millones de parámetros, al que se añaden dos cabezas pequeñas: una que predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que determina si el carácter es mayúscula. Al leer caracteres directamente, no depende de un tokenizador subword, lo que lo hace robusto ante grafías inusuales y marcas ausentes.

El entrenamiento consistió en 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres procedentes del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua), con la puntuación eliminada y el texto en minúsculas. Las lenguas se muestrean en proporción al tamaño de su texto elevado a la potencia 0,3. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, corchetes y guiones se dejan tal cual.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado tras cada carácter entre cinco clases (ninguno, punto, coma, interrogación, exclamación).
- Truecasing: restaura mayúsculas en las escrituras que las emplean.
- Uso de signos propios de cada escritura (danda, signos etiópicos, signos árabes, etc.).
- Procesamiento a nivel de carácter, sin tokenizador subword.
- Ejecución en dispositivo con ONNX Runtime sobre CPU.
- Soporte multilingüe limitado al grupo regional OA (griego, hebreo, georgiano, armenio, thaana y otras).
- No se ha documentado soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Postprocesado de salidas de ASR: el modelo toma transcripciones en minúsculas y sin puntuación y restaura puntos, comas, interrogaciones y mayúsculas, mejorando la legibilidad sin coste de GPU.
- Limpieza de mensajes de chat: normaliza mensajes rápidos escritos sin puntuación ni mayúsculas antes de almacenarlos o mostrarlos.
- Preprocesado de corpus para entrenamiento: restaura puntuación en textos históricos o de baja calidad (por ejemplo, griego antiguo `grc_Grek`) antes de usarlos en otros pipelines.
- Subtitulado automático: añade puntuación y mayúsculas a subtítulos generados por ASR para mejorar su lectura.
- Normalización de texto en aplicaciones móviles: al ejecutarse en CPU con ONNX int8, puede integrarse en apps de dispositivo sin depender de la nube.
- Indexación y búsqueda: la restauración de puntuación y mayúsculas mejora la segmentación en frases y la calidad de índices sobre texto sin formato.
- Procesamiento de lenguas de bajos recursos: cubre lenguas como `div_Thaa`, `aii_Syrc` o `tzm_Tfng` que rara vez tienen modelos dedicados.

## Benchmarks y rendimiento

Evaluación sobre documentos web reservados del corpus YellowMIST (texto en minúsculas y sin puntuación como entrada). La F1 de puntuación solo cuenta un signo como correcto si es el signo correcto en la posición correcta.

- F1 medio de puntuación: 53,2 %
- F1 medio de mayúsculas: 79,4 %

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces mayor), sobre el mismo subconjunto de 200 piezas por lengua:

| Lengua | Este modelo, puntuación | XLM-R, puntuación | Este modelo, mayúsculas | XLM-R, mayúsculas | Marcas comparadas |
|---|---|---|---|---|---|
| `ell_Grek` | 68,0 % | 61,2 % | 84,7 % | 81,8 % | 436 |

Resultados por lengua en el conjunto de test completo:

| Lengua | F1 puntuación | F1 mayúsculas | Marcas en test |
|---|---|---|---|
| `kat_Geor` | 66,2 % | – | 2339 |
| `hyw_Armn` | 57,1 % | 74,4 % | 1553 |
| `ydd_Hebr` | 55,0 % | – | 1304 |
| `grc_Grek` | 62,7 % | 89,5 % | 1167 |
| `hye_Armn` | 57,5 % | 68,7 % | 1119 |
| `ell_Grek` | 60,0 % | 73,6 % | 1045 |
| `heb_Hebr` | 63,1 % | – | 1043 |
| `div_Thaa` | 78,9 % | – | 813 |
| `xmf_Geor` | 29,6 % | – | 576 |
| `hbo_Hebr` | 13,6 % | – | 535 |
| `aii_Syrc` | 57,5 % | – | 80 |
| `syr_Syrc` | 64,8 % | – | 55 |
| `tzm_Tfng` | 50,0 % | – | 6 |
| `pnt_Grek` | 28,6 % | 90,9 % | 6 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en int8; el modelo completo ocupa unos 0,2 GB en el repositorio.
- GPU recomendadas: no requiere GPU; está diseñado para CPU con ONNX Runtime.
- Cabe en cualquier GPU de consumo e incluso en CPU de móvil.
- Opciones de despliegue: librería `yellowmist` (Python y npm), ONNX Runtime directo, PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación (ell_Grek) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-OA | 15M | 255 caracteres | 68,0 % (subconjunto) | Apache 2.0 | Hugging Face, ONNX |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~270M (18x mayor) | no disponible | 61,2 % (subconjunto) | no disponible | Hugging Face |

## Limitaciones y advertencias

- F1 de puntuación medio de 53,2 %, con resultados muy bajos en algunas lenguas (`hbo_Hebr` 13,6 %, `xmf_Geor` 29,6 %, `pnt_Grek` 28,6 %).
- `;` y `:` se aprenden como comas, salvo el signo de interrogación griego; las comillas, corchetes y guiones no se modifican.
- Contexto limitado a 255 caracteres por pieza; el texto largo debe cortarse en espacios.
- Solo cubre el grupo regional OA; no es un modelo multilingüe general.
- Riesgo de alucinación de puntuación en textos ambiguos o de dominio muy específico.
- Licencia Apache 2.0, permisiva para uso comercial.
- El repositorio está marcado como movido; las versiones nuevas de la librería cargan desde `olaverse/YellowMIST-Punct-1.0`.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-OA
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta OA: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/OA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-OA
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Modelo comparado: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
