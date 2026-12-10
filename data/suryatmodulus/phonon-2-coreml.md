# suryatmodulus/phonon-2-coreml

## Resumen

Phonon-2-coreml es la conversión a Core ML de Phonon-2, un modelo de reconocimiento automático del habla (ASR) desarrollado por Fermion Research. Se trata de un reentrenamiento con conciencia de cuantización (*quantization-aware training*) del conocido `nvidia/parakeet-tdt-0.6b-v3`, en el que cada peso del codificador se restringe a uno de cinco valores aprendidos por fila de salida. El resultado es un modelo de transcripción en inglés que mantiene el tokenizador, la ventana de 15 segundos y el contrato de decodificación del modelo original, pero con un codificador drásticamente más compacto.

La relevancia de esta ficha reside en su empaquetado para Apple Silicon: los archivos `.mlmodelc` permiten ejecutar la inferencia sobre la Neural Engine (ANE) o la GPU de los chips M-series, con variantes que van desde 176 MB hasta 470 MB según el esquema de compresión (paletas LUT densas o máscaras de dispersión más paleta). Todas las variantes producen transcripciones idénticas, lo que convierte la elección del archivo en una decisión puramente de rendimiento y consumo de memoria.

El modelo está pensado para aplicaciones de dictado, subtitulado y transcripción en dispositivos Apple (iOS 18+, macOS 15+), integrándose a través de la librería FluidAudio en Swift. Su licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (token-and-duration transducer) con codificador cuantizado en 5 valores por fila |
| Parametros totales | 0,6 mil millones (heredados de parakeet-tdt-0,6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 segundos por inferencia |
| Tipos de cuantizacion | Paleta LUT densa de 6, 3 bits; máscara dispersa con paleta de 6, 4, 2 bits; decodificador y joint en int6/fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), decodificador y joint en fp16, vocabulario JSON |
| Tamano del repo | 1,5 GB |
| Libreria | FluidAudio (Swift) |
| Modelo base | FermionResearch/Phonon-2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transducer TDT (token-and-duration transducer) de parakeet-tdt-0,6b-v3, compuesta por un preprocesador de audio, un codificador, una red de predicción (decodificador RNNT) y una red conjunta (*joint*). La innovación de Phonon-2 reside en el codificador: cada fila de pesos se restringe a cinco valores aprendidos durante un reentrenamiento con conciencia de cuantización, lo que permite exportar el modelo a Core ML mediante paletas LUT (`constexpr_lut_to_dense`) o máscaras de dispersión más paleta (`constexpr_lut_to_sparse`). Según la model card, no se añade ruido de recuantización y las cinco variantes del codificador producen transcripciones idénticas.

El decodificador y la red conjunta se reexportan desde las tablas int6 del checkpoint original, mientras que el preprocesador y el vocabulario son los de v3. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; la model card solo indica que es un reentrenamiento del modelo de NVIDIA para inglés. La ventana de decodificación es de 15 segundos y el contrato de decodificación (`Decoder` / `JointDecisionv3`) es idéntico al de parakeet-tdt-0,6b-v3-coreml.

## Capacidades

- Transcripción de voz a texto en inglés con salida de marcas de tiempo a nivel de token y palabra.
- Reconocimiento de habla en ventanas de 15 segundos, apto para audio continuo mediante segmentación.
- Decodificación TDT con predicción conjunta de token y duración, lo que reduce el número de pasos de decodificación.
- Ejecución en Neural Engine (ANE) y GPU de Apple Silicon, con compilación y caché del modelo en ANE.
- Integración nativa en Swift mediante FluidAudio (`AsrModelVersion.phonon2`) y CLI (`fluidaudiocli`).
- Capacidad de benchmark integrada (`asr-benchmark`) sobre subconjuntos de LibriSpeech.
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la transcripción ASR.
- Capacidades multilingües limitadas al inglés; no cubre los 25 idiomas de v3.

## Casos de uso

- Dictado en aplicaciones iOS y macOS: el modelo se ejecuta en la Neural Engine con un codificador de 321 MB y latencia de 18,6 ms por ventana de 15 s, lo que permite transcripción en tiempo real dentro de apps nativas.
- Subtitulado automático de vídeo en dispositivos Apple: la ventana de 15 s y las marcas de tiempo por token facilitan la generación de subtítulos sincronizados sin depender de la nube.
- Transcripción de reuniones y llamadas: en el benchmark de audio largo (Earnings-22, 60 minutos) alcanza 478× RTFx con el codificador por defecto, procesando una hora de audio en 7,5 s en un M5 Pro.
- Asistentes de voz embebidos: la integración con FluidAudio permite incorporar ASR en apps Swift sin servidor, con el codificador `Encoder_sparse-g1` (176 MB) para dispositivos con memoria limitada.
- Procesamiento por lotes de archivos de audio en macOS: el CLI `fluidaudiocli transcribe` permite automatizar la transcripción de carpetas completas con el codificador `Encoder_lut6` para maximizar velocidad.
- Aplicaciones de accesibilidad: transcripción en vivo de conversaciones para personas con discapacidad auditiva, ejecutándose localmente y sin enviar audio a servidores externos.
- Investigación en compresión de modelos ASR: las cinco variantes del codificador permiten estudiar el compromiso entre tamaño, latencia y precisión en hardware Apple.

## Benchmarks y rendimiento

Resultados de precisión sobre LibriSpeech con el codificador por defecto en ANE (M5 Pro), según la model card:

| Conjunto | v3 WER | Ultra WER | Phonon-2 WER | Phonon-2 RTFx |
|---|---|---|---|---|
| test-clean (2620 archivos) | 2,27 % | 2,13 % | 2,47 % | 159× |
| test-other (2939 archivos) | 4,12 % | 3,81 % | 4,62 % | 146× |

Rendimiento del codificador por variante (ventana de 15 s, M5 Pro):

| Archivo | Tamano | Codificacion | Latencia ANE | RTFx ANE |
|---|---|---|---|---|
| Encoder.mlmodelc (por defecto) | 321 MB | máscara dispersa + paleta 6 bits cada 8 filas | 18,6 ms | 159× |
| Encoder_sparse-g4 | 246 MB | máscara dispersa + paleta 4 bits cada 4 filas | 24,3 ms | 140× |
| Encoder_sparse-g1 | 176 MB | máscara dispersa + paleta 2 bits por fila | 70 ms | ~70× |
| Encoder_lut6 | 470 MB | paleta densa 6 bits cada 8 filas | 18,6 ms | 155× |
| Encoder_lut3 | 253 MB | paleta densa 3 bits por fila | 72 ms | 70× |
| v3 Encoder (referencia) | 445 MB | — | 23,5 ms | 149–152× |

Audio largo (Earnings-22, 3600 s, M5 Pro):

| Modelo | Tiempo | RTFx | WER |
|---|---|---|---|
| v3 | 10,9 s | 331× | 16,5 % |
| Ultra | 7,7 s | 469× | 13,5 % |
| Redux | 14,2 s | 254× | 14,8 % |
| Phonon-2 por defecto | 7,5 s | 478× | 17,2 % |
| Phonon-2 lut6 | 7,4 s | 486× | 17,2 % |
| Phonon-2 sparse-g4 | 9,0 s | 399× | 17,2 % |
| Phonon-2 sparse-g1 | 23,4 s | 154× | 17,2 % |
| Phonon-2 lut3 | 23,6 s | 152× | 17,2 % |

Fidelidad de conversión: en los primeros 100 archivos de test-clean, las transcripciones Core ML difieren de una decodificación NeMo fp32 de contexto completo en un 0,34 % de WER (1,83 % frente a 1,79 %).

## Requisitos de hardware

- Ejecución exclusiva en Apple Silicon con iOS 18+ o macOS 15+ para las variantes LUT; el decodificador y el joint requieren iOS 17+.
- Memoria: el codificador por defecto ocupa 321 MB; la variante más pequeña, 176 MB. El repo completo pesa 1,5 GB.
- GPU: en GPU el codificador por defecto tarda 16 ms pero requiere ~150 s de carga en cada arranque (materialización de pesos dispersos no cacheada); `Encoder_lut6` tarda 16 ms con 0,6 s de carga y `Encoder_lut3` 16 ms con 0,7 s.
- Neural Engine: opción por defecto en FluidAudio y única viable para trabajo en segundo plano en iOS; compila una vez (~1 min) y cachea.
- No hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI; el despliegue es mediante Core ML y FluidAudio.
- Throughput: 159× RTFx en test-clean con ANE y 478× RTFx en audio largo de 60 minutos con el codificador por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phonon-2-coreml | 0,6 B | 15 s | 2,47 % | Inglés | CC-BY-4.0 | Core ML / FluidAudio |
| parakeet-tdt-0,6b-v3 | 0,6 B | 15 s | 2,27 % | 25 idiomas | no disponible | NeMo / Core ML |
| Ultra (referencia de la model card) | no disponible | no disponible | 2,13 % | no disponible | no disponible | no disponible |
| Redux (referencia de la model card) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Phonon-2 es menos preciso que v3 en LibriSpeech (0,20 puntos en test-clean y 0,50 en test-other), pero más rápido (159× frente a 149–152× RTFx) y más compacto (321 MB frente a 445 MB). En audio conversacional largo, Ultra y Redux superan a v3 en precisión, mientras que Phonon-2 queda 0,8 puntos por debajo de v3 pero es el más rápido de los cuatro.

## Limitaciones y advertencias

- Solo soporta inglés; no cubre los 25 idiomas de parakeet-tdt-0,6b-v3.
- Precisión inferior a v3 en LibriSpeech (2,47 % frente a 2,27 % en test-clean) y en audio conversacional largo (17,2 % frente a 16,5 % en Earnings-22).
- La ventana de decodificación es de 15 segundos; el audio más largo requiere segmentación externa.
- En GPU, las variantes dispersas tardan ~150 s en cargar en cada arranque por falta de caché; conviene usar `Encoder_lut6` o `Encoder_lut3` en ese caso.
- La variante `Encoder_sparse-g1` (176 MB) reduce el throughput a ~70× RTFx, aproximadamente la mitad que el codificador por defecto.
- Riesgo de alucinación en audio con ruido, acentos no nativos o solapamiento de hablantes, inherente a los modelos ASR; no se documentan sesgos específicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Fermion Research y a los titulares del modelo base.
- Dependencia de hardware Apple Silicon; no hay ruta de despliegue en GPU NVIDIA o CPU genérica documentada.
- El modelo tiene 13 descargas y 0 likes en Hugging Face, por lo que la validación comunitaria es muy limitada.

## Enlaces

- [Hugging Face: suryatmodulus/phonon-2-coreml](https://huggingface.co/suryatmodulus/phonon-2-coreml)
- [Modelo base: FermionResearch/Phonon-2](https://huggingface.co/FermionResearch/Phonon-2)
- [parakeet-tdt-0,6b-v3-coreml](https://huggingface.co/FluidInference/parakeet-tdt-0,6b-v3-coreml)
- [Repositorio FluidAudio](https://github.com/FluidInference/FluidAudio)
- [Pull request #980 de FluidAudio](https://github.com/FluidInference/FluidAudio/pull/980)
