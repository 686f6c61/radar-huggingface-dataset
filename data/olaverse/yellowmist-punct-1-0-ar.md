# olaverse/YellowMIST-Punct-1.0-AR

## Resumen

YellowMIST-Punct-1.0-AR es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse, especializado en lenguas de escritura arabiga. Se trata de un encoder de caracteres de 15 millones de parametros, afinado a partir de `olaverse/YellowMIST-Encoder-15M-AR`, con dos cabezas de clasificacion de tokens: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que indica si el caracter debe ir en mayuscula.

El modelo resuelve un problema concreto: texto procedente de transcripcion automatica de voz (ASR) o de mensajes rapidos que carece de puntuacion y mayusculas. Al operar a nivel de caracter, evita problemas de tokenizacion con grafias inusuales o diacriticos ausentes, y emplea los signos propios de cada lengua (coma arabe ،, signo de interrogacion arabe ؟, danda para hindi, etc.). Su tamano reducido (15M de parametros, repo de 0,4 GB) lo hace apto para inferencia en dispositivo con ONNX Runtime sobre CPU.

Cubre 21 lenguas de escritura arabiga (entre ellas arabe estandar `arb`, urdu `urd`, persa `pes`, sindhi `snd`, uigur `uig`, kurdo sorani `ckb` y varias variedades dialectales), con una F1 media de puntuacion del 54,5% en el conjunto de prueba completo. El repositorio ha sido trasladado a `olaverse/YellowMIST-Punct-1.0` (carpeta `AR/`), aunque esta version permanece activa para versiones antiguas de la libreria `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de token-classification |
| Parametros totales | 15.000.855 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 255 caracteres por pieza (ventana de entrada de 256 posiciones) |
| Tipos de cuantizacion | int8 (ONNX, `model.int8.onnx`) |
| Idiomas soportados | 21 lenguas de escritura arabiga: acm, aeb, apc, arb, ars, ary, arz, azb, bjn, brh, ckb, glk, hac, mzn, pbt, pes, pnb, sdh, skr, snd, uig, urd, uzs |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte del encoder `olaverse/YellowMIST-Encoder-15M-AR` y anade dos cabezas ligeras de clasificacion por caracter: una de cinco clases para el signo de puntuacion posterior (none, period, comma, question, exclaim) y otra binaria para capitalizacion (solo aplicable a escrituras con mayusculas; las lenguas arabigas no las tienen, por lo que la metrica de mayusculas figura como no disponible). El procesamiento es a nivel de caracter, con un token especial de identificacion de lengua (`<|lang:XX|>`) al inicio de la secuencia y una mascara de atencion sobre la entrada.

El entrenamiento consistio en 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres extraidas del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua). La entrada se construye eliminando la puntuacion y pasando el texto a minusculas, de modo que el modelo aprende a reconstruir ambas. Las lenguas se muestrean en proporcion al tamano de su texto elevado a la potencia 0,3, lo que equilibra la representacion de lenguas con menos datos. Como detalle de diseno, el modelo aprende `;` y `:` como comas (salvo el signo de interrogacion griego), y deja intactas comillas, parentesis y guiones.

## Capacidades

- Restauracion de puntuacion: inserta punto, coma, interrogacion y exclamacion tras cada caracter, usando los signos propios de cada lengua (، y ؟ en escritura arabiga, danda en hindi, etc.).
- Truecasing: reconstruye mayusculas en escrituras que las emplean (no aplica a las 21 lenguas arabigas cubiertas, donde la metrica figura como no disponible).
- Procesamiento a nivel de caracter: robusto frente a grafias inusuales, diacriticos ausentes o variantes dialectales que romperian un tokenizador BPE.
- Multilingue: 21 lenguas de escritura arabiga con un unico modelo y seleccion de region por codigo de lengua.
- Inferencia en dispositivo: disenado para ejecutarse con ONNX Runtime en CPU, sin GPU.
- Integracion con libreria: disponible via `yellowmist` (Python, JavaScript y CLI).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo puramente discriminativo de etiquetado de tokens.

## Casos de uso

- Postprocesado de transcripcion automatica (ASR): el modelo recibe la salida en minusculas y sin puntuacion de un sistema de reconocimiento de voz y devuelve el texto con puntos, comas e interrogaciones, mejorando la legibilidad de subtitulos y actas.
- Normalizacion de mensajes de chat: en aplicaciones de mensajeria donde los usuarios escriben sin puntuacion ni mayusculas, el modelo restaura la forma canonica antes de almacenar o mostrar el texto.
- Limpieza de corpus para entrenamiento: al preparar datasets de texto arabigo sin puntuar (por ejemplo, procedentes de OCR o scraping), el modelo anade puntuacion coherente para mejorar la calidad del corpus.
- Procesamiento en dispositivo sin conexion: gracias a su tamano de 15M de parametros y su ejecucion con ONNX Runtime en CPU, puede integrarse en aplicaciones moviles o de escritorio que necesitan puntuar texto localmente sin enviar datos a la nube.
- Sistemas de accesibilidad: conversion de voz a texto legible para personas con discapacidad auditiva, donde la puntuacion es critica para la comprension de subtitulos en tiempo real.
- Indexacion y busqueda documental: al normalizar texto sin puntuar de archivos historicos o digitalizados, el modelo facilita la segmentacion en frases y la recuperacion de informacion.
- Pipelines de traduccion automatica: la puntuacion restaurada en el texto de origen mejora la segmentacion y la calidad de la traduccion subsiguiente.

## Benchmarks y rendimiento

Resultados en documentos web reservados del corpus YellowMIST (nunca usados en entrenamiento), con entrada en minusculas y sin puntuacion. La F1 de puntuacion cuenta un signo como correcto solo si es el signo adecuado en la posicion adecuada.

Comparativa frente a `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, aproximadamente 18 veces mayor) en el mismo subconjunto (primeros 200 fragmentos por lengua):

| Lengua | Este modelo, puntuacion | XLM-R, puntuacion | Este modelo, mayusculas | XLM-R, mayusculas | Marcas comparadas |
|---|---|---|---|---|---|
| `arb_Arab` | 70,1% | 49,6% | no disponible | no disponible | 502 |
| `pbt_Arab` | 63,7% | 44,2% | no disponible | no disponible | 568 |
| `pes_Arab` | 65,5% | 55,4% | no disponible | no disponible | 181 |

Resultados completos por lengua en el conjunto de prueba (F1 de puntuacion):

| Lengua | F1 puntuacion | Marcas en test |
|---|---|---|
| `ary_Arab` | 68,5% | 1321 |
| `pbt_Arab` | 57,8% | 1228 |
| `sdh_Arab` | 46,5% | 1218 |
| `urd_Arab` | 63,4% | 1158 |
| `hac_Arab` | 51,3% | 1141 |
| `snd_Arab` | 58,6% | 1134 |
| `aeb_Arab` | 29,7% | 1119 |
| `uig_Arab` | 64,1% | 1091 |
| `arb_Arab` | 66,7% | 1079 |
| `ckb_Arab` | 54,1% | 1049 |
| `azb_Arab` | 50,5% | 1031 |
| `apc_Arab` | 31,3% | 979 |
| `pes_Arab` | 64,7% | 959 |
| `uzs_Arab` | 75,1% | 902 |
| `bjn_Arab` | 40,8% | 847 |
| `ars_Arab` | 34,5% | 744 |
| `acm_Arab` | 42,9% | 700 |
| `arz_Arab` | 83,8% | 623 |
| `glk_Arab` | 46,5% | 362 |
| `pnb_Arab` | 56,8% | 140 |
| `mzn_Arab` | 57,1% | 21 |

Media global de F1 de puntuacion: 54,5%. Media de F1 de mayusculas: no disponible (lenguas sin mayusculas).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con cuantizacion int8 el modelo ocupa del orden de decenas de megabytes en memoria, y el repositorio completo pesa 0,4 GB.
- GPU recomendadas: ninguna; el modelo esta disenado para CPU mediante ONNX Runtime. Puede ejecutarse en cualquier GPU si se usa la version PyTorch, pero no aporta ventaja.
- Compatibilidad con GPU de consumo: si; cabe sobradamente en cualquier GPU consumer, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), libreria `yellowmist` (Python, JavaScript y CLI), PyTorch. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un encoder de clasificacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 puntuacion (subconjunto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AR | 15M | 255 caracteres | 70,1% (`arb`), 63,7% (`pbt`), 65,5% (`pes`) | Apache 2.0 | Hugging Face, ONNX int8 |
| XLM-RoBERTa punctuation fullstop truecase (`1-800-BAD-CODE`) | ~18x mayor (aprox. 270M) | no disponible | 49,6% (`arb`), 44,2% (`pbt`), 55,4% (`pes`) | no disponible | Hugging Face |

En el subconjunto comparado, el modelo de 15M supera al XLM-RoBERTa de aproximadamente 18 veces mas parametros en las tres lenguas evaluadas, con una ventaja de entre 10 y 20 puntos de F1. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La F1 media de puntuacion es del 54,5%, con lenguas que bajan hasta el 29,7% (`aeb_Arab`) o el 31,3% (`apc_Arab`), lo que limita su uso en escenarios donde se exige alta precision.
- El modelo aprende `;` y `:` como comas, por lo que no distingue estos signos en la salida.
- Deja intactos comillas, parentesis y guiones: no restaura ni normaliza estos caracteres.
- La ventana de entrada es de 255 caracteres por pieza; textos mas largos deben segmentarse externamente.
- No restaura mayusculas en las lenguas cubiertas porque las escrituras arabigas no las emplean; la metrica de mayusculas figura como no disponible.
- Riesgo de alucinacion de puntuacion: al predecir signos sobre texto sin puntuar, puede insertar marcas incorrectas en contextos ambiguos o en lenguas con pocos datos de entrenamiento.
- Sesgos: el muestreo por lengua con exponente 0,3 puede infrarrepresentar lenguas con corpus muy pequeno (por ejemplo `mzn_Arab` con solo 21 marcas en test).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de la libreria `yellowmist` si se integra en producto.
- El repositorio ha sido trasladado a `olaverse/YellowMIST-Punct-1.0` (carpeta `AR/`); las versiones nuevas de la libreria cargan desde el nuevo repositorio, por lo que conviene fijar la version o migrar la ruta.
- Para produccion, validar el rendimiento en el dominio concreto (ASR, chat, OCR) porque las metricas publicadas proceden de documentos web del corpus YellowMIST.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AR
- Repositorio nuevo (carpeta AR): https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/AR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AR
- Modelo comparado: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
