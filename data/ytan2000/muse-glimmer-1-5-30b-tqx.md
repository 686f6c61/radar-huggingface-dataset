# YTan2000/Muse-Glimmer-1.5-30B-TQX

## Resumen

Muse-Glimmer-1.5-30B-TQX es una cuantización en formato GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario YTan2000 bajo licencia Apache 2.0. El objetivo es reducir un modelo de aproximadamente 27.910 millones de parámetros a ficheros de entre 10,99 y 13,14 GiB para que pueda ejecutarse en tarjetas gráficas NVIDIA de 16 GB, empleando el motor propietario tqLLM (versión 3.8.0 o superior) con su formato TQX basado en TurboQuant.

La publicación incluye tres variantes (TQX_M, TQX_S y TQX_XS) con un promedio de 4,05, 3,80 y 3,39 bits por peso respectivamente, y añade los pesos del indexador de atención dispersa (QSA) tomados de tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer para habilitar conversaciones muy largas con decodificación especulativa mediante un modelo drafter Q4_0.

La relevancia de esta ficha radica en que cuantiza un modelo de ~28.000 millones de parámetros a un tamaño apto para GPU de consumo (RTX 5060 Ti de 16 GB) manteniendo, según el autor, entre el 96,75 % y el 98,69 % de fidelidad respecto al original BF16 medida con KL divergence sobre 210 textos de QuantMark. No está soportado en macOS y no es compatible con motores GGUF estándar como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa (QSA) incorporada; arquitectura del modelo base no detallada en la información disponible |
| Parametros totales | 27.910.175.488 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Configurable: 65.536 tokens por defecto; 131.072 con memoria de chat Q4 en 16 GB; 262.144 con memoria q8_0 en 24 GB |
| Tipos de cuantizacion | TQX_M (4,05 bits/parámetro promedio), TQX_S (3,80 bits/parámetro), TQX_XS (3,39 bits/parámetro); cuantizaciones flexibles en KV cache: q4_0, q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor tqLLM 3.8.0+) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo para generación de texto con atención dispersa habilitada mediante pesos de indexador QSA (tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer, Apache 2.0). La cuantización TQX, desarrollada para el motor tqLLM, emplea TurboQuant como método de compresión, combinando un esquema de bajo número de bits por peso con atención dispersa opcional (activada a partir de un umbral configurable con `--qsa-from`).

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras innovaciones del modelo original. Sí se documenta el método de evaluación del autor: fidelidad medida como 100 × exp(-KL) frente al original BF16 sobre el vocabulario completo, con 210 textos públicos de QuantMark (228.112 tokens) usando el programa propio de QuantMark. Los textos no se usaron para crear los ficheros. Los resultados obtenidos son ejecuciones propias del autor, no entradas publicadas en el tablero de QuantMark.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tag conversational).
- Escritura y lectura de código, matemáticas, historias, JSON y resúmenes de textos largos (evaluado por el autor con prompts específicos).
- Decodificación especulativa mediante modelo drafter Q4_0 (Muse-Glimmer-1.5-30B-assistant-Q4_0.gguf), con velocidades documentadas entre 27 y 206 tok/s según tarjeta y tipo de texto.
- Atención dispersa para conversaciones muy largas: activable a partir de un número de tokens configurable (`--qsa-from`), con ganancias de velocidad a partir de ~110.000 tokens (p. ej., 85,4 frente a 79,4 tok/s a 110k y 61,3 frente a 53,6 en RTX 5060 Ti).
- Memoria de chat cuantizable a q4_0 o q8_0 para ampliar el contexto efectivo hasta 131.072 o 262.144 tokens según VRAM disponible.
- Soporte de prompt cache (`--prompt-cache on`).
- Compatible con endpoints del Hub (tag endpoints_compatible).

## Casos de uso

- Conversaciones de larga duración en GPU de 16 GB: con TQX_S y memoria Q4 se mantienen chats de hasta 131.072 tokens con decodificación especulativa activa, útil para asistentes que conservan contexto extenso en tarjetas de consumo.
- Asistencia de programación local: el modelo escribe código a 126–176 tok/s en RTX 5060 Ti / RTX 3090 según la medición del autor, lo que permite integrarlo en editores o pipelines de generación de código en entornos sin acceso a la nube.
- Resumen de documentos largos: con ventana de 65.536 a 262.144 tokens y atención dispersa, puede procesar informes, transcripciones o expedientes extensos en una sola pasada.
- Generación de JSON estructurado: rendimiento de 142–203 tok/s en las pruebas del autor, adecuado para pipelines de extracción de datos o rellenado de formularios.
- Análisis de trazados extensos en desarrollo: la ventana de 262.144 tokens con memoria q8_0 en GPU de 24 GB permite pasar logs o volcados completos al modelo.
- Prototipado de agentes conversacionales multi-turno: la combinación de decodificación especulativa y atención dispersa mantiene velocidad de salida por encima de 50 tok/s en chats de 110.000 tokens en una RTX 5060 Ti.
- Despliegue en servidores con endpoints compatibles: el etiquetado endpoints_compatible indica que puede servirse mediante tqserve (`--port 8080`) como endpoint HTTP.

## Benchmarks y rendimiento

Fidelidad respecto al original BF16 medida como 100 × exp(-KL) sobre 210 textos QuantMark (228.112 tokens), ejecuciones propias del autor:

| Fichero | Tamano | Bits/peso | Fidelidad |
|---|---:|---:|---:|
| TQX_M | 13,14 GiB (14,22 GB descarga) | 4,05 | 98,69 % (KL 0,01315) |
| TQX_S | 12,31 GiB (13,33 GB descarga) | 3,80 | 98,18 % (KL 0,01833) |
| TQX_XS | 10,99 GiB (11,92 GB descarga) | 3,39 | 96,75 % (KL 0,0331) |

Comparación del autor con cuantizaciones de tamaño similar:

| Fichero | Tamano | Fidelidad |
|---|---:|---:|
| Unsloth UD-IQ3_XXS | 12,22 GiB | 97,10 % |
| TQX_S | 12,31 GiB | 98,18 % |
| ISTA GSQ-RCO IQ3_S | 12,52 GiB | 93,78 % |
| TQX_XS | 10,99 GiB | 96,75 % |
| TQ_XS (fichero anterior del autor) | 10,99 GiB | 95,59 % |
| ISTA GSQ-RCO IQ3_XXS | 11,76 GiB | 90,20 % |

Velocidad de escritura (tokens/s, usuario único, greedy, drafter Q4_0, mediana de 5 prompts):

| Modelo / GPU | Código | Matemáticas | Historia | JSON | Resumen | Lectura |
|---|---:|---:|---:|---:|---:|---:|
| TQX_M, RTX 3090 24 GB | 176 | 206 | 74 | 203 | 98 | 2.587 |
| TQX_M, RTX 5060 Ti 16 GB | 126 | 147 | 48 | 142 | 68 | 770 |
| TQX_S, RTX 5060 Ti 16 GB | 133 | 155 | 53 | 144 | 66 | 1.098 |
| TQX_XS, RTX 5060 Ti 16 GB | 140 | 142 | 59 | 166 | 74 | 1.132 |

Conversaciones muy largas (media de 20 respuestas, tok/s):

| Contexto | Fichero y GPU | Memoria | Normal | Atención dispersa |
|---|---|---|---:|---:|
| 110.000 tokens | TQX_S, RTX 5060 Ti 16 GB, drafter | Q4 | 53,6 | 61,3 |
| 110.000 tokens | TQX_M, RTX 5060 Ti 16 GB, drafter | Q4 | 49,6 | no disponible |

Nota: no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria; no funciona en Mac.
- VRAM: TQX_M requiere ~14,22 GB de descarga y ~13,14 GiB de pesos; TQX_S ~13,33 GB y 12,31 GiB; TQX_XS ~11,92 GB y 10,99 GiB. El autor advierte que TQX_XS no cabe en tarjetas de 12 GB (con límite de 12.288 MiB usó 13.300 MiB en su prueba).
- GPU recomendadas: RTX 3090 24 GB, RTX 5060 Ti 16 GB (mediciones del autor). Tarjetas de 24 GB admiten contexto 262.144 con memoria q8_0.
- Cabe en GPU de consumo de 16 GB (RTX 5060 Ti), no en 12 GB.
- Motor de despliegue: tqLLM 3.8.0 o superior (instalación mediante `curl -fsSL https://tqllm.com/install.sh | bash`, servidor con `tqserve`). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Con drafter Q4_0 y contexto 131.072 en RTX 5060 Ti con TQX_M, la transcripción del autor indica que el drafter se descarga cuando el chat supera ~57.000 tokens (27 tok/s a 61.717 tokens) y que recargarlo tarda ~4 segundos.
- Latencia de lectura de un prompt de 5.197–6.231 tokens: 770–2.587 tok/s según GPU (tabla de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamaño | Fidelidad (autor) | Licencia | Motor |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TQX (TQX_S) | ~27,9 B | GGUF, 12,31 GiB | 98,18 % | Apache 2.0 | tqLLM 3.8+ |
| Unsloth UD-IQ3_XXS | ~28 B | GGUF, 12,22 GiB | 97,10 % | no disponible | llama.cpp |
| ISTA GSQ-RCO IQ3_S | ~28 B | GGUF, 12,52 GiB | 93,78 % | no disponible | llama.cpp |
| TQ_XS (versión anterior, YTan2000) | ~28 B | GGUF, 10,99 GiB | 95,59 % | Apache 2.0 | tqLLM |

Comparativa de rendimiento entre TQX_XS y TQ_XS en RTX 5060 Ti (tok/s, TQX_XS frente a TQ_XS): matemáticas 142 vs 156, resúmenes 74 vs 83, código 140 vs 145, historias 59 vs 60, JSON 166 vs 155.

## Limitaciones y advertencias

- Requiere tqLLM 3.8.0 o superior y GPU NVIDIA; no es compatible con llama.cpp, Ollama ni otros motores GGUF estándar, y no funciona en Mac.
- La licencia Apache 2.0 es permisiva para uso comercial, pero el software de ejecución (tqLLM) es propietario y sus términos no se detallan.
- La atención dispersa (`--qsa-from`) es una aproximación y puede alterar el texto generado; el prompt se lee siempre con atención normal y solo acelera la escritura.
- La atención dispersa penaliza en contexto corto: en RTX 3090 la escritura fue un 4 % más lenta a 59.000 tokens (70,2 frente a 73,1 tok/s).
- El autor indica que TQX_XS excede los 12 GB de VRAM pese a su tamaño de fichero.
- Las métricas de fidelidad son mediciones propias del autor, no validaciones independientes en QuantMark.
- La arquitectura, el idioma y los datos de entrenamiento del modelo base no se documentan en la información disponible; el autor solo describe el conjunto como apto para texto en inglés.
- No hay resultados de benchmarks estándar que permitan comparar capacidades de razonamiento, código o matemáticas frente a otros modelos.
- La decodificación especulativa depende de un segundo fichero (drafter Q4_0) descargado aparte; sin él las velocidades son menores.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad.

## Enlaces

- https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQX
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer
- https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQ
- https://tqllm.com
- https://tqllm.com/install.sh
