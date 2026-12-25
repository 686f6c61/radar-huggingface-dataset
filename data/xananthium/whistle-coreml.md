# Xananthium/whistle-coreml

## Resumen

Whistle CoreML es una conversión independiente del modelo de reconocimiento automático del habla Whistle de Cactus Compute, empaquetada en formato Core ML con un runner nativo en Swift para ejecutar transcripción completamente offline en iPhone, iPad y Mac. La desarrolla Digital Disconnections (publicada bajo el usuario Xananthium) y no depende del runtime original de Cactus ni de cuentas externas.

El modelo resuelve la transcripción de voz en local con un consumo reducido: el paquete principal `cq-v2` ocupa 20,45 MB en disco (16,49 MB en ZIP) y procesa audio mono a 16 kHz. Soporta siete idiomas (inglés, español, alemán, francés, italiano, neerlandés y polaco) con una ventana de audio de 8 segundos y 96 pasos de decodificación.

Es relevante ahora porque ofrece una alternativa privada y sin conexión para dictado y subtitulado en el ecosistema Apple, con resultados de error por palabra (WER) de 11,88 % en inglés y 10,98 % en español sobre un subconjunto de FLEURS, cercanos a los del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conversión Core ML del modelo Whistle de Cactus Compute) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de 8 segundos y 96 pasos de decodificación) |
| Tipos de cuantizacion | cq (cq-v2), int4, lut4, int8, lut6, mixed y full |
| Idiomas soportados | inglés, español, alemán, francés, italiano, neerlandés y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes ML, más tokenizer.json, mel.f32 y engrams.cq2) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna, número de parámetros ni proceso de entrenamiento en la información proporcionada. La model card indica que todos los exports parten de los mismos pesos desplegados de Whistle de Cactus Compute, y que la conversión a Core ML aplica normalización de frames reales, máscaras para excluir padding y una búsqueda empaquetada del historial de tokens. Las cachés de atención usan float16 y los logits permanecen en float32.

El decoder funciona con una pasada de vista previa que selecciona un candidato y una pasada final por defecto que considera hasta tres. Los formatos cq, int4, lut4, int8, lut6, mixed y full se conservan para usuarios existentes; el estudio de cuantización original (v0.1) empleó un conjunto de pruebas y un decoder distintos.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, español, alemán, francés, italiano, neerlandés y polaco.
- Procesamiento de audio mono a 16 kHz con normalización de frames.
- Transcripción offline sin cuenta ni runtime de Cactus.
- Vista previa en directo durante el dictado, seleccionando un candidato por frame.
- Soporte de imports de audio y exportación local de texto en la app de escritorio WhistleMac.
- Dictado mediante atajo global configurable (hold-to-talk) y copia al portapapeles opcional.
- Ejecución en iPhone, iPad y Mac (iOS/iPadOS 18 y macOS 15 o posteriores).

## Casos de uso

- Dictado en macOS: WhistleMac permite activar el micrófono con un atajo global (hold-to-talk), mostrar vistas previas en vivo y copiar el texto al portapapeles de forma opcional, todo sin conexión.
- Transcripción privada en iPhone e iPad: el modelo se ejecuta on-device sin enviar audio a servidores, adecuado para notas de voz personales o profesionales con requisitos de confidencialidad.
- Importación y exportación de audio en escritorio: la app de escritorio admite imports de audio y exportación local de texto, útil para convertir grabaciones existentes a transcripciones.
- Subtitulado de clips cortos: con ventana de 8 segundos y 96 pasos de decodificación, resulta adecuado para piezas de menos de 8 segundos o segmentadas previamente.
- Integración en apps Swift nativas: el runner en Swift v0.2+ permite integrar transcripción en apps propias sin dependencias externas, incluyendo tokenizer.json, mel.f32 y engrams.cq2 en el mismo directorio.
- Evaluación de modelos de voz en el ecosistema Apple: el repositorio incluye benchmarks FLEURS y scripts de conversión en `source`, útiles para investigar cuantización en Core ML.
- Pruebas de candidatos múltiples: la pasada final con hasta tres candidatos es apropiada cuando se prioriza la precisión sobre la latencia en escenarios offline.

## Benchmarks y rendimiento

Resultados sobre los 309 clips (220 inglés, 89 español) de FLEURS de entre 20 ms y 8 segundos, con el idioma indicado por clip:

| Idioma | Grabaciones | Palabras de referencia | WER Core ML por defecto | WER Whistle original | Omisiones Core ML |
|---|---:|---:|---:|---:|---:|
| Inglés | 220 | 3.662 | 11,88 % | 11,61 % | 36 (0,98 %) |
| Español | 89 | 1.202 | 10,98 % | 11,31 % | 18 (1,50 %) |

El WER contabiliza sustituciones, palabras extra y palabras omitidas. En inglés, los 435 errores incluyen 342 sustituciones, 36 omisiones y 57 inserciones. El desglose detallado está en `Results/README.md` y el CSV en `english-spanish.csv`. No hay resultados publicados para los otros cinco idiomas soportados en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 20,45 MB para `cq-v2` (16,49 MB en ZIP); el repositorio completo ocupa 0,4 GB.
- Sistemas objetivo: iOS/iPadOS 18 y macOS 15 o posteriores.
- Plataforma: Apple Silicon (Mac y dispositivos iOS citados en la model card).
- VRAM y memoria: no disponible; la model card advierte de que la preparación inicial de Core ML puede usar mucha más memoria que el tamaño de descarga, y que el pico de memoria y rendimiento en directo en iPhone/iPad aún requieren validación en dispositivo.
- Despliegue: paquetes Core ML con runner Swift v0.2+; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son opciones para modelos de texto, no aplicables a este ASR en Core ML).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whistle CoreML (este) | ASR slim en Core ML | 8 s de audio, 96 pasos | 7 | Apache 2.0 | Hugging Face + GitHub |
| Cactus-Compute/whistle | ASR original | no disponible | no disponible | Apache 2.0 (según NOTICE) | Hugging Face |
| mrfakename/whistle-ONNX | ASR port a ONNX | no disponible | no disponible | Apache 2.0 (según NOTICE) | Hugging Face |

Los detalles de parámetros, contextos y rendimiento de las alternativas no están disponibles en la información proporcionada. El WER publicado por Whistle CoreML es comparable al del original (11,88 % frente a 11,61 % en inglés; 10,98 % frente a 11,31 % en español).

## Limitaciones y advertencias

- La ventana de 8 segundos y 96 pasos de decodificación pueden dividir discurso continuo.
- El ruido puede producir texto falso; conviene revisar transcripciones importantes.
- Los resultados de FLEURS son de clips cortos leídos en voz alta y no predicen precisión conversacional, calidad con auriculares ni rendimiento en teléfono.
- La preparación inicial de Core ML puede usar mucha más memoria que el tamaño de descarga.
- El rendimiento en directo con micrófono y la memoria pico en iPhone/iPad aún no están validados en dispositivo.
- Solo son compatibles iOS/iPadOS 18 y macOS 15 o superiores.
- Licencia Apache 2.0: se permite uso comercial, pero debe incluirse la licencia y el aviso NOTICE.
- Idiomas soportados: inglés, español, alemán, francés, italiano, neerlandés y polaco; no se garantiza calidad en idiomas fuera de esa lista.
- Requiere audio mono a 16 kHz.
- El repositorio no incluye audio de evaluación ni texto de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xananthium/whistle-coreml
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Port ONNX: https://huggingface.co/mrfakename/whistle-ONNX
- Repositorio GitHub: https://github.com/Digital-Disconnections-LTD/whistle-coreml
- App de escritorio WhistleMac: https://github.com/Digital-Disconnections-LTD/whistle-coreml/tree/main/WhistleMac
- Benchmarks: https://github.com/Digital-Disconnections-LTD/whistle-coreml/tree/main/Results
- Desglose detallado: https://github.com/Digital-Disconnections-LTD/whistle-coreml/blob/main/Results/README.md
- CSV de resultados: https://huggingface.co/Xananthium/whistle-coreml/blob/main/english-spanish.csv
- Checksums y tamaños: https://huggingface.co/Xananthium/whistle-coreml/blob/main/downloads.json
- Guía de conversión: https://github.com/Digital-Disconnections-LTD/whistle-coreml/tree/main/source
- Lanzamiento v0.2.0: https://github.com/Digital-Disconnections-LTD/whistle-coreml/releases/download/v0.2.0/whistle-coreml-cq-v0.2.0.zip
- Estudio de cuantización original: https://github.com/Digital-Disconnections-LTD/whistle-coreml/blob/main/Results/v0.1.md
- Swift v0.2: https://github.com/Digital-Disconnections-LTD/whistle-coreml/tree/v0.2.0/Swift
- Carpeta cq-v2: https://huggingface.co/Xananthium/whistle-coreml/tree/main/cq-v2
- Web de Digital Disconnections: https://digitaldisconnections.com/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
