# timmyboy26/parakeet-tdt-0.6b-v3-LiteRT-NPU

## Resumen

Parakeet TDT 0.6B v3 LiteRT NPU es una conversión del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA, empaquetado en formato LiteRT/TFLite y compilado ahead-of-time para aceleradores NPU de Qualcomm y MediaTek. Lo publica el usuario `timmyboy26` (LLM Hub) como reemplazo directo de las builds de `litert-community/parakeet-tdt-0.6b-v3`, corrigiendo un fallo de desbordamiento en float16 que afectaba a determinados SoCs.

El problema que resuelve es concreto: el encoder FastConformer contiene 120 capas LayerNorm cuyas entradas alcanzan sumas de cuadrados de hasta ~1.3e9, muy por encima del máximo de float16 (65504). En NPUs que ejecutan el grafo en float16 esto provoca salidas NaN en Snapdragon 8 Elite o salidas idénticas para cualquier audio en Dimensity 9400/9500. La solución aplicada escala las entradas de cada LayerNorm por potencias de dos (de 1/16 a 1/2048, elegidas por calibración) antes de la capa, sin reentrenar nada.

Es relevante porque permite ejecutar un modelo ASR de 0.6B parámetros íntegramente en la NPU de dispositivos móviles de gama alta, con latencias de 1,8 a 2,4 segundos para 13 segundos de audio, algo útil para transcripción on-device con privacidad y sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decoder TDT (Token-and-Duration Transducer), grafo stateful con estado LSTM |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 5 s (500 frames de 10 ms); estado recurrente entre ventanas |
| Tipos de cuantizacion | float32 parcheado para seguridad en float16; compilacion NPU con posibles conversiones internas a float16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (LiteRT), un fichero por SoC, ~1,26 GB cada uno |

## Arquitectura y entrenamiento

El modelo base es un FastConformer (variante de Conformer con atencion subsampled) acoplado a un decoder TDT para reconocimiento de voz end-to-end. La build publicada no reentrena ni modifica pesos: parte de `parakeet_tdt_0.6b_v3_5s_f32_stateful.tflite` de litert-community (commit `3ce205a`), aplica un parche (`make_fp16_safe.py`) que escala entradas de LayerNorm por potencias de dos y compila ahead-of-time con `ai-edge-litert` 2.3.0. Para MediaTek se usa el NeuroPilot SDK de `ai-edge-litert-sdk-mediatek` 2.3.0 y para Qualcomm QAIRT 2.50.0.

El grafo es "bare": no incluye front-end de audio ni tokenizer. La aplicacion debe aportar el front-end log-mel de 128 bins (pre-enfasis 0.97, FFT de 512 puntos, ventana Hann de 25 ms, hop de 10 ms, normalizacion por banda, 500 frames por ventana de 5 s), la decodificacion greedy TDT y el tokenizer de `nvidia/parakeet-tdt-0.6b-v3`. En CPU, el modelo float32 parcheado coincide con el original con un error de ~1e-3 en salidas del encoder en el rango -0,15 a 0,19.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) sobre audio en ventanas de 5 segundos con estado recurrente.
- Decodificacion TDT con prediccion conjunta de tokens y duraciones, gestionada por la aplicacion.
- Ejecucion integra en NPU de dispositivos moviles (Qualcomm Snapdragon 8 Elite y 8 Elite Gen 5; MediaTek Dimensity 9300, 9400 y 9500 verificados).
- Inferencia on-device sin conexion, adecuada para escenarios con requisitos de privacidad.
- No incluye tool calling, agentes, vision ni audio multimodal; es exclusivamente ASR.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion on-device en apps moviles: integracion del grafo LiteRT con `CompiledModel` en `Accelerator.NPU` para dictado o notas de voz sin enviar audio a la nube, con latencias de ~1,8 s por 13 s de audio en Dimensity 9300/9400.
- Subtitulado en directo de reuniones o clases: procesamiento por ventanas de 5 s con estado LSTM permite transcripcion continua en un telefono o tablet de gama alta.
- Asistentes de voz offline: el modelo alimenta un pipeline local de comando de voz sin dependencia de red, util en entornos industriales o sanitarios.
- Accesibilidad: transcripcion en tiempo real para personas con discapacidad auditiva en dispositivos Android con NPU compatible.
- Post-procesado de grabaciones en campo: dispositivos rugged con Snapdragon 8 Elite pueden transcribir audios largos por fragmentos de 5 s sin coste de servidor.
- Prototipado e investigacion en eficiencia: referencia para estudiar el impacto del desbordamiento float16 en LayerNorm y validar parches de escalado en aceleradores moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (WER, MMLU u otros). La model card solo aporta medidas de latencia en dispositivo:

| SoC | Dispositivo | Tiempo para 13 s de audio |
|---|---|---|
| MediaTek MT6989 (Dimensity 9300/9300+) | Galaxy Tab S10 Plus, Android 15 | 1,8 s |
| MediaTek MT6991 (Dimensity 9400/9400+) | Galaxy Tab S11, Android 16 | 1,8 s |
| MediaTek MT6993 (Dimensity 9500) | Galaxy Tab S12 Ultra, Android 17 | 2,2 s |
| Qualcomm SM8750 (Snapdragon 8 Elite) | Galaxy S25, Android 16 | 2,4 s |
| Qualcomm SM8850 (Snapdragon 8 Elite Gen 5) | Galaxy S26, Android 16 | 2,2 s |

## Requisitos de hardware

- Almacenamiento: ~1,26 GB por fichero TFLite (el repo completo ocupa 16,4 GB por incluir todas las variantes por SoC).
- NPU compatible verificada: MediaTek MT6989, MT6991, MT6993; Qualcomm SM8750, SM8850.
- Compiladas pero no verificadas en dispositivo: MT6877, MT6878, MT6897, MT6983, MT6985, MT8171, MT8188, MT8189.
- No soportadas: Snapdragon 8 Gen 1 (SM8450) sigue fallando con el parche; MT6879 no compila. Snapdragon 8 Gen 2/8 Gen 3 y Tensor G6 funcionan con las builds originales de litert-community.
- Runtime: LiteRT `CompiledModel` API 2.3.x con `Accelerator.NPU`; en Qualcomm se requieren las librerias QAIRT 2.50.
- No es un modelo para GPU de escritorio ni para vLLM/llama.cpp/Ollama; el despliegue es exclusivamente movil via LiteRT.
- Throughput estimado: aproximadamente 5,4x a 7,2x tiempo real segun el SoC (13 s de audio en 1,8-2,4 s).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| timmyboy26/parakeet-tdt-0.6b-v3-LiteRT-NPU | 0,6B | TFLite NPU | 5 s por ventana | CC-BY-4.0 | Hugging Face, builds por SoC |
| litert-community/parakeet-tdt-0.6b-v3 | 0,6B | TFLite | 5 s por ventana | CC-BY-4.0 | Hugging Face; falla en SM8750/MT6991/MT6993 |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | NeMo (no TFLite) | no disponible | CC-BY-4.0 | Hugging Face (modelo base) |
| Whisper small (referencia cualitativa) | ~0,24B | multiples | 30 s | MIT | amplia; no optimizado para NPU movil |

## Limitaciones y advertencias

- Solo se ha verificado transcripcion palabra por palabra en un dispositivo fisico por cada SoC listado; el resto de compilaciones no se han ejecutado.
- Snapdragon 8 Gen 1 (SM8450) no funciona con este parche y MT6879 no compila.
- En Qualcomm es obligatorio mantener buffers de entrada y salida separados por firma y copiar datos entre ellos; mezclar buffers o intercambiar estados LSTM rompe el despacho a mitad de decodificacion.
- El grafo no incluye front-end de audio ni tokenizer: una integracion incorrecta del log-mel (parametros exactos indicados) degrada la transcripcion.
- Riesgo de alucinacion propio de modelos ASR en audio ruidoso o con habla solapada; no disponible informacion sobre sesgos por idioma o acento.
- Idiomas soportados no documentados en esta ficha; conviene consultar la model card del modelo base NVIDIA.
- Licencia CC-BY-4.0 permite uso comercial con atribucion a NVIDIA NeMo, litert-community y LLM Hub; verificar los terminos del modelo base.
- El parche de escalado introduce un error de ~1e-3 en CPU frente al original; en NPU la precision efectiva depende de la conversion interna del compilador.

## Enlaces

- Hugging Face: https://huggingface.co/timmyboy26/parakeet-tdt-0.6b-v3-LiteRT-NPU
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Builds originales: https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3
- Repositorio del autor: https://github.com/timmyy123/LLM-Hub
- Ejemplo de pipeline ASR en LiteRT: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/speech_recognition
