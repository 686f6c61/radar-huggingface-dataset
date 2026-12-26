# SepRQ/seprq-3spk

## Resumen

SepRQ es un modelo auto-supervisado de representacion del habla (SSL, self-supervised learning) desarrollado por SepRQ y disenado para escenarios de multiples hablantes o "cocktail party". A diferencia de los SSL clasicos como HuBERT o WavLM, que se entrenan sobre audio monofonico, SepRQ preentrena su encoder sobre mezclas sinteticas de varios hablantes generadas al vuelo, de modo que las representaciones resultantes son directamente utiles para tareas de diarizacion, separacion y mejora de voz.

Este checkpoint concreto, seprq-3spk, es la variante preentrenada con mezclas de tres hablantes y se exporta en formato compatible con transformers (safetensors) junto con codigo remoto personalizado. Cuenta con aproximadamente 88,5 millones de parametros, un tamano de repo de 0,4 GB y una frecuencia de salida de 20 ms por frame con dimension de embedding de 576.

Su relevancia actual radica en que ofrece, con una huella de parametros propia de un modelo "Base" (~88 M), resultados de diarizacion y separacion que en los benchmarks publicados superan a SSL genericos del mismo tamano como HuBERT Base o WavLM Base+. Se distribuye bajo licencia Apache 2.0 y esta vinculado al articulo arXiv:2610.04690.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer auto-supervisado para audio, con cabeza de representacion discreta/VQ (family SepRQ/BestRQ); arquitectura detallada no disponible |
| Parametros totales | 88.557.584 (~88,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8 en la model card) |
| Idiomas soportados | no disponible (modelo de audio; entrenado sobre LibriSpeech, por tanto habla en ingles en la practica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

Otros datos tecnicos relevantes: entrada a 16 kHz mono, un frame cada 20 ms, dimension de embedding 576 y 13 capas ocultas devueltas por `output_hidden_states`.

## Arquitectura y entrenamiento

SepRQ emplea un encoder de audio auto-supervisado que produce representaciones por frame para audio de multiples hablantes. Segun la model card, el modelo se preentreno sobre mezclas de tres hablantes generadas al vuelo ("on the fly") a partir del conjunto de entrenamiento de LibriSpeech de 960 horas. Las mezclas podian incluir ademas ruido WHAM! y voz adicional de LibriSpeech, lo que introduce variabilidad de SNR y condiciones de ruido durante el preentrenamiento.

El checkpoint exportado en este repositorio incluye codigo remoto (flag `trust_remote_code=True`) que carga el wrapper de SepRQ, un preprocesador que preserva la amplitud de la forma de onda y una normalizacion de features aplicada por el encoder. La salida `last_hidden_state` tiene forma `(1, frames, 576)` con un frame cada 20 ms, y `hidden_states` devuelve 13 tensores del mismo tamano. Los detalles de objetivo de entrenamiento, funcion de perdida concreta y uso de datos adicionales se remiten al articulo (arXiv:2610.04690), no detallados en la model card.

## Capacidades

- Extraccion de representaciones de habla (feature extraction) para audio mono a 16 kHz, con un frame cada 20 ms y vectores de 576 dimensiones.
- Produccion de 13 capas ocultas (`hidden_states`) para usar en tareas downstream de audio.
- Soporte de fine-tuning: la model card indica que se puede activar `requires_grad=True`; los gradientes fluyen a traves del encoder mientras se mantiene en modo eval.
- Manejo de lotes con longitud desigual mediante `padding=True` y mascara de atencion.
- Orientado a tareas de multiples hablantes: diarizacion (SD/DER), separacion de fuente (SS/SI-SDRi) y mejora de voz (SE/PESQ, STOI).
- Compatible con el paquete `seprq` (`SepRQEncoder("SepRQ", streams=3)`) ademas de `transformers`.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo de caracteristicas de audio.

## Casos de uso

- Diarizacion de hablantes en grabaciones de reunion: usar las features del encoder como entrada a un clasificador EEND o clustering de embeddings para segmentar quien habla en cada instante en audio con tres o mas personas.
- Separacion de voz en mezclas de tres hablantes: las representaciones preentrenadas sobre mezclas de 3 speakers alimentan modelos de separacion tipo ConvTasNet/attention, mejorando el SDRi frente a SSL genericos.
- Mejora de voz (denoising/enhancement): las features capturan estructura de voz y ruido, utiles como entrada a redes de mejora que buscan subir PESQ y STOI en audio con ruido WHAM! o grabaciones reales.
- Transcripcion robusta (ASR) en entornos compartidos: el encoder puede usarse como extractor congelado para fine-tuning de ASR en audio multihablante, reduciendo la confusion entre hablantes.
- Analisis de llamadas de centro de atencion: extraer embeddings por frame para detectar turnos, cambios de hablante y calidad de audio en llamadas grabadas, alimentando dashboards de QA.
- Sistemas de identificacion/biometria de voz: los embeddings por frame pueden agregarse para construir representaciones de hablante y alimentar tareas de verificacion o clustering.
- Investigacion en modelos SSL para audio: base para reproducir y ampliar el trabajo de SepRQ con `pip install seprq`, comparando con HuBERT/WavLM en tareas multi-speaker.

## Benchmarks y rendimiento

Resultados multi-speaker SUPERB reportados en la model card (SD = diarizacion, SS = separacion, SE = mejora; LS = LibriSpeech, LL = Libri-Light, Mix = LL-60k + GigaSpeech-10k + VoxPopuli-24k). Las metricas SD y SS en la columna de SS son SI-SDRi; DER y SI-SDRi/SE en la tabla original corresponden a las columnas SD (DER) / SS (SI-SDRi) / SE (PESQ, STOI):

| Modelo | Clase | Param (M) | Datos (h) | DER ↓ | SI-SDRi ↑ | PESQ ↑ | STOI ↑ |
|---|---|---|---|---|---|---|---|
| HuBERT Base | Base | 94,68 | LS-960 | 5,88 | 9,36 | 2,58 | 93,9 |
| WavLM Base | Base | 94,70 | LS-960 | 4,55 | 10,37 | 2,58 | 94,0 |
| WavLM Base+ | Base | 94,70 | Mix-94k | 3,50 | 10,85 | 2,63 | 94,3 |
| HuBERT Large | Large | 316,62 | LL-60k | 5,75 | 10,45 | 2,64 | 94,2 |
| WavLM Large | Large | 316,62 | Mix-94k | 3,24 | 11,19 | 2,70 | 94,5 |
| C-HuBERT Base | Base | 96,00 | LS-960 | 2,77 | 11,08 | 2,63 | 94,0 |
| C-HuBERT Large | Large | 318,00 | LL-60k | 2,65 | 11,24 | 2,65 | 94,3 |
| SepRQ (2 speakers) | Base | 85,68 | LS-960 | 2,08 | 12,10 | 2,67 | 94,4 |
| BestRQ (50 Hz, ablacion 100 h) | Base | — | LS-100 | 7,24 | 9,55 | — | — |

Nota de la model card: la fila BestRQ corresponde a una ablacion separada de 100 horas (Tabla 1); el checkpoint de 960 h no tiene puntuacion en esa tabla. La comparativa multi-speaker SUPERB se reporta con la variante de dos hablantes; el checkpoint de tres hablantes se evalua en los benchmarks fuera de dominio.

Resultados fuera de dominio (EEND diarization en DIHARD 3 y separacion ConvTasNet en WSJ0-2/3mix). La fila "SepRQ (2 src)" aparece destacada en la tabla original:

| Upstream | DIHARD 3 FA/MD/SC ↓ | DIHARD 3 DER ↓ | WSJ0-2mix SDRi ↑ | WSJ0-3mix SDRi ↑ |
|---|---|---|---|---|
| Sin features SSL | 6,1 / 8,1 / 4,9 | 19,3 | 16,4 | 13,1 |
| HuBERT Base | 4,3 / 8,6 / 4,7 | 17,7 | 17,0 | 12,7 |
| WavLM Base | 4,4 / 8,3 / 4,5 | 17,3 | 17,5 | 13,2 |
| WavLM Base+ | 4,8 / 7,6 / 4,2 | 16,6 | 18,2 | 13,4 |
| SepRQ (2 src) | 4,9 / 7,4 / 3,8 | 16,1 | 19,8 | 14,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: con ~88,6 M de parametros en float32 (~354 MB de pesos) mas activaciones y buffers de audio; en fp16/bf16 alrededor de 180-200 MB de pesos. La VRAM total estimada es inferior a 1 GB para inferencia en GPU con audio de duracion moderada.
- GPU recomendadas: cualquier GPU moderna con al menos ~2 GB de VRAM libre es suficiente; A100/H100 sobran y permiten lotes grandes. En consumer, cabe en GTX 1060 6GB, RTX 2060, RTX 3060, RTX 4060 y superiores, y tambien en CPU.
- Cabe en consumer GPU: si, practicamente en cualquier GPU con >=2 GB de VRAM y en CPU (aunque mas lenta). Incluso puede ejecutarse en Apple Silicon con MPS.
- Opciones de despliegue: `transformers>=4.57,<5` con `trust_remote_code=True` (uso directo), paquete `seprq` (`pip install seprq`), y frameworks estandar de PyTorch/torchaudio. No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM/Ollama/TGI en la model card.
- Latencia y throughput estimados: no disponible (no se reportan en la model card). Por la escala (~88 M de parametros), se espera inferencia muy rapida por segundo de audio en GPU, pero conviene medirla en el entorno objetivo.
- Dependencias: `torch`, `torchaudio`, `speechbrain>=1.0.3`, `transformers>=4.57,<5`.

## Comparativa con modelos similares

| Modelo | Param (M) | Datos (h) | Tipo | DER ↓ (multi-spkr) | SI-SDRi ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| SepRQ (2 spk) | 85,68 | LS-960 | SSL cocktail-party | 2,08 | 12,10 | Apache 2.0 | HF (SepRQ/seprq-3spk y familia) |
| C-HuBERT Base | 96,00 | LS-960 | SSL cocktail-party | 2,77 | 11,08 | no disponible | HF |
| HuBERT Base | 94,68 | LS-960 | SSL generico | 5,88 | 9,36 | no disponible | HF |
| WavLM Base+ | 94,70 | Mix-94k | SSL generico | 3,50 | 10,85 | no disponible | HF |

Observaciones: SepRQ consigue en los benchmarks publicados mejor DER y SI-SDRi que C-HuBERT Base con menos parametros (85,68 M frente a 96,00 M), y supera ampliamente a HuBERT Base y a WavLM Base+ en DER y separacion, con datos de entrenamiento solo de LS-960. La comparativa de "SepRQ (2 speakers)" y el checkpoint 3-spk son variantes distintas; el paper reporta la variante 3-speaker solo en benchmarks fuera de dominio de la model card.

## Limitaciones y advertencias

- Es un modelo de extraccion de features, no de generacion de texto; no debe usarse como LLM ni para tareas de razonamiento.
- El preentrenamiento se hace sobre LibriSpeech (habla en ingles); el rendimiento en otros idiomas no esta documentado en la model card.
- No se reportan resultados propios del checkpoint de tres hablantes en la comparativa multi-speaker SUPERB: esa tabla usa la variante de dos hablantes. El 3-spk solo aparece en los benchmarks fuera de dominio.
- Los valores de "DTYPE/parametros activos" y contexto no estan documentados; ademas el uso de `trust_remote_code=True` implica ejecutar codigo arbitrario del repositorio: audita el codigo antes de desplegar en produccion.
- Sesgos: al entrenarse sobre LibriSpeech (audiolibros, dominio muy concreto) puede degradarse en audio fuera de dominio (microfonos de telefono, ruido industrial, dialectos) mas alla de lo evaluado en DIHARD 3/WSJ0.
- Riesgo de alucinacion: no aplica en sentido generativo, pero las representaciones pueden ser poco informativas en habla muy solapada (>=4 hablantes) o con SNR muy baja, lo que degrada tareas downstream.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar tambien las licencias de los datasets de evaluacion y de los modelos downstream.
- En produccion: los checkpoints no incluyen cabezas de tarea (diarizacion, separacion, ASR); hay que anadir y entrenar cabezas especificas. No hay garantia de throughput ni de compatibilidad con backends como vLLM/Ollama.
- El repo tiene 0 descargas y 0 likes y fue creado en 2026-12-25; su ecosistema es joven y puede cambiar, por lo que conviene fijar versiones y hashes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SepRQ/seprq-3spk
- Project card / repositorio principal: https://huggingface.co/SepRQ/SepRQ
- Checkpoint original (3_streams): https://huggingface.co/SepRQ/SepRQ/tree/9268e650fc222336cc8b944f3b4cf7effc704573/SepRQ/3_streams
- Articulo arXiv: https://arxiv.org/abs/2610.04690
- Articulo (HTML): https://arxiv.org/html/2610.04690
- Seccion de entrenamiento y evaluacion del paper: https://arxiv.org/html/2610.04690#S3
- Diagrama de arquitectura: https://raw.githubusercontent.com/SevKod/SepRQ/main/assets/seprq_architecture.png
- Repositorio GitHub (inferido del activo de arquitectura): https://github.com/SevKod/SepRQ
