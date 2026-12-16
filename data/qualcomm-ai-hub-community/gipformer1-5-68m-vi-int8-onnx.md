# qualcomm-ai-hub-community/gipformer1.5-68m-vi-int8-onnx

## Resumen

Gipformer 1.5 68M (Vietnamese ASR) es un paquete compacto de reconocimiento automatico del habla (ASR) para vietnamita, distribuido en formato ONNX cuantizado a INT8. Lo publica la organizacion `qualcomm-ai-hub-community` a partir del modelo base `g-group-ai-lab/gipformer1.5-68M-rnnt` (revision `dd9227dc`, licencia MIT), empaquetado y evaluado en dispositivos Snapdragon reales (`SM8650` y `SM8850`) como base abierta del proyecto HexaVoice (OneVoice AI Challenge 2026).

El modelo emplea una arquitectura Zipformer-RNNT (transducer) con unos 68 millones de parametros, dividida en encoder acustico, red de prediccion y joiner. El paquete completo ocupa aproximadamente 70,5 MB, con el encoder INT8 concentrando 68 MB, lo que lo hace apto para inferencia completamente offline en movil. Se integra mediante `sherpa-onnx` y esta orientado a despliegue en el dispositivo, no a servidor.

Su relevancia actual radica en que ofrece un ASR vietnamita abierto, con licencia MIT y precision verificada (WER del 4,53% en VIVOS y del 5,66% en FLEURS-vi test con INT8), ejecutandose en menos de 300 ms por utterance en hardware Snapdragon de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-RNNT (transducer: encoder + decoder stateless + joiner) |
| Parametros totales | ~68 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (pesos cuantizados; se reportan tambien metricas de referencia FP32) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer (RNN-T) compuesto por tres redes: un encoder acustico Zipformer de 68 MB en INT8, una red de prediccion (decoder) stateless de 1,2 MB y un joiner de 1,0 MB. El vocabulario se gestiona con BPE y un modelo SentencePiece (`bpe.model`, `bpe.vocab`, `tokens.txt`), lo que permite decodificacion greedy o beam search con hotwords. El tipo de modelo declarado en `sherpa-onnx` es `zipformer2`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF o DPO; la model card no detalla el procedimiento de entrenamiento del modelo base. La innovacion destacable de este repositorio es el empaquetado y la cuantizacion INT8 verificada en dispositivo: la degradacion frente a FP32 es de solo +0,18 puntos de WER en `hexavoice-dev-v1` (5,62% a 5,80%) y +0,17 puntos en `hexavoice-test-v1` (5,49% a 5,66%).

## Capacidades

- Reconocimiento automatico del habla en vietnamita, en modo offline.
- Decodificacion greedy y beam search con soporte de hotwords mediante vocabulario BPE/SentencePiece.
- Ejecucion en CPU en dispositivo (`provider="cpu"`, `num_threads` configurable).
- Integracion nativa con `sherpa-onnx` (`OfflineRecognizer.from_transducer`).
- Paquete optimizado para Snapdragon 8 Gen 3 (`SM8650`) y Snapdragon 8 Elite Gen 5 (`SM8850`).
- No incluye vision, audio generativo, tool calling ni modo de razonamiento; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado y transcripcion offline en aplicaciones moviles Android: el paquete de ~70 MB cabe en el APK y se ejecuta sin conexion en menos de 300 ms por utterance, adecuado para notas de voz y mensajeria.
- Subtitulado en tiempo real de audio en vietnamita: con un RTF p50 de 0,027 en `SM8850` (37x mas rapido que tiempo real), permite transcripcion continua de streams de audio con margen amplio.
- Asistentes de voz en el dispositivo: al combinarse con TTS y traduccion en el mismo dispositivo (como en el stack HexaVoice), sirve como etapa de entrada de voz en pipelines de asistente local.
- Atencion al cliente en vietnamita con procesamiento local: la licencia MIT permite integrarlo en productos comerciales sin restricciones de uso, manteniendo los datos de audio en el dispositivo.
- Transcripcion de reuniones y entrevistas: la decodificacion con hotwords permite adaptar el reconocimiento a nombres propios y terminologia de dominio sin reentrenar.
- Sistemas de voz embebidos en automocion o IoT con Snapdragon: el bajo consumo de memoria (paquete de 70,5 MB) y la ejecucion en CPU lo hacen viable en dispositivos con recursos limitados.
- Evaluacion e investigacion en ASR vietnamita: al ser un modelo abierto con metricas publicadas en VIVOS y FLEURS-vi, sirve como linea base reproducible para comparativas.

## Benchmarks y rendimiento

Metricas de WER en vietnamita (decodificacion greedy, `sherpa-onnx 2.0.1`, textnorm v2):

| Benchmark | FP32 WER | INT8 WER | Notas |
|---|---:|---:|---|
| `hexavoice-dev-v1` (FLEURS-vi dev, 128 clips) | 5,62% | 5,80% | Cascada en dispositivo SM8850: 5,88% |
| `hexavoice-test-v1` (FLEURS-vi test, 267 clips) | 5,49% | 5,66% | Delta INT8 de +0,17 puntos |
| `VIVOS` test (760 clips) | no disponible | 4,53% | Habla vietnamita real |

Rendimiento en dispositivo (Qualcomm Device Cloud, APK offline):

| Dispositivo | Configuracion | Latencia p50 | RTF p50 |
|---|---|---:|---:|
| Snapdragon 8 Elite Gen 5 (`SM8850`) | Android 16, `sherpa-onnx 2.0.1`, 4 hilos | ~251 ms | 0,027 (37x tiempo real) |
| Snapdragon 8 Gen 3 (`SM8650`) | Android 14, modo avion | <300 ms | no disponible |

En `SM8650` el modelo se ejecuta completamente offline junto a MiLMMT-1B MT y Supertonic-3 Hexagon NPU TTS con un RSS total de la aplicacion inferior a 2,5 GB.

## Requisitos de hardware

- VRAM/RAM: el paquete INT8 ocupa ~70,5 MB en disco; el encoder es de 68 MB, el decoder 1,2 MB y el joiner 1,0 MB. No se especifica el pico de memoria en ejecucion, aunque el stack completo de la app en `SM8650` se mantiene por debajo de 2,5 GB de RSS.
- GPU recomendadas: no requiere GPU; la model card indica `provider="cpu"` con `num_threads=4`. Esta validado en Snapdragon 8 Gen 3 (`SM8650`) y Snapdragon 8 Elite Gen 5 (`SM8850`).
- Cabe en hardware consumer y movil: si, es su objetivo principal; el tamano de ~70 MB lo hace viable en cualquier dispositivo movil moderno.
- Opciones de despliegue: `sherpa-onnx` (API `OfflineRecognizer.from_transducer`, `model_type="zipformer2"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR ONNX.
- Latencia y throughput: ASR p50 de ~251 ms y RTF p50 de 0,027 en `SM8850` con 4 hilos; menos de 300 ms por utterance en `SM8650`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos ASR vietnamitas. Los unicos puntos de referencia son las metricas del propio modelo frente a su version FP32 (delta INT8 de +0,17 a +0,18 puntos de WER).

| Modelo | Parametros | Contexto | WER vietnamita | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gipformer 1.5 68M INT8 ONNX (este) | ~68 M | no disponible | 4,53% VIVOS; 5,66% FLEURS-vi test | MIT | Hugging Face |
| Gipformer 1.5 68M RNNT FP32 (base) | ~68 M | no disponible | 5,49% FLEURS-vi test | MIT | Hugging Face |
| Otras alternativas ASR vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta vietnamita (`vi`); no hay capacidades multilingues declaradas.
- Es un modelo exclusivamente ASR: no genera texto, no hace razonamiento, no soporta tool calling ni vision.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede producir sustituciones o inserciones en audio ruidoso o con acentos no representados; no se documentan sesgos especificos.
- La version INT8 degrada ligeramente la precision frente a FP32 (+0,17 a +0,18 puntos de WER), aunque el impacto es pequeno.
- El fine-tune industrial `HexaASR` de HexaVoice es propietario y no esta incluido; este repositorio solo publica el modelo base limpio con licencia MIT.
- No se documentan limites de duracion de audio, ni comportamiento en streaming (el recognizer es `OfflineRecognizer`).
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda conservar la atribucion al modelo base y al empaquetado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/gipformer1.5-68m-vi-int8-onnx
- Modelo base: https://huggingface.co/g-group-ai-lab/gipformer1.5-68M-rnnt
- `sherpa-onnx`: no se proporciona enlace en la informacion disponible
- Paper, blog o demo: no disponible
