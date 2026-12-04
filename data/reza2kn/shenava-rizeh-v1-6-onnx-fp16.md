# Reza2kn/Shenava-Rizeh-v1.6-ONNX-fp16

## Resumen

Shenava-Rizeh-v1.6-ONNX-fp16 es la exportación a formato ONNX con pesos en precisión fp16 del modelo de reconocimiento automático del habla (ASR) Shenava Rizeh v1.6, desarrollado por Reza2kn. Se trata de un modelo transducer de arquitectura Zipformer2, orientado principalmente al reconocimiento de voz en persa (farsi), con soporte secundario de inglés, empaquetado para su uso con la librería sherpa-onnx en modo offline.

El modelo está pensado para inferencia en GPU y otros entornos que aprovechan fp16, manteniendo entradas y salidas en fp32. Su tamaño es reducido: el encoder ocupa 119 MB, el decoder 3 MB y el joiner 2 MB, con un vocabulario de 2.080 tokens. Esto lo hace adecuado para despliegues ligeros, embebidos o de borde, siempre que se disponga de un runtime compatible con ONNX.

La relevancia de esta variante radica en su integración directa con el ecosistema sherpa-onnx, que facilita el despliegue en producción sin necesidad de frameworks pesados. El modelo base incluye además otras distribuciones (int4 para el motor tinyasr, versiones CoreML, tract en Rust, y un módulo de diarización), lo que lo convierte en una familia coherente para tareas de voz en persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transducer, encoder-decoder-joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (esta variante); fp32, int8 e int4 en otras distribuciones de la familia |
| Idiomas soportados | Persa (fa), ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX (encoder.fp16.onnx, decoder.fp16.onnx, joiner.fp16.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer2, implementada en k2-fsa/icefall (Apache-2.0), en configuración transducer con tres componentes separados: encoder, decoder y joiner. Esta variante ONNX conserva la interfaz de la versión sherpa-onnx del mismo modelo, con pesos en fp16 y entradas/salidas en fp32, lo que permite ejecutarlo en GPUs y runtimes que aceleran fp16.

Según la model card, los modelos originales se entrenaron principalmente sobre YODAS v3 (CC BY 3.0), un corpus multilingüe de voz. El modelo base y el motor tinyasr derivan de dkaraush/tinyasr. La model card menciona también recitaciones de poesía de Ganjoor como material de audio. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (poco habituales en ASR). La conversión a fp16 se realizó con onnxconverter_common manteniendo los tipos de E/S (keep_io_types).

## Capacidades

- Reconocimiento automático del habla (ASR) offline en persa, con soporte secundario de inglés.
- Decodificación con modified_beam_search y max_active_paths configurable (por ejemplo, 4).
- Integración nativa con sherpa-onnx mediante OfflineRecognizer.from_transducer.
- Ejecución en GPU y runtimes con soporte fp16, manteniendo E/S en fp32.
- Compatible con el ecosistema de la familia Shenava Rizeh: versiones streaming, CoreML, tract (Rust) y un módulo de diarización (3,5 M de parámetros sobre este encoder).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de audio en persa en servidores con GPU: el modelo, al estar en fp16, aprovecha la aceleración hardware y puede procesar lotes de audio offline con sherpa-onnx.
- Subtitulado y generación de actas de reuniones en farsi: la decodificación offline permite transcribir grabaciones completas con un pipeline sencillo basado en OfflineRecognizer.
- Asistentes de voz embebidos: el reducido tamaño del encoder (119 MB) y del decoder/joiner (3 y 2 MB) facilita su inclusión en dispositivos con recursos limitados que soporten ONNX.
- Indexación y búsqueda de contenido audiovisual en persa: la transcripción previa permite construir índices de texto sobre archivos de audio o vídeo.
- Investigación en ASR de bajos recursos: al ser un modelo ligero con licencia GPL-3.0 y código de entrenamiento disponible en la familia, sirve como base para experimentos y ajustes finos.
- Diarización de hablantes combinada: usando el módulo Shenava-Rizeh-v1.6-Diarization sobre este mismo encoder se puede identificar quién habla en cada momento en grabaciones multihablante.
- Procesamiento de poesía y recitaciones persas: el entrenamiento incluye recitaciones de Ganjoor, lo que puede mejorar la transcripción de este tipo de contenido.

## Benchmarks y rendimiento

La model card indica que la versión fp32 obtiene 4,20 en la métrica "official TT" (mitad de validación reservada, sin modelo de lenguaje). No se proporcionan resultados desglosados de WER/CER por conjunto de evaluación ni comparaciones con otros modelos en la información disponible.

| Metrica | Resultado | Condiciones |
|---|---|---|
| Official TT | 4,20 | Version fp32, held-out half, sin LM |

## Requisitos de hardware

- VRAM estimada: muy baja; el conjunto de pesos fp16 suma aproximadamente 124 MB, por lo que la inferencia cabe en GPUs de gama baja e incluso en entornos con poca memoria.
- GPU recomendadas: cualquier GPU con soporte fp16 (por ejemplo, RTX 4090, A100, H100) para maximizar throughput; también funciona en GPUs integradas o de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con soporte ONNX Runtime.
- Opciones de despliegue: sherpa-onnx (OfflineRecognizer), ONNX Runtime; la familia incluye alternativas CoreML, tract (Rust) y tinyasr para CPU/WASM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría (ASR en persa con Zipformer/transducer) que permitan una comparación rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia GPL-3.0-or-later: el uso comercial implica obligaciones de copyleft; conviene revisar la compatibilidad con el producto antes de integrarlo.
- El modelo está orientado principalmente al persa; el soporte de inglés es secundario y no se detalla su calidad.
- No se documentan sesgos específicos, pero al entrenarse sobre YODAS v3 y recitaciones de Ganjoor puede reflejar los dominios y acentos de esas fuentes.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR, especialmente en audio ruidoso o con acentos no representados.
- No se especifican la longitud máxima de audio ni las condiciones de contexto; la variante es offline (no streaming).
- Esta variante fp16 requiere un runtime con soporte fp16; para CPU pura pueden ser preferibles las versiones int8/int4 o fp32 de la familia.
- No se han publicado métricas detalladas de WER/CER por conjunto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-ONNX-fp16
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Version sherpa-onnx (offline + streaming, fp32/int8/int4): https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-sherpa-onnx
- Version tract streaming (Rust): https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-tract-streaming
- Version CoreML fp16: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-fp16
- Version CoreML iOS15 fp16 (streaming): https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-CoreML-iOS15-fp16
- Version diarizacion: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-Diarization
- Motor y modelo base tinyasr: https://github.com/dkaraush/tinyasr
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Repositorio k2-fsa/icefall (arquitectura Zipformer2): https://github.com/k2-fsa/icefall
