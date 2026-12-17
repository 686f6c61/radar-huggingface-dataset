# prince4332/z-ak-s-smoke

## Resumen

z-ak-s-smoke es un modelo de reconocimiento automático del habla (ASR) en streaming para akan (twi), desarrollado por el usuario prince4332 y publicado bajo licencia Apache 2.0. Se basa en una arquitectura Zipformer transducer (variante Zipformer-M) entrenada desde cero con la receta `librispeech/ASR/zipformer` de icefall sobre k2, con modo causal activado (`--causal 1`) para permitir decodificación en tiempo real.

El modelo está pensado para transcripción incremental de audio en idioma akan/twi, un idioma de Ghana con recursos limitados. Usa un tokenizador BPE de 100 unidades (unigram) y procesa audio a 16 kHz con características de 80 dimensiones, con un chunk de decodificación de 16 frames (aproximadamente 320 ms) y 128 frames de contexto izquierdo.

Su relevancia radica en que cubre un idioma de bajos recursos con un pipeline desplegable en sherpa-onnx sobre CPU, aunque los resultados de evaluación publicados muestran un WER y CER del 100 % en todas las pruebas, lo que indica que el modelo no está funcional para producción en su estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (Zipformer-M, modo causal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 frames de contexto izquierdo; chunk de decodificacion de 16 frames (~320 ms) |
| Tipos de cuantizacion | fp32 e int8 (exportados a ONNX) |
| Idiomas soportados | akan (ak), twi (tw) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner); checkpoints por epoca en `checkpoints/` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer transducer, una variante eficiente del transformer para ASR que reduce el coste computacional mediante downsampling por etapas y atención lineal. Se entrenó desde cero con la receta `librispeech/ASR/zipformer` de icefall sobre k2, con la opción `--causal 1` activada, lo que permite inferencia en streaming con dependencia únicamente de contexto pasado. La configuración corresponde a Zipformer-M.

Los datos de entrenamiento provienen de tres conjuntos: ak_health, ak_bible y ak_waxal. El texto se normaliza a minúsculas sin puntuación, conservando marcas de tono y los caracteres ɛ y ɔ. El tokenizador es BPE de 100 unidades en modo unigram. El modelo publicado es el promedio de la época 2 (promediado sobre 1 época); el mejor checkpoint de validación se encuentra en el repositorio `prince4332/z-ak-s-smoke-best`. No se especifica el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, que en ASR transducer no son habituales.

## Capacidades

- Reconocimiento automático del habla en streaming para akan y twi.
- Decodificación incremental con chunk de 16 frames (~320 ms) y contexto izquierdo de 128 frames.
- Exportación a ONNX con precisión fp32 e int8 para despliegue en sherpa-onnx.
- Ejecución en CPU (evaluado con 4 hilos).
- Decodificación por búsqueda voraz (greedy search).
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real de audio en akan/twi: el modelo está diseñado para streaming con chunks de ~320 ms, lo que permitiría integrarlo en aplicaciones de subtitulado o dictado, siempre que se corrija el problema de precisión actual.
- Procesamiento de contenido religioso en twi: dado que se entrenó con ak_bible, podría emplearse para transcribir grabaciones de lecturas bíblicas, aunque los resultados de evaluación no son utilizables.
- Documentación de salud en akan: el conjunto ak_health sugiere aplicaciones en entornos sanitarios, pero el WER del 100 % impide su uso real.
- Evaluación comparativa de ASR de bajos recursos: el modelo sirve como referencia metodológica para reproducir la receta icefall/zipformer en idiomas africanos.
- Despliegue en dispositivos de borde: la exportación int8 y la ejecución en CPU con RTF de ~0,05–0,07 lo hacen computacionalmente ligero, aunque la salida no sea correcta.
- Investigación en normalización de texto akan: el pipeline conserva marcas de tono y caracteres ɛ/ɔ, lo que puede servir como base para experimentos de tokenización.

## Benchmarks y rendimiento

Evaluación en streaming con sherpa-onnx, greedy search, CPU con 4 hilos:

| Modelo/fuente | Clips | WER % | CER % | RTF |
|---|---|---|---|---|
| fp32/ak_health | 1 | 100.0 | 100.0 | 0.0749 |
| fp32/ak_bible | 2 | 100.0 | 100.0 | 0.0657 |
| fp32/ak_waxal | 1 | 100.0 | 100.0 | 0.0668 |
| int8/ak_health | 1 | 100.0 | 100.0 | 0.0525 |
| int8/ak_bible | 2 | 100.0 | 100.0 | 0.053 |
| int8/ak_waxal | 1 | 100.0 | 100.0 | 0.0577 |

Todos los resultados publicados son de WER y CER del 100 %, con un total de 4 clips evaluados. El RTF es bajo (0,05–0,07), lo que indica que el modelo es rápido pero no produce transcripciones correctas.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para CPU y su tamaño de repo es de 1,4 GB (incluye checkpoints y exportaciones).
- GPU recomendadas: no disponible; no se reportan pruebas en GPU.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño reducido de Zipformer-M, aunque no hay datos publicados.
- Opciones de despliegue: sherpa-onnx (OnlineRecognizer.from_transducer) con encoder, decoder y joiner en ONNX; también compatible con el ecosistema k2/icefall.
- Latencia y throughput: RTF de 0,0525–0,0749 en CPU con 4 hilos según la evaluación publicada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (ASR en streaming para idiomas de bajos recursos con Zipformer/icefall), cabría comparar con otros modelos Zipformer de icefall para idiomas africanos, pero no hay datos en la información disponible para establecer una tabla rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z-ak-s-smoke | no disponible | 128 frames izq. | WER 100 % | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados publicados muestran WER y CER del 100 % en todos los clips evaluados, lo que indica que el modelo no es funcional para transcripción real en su estado actual.
- La evaluación se realizó con solo 4 clips, una muestra demasiado pequeña para extraer conclusiones robustas.
- El modelo es el promedio de la época 2, un entrenamiento muy corto; el mejor checkpoint está en otro repositorio.
- Cobertura limitada a akan y twi; no soporta otros idiomas.
- El texto de salida es en minúsculas y sin puntuación, lo que limita su uso directo en aplicaciones que requieran formato.
- Riesgo de alucinación y errores de transcripción elevado dado el rendimiento observado.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo desaconseja su despliegue en producción.
- No hay datos sobre sesgos, composición exacta del dataset ni número de tokens de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/prince4332/z-ak-s-smoke
- Mejor checkpoint: https://huggingface.co/prince4332/z-ak-s-smoke-best
- Repositorio icefall (receta zipformer): no disponible en la información proporcionada
- sherpa-onnx: no disponible en la información proporcionada
