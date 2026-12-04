# ruisv/rcdl-paraformer

## Resumen

rcdl-paraformer es un paquete de modelos compilados para el reconocimiento automático de voz (ASR) en mandarín, derivado del modelo Paraformer-large de FunASR (Alibaba DAMO Academy) y adaptado específicamente para la NPU del SoC Rockchip RK3588 / RK3588S. El autor, ruisv, distribuye los tres componentes del modelo (encoder, predictor CIF y decoder) en formato `.rknn` (compilados con rknn-toolkit2 2.3.2) y en formato `.rnpu` (compilados con el compilador propio de RCDL), ambos en fp16 y listos para cargar sin necesidad de exportar desde ONNX ni de instalar el toolkit de Rockchip.

La relevancia de este modelo es práctica: elimina la fricción de desplegar ASR en placas de bajo consumo con NPU integrada, ofreciendo un pipeline zero-copy donde NPU, RGA y VPU trabajan conjuntamente a través de la librería RCDL (C++17 / Python). El modelo subyacente es un transformer no autorregresivo con vocabulario de 8404 tokens, pensado para frases cortas (hasta 24 segundos por llamada).

Se trata de un modelo de nicho, orientado a desarrolladores que trabajan con hardware Rockchip en entornos edge. No es un modelo de propósito general ni compite en benchmarks de ASR a gran escala; su valor está en la portabilidad y en la reproducibilidad exacta de las transcripciones respecto a FunASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo (Paraformer-large) con encoder SANM, predictor CIF y decoder |
| Parametros totales | no disponible (repo de 1.0 GB; pesos distribuidos en tres etapas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 24 segundos de audio por llamada (400 frames LFR); hasta 100 tokens de salida |
| Tipos de cuantizacion | fp16 (unica precision publicada) |
| Idiomas soportados | chino mandarin (zh) |
| Licencia | FunASR Model License (funasr-model-license), redistribuible con atribucion |
| Formato de pesos | `.rknn` (runtime librknnrt) y `.rnpu` (runtime propio de RCDL); vocabulario en JSON y estadisticas CMVN en `.mvn` |

## Arquitectura y entrenamiento

El modelo es Paraformer-large, un sistema ASR no autorregresivo que sustituye la decodificacion secuencial por un mecanismo de integracion y disparo continuo (CIF, continuous integrate-and-fire). El encoder SANM procesa caracteristicas LFR de `[1,400,560]` y produce `[1,400,512]`; el predictor CIF genera pesos por frame `[1,401]` y un estado oculto `[1,401,512]`; el decoder emite logits `[1,100,8404]`. El vocabulario de 8404 tokens esta incluido en el repo.

Los datos de entrenamiento originales no se detallan en la informacion proporcionada; se remite al modelo upstream de FunASR. La innovacion tecnica de esta distribucion no esta en el entrenamiento sino en la compilacion: los tres stages se han portado a NPU Rockchip en fp16, con un detalle critico documentado por el autor: el flujo residual del encoder supera el rango de fp16 (65 504) en el ultimo tercio de los 49 bloques SANM, lo que produce NaN si se compila ingenuamente. La solucion aplicada escala el flujo residual y cada rama que se suma a el, ya que cada bloque lo lee a traves de una LayerNorm que es invariante a la escala. Sin este ajuste, CIF contaria cero tokens y todas las transcripciones saldrian vacias sin error visible.

## Capacidades

- Reconocimiento de voz en mandarin a partir de audio PCM16 mono a 16 kHz.
- Transcripcion de utterances de hasta 24 segundos por llamada, con hasta 100 tokens de salida.
- Deteccion de truncamiento mediante el flag `truncated` en el resultado.
- Integracion con VAD externo (`ruisv/rcdl-silero-vad`) para grabaciones largas, una utterance por llamada.
- Dos backends de ejecucion intercambiables: `.rknn` sobre librknnrt y `.rnpu` sobre el runtime propio de RCDL, con conmutacion mediante la variable de entorno `RCDL_OPEN_NPU=1`.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo thinking.
- Capacidad multilingue limitada al chino mandarin.

## Casos de uso

- Subtitulado local en dispositivos edge: integracion en grabadoras o camaras con RK3588 que transcriben audio en el propio dispositivo sin enviar datos a la nube, aprovechando la NPU y el pipeline zero-copy de RCDL.
- Asistentes de voz embebidos: transcripcion de comandos cortos en mandarin para sistemas de control domestico o industrial sobre placas RK3588S, con una latencia de 0,76 s por utterance de 2,7-3,9 s.
- Transcripcion de reuniones en hardware de bajo consumo: combinacion con el VAD de Silero para segmentar audio largo y transcribir cada segmento por separado.
- Verificacion de pipelines TTS: el autor demuestra que una frase sintetizada por `rcdl-matcha-tts` se transcribe de vuelta a su texto original, util para tests de regresion en sistemas de sintesis.
- Despliegue en entornos sin conectividad: al no requerir librknnrt en la variante `.rnpu`, solo el driver rknpu del kernel de la placa, facilita instalaciones en campo.
- Prototipado de ASR en protoboard: permite evaluar la calidad de Paraformer-large en hardware Rockchip antes de comprometerse con un despliegue mayor, con transcripciones identicas a las de FunASR.
- Investigacion en eficiencia de NPU: los tiempos medidos (encoder 339,8 ms, decoder 51,8 ms por llamada en un nucleo NPU) sirven como referencia para estudios de rendimiento en RK3588S.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Los datos de rendimiento medidos por el autor son los siguientes:

| Metrica | Valor |
|---|---|
| Utterance de 2,7-3,9 s a texto | 0,76 s (0,50 s de encoder) |
| Encoder por llamada (un nucleo NPU, RK3588S, relojes fijos) | 339,8 ms |
| Decoder por llamada | 51,8 ms |
| Clip de referencia AISHELL-1 (4 clips) | Identico a FunASR, caracter por caracter |
| Frase sintetizada por rcdl-matcha-tts | Se transcribe de vuelta a su texto |
| Version medida | librknnrt 2.3.2, driver NPU 0.9.8 |

Nota: el tiempo es el de la ventana fija de 24 s, por lo que un comando corto cuesta lo mismo que una frase larga.

## Requisitos de hardware

- Hardware objetivo: Rockchip RK3588 o RK3588S con NPU integrada; sistema linux-aarch64.
- VRAM: no aplica; se ejecuta en la NPU del SoC, no en GPU discreta.
- Memoria del repo: 1,0 GB en total; el encoder `.rknn` ocupa 318,4 MB, el decoder 118,3 MB y el predictor 2,3 MB; las variantes `.rnpu` son ligeramente mayores (356,7 MB, 135,8 MB y 1,5 MB).
- GPU recomendadas: no aplica; no se ejecuta en A100, H100 ni RTX 4090.
- Consumer GPU: no aplica; el modelo no esta pensado para GPU de consumo.
- Opciones de despliegue: RCDL 0.3.0 o superior (via conda desde `mirrors.ruis.ai/conda`), con `ParaformerAsr.from_files`; variante `.rknn` sobre librknnrt 2.3.2 o variante `.rnpu` sobre el runtime propio de RCDL sin librknnrt.
- Latencia y throughput: 0,76 s por utterance de 2,7-3,9 s; encoder a 339,8 ms y decoder a 51,8 ms por llamada en un nucleo NPU de RK3588S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcdl-paraformer | no disponible (repo 1,0 GB) | 24 s de audio | zh | FunASR Model License | Hugging Face, compilado para RK3588 |
| FunASR Paraformer-large (upstream) | no disponible | no disponible | zh | FunASR Model License | ModelScope, pesos originales |
| Whisper (variantes) | 39M-1550M segun variante | 30 s de audio | multilingue | MIT | Hugging Face, amplia comunidad |
| Silero VAD | no disponible | no aplica (VAD) | no aplica | MIT | Hugging Face, complementario |

La comparacion con Whisper es solo orientativa: Whisper es multilingue y de proposito general, mientras que rcdl-paraformer esta especializado en mandarin y compilado para un SoC concreto. No se dispone de datos comparativos de WER entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino mandarin; no hay capacidades multilingues.
- Ventana fija de 24 s por llamada: audio mas largo requiere segmentacion previa con VAD, y el coste computacional de un comando corto es el mismo que el de una frase larga.
- Maximo de 100 tokens de salida por llamada; utterances con mas texto se truncan y deben detectarse mediante el flag `truncated`.
- Requiere hardware Rockchip RK3588 / RK3588S; no es portable a otras plataformas sin recompilacion.
- La variante `.rnpu` exige RCDL 0.3.0 o superior y el driver rknpu del kernel de la placa.
- Riesgo de transcripciones vacias silenciosas si se compila el encoder en fp16 sin el escalado del flujo residual documentado por el autor.
- Licencia FunASR Model License: permite uso, copia, modificacion y redistribucion, incluido comercial, siempre que se mantenga la atribucion a la fuente, autores y nombre del modelo.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni robustez ante ruido o acentos en la informacion disponible.
- El modelo no tiene fila en la tabla de benchmarks de RCDL; los datos de rendimiento proceden del changelog y de mediciones puntuales del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-paraformer
- Modelo upstream en ModelScope: https://modelscope.cn/models/iic/speech_paraformer-large-contextual_asr_nat-zh-cn-16k-common-vocab8404
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentacion del runtime NPU propio: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Licencia FunASR Model License: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- VAD complementario: https://huggingface.co/ruisv/rcdl-silero-vad
- TTS complementario: https://huggingface.co/ruisv/rcdl-matcha-tts
