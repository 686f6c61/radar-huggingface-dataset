# SpeechAntiSpoofingBenchmarks/RawBMamba

## Resumen

RawBMamba es un modelo de deteccion de deepfakes de audio (anti-spoofing) presentado en Interspeech 2024 por Chen et al. y empaquetado en este repositorio por SpeechAntiSpoofingBenchmarks para su evaluacion en la Arena de dicha organizacion. Opera directamente sobre la forma de onda cruda (raw waveform) mediante un front-end sinc/Res seguido de un backbone Mamba bidireccional (modelo de espacio de estados selectivo) con pooling por atencion y una cabeza de clasificacion con margen angular (A-softmax). El modelo devuelve una puntuacion donde un valor mayor indica mayor probabilidad de voz bona fide (autentica).

Con solo 720.180 parametros (0,72 M), RawBMamba es un modelo extremadamente compacto pensado para tareas de verificacion de locutor y deteccion de voz sintetica en entornos de recursos limitados. Su relevancia actual radica en que los modelos de espacio de estados (SSM) como Mamba ofrecen una alternativa eficiente a las arquitecturas transformer para modelar secuencias largas de audio, y este repositorio facilita la reproduccion de resultados de evaluacion en mas de veinte conjuntos de datos de referencia (ASVspoof2019, ASVspoof2021, ASVspoof5, InTheWild, ADD22, ADD2023, entre otros).

El repositorio incluye el checkpoint preentrenado `rawbmamba_best.pt`, el codigo de inferencia autocontenido (`mamba_ssm/`, `_net.py`, `rawbmamba.py`) y resultados detallados de EER (Equal Error Rate) por conjunto de datos. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba bidireccional (state-space model selectivo) con front-end sinc/Res, pooling por atencion y cabeza A-softmax |
| Parametros totales | 720.180 (0,72 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre la forma de onda cruda; la longitud depende del segmento de audio de entrada) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y checkpoint PyTorch `.pt`) |
| Idiomas soportados | no disponible (el modelo procesa senal de audio, no texto; el rendimiento depende del idioma del habla en los datasets de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | ONNX y PyTorch (`.pt`); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

RawBMamba procesa la forma de onda cruda del audio sin extraccion manual de caracteristicas. El front-end sinc/Res aplica filtros aprendibles tipo sincronizacion (sinc) combinados con capas residuales para transformar la senal temporal en una representacion adecuada. Sobre esa representacion actua un backbone Mamba bidireccional: dos pasadas (forward y backward) de un modelo de espacio de estados selectivo que captura dependencias temporales en ambas direcciones, algo especialmente util para detectar artefactos de sintesis que pueden aparecer en cualquier punto de la senal.

Tras el backbone, un mecanismo de pooling por atencion agrega la informacion temporal en un vector de representacion, y una cabeza con margen angular (A-softmax) produce la puntuacion final de autenticidad. La A-softmax introduce un margen angular en el espacio de caracteristicas que mejora la separacion entre clases bona fide y spoof. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo discriminativo de audio). El articulo de Interspeech 2024 (arXiv:2406.06086) y el repositorio de codigo original contienen la informacion completa de entrenamiento.

## Capacidades

- Deteccion de audio deepfake (anti-spoofing): clasifica una senal de audio como bona fide o spoof, devolviendo una puntuacion continua donde mayor valor indica mayor autenticidad.
- Operacion end-to-end sobre forma de onda cruda: no requiere extraccion manual de caracteristicas (MFCC, espectrogramas, etc.).
- Modelado temporal bidireccional: el backbone Mamba bidireccional captura dependencias en ambos sentidos del tiempo, util para detectar artefactos de sintesis distribuidos en la senal.
- Evaluacion en multiples dominios: el repositorio reporta resultados en mas de veinte conjuntos de datos (ASVspoof2019/2021/5, InTheWild, ADD22, ADD2023, CFAD, CD-ADD, CVoiceFake, DeepVoice, LibriSeVoc, SONAR, ArAD, DECRO, J-SPAW, ODSS, HABLA, DFADD, PyAra, XMAD, EmoSpoofTTS, LRLspoof).
- Inferencia via ONNX y PyTorch: el modelo se distribuye en formato ONNX y checkpoint PyTorch, facilitando el despliegue en distintos entornos.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo discriminativo especifico de audio.

## Casos de uso

- Verificacion de autenticidad en sistemas de autenticacion de voz (ASV): el modelo puede integrarse como modulo de deteccion de spoofing antes de la verificacion de locutor, rechazando audios sinteticos o replay que intenten suplantar la identidad. Su EER de 1,18 % en ASVspoof2019_LA lo hace adecuado para este escenario en condiciones de laboratorio.
- Moderacion de contenido en plataformas de audio: analizar clips subidos por usuarios para detectar voz generada por IA antes de su publicacion, usando la puntuacion continua como umbral configurable segun la politica de la plataforma.
- Deteccion de fraude telefonico: en centralitas o sistemas de atencion al cliente, analizar en tiempo real o en diferido las llamadas para identificar voces sinteticas empleadas en intentos de fraude o suplantacion.
- Evaluacion de modelos TTS y voice cloning: servir como metrica objetiva de calidad de deteccion al comparar la fidelidad de distintos generadores de voz, usando los resultados por dataset del repositorio como referencia.
- Investigacion en anti-spoofing: base reproducible para comparar nuevas arquitecturas (transformers, CNN, otros SSM) contra un baseline Mamba compacto con resultados publicados en multiples benchmarks.
- Despliegue en dispositivos con recursos limitados: con 0,72 M de parametros y exportacion ONNX, el modelo puede ejecutarse en CPUs, moviles o sistemas embebidos para deteccion local de audio sintetico sin depender de la nube.
- Filtrado en pipelines de datos de habla: descartar automaticamente muestras sinteticas de un corpus de entrenamiento para evitar contaminacion en el desarrollo de modelos ASR o TTS.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a EER % (Equal Error Rate, menor es mejor) sobre distintos conjuntos de evaluacion. Para EmoSpoofTTS y LRLspoof, que son spoof-only, se usa 1-SRR % en el umbral EER de DeepVoice.

| Dataset | EER % |
|---|---|
| ASVspoof2019_LA | 1,18 |
| ASVspoof2021_LA | 9,38 |
| ASVspoof2021_DF | 16,59 |
| ASVspoof5 | 37,94 |
| InTheWild | 47,82 |
| ADD22_eval_31 | 38,71 |
| ADD2023_track12_test_r1 | 39,58 |
| CFAD | 35,15 |
| CD-ADD | 50,21 |
| CVoiceFake_small | 49,18 |
| DeepVoice | 47,61 |
| LibriSeVoc | 38,34 |
| SONAR | 49,87 |
| ArAD | 46,07 |
| DECRO | 17,91 |
| J-SPAW_LA | 47,62 |
| ODSS | 52,90 |
| HABLA | 36,71 |
| DFADD | 17,33 |
| PyAra | 15,19 |
| XMAD | 30,63 |

No se han publicado en la informacion disponible resultados comparativos directos con otros modelos en estos mismos benchmarks, aunque la Arena de SpeechAntiSpoofingBenchmarks mantiene rankings publicos que permiten la comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 0,72 M de parametros (menos de 3 MB en float32 para los pesos). El consumo real dependera del tamano del segmento de audio procesado y de las activaciones intermedias.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; el modelo tambien puede ejecutarse en CPU sin problemas de rendimiento significativos para audio de duracion tipica.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: inferencia via PyTorch (checkpoint `.pt` con el codigo incluido en el repositorio) o via ONNX Runtime (formato ONNX incluido). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el reducido numero de parametros, se espera baja latencia, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables en los mismos benchmarks. La Arena de SpeechAntiSpoofingBenchmarks (enlace en la seccion de enlaces) mantiene rankings publicos que permiten comparar RawBMamba con otros sistemas evaluados en el mismo conjunto de datasets. Como referencia de categoria, los modelos tipicos de anti-spoofing de audio incluyen arquitecturas basadas en CNN (como RawNet2), transformers (como Wav2Vec2 fine-tuned) y otros SSM, pero no se han proporcionado sus cifras en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RawBMamba | 0,72 M | no disponible | MIT | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento degradado en dominios fuera de distribucion: los EER superan el 35 % en la mayoria de datasets de evaluacion (ASVspoof5, InTheWild, ADD22, ADD2023, CFAD, CD-ADD, CVoiceFake, DeepVoice, LibriSeVoc, SONAR, ArAD, J-SPAW, ODSS, HABLA), lo que indica una generalizacion limitada a condiciones acusticas, idiomas y metodos de sintesis no vistos durante el entrenamiento. Solo en ASVspoof2019_LA (1,18 %), ASVspoof2021_LA (9,38 %), DECRO (17,91 %), DFADD (17,33 %) y PyAra (15,19 %) se obtienen cifras competitivas.
- Riesgo de falsos positivos y falsos negativos: al ser un clasificador binario con puntuacion continua, el umbral debe calibrarse por dominio; un umbral fijado en un dataset puede no ser optimo en otro.
- Sesgos por idioma y acento: no se dispone de informacion sobre la composicion linguistica del entrenamiento; los resultados variables entre datasets (por ejemplo, PyAra 15,19 % frente a HABLA 36,71 %) sugieren sensibilidad a las caracteristicas del habla y del canal.
- Dependencia de la calidad del audio: el modelo opera sobre forma de onda cruda, por lo que ruido, reverberacion, compresion o recorte pueden afectar a la puntuacion.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveat para produccion: con EER elevados en muchos dominios, no se recomienda su uso como unico mecanismo de decision en sistemas criticos sin una capa adicional de verificacion o un modelo complementario entrenado en el dominio objetivo.
- No es un modelo generativo ni conversacional: no debe emplearse para tareas de texto, razonamiento o agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/RawBMamba
- Codigo original: https://github.com/cyjie429/RawBMamba
- Articulo (arXiv): https://arxiv.org/abs/2406.06086
- Arena de evaluacion: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=rawbmamba
