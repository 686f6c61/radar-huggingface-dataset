# olaverse/YellowMIST-Punct-1.0-AP

## Resumen

YellowMIST-Punct-1.0-AP es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) desarrollado por olaverse, afinado a partir del encoder de caracteres YellowMIST-Encoder-15M-AP. Resuelve un problema concreto: anadir signos de puntuacion y capitalizacion correctos a texto que carece de ellos, como salidas de reconocimiento automatico del habla (ASR) o mensajes rapidos de chat. El modelo escribe los signos propios de cada idioma (danda para hindi, signos etiopes para amharico, signos arabes, etc.).

Se trata de un modelo muy pequeno, de aproximadamente 15 millones de parametros, disenado para ejecucion en dispositivo (on-device), con una variante por grupo de escritura o region. Esta version cubre la region Asia-Pacifico en escritura latina, con 85 idiomas evaluados. Al operar a nivel de caracter, evita problemas de tokenizacion con ortografias inusuales o marcas tonalas ausentes.

Su relevancia actual radica en que ofrece una alternativa ligera y multilingue frente a modelos mucho mayores (como XLM-RoBERTa) para una tarea de postprocesado de texto muy comun en pipelines de ASR y normalizacion de datos, con licencia Apache 2.0 y despliegue sencillo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (base YellowMIST-Encoder-15M-AP) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.006.935 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; cuantizacion no especificada) |
| Idiomas soportados | 85 idiomas de Asia-Pacifico en escritura latina (ace, ban, ben, ceb, eng, fil, hin, ind, jav, jpn, mal, mar, tam, tel, vie, zsm, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo se construye sobre YellowMIST-Encoder-15M-AP, un encoder de caracteres de 15 millones de parametros, al que se anaden dos cabezas pequenas: una que predice el signo de puntuacion tras cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que determina si el caracter es mayuscula. Al procesar caracteres en lugar de subpalabras, el modelo es robusto ante ortografias poco frecuentes y ausencia de marcas tonalas.

El entrenamiento se realizo mediante fine-tuning supervisado sobre documentos web reservados del corpus YellowMIST (no usados en entrenamiento). La tarea consiste en reconstruir puntuacion y mayusculas a partir de texto en minusculas y sin puntuacion. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Restauracion de puntuacion: inserta el signo adecuado tras cada caracter segun el idioma (punto, coma, interrogacion, exclamacion, danda, signos etiopes, arabes, etc.).
- Truecasing: determina que caracteres deben ir en mayuscula.
- Procesamiento a nivel de caracter: tolera ortografias inusuales y marcas tonalas ausentes sin depender de tokenizador.
- Multilingue: cubre 85 idiomas de Asia-Pacifico en escritura latina.
- Ejecucion en dispositivo: tamano reducido (15M) apto para entornos con recursos limitados.
- Clasificacion de tokens (pipeline token-classification) con salidas de dos cabezas.
- No incluye generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Postprocesado de ASR: tras la transcripcion automatica de voz, el modelo anade puntuacion y mayusculas para producir texto legible, aprovechando su tolerancia a nivel de caracter.
- Normalizacion de mensajes de chat: restaura puntuacion y capitalizacion en mensajes rapidos sin signos, mejorando la presentacion antes de almacenarlos o analizarlos.
- Limpieza de corpus web: textos extraidos de la web que han perdido puntuacion o mayusculas se pueden restaurar para alimentar pipelines de NLP posteriores.
- Procesamiento en dispositivo (edge): al ser un modelo de 15M, puede ejecutarse en moviles o dispositivos embebidos para tareas de preprocesado sin conexion.
- Sistemas multilingues de Asia-Pacifico: normalizacion de texto en idiomas como indonesio, javanes, tagalo, vietnamita, hindi en latin, entre otros 85, con signos propios de cada lengua.
- Preprocesado para busqueda y recuperacion: restaurar puntuacion y mayusculas mejora la segmentacion de frases y la indexacion en motores de busqueda o sistemas de recuperacion documental.
- Subtitulado y transcripcion: mejora la legibilidad de subtitulos generados automaticamente antes de su publicacion.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (entrada en minusculas y sin puntuacion; F1 de puntuacion exige el signo correcto en la posicion correcta).

Metricas globales:

| Metrica | Valor |
|---|---|
| F1 medio de puntuacion | 53,3 % |
| F1 medio de mayusculas | 64,5 % |

Comparativa con XLM-RoBERTa (1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase, ~18 veces mayor), sobre el mismo subconjunto (primeros 200 fragmentos por idioma):

| Idioma | Puntuacion (este modelo) | Puntuacion (XLM-R) | Mayusculas (este modelo) | Mayusculas (XLM-R) | Marcas comparadas |
|---|---|---|---|---|---|
| eng_Latn | 74,3 % | 48,2 % | 91,8 % | 74,8 % | 798 |
| ind_Latn | 48,8 % | 48,2 % | 68,8 % | 60,9 % | 585 |

Ejemplos destacados del conjunto completo de 85 idiomas (F1 de puntuacion / F1 de mayusculas): uzn_Latn 88,6 % / 94,9 %; jpn_Latn 81,3 % / 93,3 %; nrm_Latn 81,5 % / 77,0 %; eng_Latn 71,4 % / 91,6 %; zsm_Latn 75,8 % / 85,0 %; pam_Latn 95,0 % / 50,0 %; zha_Latn 96,8 % / 96,4 %. Los valores mas bajos se dan en mal_Latn (22,2 % / 39,2 %), kan_Latn (25,3 % / 46,1 %) y ace_Latn (30,0 % / 65,2 %).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB en precision completa (15M de parametros, ~60 MB en FP32; ~30 MB en FP16). El tamano del repositorio es de 0,4 GB incluyendo todos los formatos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en GPU consumer: si, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: PyTorch, ONNX Runtime, y la libreria `yellowmist` del autor. Compatible con pipelines de token-classification de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su tamano, se espera baja latencia en CPU y dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion (eng) | Mayusculas (eng) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AP | 15M | No disponible | 74,3 % (subconjunto) | 91,8 % (subconjunto) | Apache 2.0 | Hugging Face |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (XLM-R base, ~18x mayor) | No disponible | 48,2 % (subconjunto) | 74,8 % (subconjunto) | No disponible | Hugging Face |
| YellowMIST-Punct-1.0 (repo principal) | 15M (misma familia) | No disponible | Mismos archivos | Mismos archivos | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio ha sido movido a `olaverse/YellowMIST-Punct-1.0`, carpeta `AP/`; este repo se mantiene por compatibilidad con versiones antiguas de la libreria `yellowmist`.
- Rendimiento desigual entre idiomas: F1 de puntuacion desde 22,2 % (mal_Latn) hasta 96,8 % (zha_Latn); conviene validar por idioma antes de produccion.
- Riesgo de insercion incorrecta de signos o mayusculas en textos ambiguos; el F1 medio de puntuacion es 53,3 %, por lo que no es apto para tareas que exijan alta precision sin revision.
- Solo cubre escritura latina de la region Asia-Pacifico; no cubre otras escrituras ni regiones.
- No es un modelo generativo: no produce texto nuevo ni razona; solo clasifica signos y mayusculas por caracter.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de atribucion.
- No hay informacion sobre sesgos especificos ni sobre el numero de tokens de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AP
- Repositorio principal (nueva ubicacion): https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta AP en el repo principal: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/AP
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AP
- Modelo comparable XLM-R: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
