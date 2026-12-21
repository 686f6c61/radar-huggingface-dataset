# olaverse/YellowMIST-Punct-1.0-AMR

## Resumen
YellowMIST-Punct-1.0-AMR es un modelo de restauración de puntuación y truecasing (recapitalización) para texto sin puntuación ni mayúsculas, desarrollado por olaverse. Está construido sobre un encoder a nivel de carácter de 15 millones de parámetros (YellowMIST-Encoder-15M-AMR) con dos cabezas de clasificación de tokens: una que predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que decide si el carácter debe ir en mayúscula.

El modelo está especializado en el grupo regional de las Américas con escritura latina, cubriendo 22 idiomas (entre ellos inglés, haitiano, papiamento, quechua, guaraní, náhuatl, klingon y toki pona). Al operar sobre caracteres, no depende de un tokenizador BPE y tolera ortografías irregulares o marcas diacríticas ausentes. Su tamaño reducido y su formato ONNX lo hacen apto para ejecución en CPU y dispositivos con recursos limitados.

Es relevante porque cubre lenguas de bajos recursos que los grandes modelos multilingües tienden a descuidar, y porque ofrece una alternativa ligera frente a modelos tipo XLM-RoBERTa mucho mayores para tareas de post-procesado de ASR y normalización de texto informal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de carácter (base: YellowMIST-Encoder-15M-AMR) con dos cabezas de token-classification |
| Parametros totales | 15.023.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por fragmento (hasta 255 caracteres de entrada más token de idioma) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en precisión completa |
| Idiomas soportados | 43 códigos de idioma listados (agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap); 22 idiomas latinos evaluados en este checkpoint AMR |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento
El modelo parte de YellowMIST-Encoder-15M-AMR, un encoder a nivel de carácter de 15 millones de parámetros, y añade dos cabezas de clasificación por posición: una para el signo de puntuación posterior a cada carácter y otra para decidir si el carácter es mayúscula. La entrada se procesa como secuencia de caracteres precedida por un token de idioma (`<|lang:xxx|>`), lo que permite que un único modelo sirva para múltiples lenguas sin tokenizador subword.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST, aproximadamente 20 millones de caracteres por idioma, con la puntuación eliminada y el texto en minúsculas. Los idiomas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la presencia de lenguas de bajos recursos. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, corchetes y guiones se dejan intactos.

## Capacidades
- Restauración de puntuación: inserta punto, coma, interrogación y exclamación en el lugar correcto tras cada carácter.
- Truecasing: decide qué caracteres deben ir en mayúscula.
- Soporte de signos específicos por lengua: danda (।) para hindi, ። y ፣ para amharés, ، y ؟ para escritura árabe, etc.
- Funcionamiento a nivel de carácter: tolera ortografías irregulares y marcas diacríticas ausentes sin romper la tokenización.
- Multilingüe: 22 idiomas latinoamericanos evaluados en este checkpoint, con soporte de idioma mediante token explícito.
- Inferencia en ONNX Runtime sobre CPU.
- No soporta tool calling, agentes, visión ni audio.

## Casos de uso
- Post-procesado de salida ASR: el modelo restaura puntuación y mayúsculas en transcripciones de voz en tiempo real o diferido, mejorando la legibilidad sin necesidad de GPU.
- Normalización de mensajes de chat: convierte texto informal en minúsculas y sin puntuación en texto presentable antes de mostrarlo o almacenarlo, con coste computacional mínimo.
- Subtitulado automático: añade puntuación a subtítulos generados por reconocimiento de voz para lenguas indígenas o minoritarias del continente americano.
- Preprocesado para pipelines de NLP: mejora la calidad de texto de entrada a modelos posteriores de traducción, resumen o clasificación.
- Digitalización de textos históricos o dialectales: restaura puntuación en corpus transcritos sin normalizar, incluyendo ortografías no estándar.
- Aplicaciones móviles o embebidas: al ser un modelo de 15M de parámetros en ONNX int8, puede ejecutarse en dispositivos sin GPU para corrección de texto en local.
- Accesibilidad: mejora la lectura de texto generado por sistemas de dictado para usuarios con discapacidad visual o cognitiva.

## Benchmarks y rendimiento
Resultados sobre documentos web retenidos del corpus YellowMIST (entrada en minúsculas y sin puntuación; F1 de puntuación y F1 de mayúsculas):

| Metrica | Valor |
|---|---|
| F1 medio de puntuación | 53,9 % |
| F1 medio de mayúsculas | 68,1 % |

Comparativa con XLM-RoBERTa (~18 veces mayor) en el subconjunto común de 200 fragmentos por idioma:

| Idioma | Este modelo, puntuación | XLM-R, puntuación | Este modelo, mayúsculas | XLM-R, mayúsculas | Marcas comparadas |
|---|---|---|---|---|---|
| eng_Latn | 75,7 % | 48,2 % | 92,3 % | 74,8 % | 798 |

Resultados por idioma (conjunto completo de test):

| Idioma | F1 puntuación | F1 mayúsculas | Marcas en test |
|---|---|---|---|
| gcf_Latn | 34,1 % | 48,0 % | 2136 |
| quy_Latn | 53,1 % | 43,0 % | 1833 |
| gug_Latn | 25,5 % | 54,2 % | 1818 |
| eng_Latn | 72,3 % | 92,2 % | 1663 |
| hat_Latn | 46,8 % | 65,2 % | 1440 |
| pap_Latn | 59,4 % | 82,1 % | 1316 |
| kal_Latn | 65,9 % | 82,4 % | 859 |
| tok_Latn | 80,9 % | 84,5 % | 760 |
| tlh_Latn | 47,8 % | 94,4 % | 617 |
| tzh_Latn | 37,5 % | 46,4 % | 416 |
| arn_Latn | 44,3 % | 69,3 % | 408 |
| quz_Latn | 43,8 % | 44,0 % | 252 |
| yua_Latn | 61,4 % | 73,7 % | 192 |
| lfn_Latn | 82,6 % | 80,9 % | 142 |
| nah_Latn | 34,9 % | 66,7 % | 95 |
| srn_Latn | 25,2 % | 42,9 % | 92 |
| ayr_Latn | 53,0 % | 53,9 % | 66 |
| qup_Latn | 45,9 % | 81,2 % | 64 |
| guc_Latn | 39,3 % | 67,6 % | 28 |
| avk_Latn | 91,9 % | 95,0 % | 18 |
| jbo_Latn | 87,5 % | no disponible | 17 |
| atj_Latn | 53,3 % | 63,2 % | 9 |

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en precisión completa (modelo de ~15M de parámetros); menos de 100 MB en ONNX int8.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (recomendado, CPU), librería `yellowmist` (Python, npm, CLI), PyTorch.
- Latencia y throughput: no disponible en la información proporcionada; al ser un modelo de 15M de parámetros en CPU con ONNX int8, se espera baja latencia por fragmento de 256 caracteres.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Puntuación (eng) | Mayúsculas (eng) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AMR | 15M | 256 caracteres | 75,7 % (subconjunto) | 92,3 % (subconjunto) | Apache 2.0 | Hugging Face, ONNX |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (18x mayor) | 512 tokens | 48,2 % (subconjunto) | 74,8 % (subconjunto) | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos específicos de restauración de puntuación para lenguas amerindias en la información proporcionada.

## Limitaciones y advertencias
- F1 medio de puntuación del 53,9 %: el rendimiento varía mucho por idioma (desde 25,2 % en srn_Latn hasta 91,9 % en avk_Latn), por lo que no es fiable en todos los idiomas cubiertos.
- Los signos `;` y `:` se aprenden como comas, lo que introduce errores sistemáticos en textos que los requieran.
- Las comillas, corchetes y guiones no se restauran.
- Ventana de 256 caracteres por fragmento: textos largos deben dividirse, lo que puede afectar a la coherencia en los límites.
- Riesgo de alucinación de puntuación en textos ambiguos o con estructuras atípicas.
- Repositorio movido: el modelo se trasladó a `olaverse/YellowMIST-Punct-1.0` (carpeta `AMR/`); este repo se mantiene solo para versiones antiguas de la librería `yellowmist`.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft.
- No apto para tareas generativas, razonamiento, código ni visión.

## Enlaces
- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AMR
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta AMR en el repo nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/AMR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AMR
- Modelo comparado: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
