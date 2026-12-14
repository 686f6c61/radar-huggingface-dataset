# ramin-mahmoodi/persian-zipformer-asr

## Resumen

Persian Zipformer-Transducer ASR es un sistema de reconocimiento automático del habla (ASR) para persa (farsi) desarrollado por Ramin Mahmoodi y publicado en Hugging Face bajo licencia Apache 2.0. Está construido sobre la arquitectura Zipformer-Transducer (variante `pruned_transducer_stateless7`, también conocida como `zipformer2`), una familia de modelos de reconocimiento de voz de la librería k2-fsa/icefall que combina un encoder convolucional con atención, un decoder predictivo y un joiner, todo dentro del paradigma transducer. El modelo tiene aproximadamente 65,3 millones de parámetros y se distribuye exclusivamente en formato ONNX (FP32 e INT8), lo que elimina la dependencia de PyTorch o CUDA en tiempo de inferencia.

El modelo se entrenó con más de 830 horas de audio persa procedente de Common Voice 17.0, Google FLEURS y el Mana Persian Corpus, y se exportó a ONNX cuantizado en INT8 con un paquete total de unos 110 MB (encoder 108 MB, decoder 1,7 MB, joiner 0,4 MB). Su integración nativa con sherpa-onnx permite desplegarlo en CPU, Android, iOS, Raspberry Pi, WebAssembly y Node.js sin frameworks pesados. La motivación principal es ofrecer un motor ASR persa de bajo coste computacional y alta velocidad (RTF < 0,05 en CPU estándar) apto para producción embebida y edge.

Es relevante ahora porque el persa es un idioma con cobertura ASR comercial limitada y porque este modelo demuestra que un transducer compacto cuantizado puede alcanzar una precisión de caracteres superior al 94 % en benchmarks públicos manteniendo un footprint de ~110 MB. Incluye además un postprocesador específico (`PersianPostProcessor`) que restaura el ZWNJ (نیم‌فاصله) en prefijos, sufijos y compuestos, un detalle tipográfico crítico para la calidad del texto persa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-Transducer (`zipformer2`, `pruned_transducer_stateless7`) |
| Parametros totales | ~65,3 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada en ventanas de 16 kHz, 80-dim log-mel, ventana 25 ms, salto 10 ms) |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 |
| Idiomas soportados | persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner) + `tokens.txt` (SentencePiece BPE, 1.024 unidades) |

## Arquitectura y entrenamiento

El modelo sigue el esquema transducer (RNN-T) con encoder Zipformer, un decoder predictivo ligero y un joiner que combina ambas representaciones. La variante `pruned_transducer_stateless7` corresponde a Zipformer2, que emplea bloques con attention lineal y convoluciones depthwise para reducir coste computacional manteniendo capacidad de modelado temporal. La entrada es audio a 16 kHz con features log-mel de 80 dimensiones (ventana de 25 ms, salto de 10 ms), y el vocabulario es de 1.024 subunidades BPE generadas con SentencePiece.

El entrenamiento se realizó sobre más de 830 horas de audio persa combinando Common Voice 17.0, Google FLEURS y Mana Persian Corpus. Los pesos publicados corresponden a la media de los 5 mejores checkpoints (pasos 122,5k–132,5k, época 5). La decodificación recomendada es `modified_beam_search` con `max_active_paths=4`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación posteriores; se trata de un modelo puramente supervisado sobre transcripciones. La innovación práctica principal es la exportación a ONNX INT8 con pérdida de precisión inferior al 0,05 % respecto a FP32, junto con el postprocesador tipográfico para ZWNJ.

## Capacidades

- Reconocimiento de voz offline (transcripción de audio pregrabado) en persa.
- Decodificación con `modified_beam_search` y poda de caminos (`max_active_paths=4`).
- Ejecución sin PyTorch ni CUDA: solo requiere sherpa-onnx y un runtime ONNX.
- Cuantización INT8 con precisión prácticamente idéntica a FP32 y ~60 % menos RAM.
- Postprocesado tipográfico persa: restauración de ZWNJ en prefijos (`می‌`), sufijos (`ها`, `تر`) y compuestos.
- Despliegue multiplataforma: C++, Python, Android, iOS, Flutter, Node.js y WebAssembly vía sherpa-onnx.
- No soporta tool calling, function calling, agentes, visión, audio de entrada distinto de voz, ni modo thinking; es un ASR puro.
- Capacidad multilingüe limitada al persa (no se documentan otros idiomas).

## Casos de uso

- Subtitulado y transcripción de archivos de audio y vídeo en persa: el modelo procesa audio a 16 kHz y decodifica con beam search; su RTF < 0,05 en CPU permite transcribir horas de material en minutos sin GPU.
- Asistentes de voz en aplicaciones móviles Android/iOS: el paquete INT8 de ~110 MB se copia a los assets de la app y se ejecuta con los binarios oficiales de sherpa-onnx, sin necesidad de backend.
- Transcripción en edge y Raspberry Pi: al no requerir CUDA ni PyTorch, se despliega en dispositivos de bajos recursos para dictado o notas de voz offline.
- Atención al cliente y centros de llamadas: transcripción por lotes de grabaciones para análisis de calidad, búsqueda y cumplimiento, con el postprocesador ZWNJ para generar texto persa tipográficamente correcto.
- Investigación lingüística y corpus: generación de transcripciones a escala sobre Common Voice o FLEURS para estudios fonéticos y de evaluación, dado el WER/CER publicado en esos mismos conjuntos.
- Accesibilidad: subtitulado en tiempo casi real de reuniones o clases en persa en equipos de sobremesa sin GPU dedicada.
- Integración en pipelines web (Node.js/WASM): transcripción en el navegador o en funciones serverless sin dependencias nativas pesadas.

## Benchmarks y rendimiento

Evaluación con `modified_beam_search` (`max_active_paths=4`), según la model card:

| Conjunto de test | Horas / muestras | WER (%) | CER (%) | Precisión palabra (%) | Precisión carácter (%) |
|---|---|---|---|---|---|
| Mozilla Common Voice 17.0 (fa) | 1.200+ enunciados | 18,75 | 5,05 | 81,25 | 94,95 |
| Google FLEURS (fa_ir) | 871 enunciados | 25,73 | 5,82 | 74,27 | 94,18 |
| Studio Reading Corpus | 2.000+ enunciados | 5,30 | 1,80 | 94,70 | 98,20 |

La model card indica que la cuantización INT8 mantiene la precisión de FP32 con un margen inferior al 0,05 %, reduce el uso de RAM ~60 % y acelera la inferencia en CPU entre un 35 % y un 40 %. No se han publicado comparaciones con otros modelos ASR persa en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. En GPU solo se usaría un runtime ONNX con ejecución CUDA, no documentado en la model card.
- RAM estimada: el paquete INT8 completo ocupa ~110 MB; con overhead de runtime, un proceso de inferencia típico requiere del orden de cientos de MB, no especificado con precisión.
- GPU recomendadas: no disponibles; el modelo no las requiere.
- Cabe en cualquier CPU de consumo, Raspberry Pi, móvil Android/iOS y entornos edge.
- Opciones de despliegue: sherpa-onnx (CLI `sherpa-onnx-offline`, API Python `OfflineRecognizer.from_transducer`), binarios Android/iOS, Flutter, Node.js y WebAssembly. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un transducer ASR).
- Latencia y throughput: RTF < 0,05 en CPU estándar (10 s de audio en menos de 0,5 s); INT8 un 35–40 % más rápido que FP32 en CPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks ni especificaciones de modelos ASR persa comparables (por ejemplo, variantes Whisper ajustadas a persa o modelos de k2-fsa/icefall para farsi). Por tanto, la comparativa cuantitativa se indica como no disponible.

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Persian Zipformer-Transducer ASR (este) | ~65,3 M | audio 16 kHz, 80-dim log-mel | Apache 2.0 | ONNX FP32/INT8 | Hugging Face + sherpa-onnx |
| Alternativas ASR persa comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo reconoce persa (fa); no es multilingüe y no se documentan otros idiomas.
- Es un modelo ASR offline: no está diseñado para streaming en tiempo real ni para tool calling, agentes o razonamiento multi-paso.
- El WER en FLEURS es del 25,73 %, lo que indica degradación en audio de dominio abierto, ruidoso o con acentos no representados en el entrenamiento; el rendimiento del 5,30 % en el Studio Reading Corpus refleja un dominio limpio y controlado.
- Riesgo de errores en nombres propios, términos técnicos y números; el vocabulario BPE de 1.024 unidades es limitado.
- La restauración de ZWNJ es heurística y puede introducir errores tipográficos en casos ambiguos.
- No se documentan sesgos específicos ni evaluación de robustez ante ruido, pero al entrenarse con Common Voice y FLEURS hereda los sesgos de composición de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los datasets de entrenamiento (Common Voice 17.0 y FLEURS) para obligaciones de atribución.
- No hay garantía de soporte ni mantenimiento por parte del autor; el repositorio tiene 0 descargas y 2 likes en el momento de la consulta.
- No se publican datos de calibración de confianza ni de detección de silencio/no-voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramin-mahmoodi/persian-zipformer-asr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ramin-mahmoodi/persian-zipformer-asr-demo
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Documentación sherpa-onnx para Android: https://k2-fsa.github.io/sherpa/onnx/android/index.html
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
