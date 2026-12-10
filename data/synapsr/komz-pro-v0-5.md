# Synapsr/komz-pro-v0.5

## Resumen

Komz Pro v0.5 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (con sus cuatro dialectos, incluido el gwenedeg o vannetais) y frances, desarrollado por Synapsr. Se construye sobre el modelo NVIDIA Parakeet-TDT 0.6B v3, un transformer FastConformer de 128 canales mel con decodificador TDT (Token-and-Duration Transducer), y anade un tokenizador BPE dedicado de 2.048 tokens entrenado especificamente para breton (ortografia Peurunvan y gwenedeg) y frances.

El modelo resuelve un problema concreto: el breton es una lengua celta minorizada con escasa representacion en los sistemas ASR comerciales, que suelen degradarse o alucinar en dominios de baja resource. Komz Pro v0.5 se presenta como el primer modelo ASR no basado en Whisper para breton sin herencia de pesos `Bretagne/*`, y declara mejoras sobre su version anterior (v0.4) en los siete benchmarks publicados, con cero perdida por cuantizacion en CPU segun el autor.

Es relevante ahora porque ofrece una via de despliegue ligera (runtime sherpa-onnx con cuantizacion INT8 de 922,7 MB) y velocidades declaradas de 31-46x tiempo real en CPU y 420-516x en GPU, lo que lo hace viable para transcripcion de archivo y radio en hardware modesto. El repositorio ocupa 3,4 GB e incluye pesos en formato ONNX y NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT: FastConformer de 128 canales mel + decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 627 M (modelo base Parakeet-TDT 0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | INT8 (runtime sherpa-onnx); BF16 en NeMo GPU |
| Idiomas soportados | Breton (br, cuatro dialectos incluido gwenedeg) y frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (sherpa-onnx), NeMo; tamano repo 3,4 GB; Sherpa INT8 922,7 MB |
| Tokenizador | BPE dedicado de 2.048 tokens (breton Peurunvan + gwenedeg + frances) |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Libreria | sherpa-onnx |
| Tarea | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Parakeet-TDT de NVIDIA: un encoder FastConformer que procesa espectrogramas de 128 bandas mel y un decodificador transducer TDT que predice conjuntamente tokens y duraciones, lo que permite decodificacion no autorregresiva eficiente. Sobre esta base, Synapsr sustituye el tokenizador original por un BPE de 2.048 tokens entrenado especificamente para breton (ortografia Peurunvan y variante gwenedeg) y frances, y ajusta los pesos para el dominio bilingue. El autor declara explicitamente que no hay pesos con herencia `Bretagne/*`, es decir, que el ajuste no parte de modelos comunitarios previos de breton.

La informacion disponible no detalla el volumen de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo ASR). Se menciona el uso de un modelo de lenguaje de 5-gramas como opcion de rescoring en la decodificacion NeMo, que mejora el WER en la mayoria de conjuntos. La innovacion principal declarada es la combinacion de un tokenizador BPE especifico para breton con el decoder TDT, junto con la ausencia de perdida por cuantizacion INT8 en CPU y cero bucles de repeticion en los conjuntos Selaou, Vannetais, CV22 y FR.

## Capacidades

- Transcripcion de voz a texto en breton (los cuatro dialectos, con enfasis en gwenedeg/vannetais) y en frances, de forma bilingue.
- Reconocimiento sobre audio de radio, archivos de dominio publico y corpus de dialectos rurales (BSDB/CRBC).
- Decodificacion con modelo de lenguaje de 5-gramas opcional (NeMo) para reducir WER.
- Despliegue en CPU con cuantizacion INT8 mediante sherpa-onnx, con velocidades declaradas de 31-46x tiempo real.
- Despliegue en GPU con NeMo en BF16, con velocidades declaradas de 420-516x tiempo real.
- Robustez declarada frente a alucinaciones en audio musical o jingles (tasa de alucinacion del 46,0 % en HardNegs-100 sin VAD, frente al 90-100 % de Whisper/Vosk/MMS).
- No es un modelo de lenguaje: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No dispone de capacidades de vision ni de audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de archivo de radio en breton: el modelo procesa emisiones completas a 31-46x tiempo real en CPU con sherpa-onnx INT8, lo que permite transcribir horas de audio en minutos en un servidor sin GPU; el WER declarado en Selaou-Expert-Clean es del 16,93 %.
- Subtitulado de contenido audiovisual bilingue breton-frances: al cubrir ambos idiomas con un unico modelo y tokenizador, evita cambiar de motor entre segmentos en frances y en breton, con un WER declarado del 9,75 % en el test French Radio 20.
- Digitalizacion de archivos dialectales rurales: el modelo esta ajustado sobre corpus BSDB/CRBC (91,8 % del conjunto Public Gold) y obtiene un WER del 42,50 % en ese dominio dificil, frente al 56,21 % de Whisper-large-v3-turbo segun el autor.
- Investigacion linguistica y documentacion del gwenedeg: el test ciego Selaou-Vannetais-Eval (559 segmentos) reporta 16,98 % WER y 6,39 % CER con sherpa INT8, lo que lo hace util para anotar corpus de esta variante.
- Aplicaciones de accesibilidad para hablantes de breton: al caber en CPU con 922,7 MB en INT8, puede integrarse en servicios locales o de borde sin GPU dedicada.
- Filtrado y deteccion de voz en emisiones musicales: la tasa de alucinacion declarada del 46,0 % en audio musical sin VAD, muy inferior a la de Whisper/Vosk/MMS (90-100 %), lo reduce falsos positivos en pipelines de radio.
- Preservacion del patrimonio oral: transcripcion masiva de grabaciones de dominio publico y Lingua Libre (7,7 % del conjunto Public Gold) para construir corpus textuales en breton.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Sherpa INT8 CPU | NeMo BF16 GPU | NeMo BF16 + 5-gram LM |
|---|---|---|---|---|
| Public Gold Breton Full (2.725 segs) | WER | 42,50 % | 42,06 % | 40,97 % |
| Public Gold Breton Full (2.725 segs) | CER | 23,71 % | no disponible | no disponible |
| Common Voice 22.0 Breton (2.865 segs) | WER | 15,87 % | no disponible | 14,02 % |
| Common Voice 22.0 Breton (2.865 segs) | CER | 6,38 % | no disponible | 5,74 % |
| Selaou-Expert-Clean (365 segs) | WER | 16,93 % | 16,71 % | 16,05 % |
| Selaou-Expert-Clean (365 segs) | CER | 8,88 % | no disponible | no disponible |
| Selaou-Vannetais-Eval (559 segs) | WER | 16,98 % | no disponible | 16,29 % |
| Selaou-Vannetais-Eval (559 segs) | CER | 6,39 % | no disponible | no disponible |
| French Radio 20 (20 segs) | WER | 9,75 % | 8,60 % | no disponible |
| French Radio 20 (20 segs) | CER | 4,55 % | 4,14 % | no disponible |

Comparaciones declaradas por el autor frente a otras referencias: en Common Voice 22.0, Komz Pro v0.5 (15,87 %) supera a Komz Pro v0.4 (18,44 %), a gweltou/whisper-small-br_260315 (27,66 %) y a gweltou/vosk-model-br-26.01 (28,17 %). En Selaou-Vannetais-Eval, 16,98 % frente a 32,50 % de Pro v0.4 y 33,25 % de Bretagne/whisper-large-v3-turbo. En Selaou-Expert-Clean, 16,93 % frente a 17,88 % de Pro v0.4, 31,21 % de Vosk y 37,01 % de gweltou Whisper-small. En Public Gold, 42,50 % frente a 46,14 % de Pro v0.4 y 56,21 % de Bretagne/whisper-large-v3-turbo.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 627 M parametros; en BF16 requiere aproximadamente 1,3 GB de VRAM para los pesos, mas memoria para activaciones y decodificacion (estimacion orientativa, no declarada por el autor). En INT8, el paquete sherpa-onnx ocupa 922,7 MB.
- GPU recomendadas: el autor reporta 420-516x tiempo real en GPU con NeMo BF16; no especifica modelos concretos de GPU. Cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente para inferencia en BF16, aunque este dato no esta confirmado en la informacion.
- CPU: viable con sherpa-onnx INT8 a 31-46x tiempo real, sin necesidad de GPU.
- Cabe en GPU de consumo: si, dado el tamano de 627 M parametros; no se especifican modelos concretos (RTX 4090, etc.) en la informacion.
- Opciones de despliegue: sherpa-onnx (ONNX INT8, CPU), NeMo (BF16 GPU, con rescoring opcional de 5-gramas). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un modelo ASR.
- Latencia y throughput: 31-46x tiempo real en CPU INT8; 420-516x tiempo real en GPU BF16, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER CV22 Breton | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Pro v0.5 | 627 M | no disponible | 15,87 % (INT8) | CC-BY-4.0 | Hugging Face (Synapsr) |
| Komz Pro v0.4 | no disponible | no disponible | 18,44 % | no disponible | Hugging Face (Synapsr) |
| gweltou/whisper-small-br_260315 | no disponible (Whisper small) | no disponible | 27,66 % | no disponible | Hugging Face (gweltou) |
| gweltou/vosk-model-br-26.01 | no disponible (Vosk) | no disponible | 28,17 % | no disponible | Hugging Face (gweltou) |
| Bretagne/whisper-large-v3-turbo | no disponible (Whisper large-v3-turbo) | no disponible | no disponible (33,25 % en Selaou-Vannetais) | no disponible | Hugging Face (Bretagne) |

Los datos de WER de los modelos comparados provienen de las afirmaciones del autor de Komz Pro v0.5; no se han verificado de forma independiente. Para los modelos alternativos no se dispone de especificaciones detalladas de parametros, contexto o licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como no verificados; no se han validado de forma independiente.
- El WER en el conjunto Public Gold Breton Full es alto (42,50 %), lo que refleja la dificultad de los dialectos rurales y limita su uso en produccion sobre ese dominio sin revision humana.
- La tasa de alucinacion en audio musical sin VAD es del 46,0 %, segun el autor; sigue siendo elevada y recomienda el uso de VAD en pipelines de radio.
- El modelo solo cubre breton y frances; no soporta otros idiomas y no es un modelo de lenguaje general.
- No se detalla la composicion del dataset de entrenamiento ni el volumen de horas de audio, lo que dificulta evaluar sesgos y cobertura dialectal.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se especifican restricciones adicionales sobre los datos de entrenamiento del modelo base (NVIDIA Parakeet-TDT 0.6B v3), cuya licencia original conviene revisar.
- El modelo no dispone de soporte para tool calling, agentes ni razonamiento multi-paso, por lo que no debe emplearse en tareas de ese tipo.
- El rendimiento en gwenedeg se evalua con un unico conjunto ciego (559 segmentos); la generalizacion a otras variantes dialectales no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.5
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Sitio del proyecto Komz: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Conjunto Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
