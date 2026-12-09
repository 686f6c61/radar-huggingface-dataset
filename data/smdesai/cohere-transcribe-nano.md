# smdesai/cohere-transcribe-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) multilingue de 456 millones de parametros, desarrollado originalmente por Cohere y Cohere Labs. Esta ficha concreta corresponde a la conversion realizada por el usuario `smdesai` al formato Apple Core AI (`.aimodel`), pensada para ejecutarse integramente en la Apple Neural Engine (ANE) de dispositivos con iOS 27 o macOS 27 en adelante.

El modelo base emplea una arquitectura FastConformer encoder-decoder con dos cabezas de alineacion a nivel de palabra (una cabeza CTC en la capa 8 y una cabeza de fronteras de palabra con convolucion dilatada en la capa 18), lo que permite obtener marcas temporales precisas por palabra ademas de la transcripcion. Soporta 14 idiomas con deteccion automatica de idioma y dos modos de transcripcion: `clean` (texto limpio) y `verbatim` (transcripcion literal).

La relevancia de esta version radica en que toda la inferencia se ejecuta en la Neural Engine sin actividad de GPU ni Metal, lo que habilita transcripcion en segundo plano en dispositivos moviles con un consumo energetico reducido. El paquete recomendado (FP16 con paletizacion K-means de 8 bits) ocupa 535 MB y mantiene una tasa de error de palabra (WER) de solo 0,52% frente a la referencia FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder con cabezas duales de alineacion a nivel de palabra (CTC + convolucion dilatada) |
| Parametros totales | 456 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 10 s, 20 s y 35 s; KV cache de hasta 512 tokens en el decoder) |
| Tipos de cuantizacion | FP16 sin comprimir; FP16 + paletizacion K-means de 8 bits (group_size=16) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) + deteccion automatica de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI), `embed_tokens.bin` (FP16), tokenizers en JSON |

## Arquitectura y entrenamiento

El modelo base es un FastConformer encoder-decoder disenado para ASR. El encoder procesa espectrogramas log-Mel de 128 bins (16 kHz mono, `n_fft=512`, `win_length=400`, `hop_length=160`, preenfasis 0,97) y genera representaciones que el decoder autorregresivo consume paso a paso con atencion de grupo (GQA) y cache KV de hasta 512 tokens. Las dos cabezas de alineacion (CTC en la capa 8 y fronteras de palabra con `Conv1d` dilatada en la capa 18) permiten obtener timestamps por palabra mediante alineamiento forzado.

La conversion a Core AI introduce varias optimizaciones tecnicas para lograr el 100% de colocacion en ANE: normalizacion de residuos segura frente a desbordamiento FP16 (normalizacion por `max_abs` con `reciprocal`), permutacion de ejes de softmax para reducir en `dim=1`, expresion del GLU del Conformer mediante `chunk` + `sigmoid` con `BatchNorm1d` plegado en las convoluciones depthwise, descomposicion de la convolucion dilatada de la cabeza de alineacion en convoluciones 1x1 desplazadas, precalculo de K y V de la atencion cruzada por fragmento de audio, y lookup de embeddings y RoPE en el host para evitar `gather_nd`. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Transcripcion automatica del habla multilingue en 14 idiomas con deteccion automatica del idioma.
- Dos modos de transcripcion: `clean` (texto normalizado) y `verbatim` (transcripcion literal con muletillas y repeticiones).
- Marcas temporales a nivel de palabra mediante cabezas duales de alineacion (CTC + fronteras de palabra).
- Alineamiento forzado (forced alignment) para sincronizar transcripciones con audio.
- Procesamiento por fragmentos de audio de 10 s, 20 s y 35 s con pesos compartidos entre ellos.
- Ejecucion integra en Apple Neural Engine sin actividad de GPU ni Metal.
- Funcionamiento en segundo plano seguro en iOS 27 y macOS 27.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de la propia transcripcion.

## Casos de uso

- Transcripcion en segundo plano en apps iOS: el modelo se ejecuta integramente en la Neural Engine sin actividad de GPU, lo que permite grabar y transcribir reuniones o notas de voz mientras la app esta en background sin penalizar la bateria ni bloquear la GPU.
- Subtitulado automatico con timestamps: las dos cabezas de alineacion generan marcas temporales por palabra con una desviacion media de 1,02 ms frente a la referencia FP32, adecuado para generar subtitulos sincronizados en video.
- Actas de reuniones multilingues: con soporte de 14 idiomas y deteccion automatica, el modelo puede transcribir conversaciones en las que se alternan idiomas y producir actas en modo `clean`.
- Busqueda y analisis de audio en macOS: transcripcion local de grandes volumenes de audio sin enviar datos a la nube, gracias a la ejecucion on-device y a la licencia Apache 2.0.
- Alineamiento forzado de transcripciones existentes: el modo de alineamiento permite sincronizar guiones o transcripciones ya existentes con el audio para generar karaoke o resaltado en tiempo real.
- Asistentes de voz accesibles: integracion en apps de accesibilidad para convertir voz en texto en tiempo real en el dispositivo, con el paquete de 535 MB que cabe holgadamente en el almacenamiento de un iPhone.
- Herramientas de dictado en macOS: dictado por voz local y privado en aplicaciones de escritorio, con el modo `verbatim` para transcripcion literal de notas.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de 28 clips multilingues de FLEURS, comparando contra las salidas de referencia FP32 del modelo original en modo `clean` y `verbatim`:

| Variante | Unidad de computo | Coincidencia exacta (28 clips) | WER vs. referencia FP32 | Diferencia de timestamps (media / P95 / max) |
|---|---|---|---|---|
| `float16` | Apple Neural Engine | 26 / 28 (92,9%) | 0,39% | 1,02 ms / 0,00 ms / 90 ms |
| `float16_pal8g16` | Apple Neural Engine | 26 / 28 (92,9%) | 0,52% | 1,33 ms / 0,00 ms / 120 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en la Apple Neural Engine, no en GPU.
- Tamano en disco: 535 MB (variante recomendada `float16_pal8g16`) o 903,5 MB (variante `float16` sin comprimir).
- Hardware recomendado: dispositivos Apple Silicon con Neural Engine y iOS 27.0+ o macOS 27.0+.
- Cabe en consumer: si, en cualquier iPhone, iPad o Mac con Apple Silicon compatible con iOS 27 / macOS 27.
- Opciones de despliegue: Core AI (`.aimodel`) con los entrypoints `encode_10s`, `encode_20s`, `encode_35s`, `decoder_step`, `align_10s`, `align_20s` y `align_35s`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es especifico de Apple.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / ventana | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (esta ficha, Core AI) | 456 M | 14 | fragmentos de 10/20/35 s | Apache 2.0 | `.aimodel` (ANE) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 456 M | 14 | fragmentos de 10/20/35 s | Apache 2.0 | safetensors / HF Transformers |
| Whisper (variantes de tamano similar) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada, por lo que no se pueden establecer comparaciones de rendimiento fiables.

## Limitaciones y advertencias

- Requiere iOS 27.0+ o macOS 27.0+ y hardware Apple Silicon con Neural Engine; no es desplegable en otras plataformas ni en GPU tradicionales.
- El formato `.aimodel` es propietario de Apple, lo que limita la portabilidad del artefacto a otros entornos.
- Solo se evaluo sobre 28 clips multilingues de FLEURS; el rendimiento en dominios ruidosos, acentos marcados o audio de baja calidad no esta documentado.
- Riesgo de alucinacion en segmentos de silencio o ruido, comun en modelos ASR encoder-decoder; no se documenta mitigacion especifica.
- La ventana de audio esta limitada a fragmentos de 10, 20 o 35 segundos, lo que requiere segmentacion externa para audios largos.
- No se documentan sesgos por idioma, genero o acento en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original de Cohere Labs.
- El modelo no ofrece tool calling, agentes ni capacidades multimodales mas alla del audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smdesai/cohere-transcribe-nano
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
