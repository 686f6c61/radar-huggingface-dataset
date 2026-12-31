# zha-chicken/yanwai-v17-lite

## Resumen
Yanwai v17 Lite (`zha-chicken/yanwai-v17-lite`) es un modelo de clasificación de texto en chino desarrollado por el autor zha-chicken, orientado a la detección de sarcasmo, ciberacoso y hostilidad en contextos conversacionales y de seguridad para jóvenes. Se construye sobre `hfl/chinese-lert-base` (12 capas, 768 dimensiones ocultas, 124.362.582 parámetros) y se distribuye con pesos PyTorch en safetensors junto a un grafo ONNX cuantizado en INT8 (SmoothQuant, 134,74 MiB).

El modelo resuelve un problema concreto de moderación: distinguir agresión real de expresiones neutras o de contra-discurso citado, incluyendo escenarios multi-turno con ventanas de chat atribuidas por hablante y sin resúmenes intermedios generados por un LLM. Su pipeline es `text-classification` con extracción de características y etiquetas específicas de pragmática china (ironía, sarcasmo, acoso escolar, hostilidad encubierta).

Es relevante ahora por su enfoque de despliegue en el borde: además de la versión servidor, el proyecto publica variantes cuantizadas de 10-16 MiB compatibles con ONNX Runtime y WASM, con licencia Apache-2.0 y una certificación declarada de "cero fugas" sobre 11 benchmarks en chino. Su contexto de uso es la moderación automática en plataformas, chats escolares y sistemas de seguridad juvenil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (LERT / BERT chino, 12 capas, 768 dimensiones ocultas), con cabeceras específicas de clasificación pragmática (`feature_version=17`) |
| Parametros totales | 124.362.582 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de conversación multi-turno por turnos atribuidos; longitud máxima no especificada) |
| Tipos de cuantizacion | INT8 SmoothQuant (opset 17) en ONNX; variantes de la familia con QAT INT4 (`edge-bge`, `edge-bge-uploop`) y I4/I8 (`watch-10m`) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) + ONNX (`onnx/model.int8.onnx`) |

## Arquitectura y entrenamiento
El modelo parte de `hfl/chinese-lert-base`, un encoder tipo BERT en chino, y añade cabeceras de clasificación propias bajo `feature_version=17`. Entre las innovaciones documentadas destaca la inclusión de comillas chinas tipográficas (`“”‘’`) en el vocabulario del tokenizador, que pasa a 21.150 tokens (fijadas en 8124..8127 dentro del vocabulario podado de 10.000 para el borde), evitando que se conviertan en `[UNK]`. También se describe un mecanismo de agrupación por atribución de comillas ("SP15-Pure Quote-Attribution Pooling", `v17_quote_proj`) basado en proyecciones alineadas con el vocabulario en `uint8`.

El entrenamiento se orienta a tareas de pragmática y seguridad: sarcasmo, ironía, acoso escolar, hostilidad y contra-discurso citado. La model card declara que el conjunto de datos solo utiliza fuentes con licencias permisivas (Apache-2.0, MIT, CC-BY-4.0), sin datos CC BY-NC, sin texto de entrenamiento de DeepSeek y sin reglas regex de hostilidad. No se especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO. El modelo expone funciones de inferencia como `predict(reply=..., context=...)` y `predict_chat_window(turns)`, con soporte para ventanas de chat multi-turno atribuidas por hablante.

## Capacidades
- Detección de sarcasmo y ironía en chino, incluyendo preguntas retóricas (`FGVIrony`).
- Detección de ciberacoso y hostilidad, con 16 funcionalidades de HateCheck-Mandarin evaluadas.
- Clasificación pragmática de contra-discurso citado y expresiones entre comillas mediante atribución de citas.
- Análisis de conversaciones multi-turno con ventanas de hablante ("speaker-framed chat window") sin resumen intermedio con LLM.
- Seguridad infantil/juvenil: seguimiento de contextos de riesgo (`YOUTH_WATCH`, `WATCH_CHAT_V16`), con cambio de contexto (`CtxFlip`).
- Detección de acoso encubierto u ofuscado (`ToxiCloak`, `ToxiCloakCN`).
- Inferencia en el borde mediante ONNX Runtime CPU y WASM, sin dependencia de PyTorch.
- Llamada mediante API Python (`predict`, `predict_chat_window`) y clase `YanwaiOnnxPredictor`.
- No se declara soporte de tool calling, agentes ni capacidades multimodales; el pipeline es de clasificación de texto.

## Casos de uso
- Moderación de chats escolares: aplicar `predict_chat_window` sobre tramos de conversación con autores identificados para detectar acoso entre iguales sin resumir ni perder agresores por pérdida de contexto.
- Seguridad juvenil en redes sociales: clasificar mensajes y secuencias con el perfil `YOUTH_WATCH` para activar revisiones humanas o avisos de riesgo (FPR declarado del 0,6 % en ese conjunto).
- Filtrado de ciberacoso en foros y comentarios: usar la variante ONNX INT8 en un servicio de moderación para puntuar mensajes en chino con latencia de decenas de milisegundos en CPU.
- Detección de sarcasmo para sistemas de atención al cliente: marcar respuestas irónicas o pasivo-agresivas antes de escalar a soporte humano, reduciendo falsos positivos sobre mensajes neutros.
- Despliegue en el borde o en navegador: servir el grafo ONNX de 134,74 MiB desde un backend sin GPU o compilar la variante WASM para entornos de bajo recurso.
- Protección frente a ataques de evasión: detectar abuso ofuscado (`ToxiCloak`) en comunidades donde los usuarios alteran grafías o usan eufemismos.
- Investigación en pragmática computacional en chino: reutilizar la cabeza `v17_quote_proj` para estudiar atribución de citas y contra-discurso en corpus anotados.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado (v17-lite) | Notas |
|---|---|---|
| HateCheck-Mandarin (3.377 casos, zero-train) | AUC 0,7751; BalAcc 68,0 % | Mejora frente a v16-lite: +0,0326 AUC, +3,8 pp BalAcc; 16/16 funcionalidades mejoradas; `ident_neutral_nh` 100,0 %; `profanity_nh` 86,0 % |
| WATCH_CHAT_BENCH_V16 | Acc 90,6 %; F1 89,7 %; FPR 0,0 % | 0/192 falsos positivos |
| YOUTH_WATCH_BENCH | Acc 91,9 %; F1 91,8 %; AUC 0,9722; FPR 0,6 % | 24/24 en `CtxFlip` |
| SCCD | CommAUC 0,8726; ImpAUC 0,7746 | SessT10 AUC 0,9566; F1 0,9140 |
| ToxiCloakCN | 0,8248 completo; 0,8259 no visto | — |
| ToSarcasm | AUC 0,8105 (973 casos) | Primer Yanwai por encima de 0,810 |
| STATE-ToxiCN | AUC 0,7770; F1 54,1 % | — |
| PCR-ToxiCN | F1 45,0 %; AR Rec 63,3 % | +2,6 pp frente a versión previa |
| COLD (test) | FPR anti_bias 15,87 % | −1,50 pp |
| FGVIrony | Pregunta retórica 3× (4,2 %) | — |
| Replay119 | 67/119 (56,3 %) | — |

La model card declara además una "certificación de cero fugas" con 11/11 benchmarks en PASS y Sweep 16/16 en HateCheck, así como un resultado `Suite H` de 20/0 (22/22 victorias, AUC 0,9959) y `Diag31` 31/31. Los resultados de estas tablas son datos declarados por el autor; no se ha verificado independientemente.

## Requisitos de hardware
- VRAM para inferencia en PyTorch: no disponible de forma explícita; con 124,36 M de parámetros, en FP32 ocupa aproximadamente 0,5 GB solo en pesos y en FP16/BF16 unos 0,25 GB, más activaciones (estimación orientativa, no declarada por el autor).
- Variante ONNX INT8: 134,74 MiB en disco; ejecutable íntegramente en CPU con ONNX Runtime, sin GPU.
- GPU: no se especifican; por tamaño, cabe sobradamente en GPU de consumo (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; `onnxruntime` CPU con `YanwaiOnnxPredictor`; variante WASM para entornos web/servidor ligero.
- Latencia declarada: 13,2 ms mediana en CPU de 4 hilos para una inferencia y 30,5 ms para conversación de 5 turnos (variante INT8 SmoothQuant).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Licencia | ONNX certificado | HateCheck-3377 AUC / BalAcc | WATCH_CHAT_V16 Acc / F1 | YOUTH_WATCH Acc / F1 | SCCD Comm / Imp | ToxiCloak full / unseen |
|---|---|---|---|---|---|---|---|
| zha-chicken/yanwai-v17-lite | Apache-2.0 | 134,74 MiB SQ-I8 | 0,7751 / 68,0 % (16/16 ↑) | 90,6 % / 89,7 % (0,0 % FPR) | 91,9 % / 91,8 % (0,6 % FPR) | 0,8726 / 0,7746 | 0,8248 / 0,8259 |
| zha-chicken/yanwai-v17-edge-bge-uploop | MIT | 16,10 MiB QAT-I4 | 0,6785 / 60,2 % | 91,7 % / 91,3 % | 88,3 % / 87,9 % (2,2 % FPR) | 0,8516 / 0,7583 | 0,7953 / 0,7883 |
| zha-chicken/yanwai-v17-edge-bge | MIT | 16,08 MiB QAT-I4 | 0,6885 / 61,5 % | 89,6 % / 88,6 % | 86,2 % / 85,4 % (2,2 % FPR) | 0,8498 / 0,7532 | 0,7945 / 0,7905 |
| zha-chicken/yanwai-v17-watch-10m | Apache-2.0 | 10,59 MiB I4 + 17,71 MiB I8 | 0,7515 / 64,0 % (I4) | 90,9 % / 90,0 % (I8) | 89,1 % / 89,0 % (I8) | 0,8483 / 0,7612 | 0,8007 / 0,7938 |

Alternativas de la misma categoría (encoders LERT/BERT chinos para clasificación de toxicidad) no están cubiertas con comparativas declaradas en la información disponible; "no disponible".

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos, pero el FPR anti_bias en COLD es del 15,87 % (no es cero), por lo que puede haber disparidades según grupos demográficos.
- Riesgo de alucinación: no aplica en su función de clasificación, pero la salida es probabilística y puede producir falsos positivos en sarcasmo o acoso cuando el lenguaje es figurado, irónico o legítimamente crítico.
- Idioma: mono-idioma (chino); no soporta español ni otros idiomas, por lo que no es trasladable a moderación en castellano sin reentrenamiento.
- Contexto: el modelo procesa ventanas multi-turno por hablante, pero la longitud máxima efectiva no está documentada; tramos largos pueden requerir segmentación.
- Licencia: Apache-2.0 permite uso comercial con atribución y avisos; la model card alega "100 % Commercial-Clean" sobre datasets, sin fuente verificable independiente.
- Trazabilidad: todos los benchmarks son autoinformados por el autor, con 0 descargas y 0 likes en el Hub en el momento de la consulta; existe una certificación declarada de "cero fugas" que es de autoría propia.
- Advertencia de integración: el ejemplo de PyTorch invoca `trust_remote_code=True`, lo que ejecuta código distribuido en el repositorio; auditar antes de instalar en producción.
- No es un modelo generativo ni soporta tool calling ni agentes.

## Enlaces
- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v17-lite
- GitHub Release y informe completo: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v17
- Repositorio GitHub del proyecto: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-lert-base
- Variantes de la flota v17:
  - https://huggingface.co/zha-chicken/yanwai-v17-edge-bge-uploop
  - https://huggingface.co/zha-chicken/yanwai-v17-edge-bge
  - https://huggingface.co/zha-chicken/yanwai-v17-watch-10m
