# wq2012/ls_conformer_small_arcface

## Resumen

`ls_conformer_small_arcface` es un checkpoint de reconocimiento y verificacion de locutor (speaker verification / speaker recognition) desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos de speaker recognition publicados en la literatura. El modelo no es un producto oficial de Google; es una reproduccion independiente escrita a partir de los papers (GE2E, Dr-Vectors, ATP y PFAS) sin codigo ni datos propietarios.

El modelo combina un backbone Conformer de tamano "small" (variante de la arquitectura convolucional + self-attention) con pooling temporal atencional (ATP), un objetivo de entrenamiento ArcFace y un scorer de similitud coseno que produce embeddings de locutor de 192 dimensiones. El checkpoint entregado tiene 2.029.892 parametros de inferencia (encoder + cabeza de scoring, excluyendo los pesos del clasificador solo de entrenamiento) y se distribuye en formato SafeTensors y Flax Msgpack.

Su relevancia practica es acotada pero real: es un checkpoint convergido y reproducible que sirve como referencia controlada en el benchmark de FlaxSpeaker, no como modelo de produccion. Fue entrenado exclusivamente con LibriSpeech (232 locutores, 5.788 enunciados, 2.400 pasos, ~26,54 epocas) en una workstation CPU, por lo que sus metricas de EER son muy superiores a las de sistemas industriales entrenados sobre VoxCeleb2-dev. Su valor radica en la trazabilidad del proceso, la licencia Apache 2.0 y la ligereza del modelo (~2M parametros), que permite ejecutarlo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer ("small") con pooling temporal atencional (ATP); objetivo ArcFace; scorer coseno |
| Parametros totales | 2.029.892 (parametros de inferencia: encoder + cabeza de scoring; excluye clasificador solo de entrenamiento) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible. Se entrena con recortes variables de U(90, 180) frames; no se documenta ventana maxima de inferencia |
| Tipos de cuantizacion | No disponible. El autor solo publica pesos en SafeTensors y Flax Msgpack sin cuantizar |
| Idiomas soportados | No disponibles (modelo de embeddings de locutor; los datos de entrenamiento son LibriSpeech en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`) y Flax Msgpack (`flax_model.msgpack`) |

Otros datos: entrada de audio con `80`-dim natural-log Mel a `16000` Hz, VAD por energia a nivel de frame y CMVN mediante `flaxspeaker.AudioFrontend` (no es un `AutoFeatureExtractor` de Hugging Face). Dimensión del embedding de salida: 192. Descargas: 178; likes: 0.

## Arquitectura y entrenamiento

El backbone es un Conformer (convoluciones + self-attention) en variante `small`, seguido de un pooling temporal atencional (ATP) tomado de un paper de identificacion de idioma en streaming y un objetivo ArcFace con margen angular que se rampa linealmente durante los primeros 300 pasos (`margin_warmup_steps`) antes de fijarse al margen objetivo. La verificacion se resuelve por similitud coseno entre embeddings de 192 dimensiones. El pipeline reproduce ademas elementos de GE2E (loss end-to-end generalizada), Dr-Vectors (Decision ResNet y loss mejorada) y PFAS (scoring atencional sin parametros).

El entrenamiento se realizo con 2.400 pasos de gradiente, batch de 64 enunciados (8 locutores x 4), ~26,54 epocas sobre 5.788 enunciados de LibriSpeech (232 locutores) con semilla 42 y warmup de 240 pasos, en una workstation CPU. Se uso margen de seguridad `S_safe = X + 2 epochs`. Los recortes de entrenamiento son variables U(90, 180) frames con mascara de validez exacta. La evolucion del EER in-domain en LibriSpeech muestra convergencia: 24,47 % (1-utt) / 20,20 % (3-utt) en el paso 400; 8,33 % / 4,40 % en el paso 2000; 8,13 % / 4,20 % en el paso final 2400. El resultado final con pooling universal es 16,23 % (1-utt) / 12,40 % (3-utt). La desviacion estandar entre semillas 0-2 del EER pooled 1-utt es de 0,08-0,41 % absoluto, y la mitad de la anchura del intervalo bootstrap del 95 % con 8.000 ensayos es ~0,8 %. El autor advierte que este checkpoint es un benchmark de corpus pequeno convergido y no una reproduccion a escala de los resultados de los papers originales.

## Capacidades

- Extraccion de embeddings de locutor de 192 dimensiones (pipeline `feature-extraction`).
- Verificacion de locutor (1:1) mediante similitud coseno entre embeddings.
- Reconocimiento/identificacion de locutor (1:N) comparando embeddings frente a una galeria.
- Evaluacion con metricas EER, minDCF y ROC-AUC, documentadas en `eval_results.json`.
- Soporte de evaluacion multi-dominio (1-utt y 3-utt), incluyendo un subconjunto de 10 locutores de VoxCeleb1-O.
- Entrada de audio gestionada por frontend propio (`flaxspeaker.AudioFrontend`): 80-dim natural-log Mel a 16 kHz, VAD por energia y CMVN.
- No dispone de generacion de texto, vision, tool calling, agentes, razonamiento multietapa ni capacidades multilingues documentadas.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de acceso: el modelo genera embeddings ligeros (192 dim) aptos para comparacion coseno contra una plantilla guardada, con requisitos de memoria muy bajos (~2M parametros) que permiten ejecucion en CPU.
- Baseline reproducible para investigacion: sirve como punto de partida auditable (licencia Apache 2.0, codigo JAX/Flax, semilla y fingerprints documentados) para validar pipelines propios de speaker recognition antes de escalar a corpus mayores.
- Segmentacion y verificacion en pipelines de audio division de reunion: al emparejar el embedding de cada segmento con embeddings de oradores conocidos se puede asignar hablante en grabaciones con turnos de palabra.
- Pruebas de regresion de librerias y frameworks: los fingerprints step-0 y las metricas archivadas permiten comprobar que una refactorizacion de `flaxspeaker` reproduce exactamente el comportamiento del checkpoint.
- Deteccion de voz suplantada o no autorizada en conjuntos internos: el EER de 8,13 % (1-utt) en dominio LibriSpeech marca un suelo util para prototipos cerrados, siempre que los locutores sean similares a los de entrenamiento.
- Estudio de tecnicas de loss y pooling: la combinacion ArcFace + ATP + scoring coseno permite comparar frente a alternativas (GE2E, Dr-Vectors, PFAS) usando el mismo backbone y corpus cerrado.
- Evaluacion comparativa de software de inferencia (JAX puro frente a exportaciones): al ser un modelo pequeno, aloja experimentos de latencia y throughput sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card y en `eval_results.json`:

| Metrica | 1-utt EER | 3-utt EER | Contexto |
|---|---|---|---|
| In-domain LibriSpeech (paso final 2400) | 8,13 % | 4,20 % | Pooling estandar |
| In-domain LibriSpeech (paso final 2400) | 16,23 % | 12,40 % | Pooling universal |
| In-domain LibriSpeech (paso 2000, "knee") | 8,33 % | 4,40 % | Pooling estandar |
| In-domain LibriSpeech (paso 400) | 24,47 % | 20,20 % | Pooling estandar |

Referencias de contexto (no obtenidas con este modelo, segun el propio autor): ECAPA-TDNN sobre VoxCeleb2-dev alcanza ~0,9 % EER en VoxCeleb1-O completo (Desplanques et al., 2020), y sistemas de menos de 1M parametros ~2 % (Wang et al., EfficientTDNN, 2022). Los valores de minDCF, ROC-AUC e intervalos bootstrap del 95 % estan en `eval_results.json`, pero no se transcriben en la informacion disponible. No se han publicado resultados de benchmarks en tareas generales (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 2.029.892 parametros, en punto flotante de 32 bits los pesos ocuparian ~8 MB.
- GPU: no se necesita GPU. Se ejecuta en CPU (el propio entrenamiento se hizo en una workstation CPU).
- GPU de consumo: cabe en cualquier GPU consumer (RTX 3060, RTX 4090, integradas), pero el uso en GPU aporta poco por el tamano.
- Opciones de despliegue: entorno Python/JAX con la libreria `flaxspeaker` (PyPI) y carga de SafeTensors o Flax Msgpack desde Hugging Face Hub. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (son runtimes de LLM, no aplicables a este modelo).
- Latencia y throughput: no disponibles. El recorte de entrada de 90-180 frames a 16 kHz sugiere inferencias cortas por segmento, pero no se documentan mediciones.

## Comparativa con modelos similares

No se dispone de comparativas directas publicadas para este checkpoint. Como alternativas de la misma categoria de speaker embeddings, sin datos de comparacion propios:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ls_conformer_small_arcface` (este) | 2,03 M | No disponible (crops 90-180 frames) | 8,13 % EER in-domain LibriSpeech (1-utt) | Apache 2.0 | Hugging Face + PyPI |
| ECAPA-TDNN (VoxCeleb2-dev) | No disponible en esta ficha | No disponible | ~0,9 % EER VoxCeleb1-O | No disponible | No disponible |
| EfficientTDNN (<1M parametros, Wang et al. 2022) | <1 M | No disponible | ~2 % EER | No disponible | No disponible |

La comparativa no es homogenea: los dos modelos de referencia estan entrenados sobre miles de locutores (VoxCeleb2-dev), mientras que este checkpoint lo esta sobre 232 locutores de LibriSpeech, lo que fija su limite de EER. Para comparaciones justas debe usarse el mismo conjunto de evaluacion dentro del propio benchmark de FlaxSpeaker.

## Limitaciones y advertencias

- Checkpoint de benchmark de corpus pequeno: 232 locutores y ~26,54 epocas. El autor advierte explicitamente que no es una reproduccion a escala de los resultados de los papers y que su EER esta acotado por la diversidad de locutores.
- No es un producto oficial de Google; es una reimplementacion independiente en JAX/Flax.
- Evaluacion fuera de dominio muy limitada: solo se reporta un subconjunto de 10 locutores de VoxCeleb1-O en `eval_results.json`, insuficiente para garantizar generalizacion.
- Sesgos de dominio probables: audio de LibriSpeech (lectura de audiolibros, ingles, 16 kHz) frente a conversacion espontanea, telefono o ruido real.
- Riesgo de alucinacion no aplica (no genera texto), pero si riesgo de falsas aceptaciones/rechazos en verificacion por el EER relativamente alto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero sin garantias; revise los terminos de los datasets de origen en caso de redistribucion.
- Frontend no estandar: usa `flaxspeaker.AudioFrontend`, no un `AutoFeatureExtractor`, por lo que el pipeline de Hugging Face requiere codigo adicional.
- Idiomas no declarados; se entrena avec audio en ingles de LibriSpeech, aunque el componente espectral (log-Mel) es independiente del idioma.
- Etiquetas think no aparecen en la model card; no hay modo de razonamiento ni generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/ls_conformer_small_arcface
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP (language identification): https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
