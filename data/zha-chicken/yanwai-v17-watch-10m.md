# zha-chicken/yanwai-v17-watch-10m

## Resumen

Yanwai v17 Watch 10M (`zha-chicken/yanwai-v17-watch-10m`) es un modelo de clasificación de texto en chino destinado a la detección de sarcasmo, acoso digital, hostilidad y otras señales pragmáticas en conversaciones, con orientación específica a la seguridad de menores y al despliegue en dispositivos de borde. Lo desarrolla el usuario zha-chicken y se distribuye bajo licencia Apache 2.0.

El modelo parte de `hfl/chinese-lert-small` (12 capas, 19,75 M de parámetros) y se publica en dos exportaciones ONNX cuantizadas: una versión QAT-INT4 de 10,59 MiB y una versión Pure-INT8 de 17,71 MiB, ambas en opset 17 y verificadas en `ort-wasm 1.20.1`. Además de los pesos en safetensors para `transformers`, el repositorio incluye los artefactos ONNX y sus metadatos y vocabulario.

Su relevancia radica en el objetivo declarado de ejecutar moderación de contenido y análisis pragmático multi-turno en hardware muy restringido (relojes inteligentes, navegador mediante WASM, CPU sin GPU), con métricas publicadas en un conjunto de benchmarks en mandarín y una declaración de certificación de "cero fuga" sobre 11 benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de `hfl/chinese-lert-small`, 12 capas) |
| Parametros totales | 20.065.566 (metadatos del Hub); la model card indica 19,75 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana multi-turno nativa con encuadre por hablante; no se especifica el número de tokens) |
| Tipos de cuantizacion | QAT-INT4 (`130:131`, 10,59 MiB) y Pure SmoothQuant INT8 (`130:131`, 17,71 MiB); pesos PyTorch en safetensors |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) y ONNX (opset 17, sin operadores personalizados en la versión INT8) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de 12 capas basado en `hfl/chinese-lert-small`, adaptado a una "feature_version=17" que incluye, entre otros cambios, la incorporación de comillas tipográficas chinas (`“”‘’`) al vocabulario para evitar tokens desconocidos. El vocabulario de las exportaciones ONNX tiene 10.000 entradas. El modelo expone la API `predict(reply=..., context=...)` para turnos únicos, eventos y contra-respuestas citadas, y `predict_chat_window(turns, ...)` para ventanas de conversación multi-turno con encuadre de hablante, sin resumen intermedio mediante LLM. La cabeza de salida es de clasificación de texto.

No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del corpus. La model card sí declara una política de datos "100% comercialmente limpia" (solo Apache 2.0, MIT y CC-BY 4.0, sin datos CC BY-NC, sin texto de entrenamiento de DeepSeek y sin reglas regex de hostilidad) y una "certificación de cero fuga" con resultado 0/0 sobre 11 benchmarks: STATE-ToxiCN, PCR-ToxiCN, ToxiRewriteCN, HateCheck-Mandarin, FGVIrony, ToSarcasm, COLD test, SCCD, ToxiCloakCN, YOUTH_WATCH_BENCH y WATCH_CHAT_BENCH_V16, además de duelos históricos de red team. No se indica si hubo RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Clasificación de texto en chino para detección de sarcasmo, acoso digital y hostilidad.
- Detección de burla, insultos y señales pragmáticas en contextos conversacionales (incluida la contra-respuesta citada o "counter-quote").
- Análisis de conversaciones multi-turno con ventana nativa de chat y encuadre de hablante, sin resumir mediante un LLM externo.
- Evaluación de seguridad de menores y de chats juveniles (benchmarks YOUTH_WATCH y WATCH_CHAT_V16).
- Detección de variantes y evasión (ToxiCloakCN, TOXiCN, SCCD de comunicación implícita).
- Ejecución en borde y en navegador: inferencia ONNX Runtime sobre CPU y ejecución verificada en `ort-wasm 1.20.1`.
- La pipeline del Hub es `text-classification` y el tag del repositorio es `feature-extraction`, por lo que se obtienen representaciones y logits de clasificación según la llamada.
- No se declaran capacidades de generación de texto, código, matemáticas, visión ni audio.

## Casos de uso

- Moderación de chats de menores en aplicaciones escolares o de mensajería: el modelo procesa ventanas multi-turno con hablantes identificados y detecta acoso repetido o burlas encadenadas sin depender de un resumen externo.
- Supervisión en relojes inteligentes o dispositivos de baja memoria: la exportación QAT-INT4 (10,59 MiB, 4,18 ms en 1 hilo de CPU) permite clasificar mensajes en el propio dispositivo sin enviar contenido a la nube.
- Filtrado ejecutado en el navegador con WASM: la exportación ONNX Pure-INT8 con `ort-wasm` (27,8 ms de mediana, diferencia máxima de 0,067 respecto a la referencia) permite moderar formularios y chats del lado cliente.
- Detección de sarcasmo y contra-respuesta citada en sistemas de soporte: `predict(reply=..., context=...)` identifica comentarios irónicos que citan literalmente un insulto para condenarlo y evita falsos positivos en ese patrón (counter_quote_nh 67,7 %).
- Revisión previa de publicaciones en plataformas comunitarias: se usa como etapa de puntuación para enrutar contenido ambiguo hacia revisión humana, con bajo coste computacional en CPU.
- Auditoría de seguridad y red team internos: la API de chat multi-turno permite reproducir y verificar conjuntos de prueba adversariales de evasión y acoso implícito.
- Investigación en pragmática computacional del chino: las salidas y los benchmarks publicados permiten comparar intervalos de detección de lenguaje implícito con un modelo de tamaño reducido y licencia permisiva.

## Benchmarks y rendimiento

Los datos provienen de la comparativa propia del autor en la model card. Se presentan tal cual y solo para los modelos de la familia Yanwai v17.

| Métrica | watch-10m (I4, 10,59 MiB) | watch-10m (I8, 17,71 MiB) | v17-lite (134,74 MiB, SQ-I8) | Fabrica (referencia histórica) |
|---|---:|---:|---:|---:|
| HateCheck-Mandarin (3.377, zero-train) AUC | 0,7515 | 0,7467 | 0,7751 | v16-lite: 0,7425 |
| HateCheck-Mandarin Balanced Accuracy | 64,0 % | No disponible | 68,0 % | No disponible |
| WATCH_CHAT_V16 Acc / F1 | 88,8 % / 87,5 % (pair rank 96/96) | 90,9 % / 90,0 % (AUC 0,9905, FPR 0,5 %) | 90,6 % / 89,7 % (0,0 % FPR) | No disponible |
| YOUTH_WATCH Acc / F1 | No disponible | 89,1 % / 89,0 % (24/24 CtxFlip) | 91,9 % / 91,8 % | No disponible |
| SCCD Comm / Imp | No disponible | Numérico no presente; Imp 0,7612 | 0,8726 / 0,7746 | No disponible |
| ToxiCloak full / unseen | No disponible | 0,8007 / 0,7938 | 0,8248 / 0,8259 | No disponible |
| ToSarcasm F1 | +5,2 pp frente a la referencia | +3,7 pp frente a la referencia | No disponible | No disponible |
| COLD anti_bias FPR | 16,17 % (-6,58 pp) | 16,17 % (-6,58 pp) | No disponible | No disponible |

Datos complementarios declarados por el autor: counter_quote_nh 67,7 % (+6,1 pp), counter_ref_nh 74,4 % (+7,9 pp), derog_impl_h 13,6 % (aproximadamente duplicado), ident_neutral_nh 100,0 % y R1 fp_traps 5,0 %. La model card indica que la versión QAT-I4 (`10,59 MiB`) supera a `v16-lite` (`134,6 MiB`) en HateCheck-Mandarin, con una diferencia de AUC de +0,0284 (I4) y +0,0264 (I8).

## Requisitos de hardware

- VRAM estimada: no aplica en las exportaciones ONNX, que se ejecutan en CPU. Para PyTorch, el modelo pesa del orden de decenas de MB en pesos; no se publica un requisito explícito de VRAM.
- GPU recomendadas: no se especifican; el autor declara ejecución en CPU y en WASM, con lo que cualquier GPU consumer sobraría para el tamaño del modelo.
- Cabe en GPU consumer: sí, con amplio margen (tamaño del repositorio 0,1 GB).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; `onnxruntime` en CPU mediante `YanwaiOnnxPredictor` del paquete `zhtone`; `ort-wasm 1.20.1` en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: QAT-INT4 en CPU de 1 hilo, 4,18 ms; WASM mediana de 33,3 ms (I4) y 27,8 ms (I8). No se publica throughput.

## Comparativa con modelos similares

| Modelo | Licencia | ONNX certificado | HateCheck-3377 AUC / BalAcc | WATCH_CHAT_V16 Acc / F1 | YOUTH_WATCH Acc / F1 | SCCD Comm / Imp |
|---|---|---:|---:|---:|---:|---:|
| zha-chicken/yanwai-v17-watch-10m | Apache 2.0 | 10,59 MiB I4 + 17,71 MiB I8 | 0,7515 / 64,0 % (I4) | 90,9 % / 90,0 % (I8) | 89,1 % / 89,0 % (I8) | 0,8483 / 0,7612 |
| zha-chicken/yanwai-v17-lite | Apache 2.0 | 134,74 MiB SQ-I8 | 0,7751 / 68,0 % | 90,6 % / 89,7 % | 91,9 % / 91,8 % | 0,8726 / 0,7746 |
| zha-chicken/yanwai-v17-edge-bge-uploop | MIT | 16,10 MiB QAT-I4 | 0,6785 / 60,2 % | 91,7 % / 91,3 % | 88,3 % / 87,9 % | 0,8516 / 0,7583 |
| zha-chicken/yanwai-v17-edge-bge | MIT | 16,08 MiB QAT-I4 | 0,6885 / 61,5 % | 89,6 % / 88,6 % | 86,2 % / 85,4 % | 0,8498 / 0,7532 |

Frente a los modelos `edge-bge`, watch-10m obtiene mejores resultados en HateCheck y en YOUTH_WATCH con un artefacto de menor tamaño (10,59 MiB frente a 16,08-16,10 MiB), mientras que `v17-lite` mantiene la mejor puntuación global a costa de un artefacto aproximadamente diez veces mayor. No se dispone de comparativas con modelos de terceros en la información facilitada.

## Limitaciones y advertencias

- El modelo solo está destinado a texto en chino. No se declara soporte para otros idiomas, incluido el español.
- Métricas absolutas moderadas en algunas tareas: Balanced Accuracy de 64,0 % en HateCheck-Mandarin y FPR anti-sesgo de 16,17 % en COLD, por lo que conviene combinarlo con revisión humana en decisiones de alto impacto.
- Los sesgos concretos no están documentados; la model card solo aporta métricas de falsos positivos en COLD y de ident_neutral_nh.
- Riesgo de falsos positivos y negativos en ironía y en lenguaje implícito o evasión, aunque se publican resultados específicos de ToxiCloakCN, ToSarcasm y contrarréplicas.
- Los datos de rendimiento proceden exclusivamente del autor y de su propia familia de modelos; no se han verificado de forma independiente en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que el corpus de entrenamiento evita datos no comerciales; no se detalla el procedimiento de verificación más allá del resultado 0/0 en sus benchmarks.
- La API de múltiples turnos y el código personalizado requieren `trust_remote_code=True` o el paquete `zhtone`; conviene auditar ese código antes de integrarlo en producción.
- No se especifica la longitud máxima de contexto ni el comportamiento ante entradas extremadamente largas.
- No se han publicado datos sobre deriva en dominios distintos de los benchmarks evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v17-watch-10m
- Modelo base: https://huggingface.co/hfl/chinese-lert-small
- Release y informe completo: https://github.com/zha-chicken/yanwai/releases/tag/yanwai-v17
- Familia relacionada: https://huggingface.co/zha-chicken/yanwai-v17-lite
- Familia relacionada: https://huggingface.co/zha-chicken/yanwai-v17-edge-bge-uploop
- Familia relacionada: https://huggingface.co/zha-chicken/yanwai-v17-edge-bge
