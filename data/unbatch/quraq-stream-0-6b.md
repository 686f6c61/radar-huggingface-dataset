# unbatch/quraq-stream-0.6b

## Resumen

Quraq-Stream-0.6B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Unbatch, empresa especializada en procesamiento de voz para lenguas de Asia Central. El modelo esta disenado para transcripcion en tiempo real de audio en kazajo, ruso e ingles, con soporte especifico para habla con mezcla de idiomas (code-switching) y audio telefonico de 8 kHz. Deriva del encoder de `nvidia/parakeet-tdt-0.6b-v3`, al que se ha aplicado un ajuste fino con una nueva cabeza CTC y un vocabulario propio.

Con 609.981.441 parametros y un tamano de checkpoint de 2,4 GB, el modelo ocupa entre 2 y 2,5 GB de memoria GPU durante la inferencia, lo que lo hace viable en GPU de consumo. En una NVIDIA H200 procesa un chunk de 320 ms de audio en aproximadamente 21 ms de computo en modo de decodificacion fragmentada. Su principal valor diferencial es el manejo de habla mixta kazajo-ruso, donde supera ampliamente a Whisper large-v3-turbo (38,9% frente a 80,6% de WER en `tim2190_cs`).

El modelo se distribuye bajo licencia CC-BY-4.0 y se publica junto con una exportacion ONNX FP32 (opset 17) y el codigo de inferencia en el repositorio `github.com/unbatch/quraq`. No es compatible con los pipelines estandar de `transformers`: requiere el paquete `quraq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de parakeet-tdt-0.6b-v3 ajustado con cabeza CTC (no se especifica si el encoder es Conformer o FastConformer) |
| Parametros totales | 609.981.441 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming por chunks de 320 ms) |
| Tipos de cuantizacion | FP32 (exportacion ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Kazajo (kk), ruso (ru), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo parte del encoder de `nvidia/parakeet-tdt-0.6b-v3`, que se somete a un ajuste fino y se le anade una cabeza CTC nueva con vocabulario propio (token blank en el indice 1024, decodificable con `onnx/spm.model`). La entrada son caracteristicas log-mel de 128 bins junto con una mascara de atencion; la salida son logits CTC y sus longitudes. El uso de CTC en lugar de TDT permite decodificacion fragmentada con baja latencia, adecuada para streaming.

El entrenamiento utilizo 1.480,6 horas de audio, todas con licencias que permiten uso comercial: 525,0 h de kazajo de `govnejri/kazakh_speech_mfa_punctuation` (MIT), 497,5 h de ruso e ingles de `espnet/yodas-granary` (CC-BY-3.0), 98,8 h de kazajo de `farabi-lab/kazakh-stt` (AFL-3.0), 79,5 h de ruso de `Vikhrmodels/ToneBooks` (Apache-2.0), 59,8 h de ruso de `bond005/sova_rudevices` (CC-BY-4.0), 207,3 h de clips empalmados o unidos de las fuentes anteriores y 12,6 h de frases sinteticas generadas con Qwen3-TTS. Los conjuntos `InflexionLab/Aralas` y `Joarnixon/open-stt-calls` se reservaron unicamente para evaluacion. No se documenta el uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en kazajo, ruso e ingles con deteccion automatica del idioma.
- Manejo de code-switching (habla que mezcla kazajo y ruso dentro de la misma conversacion).
- Generacion de puntuacion y mayusculas en la salida.
- Decodificacion en streaming por chunks de 320 ms con baja latencia (21 ms de computo por chunk en H200).
- Robustez en audio telefonico de 8 kHz y audio de dispositivos moviles ruidosos.
- Exportacion ONNX para despliegue fuera de PyTorch (coincidencia con PyTorch dentro de 1,3e-5).
- Servidor compatible con OpenAI mediante `quraq.serve_bridge`.
- No soporta tool calling, agentes, vision ni audio de entrada distinto al ASR.

## Casos de uso

- Transcripcion de llamadas telefonicas en kazajo y ruso: el modelo esta entrenado especificamente con audio de 8 kHz simulado y llamadas reales (`open_calls_ru`), por lo que mantiene un WER de 36,0% y 16,6% en esos escenarios, donde Whisper large-v3-turbo obtiene 31,2% y 8,4% respectivamente.
- Subtitulado en directo de reuniones bilingues kazajo-ruso: el soporte de code-switching reduce el WER a 38,9% en `tim2190_cs` frente a 80,6% de Whisper, lo que lo hace util para entornos laborales donde los hablantes alternan idiomas.
- Atencion al cliente automatizada en centros de llamadas de Kazakhstan: con 0,6B de parametros y 2-2,5 GB de VRAM, se puede desplegar en una GPU de consumo por instancia y procesar llamadas concurrentes con baja latencia.
- Transcripcion de podcasts y contenido multimedia mixto: aunque el WER es alto en podcasts ruidosos (64,3% en `aralas_test_disjoint`), sigue siendo significativamente mejor que Whisper (128,2%) en ese tipo de contenido.
- Sistemas de dictado y notas medicas o legales con revision humana: la puntuacion y mayusculas automaticas facilitan la lectura, aunque el autor advierte explicitamente de que no debe usarse sin revision humana en decisiones medicas o legales.
- Integracion en pipelines de transcripcion on-premise mediante ONNX: la exportacion FP32 con opset 17 permite ejecutar el modelo en entornos sin PyTorch o con requisitos de portabilidad.
- Prototipado de asistentes de voz en kazajo: al ser un modelo pequeno y con licencia CC-BY-4.0, se puede usar comercialmente en productos derivados citando la autoria.

## Benchmarks y rendimiento

Word error rate (menor es mejor). Todos los modelos eligen el idioma automaticamente. El scorer ignora puntuacion y mayusculas.

| Conjunto de prueba | Descripcion | Quraq-Stream-0.6B | Quraq-1.7B | Whisper large-v3-turbo |
|---|---|---:|---:|---:|
| `fleurs_kk` | Kazajo, lectura | 17,2% | **11,4%** | 22,4% |
| `tel8k_fleurs_kk` | Kazajo, telefono 8 kHz | 26,3% | **17,3%** | 39,6% |
| `farabi_kk` | Kazajo, movil | 21,1% | **12,4%** | 20,8% |
| `fleurs_ru` | Ruso, lectura | 12,3% | 7,1% | **5,4%** |
| `tel8k_fleurs_ru` | Ruso, telefono 8 kHz | 16,6% | 11,1% | **8,4%** |
| `sova_ru` | Ruso, dispositivos ruidosos | 21,3% | **18,1%** | 19,4% |
| `open_calls_ru` | Ruso, llamadas reales | 36,0% | **30,7%** | 31,2% |
| `fleurs_en` | Ingles, lectura | 12,7% | **4,9%** | 5,3% |
| `tim2190_cs` | Kazajo + ruso mezclado | 38,9% | **26,1%** | 80,6% |
| `tel8k_tim2190_cs` | Mezclado, telefono 8 kHz | 45,5% | **32,1%** | 83,5% |
| `aralas_test_disjoint` | Podcasts, mezclado | 64,3% | **59,1%** | 128,2% |

`tel8k` indica las mismas grabaciones pasadas por una linea telefonica simulada de 8 kHz. El WER puede superar el 100% cuando el modelo anade palabras extra. Frente a Whisper, este modelo es mejor en kazajo leido y habla mezclada, esta a la par en `farabi_kk` y es peor en ruso e ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: 2 a 2,5 GB de memoria GPU en FP32 (segun el autor).
- GPU recomendadas: NVIDIA H200 para maxima eficiencia (21 ms de computo por chunk de 320 ms); cualquier GPU con al menos 3 GB de VRAM libre puede ejecutar el modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090, RTX 3090, RTX 4070, RTX 3060 (12 GB) o incluso modelos con 4 GB o mas de VRAM.
- Opciones de despliegue: paquete `quraq` con PyTorch (runtime `QuraqStreamModelRuntime`), servidor compatible con OpenAI via `python -m quraq.serve_bridge`, y exportacion ONNX (opset 17) para runtimes ONNX. No es compatible con `transformers` pipelines.
- Latencia y throughput estimados: 21 ms de computo por chunk de 320 ms en una NVIDIA H200 en decodificacion fragmentada. No se publican cifras de throughput concurrente ni latencias en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto / modo | WER kk (FLEURS) | WER ru (FLEURS) | WER mixto (`tim2190_cs`) |
|---|---|---|---|---|---|---|---|
| Quraq-Stream-0.6B | 0,6B | kk, ru, en | CC-BY-4.0 | Streaming por chunks de 320 ms | 17,2% | 12,3% | 38,9% |
| Quraq-1.7B | ~1,7B | kk, ru, en | no disponible | no disponible | 11,4% | 7,1% | 26,1% |
| Whisper large-v3-turbo | no disponible | multilingue | no disponible | offline | 22,4% | 5,4% | 80,6% |

La ventaja diferencial de Quraq-Stream-0.6B es el streaming con baja latencia y el code-switching en habla mezclada kazajo-ruso. Su principal desventaja frente a Whisper large-v3-turbo es la precision en ruso e ingles leido, y frente a Quraq-1.7B es inferior en todos los conjuntos de prueba.

## Limitaciones y advertencias

- Su WER es superior al de Quraq-1.7B en todos los conjuntos de prueba y superior al de Whisper large-v3-turbo en ruso e ingles.
- En habla rapida puede omitir letras o palabras cortas: el modelo escribira como maximo 12,5 piezas de palabra por segundo.
- El habla mezclada y los podcasts ruidosos son escenarios dificiles: los WER llegan al 64,3% en `aralas_test_disjoint`. Ademas, `tim2190_cs` solo contiene 31 clips, por lo que sus cifras son aproximadas.
- Riesgo de alucinacion: el WER puede superar el 100% cuando el modelo anade palabras que no existen en el audio.
- No debe usarse sin revision humana en decisiones medicas, legales o similares.
- No es cargable mediante pipelines de `transformers`: requiere el paquete `quraq` y un runtime especifico.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribucion al autor (Unbatch) y a los datos de entrenamiento correspondientes.
- No se documentan sesgos linguisticos especificos ni el comportamiento en lenguas distintas de kazajo, ruso e ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unbatch/quraq-stream-0.6b
- Repositorio de codigo, gateway y evaluacion: https://github.com/unbatch/quraq
- Documentacion de benchmarks: https://github.com/unbatch/quraq/blob/main/docs/BENCHMARKS.md
- Documentacion de entrenamiento: https://github.com/unbatch/quraq/blob/main/docs/TRAINING.md
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo de mayor precision (Quraq-1.7B): https://huggingface.co/unbatch/quraq-1.7b
- Sitio del autor: https://unbatch.dev
- Conjunto de datos `govnejri/kazakh_speech_mfa_punctuation`: https://huggingface.co/datasets/govnejri/kazakh_speech_mfa_punctuation
- Conjunto de datos `espnet/yodas-granary`: https://huggingface.co/datasets/espnet/yodas-granary
- Conjunto de datos `farabi-lab/kazakh-stt`: https://huggingface.co/datasets/farabi-lab/kazakh-stt
- Conjunto de datos `Vikhrmodels/ToneBooks`: https://huggingface.co/datasets/Vikhrmodels/ToneBooks
- Conjunto de datos `bond005/sova_rudevices`: https://huggingface.co/datasets/bond005/sova_rudevices
