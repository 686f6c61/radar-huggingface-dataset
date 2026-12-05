# Reza2kn/Shenava-Rizeh-v1.6-Diarization

## Resumen

Shenava-Rizeh-v1.6-Diarization es un modulo de diarizacion de hablantes (identificar quien habla y cuando) construido sobre el reconocedor de voz persa Shenava Rizeh v1.6, desarrollado por el autor independiente Reza2kn. No es un modelo autonomo de ASR, sino una cabeza de hablante de solo 3,5 M de parametros que reutiliza las primeras capas del encoder de Rizeh (embedding y stacks 0-1), donde la identidad del hablante aun esta presente. El resultado es que una sola pasada del encoder produce transcripcion y caracteristicas de hablante de forma simultanea, con un coste conjunto de unos 63 M de parametros frente a los aproximadamente 160 M que supondria anadir un diarizador independiente de 100 M.

El modelo resuelve un problema concreto en el ecosistema persa: la diarizacion de conversaciones reales (llamadas telefonicas, programas de radio) con hasta 4 hablantes, en un formato desplegable en CPU y dispositivos Apple. Combina un frontend ONNX ligero con un sistema de cache de hablantes disenado para audio largo, que mantiene la numeracion de cada voz a lo largo de grabaciones de varios minutos. Los pesos se distribuyen en ONNX (fp32 e int8) y CoreML (fp16), con un tamano de repositorio de 0,6 GB.

La relevancia actual radica en su eficiencia: alcanza un DER (Diarization Error Rate) a nivel de trama del 9,7% en conversaciones largas en persa con hablantes no vistos en entrenamiento, frente al 46% del mismo sistema sin la cache de hablantes, y supera ampliamente a diarizadores genericos de mayor tamano como Nemotron-3-Diarization (100 M) en conversaciones simuladas (7,6-8,1% frente a 21,2%). Esta pensado para integrarse en pipelines de ASR persa ya existentes sin duplicar el coste computacional del encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de diarizacion sobre encoder Zipformer (Rizeh v1.6); frontend + head en ONNX/CoreML |
| Parametros totales | 3,5 M (head) + 6,6 M (frontend); encoder_spk reutiliza el encoder de Rizeh v1.6 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de 40 s (30 s en CoreML); audio largo mediante cache de hablantes por chunks |
| Tipos de cuantizacion | fp32, int8 (ONNX); fp16 con reducciones fp32 (CoreML) |
| Idiomas soportados | Persa (fa) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | ONNX (.onnx, .int8.onnx), CoreML (.mlpackage), script de referencia diarize.py |

## Arquitectura y entrenamiento

La arquitectura sigue un esquema tipo Sortformer: una cabeza ligera de 3,5 M de parametros que consume las caracteristicas `spk_feats` (tensor de forma 1 x T x 640 a 50 Hz) extraidas de las capas tempranas del encoder Zipformer de Rizeh v1.6. El frontend opcional (6,6 M) ejecuta solo embed + stack 0 + stack 1 para producir esas caracteristicas sin correr el ASR completo. La cabeza genera `probs` (1 x ceil(T/2) x 4), es decir, actividad por hablante cada 40 ms, numerando a los hablantes por orden de primera aparicion. El encoder de Rizeh permanece congelado durante el entrenamiento; solo se entrena la cabeza.

Los datos de entrenamiento incluyen conversaciones persas simuladas a partir de 3.535 hablantes de Common Voice, 420 grabaciones reales de telefonia y llamadas etiquetadas por nvidia/Nemotron-3-Diarization, fondos de musica y ruido (MUSAN y un conjunto de setar persa solista), y ejemplos en el formato de cache de hablantes. La funcion de perdida es BCE de tipo arrival-order al estilo Sortformer. La innovacion tecnica clave es la cache de hablantes: para audio largo, el sistema procesa chunks de 40 s (30 s en CoreML) y antepone a cada chunk los 8 s mas confiables de cada hablante ya escuchado, de modo que un hablante cacheado conserva su numero y una voz nueva recibe el siguiente libre. La cache se reconstruye a partir de las tramas de un solo hablante con alta confianza de cada chunk.

## Capacidades

- Diarizacion de hablantes ("quien habla y cuando") para hasta 4 hablantes por grabacion.
- Deteccion de actividad de voz (pipeline_tag: voice-activity-detection).
- Salida en formato RTTM y modo de relleno de pausas (gap < 2 s) estilo retransmision.
- Integracion con ASR: `encoder_spk` produce `encoder_out` (transcripcion) y `spk_feats` en una sola pasada, con transcripciones identicas en 30/30 clips de prueba.
- Modo diarizacion sin ASR mediante `frontend.onnx` + `head.onnx`.
- Ejecucion en CPU (onnxruntime, 4 hilos) y en GPU de Apple via CoreML (iOS 16+).
- Manejo de audio largo mediante cache de hablantes por chunks.
- Tolerancia a musica instrumental y ruido de fondo (el canto no se trata como hablante).
- Cuantizacion int8 disponible para reducir coste.

## Casos de uso

- Transcripcion con atribucion de hablante en llamadas telefonicas: el sistema procesa chunks de 40 s con cache de hablantes y permite saber que operador o cliente dijo cada frase, con un DER del 7,5% en conversaciones reales de telefonia.
- Analisis de programas de radio persas (por ejemplo Golha): diarizacion de los primeros 90 s con relleno de pausas para separar locutores, asumiendo la limitacion de 4 hablantes y etiquetas gruesas.
- Pipelines de ASR persa existentes en sherpa-onnx: sustituir `encoder.onnx` por `encoder_spk.onnx` sin cambiar el resto del pipeline, obteniendo diarizacion a coste cero de parametros adicionales y transcripciones identicas.
- Subtitulado o indexacion de reuniones y entrevistas de hasta 4 participantes: la cache mantiene la numeracion de hablantes a lo largo de grabaciones de 3-7 min, facilitando la generacion de transcripciones etiquetadas por voz.
- Aplicaciones moviles de iOS: despliegue en CoreML (iOS 16+, CPU+GPU) con 63 ms por 30 s para `encoder_spk` y 6 ms para la cabeza, adecuado para procesamiento en dispositivo.
- Moderacion y analisis de calidad en centros de llamadas: deteccion de turnos de palabra y actividad por hablante para medir tiempos de respuesta y solapamientos.
- Investigacion en diarizacion de bajo recurso para persa: base ligera (3,5 M) y reproducible para experimentar con caches y esquemas Sortformer.

## Benchmarks y rendimiento

DER a nivel de trama, sin collar, contando todos los hablantes. Menor es mejor.

| Prueba | Este modelo | Notas |
|---|---|---|
| Conversaciones largas: 16 grabaciones de 3-7 min, 2-4 hablantes de Common Voice persa no vistos en entrenamiento (fp32) | 9,7% (recuento de hablantes correcto en 11/16) | int8: 9,8%; sin cache: 46% |
| Conversaciones reales de telefonia (80 ventanas reservadas, etiquetas de nvidia/Nemotron-3-Diarization) | 7,5% (recuento correcto en 73/80) | - |
| Conversaciones simuladas, <= 90 s, 24 streams | 7,6-8,1% | Nemotron-3-Diarization (100 M): 21,2% |
| Programas de radio Golha, primeros 90 s, relleno de pausas < 2 s | 26,6% | Nemotron-3: 33,8%; etiquetas gruesas que cuentan cantantes |

Velocidad: 108x tiempo real en CPU (onnxruntime, 4 hilos, frontend + head). En un M2 con CoreML en GPU: 63 ms por 30 s para `encoder_spk`, mas 6 ms para la cabeza.

## Requisitos de hardware

- VRAM/CPU: el modelo es muy ligero (3,5 M + 6,6 M parametros); cabe holgadamente en cualquier CPU moderna y en GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con onnxruntime. En Apple Silicon, CoreML en GPU (M2 y superiores) ofrece 63 ms por 30 s para `encoder_spk`.
- Cabe en GPU de consumo: si, en cualquier GPU (incluso integradas), aunque el diseno prioriza CPU.
- Opciones de despliegue: onnxruntime (CPU), CoreML (iOS 16+, CPU+GPU), script `diarize.py` de referencia con numpy + onnxruntime + soundfile, integracion en sherpa-onnx sustituyendo `encoder.onnx`.
- Latencia y throughput: 108x tiempo real en CPU con 4 hilos; 63 ms + 6 ms por ventana de 30 s en M2 con CoreML.
- Nota: las builds CoreML int4 y el Neural Engine no estan soportados (el compilador ANE rechaza estos grafos); usar CPU+GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | DER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava-Rizeh-v1.6-Diarization | 3,5 M (head) + 6,6 M (frontend) | 40 s por chunk + cache | 9,7% (largas), 7,5% (telefonia) | GPL-3.0-or-later | Hugging Face (ONNX/CoreML) |
| nvidia/Nemotron-3-Diarization | 100 M | No disponible | 21,2% (simuladas), 33,8% (Golha) | No disponible | Hugging Face |
| Diarizador generico de ~100 M anadido a Rizeh | ~100 M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Maximo de 4 hablantes por grabacion; con 5 o mas personas (programas completos de Golha, paneles) se fusionan algunas voces.
- Solo persa (fa); no soporta otros idiomas.
- La musica instrumental se tolera, pero el canto no se trata como hablante; las etiquetas de Golha son gruesas y cuentan cantantes, lo que infla el DER en esa prueba.
- La cache de hablantes es critica: sin ella el DER sube al 46% en conversaciones largas.
- Las builds CoreML int4 y el Neural Engine no estan soportados; usar CPU+GPU.
- Licencia GPL-3.0-or-later: el uso comercial implica obligaciones de copyleft (distribucion del codigo fuente bajo la misma licencia).
- Riesgo de confusion de hablantes en audio con solapamientos fuertes o voces muy similares; el recuento de hablantes no fue correcto en 5 de 16 grabaciones largas.
- Modelo derivado de Rizeh v1.6; hereda las limitaciones del ASR base en cuanto a calidad de transcripcion y dominio.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6-Diarization
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Repositorio tinyasr (base de construccion): https://github.com/dkaraush/tinyasr
- nvidia/Nemotron-3-Diarization (referencia y etiquetado): https://huggingface.co/nvidia/Nemotron-3-Diarization
- Mozilla Common Voice: https://commonvoice.mozilla.org
- MUSAN: https://www.openslr.org/17/
- Razavipour/persian-solo-setar: https://huggingface.co/Razavipour/persian-solo-setar
