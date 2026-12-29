# SepRQ/seprq-2spk

## Resumen

SepRQ (2 speakers) es un modelo de representaciones de voz auto-supervisado orientado a escenas con multiples hablantes, desarrollado por SepRQ y descrito en el articulo arXiv:2610.04690 de Baroudi, Bredin y Marxer. Resuelve un problema concreto: obtener embeddings de voz utiles cuando el audio contiene mezclas de dos interlocutores, un escenario en el que los modelos SSL genericos como HuBERT o WavLM degradan su rendimiento. La propuesta se basa en aprendizaje de representaciones sin mascara y con separacion de fuentes a multiples escalas, de ahi el nombre SepRQ.

Arquitectura de tipo transformer auto-supervisado con cerca de 85,68 millones de parametros en la configuracion publicada, etiquetada como "Base". Genera un frame cada 20 ms con vectores de 576 dimensiones y expone 13 capas de estados ocultos. El preentrenamiento se realizo sobre mezclas de dos hablantes generadas al vuelo a partir del conjunto LibriSpeech de 960 horas, con ruido WHAM! y voz adicional de LibriSpeech como opciones de aumento.

Su relevancia actual radica en que mejora a los SSL de cockteler-party de referencia en tareas de diarizacion, separacion e inteligencia de voz sobre SUPERB multihablante, manteniendo un tamano de modelo Base y una licencia Apache 2.0 permisiva para uso comercial e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-supervisado (SSL) con separacion de fuentes a multiples escalas; capa de extraccion de caracteristicas de voz |
| Parametros totales | 88.557.584 (segun metadatos del Hub); 85,68 M reportados en la tabla de resultados |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la salida es un frame cada 20 ms; no se especifica ventana maxima de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el entrenamiento usa LibriSpeech, que es ingles, pero la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, con codigo personalizado `trust_remote_code=True`) |

## Arquitectura y entrenamiento

SepRQ es un modelo de aprendizaje auto-supervisado de representaciones de voz (SSL) disenado especificamente para mezclas de hablantes. A diferencia de los SSL genericos que se preentrenan sobre audio limpio de un solo hablante, SepRQ aplica un esquema de separacion de fuentes a multiples escalas sin enmascaramiento, de modo que las representaciones aprendidas capturan informacion de cada fuente incluso cuando hay solapamiento temporal. La model card no detalla el numero de capas del encoder ni la configuracion exacta de atencion; si indica que la salida tiene 13 estados ocultos y una dimension de 576 por frame, con una tasa de 20 ms por frame (50 Hz).

El preentrenamiento se llevo a cabo sobre mezclas de dos hablantes generadas al vuelo a partir de las 960 horas de entrenamiento de LibriSpeech. Las mezclas podian incorporar ruido de WHAM! y voz adicional de LibriSpeech, lo que introduce variabilidad acustica y condiciones de cockteler-party. El modelo se distribuye a traves de `transformers` con codigo personalizado y se puede usar congelado para extraccion de caracteristicas o con gradientes activados para fine-tuning. No se mencionan etapas de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo SSL de extraccion de caracteristicas.

## Capacidades

- Extraccion de caracteristicas de voz a partir de audio mono a 16 kHz, con un vector de 576 dimensiones cada 20 ms.
- Acceso a los 13 estados ocultos del modelo para tareas aguas abajo que requieran representaciones intermedias.
- Procesamiento por lotes con padding y mascara de atencion para secuencias de distinta duracion.
- Uso como backbone congelado o para fine-tuning en tareas de voz.
- Orientado a tareas de escenas multihablante: diarizacion, separacion de fuentes y evaluacion de inteligencia de voz (SUPERB multihablante).
- No es un modelo generativo: no produce texto, codigo ni respuestas, ni soporta tool calling o razonamiento multi-paso.
- No se declaran capacidades de vision, audio-vision ni modo de pensamiento.

## Casos de uso

- Diarizacion de hablantes en reuniones y llamadas: el modelo genera representaciones cada 20 ms que alimentan un clasificador o agrupador de segmentos; su entrenamiento sobre mezclas de dos hablantes lo hace adecuado para separar y distinguir dos interlocutores solapados en audio de reunion.
- Separacion de fuentes en grabaciones de dos personas: los estados ocultos de SepRQ sirven como entrada a un modulo de separacion o a un decoder que reconstruye cada voz; los resultados de SUPERB muestran mejoras en SI-SDRi y DER frente a SSL genericos.
- Preprocesado para transcripcion con solapamiento: en pipelines ASR donde dos personas hablan a la vez, SepRQ puede actuar como extractor que ayuda a segmentar o acondicionar el audio antes de pasar por un modelo ASR.
- Analisis de llamadas de atencion al cliente: extraer embeddings por frame para tareas de segmentacion, deteccion de cambios de turno y clasificacion de emocion o intencion en grabaciones con dos participantes.
- Investigacion en aprendizaje auto-supervisado de voz: servir como backbone Base para replicar o extender los experimentos de SUPERB multihablante descritos en el articulo, con fine-tuning sobre tareas etiquetadas.
- Sistemas de identificacion de hablante en entornos ruidosos: combinado con WHAM! durante el entrenamiento, el modelo es robusto a ruido de fondo y puede usarse como extractor para verificacion o clustering de hablantes.
- Prototipado rapido en Python con `transformers`: al integrarse en la libreria estandar, permite cargar el modelo con `AutoModel` y ejecutar extraccion en GPU o CPU sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados de SUPERB multihablante reportados en la model card (SD: DER, SS: SI-SDRi, SE: PESQ y STOI). Flechas indican la direccion mejor.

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
| BestRQ (50 Hz) | Base | No disponible (TODO) | LS-960 | No disponible (TODO) | No disponible (TODO) | No disponible (TODO) | No disponible (TODO) |

En los datos publicados, SepRQ supera a C-HuBERT Base y C-HuBERT Large en DER, SI-SDRi, PESQ y STOI, y lo hace con menos parametros que los modelos Base y con solo 960 horas de LibriSpeech.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~88,6 M de parametros; en precision completa (fp32) el peso ronda los 354 MB y en fp16/bf16 los ~177 MB, a lo que se suma la memoria de activaciones y estados ocultos (13 tensores de dimension 576 por frame). En practica cabe en cualquier GPU consumer con 4 GB o mas, incluso en CPU.
- GPU recomendadas: no requiere hardware de数据中心; RTX 3060/4060, RTX 4090, A100 o H100 son suficientes y sobrados. Para fine-tuning, se recomienda al menos 8-12 GB de VRAM en funcion del tamano de lote.
- Cabe en GPU consumer: si, en tarjetas como GTX 1660, RTX 2060, RTX 3060, RTX 4090, entre otras, siempre que la longitud de audio por lote no sea excesiva.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoFeatureExtractor` (requiere `trust_remote_code=True`), `torch` y `torchaudio`, `speechbrain>=1.0.3`, `transformers>=4.57,<5`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Param (M) | Contexto / Salida | DER ↓ | SI-SDRi ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SepRQ (2 speakers) | 85,68 | Frame cada 20 ms, 576 dim | 2,08 | 12,10 | Apache 2.0 | Hugging Face (`SepRQ/seprq-2spk`) |
| C-HuBERT Base | 96,00 | Representaciones SSL de voz | 2,77 | 11,08 | Apache 2.0 (repositorio C-HuBERT) | Hugging Face |
| WavLM Base+ | 94,70 | Representaciones SSL de voz | 3,50 | 10,85 | MIT | Hugging Face |
| HuBERT Base | 94,68 | Representaciones SSL de voz | 5,88 | 9,36 | Apache 2.0 | Hugging Face |

SepRQ se compara favorablemente con los SSL de cocktail-party y genericos en los datos publicados, con una licencia permisiva y un tamano Base.

## Limitaciones y advertencias

- El preentrenamiento se realizo sobre LibriSpeech, que es ingles; no se declaran otros idiomas, por lo que el rendimiento en castellano u otras lenguas no esta garantizado.
- El modelo esta disenado para mezclas de dos hablantes; su comportamiento con tres o mas hablantes o con senales muy reverberantes no se ha documentado.
- No es un modelo generativo ni de comprension semantica; no sirve para tareas de texto, codigo o razonamiento.
- Requiere cargar codigo personalizado (`trust_remote_code=True`), lo que implica revisar el codigo antes de usarlo en entornos de produccion.
- La tabla de resultados incluye la fila BestRQ con valores "TODO", por lo que la comparacion con esa variante no esta completa.
- No hay datos sobre cuantizacion, VRAM exacta en produccion ni latencia en los materiales facilitados.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar el aviso de licencia y las atribuciones correspondientes.
- La model card no menciona sesgos, tasas de alucinacion (no procede en un extractor) ni limitaciones de contexto maximo.

## Enlaces

- Hugging Face: https://huggingface.co/SepRQ/seprq-2spk
- Paper (arXiv): https://arxiv.org/abs/2610.04690
- Paper (HTML): https://arxiv.org/html/2610.04690
- Repositorio GitHub del proyecto: https://github.com/SevKod/SepRQ
- Logo del proyecto: https://raw.githubusercontent.com/SevKod/SepRQ/main/assets/seprq-logo-card.png
- Diagrama de arquitectura: https://raw.githubusercontent.com/SevKod/SepRQ/main/assets/seprq_architecture.png
