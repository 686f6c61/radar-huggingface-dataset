# Vana-Labs/stt-lapillus-v3-armenian

## Resumen

`Vana-Labs/stt-lapillus-v3-armenian` es una exportacion ONNX cuantizada en INT8 del modelo de reconocimiento automatico del habla (ASR) Lapillus v3, especializado en armenio oriental. El modelo original fue creado por Davit Ghazaryan mediante fine-tuning de Lapillus v1 sobre datos privados, y Vana Labs ha convertido su rama RNN-T a grafos ONNX separados con cuantizacion dinamica por canal, sin entrenamiento adicional, para ejecucion local sobre CPU.

La arquitectura subyacente es un FastConformer hibrido de NVIDIA con rama RNN-T (no incluye la rama CTC en esta exportacion). El modelo acepta audio mono a 16 kHz y produce transcripciones con puntuacion y mayusculas, con un vocabulario de 1.024 tokens. En 932 grabaciones del conjunto FLEURS en armenio obtiene un WER del 10,50% en Apple M5 y del 10,49% en Intel Xeon, frente al 11,03% y 11,05% del baseline de NVIDIA con el mismo limite de tres simbolos por paso.

Es relevante porque demuestra que un ASR de calidad para un idioma de bajos recursos puede ejecutarse en CPU con un paquete de unos 138 MB, lo que habilita despliegues locales en aplicaciones de atencion al cliente o transcripcion sin depender de GPU ni de servicios en la nube. El repo ocupa 0,1 GB y la licencia es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con rama RNN-T (exportacion ONNX del modelo hibrido de NVIDIA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por frame de 10 ms, factor de subsampling 8, estados de [1, batch, 640]) |
| Tipos de cuantizacion | INT8 dinamica con signo por canal |
| Idiomas soportados | armenio (codigo `hy`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`, `nemo80.onnx`) |

## Arquitectura y entrenamiento

El modelo es un FastConformer (conformer con subsampling de tipo fast) de NVIDIA, originalmente hibrido CTC/RNN-T, del que Vana Labs ha exportado unicamente la rama RNN-T a dos grafos ONNX: un encoder con 512 canales de salida (132.229.419 bytes) y un decoder conjuntivo que contiene el predictor recurrente y la red joint (6.057.556 bytes). El extractor de caracteristicas `nemo80.onnx` (89.473 bytes) opera con 80 bandas. El vocabulario tiene 1.024 tokens mas un token blank en el indice 1024, y coincide byte a byte con el del bundle de NVIDIA fijado por Vana Labs.

Lapillus v3 se creo por fine-tuning de Lapillus v1 sobre datos privados, segun la model card original. Vana Labs no realizo entrenamiento adicional: solo exporto los grafos ONNX y aplico cuantizacion INT8 dinamica con signo por canal. La decodificacion es RNN-T voraz (greedy) con un maximo de tres simbolos emitidos por paso del encoder; el frame shift es de 10 ms y el factor de subsampling es 8. La exportacion no incluye rama CTC, modelo de lenguaje externo, rescoring ni identificacion de hablante.

## Capacidades

- Reconocimiento automatico del habla en armenio oriental sobre audio mono a 16 kHz.
- Transcripcion con puntuacion y mayusculas (caracteristica experimental segun la model card).
- Ejecucion local en CPU mediante ONNX Runtime o `onnx-asr`.
- Decodificacion RNN-T voraz con hasta tres simbolos por paso del encoder.
- Extraccion de caracteristicas integrada (80 bandas) mediante `nemo80.onnx`.
- No incluye deteccion de hablante, diarizacion, modelo de lenguaje externo ni rescoring.
- No soporta tool calling ni capacidades de agente (es un modelo puramente ASR).

## Casos de uso

- Atencion al cliente en armenio: transcripcion de llamadas de centros de contacto con el modelo ejecutandose en CPU en el propio servidor, lo que reduce costes y evita enviar audio a terceros; el tamaño de 138 MB facilita el despliegue en contenedores pequenos.
- Subtitulado y transcripcion de contenido en armenio: procesado por lotes de grabaciones claras de voz, con la ventaja de que el modelo produce puntuacion y mayusculas directamente.
- Aplicaciones de escritorio y moviles sin GPU: integracion mediante ONNX Runtime en entornos donde no hay acelerador disponible, aprovechando que el modelo cabe en CPU y usa INT8.
- Transcripcion de notas de voz o grabaciones de reunion en entornos con hardware modesto: util para prototipos y herramientas internas, aunque la model card advierte que el rendimiento puede degradarse con solapamiento de hablantes o cambios de idioma.
- Evaluacion y benchmarking de ASR en armenio: el repositorio incluye scripts de verificacion (`tests/check.py`) y resultados por grabacion (`tests/fleurs.csv`) que permiten reproducir las mediciones de WER.
- Pipelines de investigacion en idiomas de bajos recursos: punto de partida para comparar cuantizacion INT8 frente a FP16/FP32 o para fine-tuning posterior sobre dominios especificos.

## Benchmarks y rendimiento

| Prueba | NVIDIA (baseline) | Lapillus v3 |
|---|---:|---:|
| Apple M5, Tetro CPU, 932 clips | 11,03% WER | 10,50% WER |
| Intel Xeon, ONNX Runtime CPU, 932 clips | 11,05% WER | 10,49% WER |
| Apple M5, 538 s de audio, mediana de 3 ejecuciones | 6,83 s | 5,30 s |
| Intel Xeon, misma muestra de tiempo | 26,70 s | 19,13 s |
| Apple M5, segunda muestra de 551 s | 9,41 s | 7,54 s |
| Tamaño de cinco ficheros de runtime (MB) | 136,58 | 138,39 |

Los resultados corresponden a grabaciones de lectura en armenio oriental; los tiempos excluyen carga del modelo y decodificacion de audio. El baseline es la exportacion INT8 de NVIDIA (`Vana-Labs/stt-fastconformer-armenian`) con el mismo limite de tres simbolos.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta pensado para ejecutarse en CPU con ONNX Runtime o `onnx-asr`; el paquete completo de cinco ficheros ocupa unos 138 MB.
- GPU no necesaria; no hay datos publicados sobre aceleracion en GPU.
- Cabe en cualquier equipo consumer y tambien en dispositivos con recursos limitados, dado el tamaño de ~138 MB en INT8.
- Despliegue soportado por `onnx-asr==0.13.0` y ONNX Runtime; el repo incluye un script de verificacion `tests/check.py` (Python 3.12 para la transcripcion, Python 3.11 o superior para solo verificar ficheros y puntuaciones).
- Latencia medida: 5,30 s para 538 s de audio en Apple M5 (mediana de tres ejecuciones) y 19,13 s en Intel Xeon para la misma muestra. En una segunda muestra de 551 s en Apple M5, 7,54 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | WER (FLEURS, 932 clips) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `Vana-Labs/stt-lapillus-v3-armenian` | FastConformer RNN-T ONNX INT8 | no disponible | 10,50% / 10,49% | CC BY 4.0 | Hugging Face |
| `Vana-Labs/stt-fastconformer-armenian` (baseline NVIDIA) | FastConformer hibrido ONNX INT8 | no disponible | 11,03% / 11,05% | segun repositorio original (no disponible) | Hugging Face |
| `davitlive5/Lapillus-v3` | FastConformer RNN-T (NeMo) | no disponible | no disponible | no disponible | Hugging Face |
| `davitlive5/Lapillus-v1` | FastConformer RNN-T (NeMo) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo linaje; no se han encontrado otros modelos ASR en armenio en la informacion disponible.

## Limitaciones y advertencias

- El AVISO de la model card indica que el conversor esta en fase experimental y que el texto devuelto incluye puntuacion y mayusculas de forma experimental.
- En habla corta y silenciosa el modelo puede devolver texto vacio; se documenta un segmento con palabras reconocibles que se transcribio como vacio en una reproduccion.
- El rendimiento medido corresponde a grabaciones de lectura en armenio oriental; los resultados pueden diferir en reuniones, con hablantes solapados, en armenio occidental o en conversaciones con cambio de idioma.
- No incluye rama CTC, modelo de lenguaje externo, rescoring ni identificacion de hablante.
- El modelo no realiza entrenamiento adicional sobre este artefacto: los sesgos del modelo base se heredan sin cambios.
- Licencia CC BY 4.0: permite uso comercial con atribucion, enlace a la licencia e indicacion de cambios; no implica endorsement.
- La primera ejecucion larga en Mac en el conjunto de pruebas tuvo cargas en competencia y Lapillus tardo mas que el baseline en ese caso particular.
- No se ha publicado informacion sobre sesgos demograficos ni sobre calidad en otros dialectos del armenio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vana-Labs/stt-lapillus-v3-armenian
- Modelo original Lapillus v3: https://huggingface.co/davitlive5/Lapillus-v3
- Revision especifica de Lapillus v3 congelada: https://huggingface.co/davitlive5/Lapillus-v3/tree/a1f152f32b06c808e330b1d675f3dab6a28aaefc
- Modelo original Lapillus v1: https://huggingface.co/davitlive5/Lapillus-v1
- Modelo base de NVIDIA: https://huggingface.co/nvidia/stt_hy_fastconformer_hybrid_large_pc
- Baseline de NVIDIA para comparacion: https://huggingface.co/Vana-Labs/stt-fastconformer-armenian
- Revision fijada del bundle de NVIDIA: https://huggingface.co/Vana-Labs/stt-fastconformer-armenian/tree/ec92cef52199c3874681321b13853e8fe602d23f
- Proyecto Tetro: https://github.com/VanaLabs/tetro
- Herramientas de conversion y extraccion de caracteristicas: https://github.com/istupakov/onnx-asr/tree/6febc4401ccc0a3adeb22b022b75e0d509a1f3f2
- Articulo FastConformer: https://arxiv.org/abs/2205.12446
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentacion adicional en el repositorio: `TESTS.md`, `ONNX_MODEL_SHA256.txt`, `tests/fleurs.csv`, `tests/check.py`, `conversion/README.md`, `ONNX-ASR-LICENSE.txt`
