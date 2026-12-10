# olaverse/YellowMIST-Encoder-15M-OA

## Resumen

YellowMIST-Encoder-15M-OA es un encoder de caracteres de 15 millones de parámetros desarrollado por Olaverse Labs, diseñado específicamente para ajuste fino en tareas de procesamiento de texto a nivel de carácter sobre dispositivos locales. Cubre un grupo de 17 lenguas escritas en alfabetos griego, hebreo, georgiano, armenio y thaana, incluyendo variedades históricas como el griego antiguo (`grc_Grek`), el hebreo bíblico (`hbo_Hebr`) o el siríaco (`syr_Syrc`), además de lenguas minoritarias como el tamazight en tifinagh (`tzm_Tfng`) o el nko (`nqo_Nkoo`).

El modelo emplea una arquitectura híbrida propia llamada Dew (preset `dew-1-enc-hybrid`), que combina capas bidireccionales de Gated DeltaNet con capas de atención convencional, con un tamaño oculto de 320 y 6 capas. Funciona a nivel de puntos de código Unicode normalizados en NFC, por lo que no requiere tokenizador y tolera cualquier variante ortográfica o marcas diacríticas dentro de su script.

Su relevancia radica en su tamaño extremadamente reducido (60 MB en fp32, unos 15 MB en int8) y su orientación a tareas de etiquetado y corrección: detección de cambio de código, segmentación de palabras, autocorrección, restauración de tonos y diacríticos, puntuación, mayúsculas y NER ligero. Es un modelo base para ajuste fino, no un modelo generativo, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas (4 bidireccionales Gated DeltaNet + 2 de atención), FFN SwiGLU densa, hidden size 320 |
| Parametros totales | 15.014.928 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; admite textos más largos en inferencia |
| Tipos de cuantizacion | int8 mencionado en la model card (archivo no exportado aún); fp32 disponible |
| Idiomas soportados | 17: aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportación ONNX disponible vía la librería `yellowmist` |

## Arquitectura y entrenamiento

La arquitectura Dew en su preset `dew-1-enc-hybrid` sigue el patrón `GGAGGA`: cuatro capas bidireccionales de Gated DeltaNet (memoria de tamaño fijo leída en ambas direcciones) intercaladas con dos capas de atención, cada una seguida de un bloque feed-forward SwiGLU denso. El hidden size es 320 y el modelo procesa caracteres (puntos de código NFC) en lugar de tokens subpalabra, con una etiqueta de idioma al inicio del texto (`<|lang:xxx_Xxxx|>`) que condiciona la codificación. La capa Gated DeltaNet proviene del trabajo de Yang, Kautz y Hatamizadeh (2024) y el entrenamiento utiliza los kernels de `flash-linear-attention` en GPU.

El objetivo de entrenamiento es masked characters: se enmascaran spans de 3 caracteres en el 15 % de las posiciones y el modelo los reconstruye. Los datos proceden del corpus YellowMIST (texto web y de chat con cribado de licencias), con 2.46B caracteres únicos en este grupo lingüístico. El modelo se entrenó sobre 8.0B caracteres en 122.070 pasos de 128 × 512. Las lenguas pequeñas se repiten como máximo 4 veces y el inglés está limitado a un cuarto del texto de entrenamiento. Un piloto con 3 semillas sobre datos de África Occidental mostró que esta arquitectura supera a un encoder transformer del mismo tamaño en todas las pruebas (65.89 frente a 64.43 en caracteres enmascarados, por ejemplo).

## Capacidades

- Relleno de caracteres enmascarados (pipeline `fill-mask`) a nivel de punto de código Unicode.
- Detección de cambio de código (code-switching) entre lenguas del grupo.
- Segmentación de palabras y delimitación de fronteras léxicas.
- Autocorrección ortográfica tolerante a variantes y marcas diacríticas.
- Restauración de tonos y diacríticos (probado en griego y maldivo).
- Restauración de puntuación y mayúsculas.
- NER ligero y etiquetado de secuencias a nivel de carácter.
- Capacidad multilingüe restringida a los 17 idiomas del grupo (griego, hebreo, georgiano, armenio, thaana y siríaco).
- No genera texto libre: es un encoder bidireccional pensado para etiquetar o corregir.

## Casos de uso

- Puntuación y mayúsculas automáticas en transcripciones de voz o texto de chat: se ajusta el encoder sobre párrafos del idioma objetivo y se aplica la cabeza de puntuación incluida en la librería `yellowmist`; su ventana de 512 caracteres cubre frases y párrafos cortos típicos de ASR.
- Restauración de diacríticos en griego o maldivo: útil para normalizar texto sin tildes procedente de entradas de teclado o corpus históricos; el modelo reporta un 97.8 % de palabras correctas en la sonda de dos lenguas.
- Segmentación de palabras en lenguas sin separadores claros o con escritura compleja (thaana, siríaco): el encoder etiqueta fronteras a nivel de carácter sin necesidad de tokenizador.
- Detección de cambio de código en conversaciones multilingües: apropiado para moderación o análisis sociolingüístico en comunidades que alternan griego, hebreo o armenio con otras lenguas.
- Corrección ortográfica en teclados móviles y asistentes on-device: con 15 MB en int8 cabe en el almacenamiento de un móvil y se ejecuta sin GPU, lo que permite autocorrección local sin enviar texto a la nube.
- Etiquetado NER ligero en documentos históricos o religiosos: el soporte de griego antiguo, hebreo bíblico y siríaco permite procesar corpus patrísticos o manuscritos con un modelo pequeño ajustado a las entidades de interés.
- Normalización de texto previa a pipelines de búsqueda o indexación en lenguas minoritarias del Cáucaso y el Índico.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (no vistos en entrenamiento), según la model card:

| Metrica | Resultado global |
|---|---|
| Caracteres enmascarados correctos | 73.2 % |
| Restauración de marcas (media de 2 lenguas) | 97.8 % de palabras |
| F1 de puntuación | 47.4 |
| F1 de mayúsculas | 65.2 |

Desglose por lengua (selección):

| Idioma | Caracteres enmascarados % | Restauración de marcas % | F1 puntuación | F1 mayúsculas |
|---|---|---|---|---|
| ell_Grek | 84.1 | 95.6 | 50.8 | 75.3 |
| heb_Hebr | 68.7 | – | 43.8 | 75.1 |
| kat_Geor | 82.0 | – | 61.5 | 73.5 |
| hye_Armn | 85.7 | – | 75.9 | 86.6 |
| div_Thaa | 83.6 | 99.9 | 89.8 | 48.7 |
| ydd_Hebr | 81.9 | – | 48.5 | 69.4 |
| hyw_Armn | 72.9 | – | 55.9 | 83.6 |
| grc_Grek | 77.2 | – | 44.0 | 73.7 |
| hbo_Hebr | 76.8 | – | 2.0 | 80.9 |
| syr_Syrc | 68.6 | – | 66.7 | 71.4 |
| xmf_Geor | 37.9 | – | 21.1 | 0.0 |
| aii_Syrc | 63.8 | – | 52.9 | 93.3 |
| pnt_Grek | 69.1 | – | 0.0 | 80.7 |

Las lenguas con menos de 1M de caracteres (syc, tzm, nqo, rmn) no tienen sonda o su conjunto de test es demasiado pequeño para dar una puntuación estable.

## Requisitos de hardware

- VRAM estimada: menos de 100 MB en fp32 para inferencia; unos 15-20 MB en int8 (cuantización no exportada aún).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) e incluso en CPU y en dispositivos móviles.
- Opciones de despliegue: `transformers` con el paquete `dew-lm[hf]` para registrar la arquitectura; librería `yellowmist` con exportación a ONNX para despliegue en producción; `pip install yellowmist` para el flujo de ajuste fino.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por secuencia de 512 caracteres en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| YellowMIST-Encoder-15M-OA | 15.0M | 512 caracteres | Encoder híbrido carácter, 17 lenguas | Apache 2.0 |
| Encoder transformer 15M (línea base del piloto) | ~15M | 512 caracteres | Transformer encoder denso | no disponible |
| BERT-base multilingüe | 178M | 512 tokens | Transformer encoder subpalabra | Apache 2.0 |
| XLM-R base | 278M | 512 tokens | Transformer encoder subpalabra | MIT |

La comparativa con BERT-base y XLM-R es orientativa por tamaño: YellowMIST es un orden de magnitud menor y opera sobre caracteres, lo que le da ventaja en lenguas con ortografía irregular o escrituras no latinas, pero carece de la cobertura de 100+ lenguas de los modelos multilingües grandes.

## Limitaciones y advertencias

- Es un modelo base para ajuste fino: sin una cabeza de tarea ajustada no produce etiquetas útiles de producción.
- Cobertura desigual: varias lenguas tienen menos de 1M de caracteres (syc, tzm, nqo, rmn) y sus resultados son inestables o inexistentes; el georgiano `xmf_Geor` muestra un rendimiento muy bajo (37.9 % en caracteres enmascarados, F1 de mayúsculas 0.0).
- No genera texto: no debe usarse como modelo causal o instructivo.
- Ventana de 512 caracteres: aunque admite textos más largos en inferencia, el rendimiento fuera de esa longitud no está validado.
- Riesgo de sesgo derivado del corpus web y de chat del que procede el entrenamiento; no se documentan análisis de sesgo.
- Riesgo de alucinación en el relleno de caracteres enmascarados cuando el contexto es ambiguo o la lengua tiene pocos datos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar en el dominio objetivo antes de desplegar.
- La cuantización int8 está mencionada pero no se ha publicado el archivo; el despliegue en dispositivos muy limitados requiere generarlo.
- Requiere el paquete `dew-lm` para cargar la arquitectura en `transformers`; sin él, la carga falla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-OA
- Repositorio de la arquitectura Dew: https://github.com/Olaverse-Labs/dew
- Librería yellowmist: https://github.com/Olaverse-Labs/yellowmist
- Documentación de yellowmist: https://olaverse-labs.github.io/yellowmist/
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paper de Gated DeltaNet: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
