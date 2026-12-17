# prince4332/z-ak-s-best

## Resumen

z-ak-s-best es un modelo de reconocimiento automático del habla (ASR) en streaming para akan (twi), desarrollado por el usuario prince4332 y entrenado desde cero con la receta `librispeech/ASR/zipformer` de icefall. Se basa en una arquitectura Zipformer-M de tipo transducer (encoder, decoder y joiner) con decodificación causal, pensada para reconocimiento de voz en tiempo real mediante sherpa-onnx.

El modelo emplea un vocabulario BPE de 500 unidades (unigram) y se entrenó sobre los corpus `ak_bible` y `ak_waxal`. El texto de salida es en minúsculas y sin puntuación, pero conserva las marcas de tono y los caracteres ɛ y ɔ. El checkpoint publicado corresponde a la mejor pérdida de validación (0,5189) en la época 2 sin promediar; la versión final promediada está en el repositorio `prince4332/z-ak-s`.

Es relevante porque cubre una lengua de bajos recursos (akan/twi) con un modelo ligero, cuantizable a int8 y desplegable en CPU, lo que facilita aplicaciones de transcripción en streaming en entornos con hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-M transducer (encoder, decoder, joiner), causal (`--causal 1`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | chunk de decodificación de 16 frames (~320 ms), contexto izquierdo de 128 frames |
| Tipos de cuantizacion | fp32 e int8 (ONNX) |
| Idiomas soportados | akan (ak), twi (tw) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner) para sherpa-onnx |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer-M entrenado desde cero con la receta `librispeech/ASR/zipformer` de icefall, en configuración causal (`--causal 1`), lo que habilita la inferencia en streaming. La tokenización es BPE de 500 unidades (unigram) y la entrada de audio se procesa con características de 80 dimensiones a 16 kHz.

Los datos de entrenamiento provienen de `ak_bible` y `ak_waxal`. El texto se normaliza a minúsculas sin puntuación, manteniendo marcas de tono, ɛ y ɔ. La decodificación en streaming usa un chunk de 16 frames (~320 ms) con 128 frames de contexto izquierdo. El checkpoint publicado es el de mejor pérdida de validación (0,5189105322800539) en la época 2 sin promediar; el modelo final promediado se distribuye en `prince4332/z-ak-s`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en streaming para akan/twi.
- Decodificación causal con chunk de 16 frames (~320 ms) y contexto izquierdo de 128 frames.
- Inferencia en CPU mediante sherpa-onnx con búsqueda greedy.
- Cuantización a int8 con pérdida mínima de precisión respecto a fp32.
- Procesamiento de texto en minúsculas sin puntuación, preservando marcas de tono y caracteres ɛ y ɔ.
- No dispone de soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real de audio en akan/twi: el modelo procesa audio en chunks de ~320 ms con contexto izquierdo de 128 frames, adecuado para subtitulado o dictado en directo.
- Despliegue en dispositivos con CPU: la versión int8 alcanza un RTF de 0,0313–0,0345 con 4 hilos, lo que permite ejecución en servidores modestos o equipos de borde sin GPU.
- Aplicaciones de atención al ciudadano en lenguas locales: transcripción de llamadas o mensajes de voz en akan/twi para servicios públicos o comunitarios.
- Investigación en ASR de bajos recursos: base para fine-tuning o comparación de técnicas de streaming en lenguas africanas.
- Integración en pipelines de sherpa-onnx: el modelo se carga con `OnlineRecognizer.from_transducer` y se encadena con lógica de negocio en Python.
- Archivado y búsqueda de contenido oral: transcripción de grabaciones de sermones, radio o entrevistas en akan/twi para indexación posterior.

## Benchmarks y rendimiento

Evaluación en streaming con sherpa-onnx, búsqueda greedy, CPU con 4 hilos:

| Modelo/fuente | Clips | WER % | CER % | RTF |
|---|---|---|---|---|
| fp32/ak_bible | 200 | 39,13 | 19,0 | 0,0431 |
| fp32/ak_waxal | 300 | 62,76 | 38,29 | 0,0374 |
| int8/ak_bible | 200 | 39,72 | 19,44 | 0,0345 |
| int8/ak_waxal | 300 | 63,01 | 38,54 | 0,0313 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para inferencia en CPU mediante sherpa-onnx.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en CPU: sí, con 4 hilos alcanza RTF de 0,0313–0,0431 según cuantización y conjunto de evaluación.
- Opciones de despliegue: sherpa-onnx (OnlineRecognizer con encoder, decoder y joiner en ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0313–0,0431 en CPU con 4 hilos; latencia de chunk de ~320 ms.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de ASR Zipformer en streaming para lenguas de bajos recursos; no se han encontrado alternativas documentadas en la información disponible.

## Limitaciones y advertencias

- WER elevado: 39,13 % en `ak_bible` y 62,76 % en `ak_waxal` en fp32, lo que limita su uso en producción sin revisión humana.
- Sesgo de dominio: entrenado solo con `ak_bible` y `ak_waxal`, por lo que puede degradarse en otros dominios o acentos.
- Cobertura lingüística restringida a akan/twi; no soporta otras lenguas.
- Salida en minúsculas y sin puntuación; requiere postprocesado si se necesita texto formateado.
- El checkpoint publicado es el de mejor pérdida de validación en la época 2 sin promediar; el modelo final promediado está en otro repositorio.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- Riesgo de alucinación en ASR: posible inserción de texto incorrecto en audio ruidoso o fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/prince4332/z-ak-s-best
- Modelo final promediado: https://huggingface.co/prince4332/z-ak-s
