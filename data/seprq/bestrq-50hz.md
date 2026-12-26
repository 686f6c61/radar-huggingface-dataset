# SepRQ/bestrq-50hz

## Resumen

BestRQ (50 Hz) es un modelo de representacion de voz auto-supervisado desarrollado por el equipo SepRQ (Séverin Baroudi, Hervé Bredin y Ricard Marxer), exportado a formato transformers en el Hub bajo la cuenta SepRQ. Se trata del baseline de prediccion enmascarada para hablante unico de la familia SepRQ, disenado para extraer representaciones latentes de audio a 50 Hz (un frame cada 20 ms) mediante el aprendizaje de objetivos de un cuantizador aleatorio fijo sobre frames enmascarados.

El modelo cuenta con 88,56 millones de parametros y produce representaciones de dimension 576 a una tasa de 50 frames por segundo desde audio mono a 16 kHz. Su relevancia radica en que sirve como pieza de referencia para la investigacion en separacion de fuentes y representacion de mezclas de voz, y permite extraccion de caracteristicas congeladas o fine-tuning sobre tareas aguas abajo como diarizacion, separacion y mejora de voz.

Se publica bajo licencia Apache 2.0, con pesos en safetensors y codigo personalizado (`trust_remote_code=True`) que carga el wrapper de SepRQ. El checkpoint liberado se entrena sobre las 960 horas de LibriSpeech (single-speaker).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer auto-supervisado (BestRQ, prediccion enmascarada) |
| Parametros totales | 88.557.424 (88,56 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana variable; 1 frame cada 20 ms, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre LibriSpeech en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BestRQ (50 Hz) es un modelo de representacion de voz auto-supervisado que sigue el paradigma BestRQ: durante el preentrenamiento se enmascaran frames de la señal de entrada y la red aprende a predecir objetivos generados por un cuantizador aleatorio fijo (random quantizer) sobre esos frames. Patron closely related a los enfoques tipo HuBERT/BEST-RQ, pero orientado a representaciones de hablante unico para servir de baseline dentro de la linea SepRQ. El encoder produce secuencias de 576 dimensiones a 50 Hz, es decir, un vector cada 20 ms, ademas de exponer 13 estados ocultos intermedios (hidden states) para uso aguas abajo. El preprocesador de forma de onda preserva la amplitud y el encoder aplica su propia normalizacion de caracteristicas.

El checkpoint publicado se preentreno sobre las 960 horas completas del conjunto de entrenamiento de LibriSpeech (hablante unico). Los detalles completos de optimizacion, composicion de datos y receta de entrenamiento estan en el paper SepRQ (arXiv:2610.04690), en el que esta arquitectura actua como baseline frente a variantes multi-hablante y de separacion. No se especifica un regimen de RLHF/DPO, ni el numero exacto de tokens de audio procesados, ni se describen innovaciones adicionales como decodificacion especulativa o atencion lineal; en la informacion disponible no constan.

## Capacidades

- Extraccion de caracteristicas de voz auto-supervisadas a 50 Hz (vector de 576 dimensiones por frame, 1 frame cada 20 ms) desde audio mono a 16 kHz.
- Produccion de 13 hidden states por capa, utiles para sondeos (probing) y fine-tuning.
- Soporte de fine-tuning posterior congelando o no el encoder (el snippet del autor demuestra `requires_grad_(True)` con el encoder en modo eval).
- Extraccion congelada (frozen feature extraction) sin reentrenar pesos.
- Procesamiento de lotes con relleno (padding) mediante `attention_mask` para longitudes irregulares.
- Integracion con el paquete `seprq` (clase `SepRQEncoder`) ademas de `transformers` con `trust_remote_code=True`.
- No que consta: generacion de texto, razonamiento, matematicas, vision, tool calling, function calling, capacidades de agente, thinking mode, audio generativo o capacidades multilingues explicitas. La model card no las menciona.

## Casos de uso

- Diarizacion de hablantes (speaker diarization): usar el encoder congelado para extraer embeddings por frame y entrenar un clasificador/agrupador que asigne hablantes a uttarencias; en el paper, SepRQ (base) obtiene DER 2,08 frente a 2,65-5,88 de baselines (C-HuBERT Large y HuBERT Base) en el escenario reportado.
- Separacion de voz (speech separation): servir como bonificador/encoder de referencia en pipelines que reciben mezclas de dos speakers y predicen mascaras o embeddings separados; en la tabla del autor, SepRQ reporta SI-SDRi 12,10 frente a 11,24 de C-HuBERT Large.
- Mejora de voz (speech enhancement): extraer representaciones de audio ruidoso como entrada a un head de mejora, con metricas PESQ 2,67 y STOI 94,4 reportadas para SepRQ en la tabla.
- Fine-tuning sobre tareas aguas abajo de voz para investigacion: cargar el checkpoint con `AutoModel.from_pretrained` y anadir cabezas para reconocimiento de fonemas, deteccion de emocion o extraccion de speaker embeddings, aprovechando los 13 hidden states.
- Investigacion de representaciones de hablante unico: usar BestRQ como baseline controlado (entrenado en LibriSpeech 960 h) para aislar el efecto de tecnicas de separacion o enmascarado en nuevos experimentos.
- Extraccion de caracteristicas en pipelines de audio a gran escala: al ser un encoder ligero (88,56 M) y operar a 50 Hz, permite procesar horas de audio en lotes para indexacion o clustering de voz.
- Construccion de sistemas de analisis de reuniones: combinar los embeddings a 50 Hz con segmentacion temporal para clasificar turnos de habla y detectar cambios de speaker en grabaciones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del checkpoint de 960 horas de BestRQ (50 Hz) en la informacion disponible. La model card indica explicitamente que la fila de BestRQ corresponde a una ablacion separada de 100 horas (LS-100) en la Tabla 1 del paper y que el checkpoint liberado de 960 horas no tiene puntuacion en esa tabla. Los datos disponibles de esa ablacion y del modelo hermano SepRQ (2 speakers) son:

| Modelo | Clase | Parametros (M) | Datos (h) | SD (DER ↓) | SS (SI-SDRi ↑) | SE (PESQ ↑) | SE (STOI ↑) |
|---|---|---|---|---|---|---|---|
| HuBERT Base | Base | 94,68 | LS-960 | 5,88 | 9,36 | 2,58 | 93,9 |
| WavLM Base | Base | 94,70 | LS-960 | 4,55 | 10,37 | 2,58 | 94,0 |
| WavLM Base+ | Base | 94,70 | Mix-94k | 3,50 | 10,85 | 2,63 | 94,3 |
| HuBERT Large | Large | 316,62 | LL-60k | 5,75 | 10,45 | 2,64 | 94,2 |
| WavLM Large | Large | 316,62 | Mix-94k | 3,24 | 11,19 | 2,70 | 94,5 |
| C-HuBERT Base | Base | 96,00 | LS-960 | 2,77 | 11,08 | 2,63 | 94,0 |
| C-HuBERT Large | Large | 318,00 | LL-60k | 2,65 | 11,24 | 2,65 | 94,3 |
| SepRQ (2 speakers) | Base | 85,68 | LS-960 | 2,08 | 12,10 | 2,67 | 94,4 |
| BestRQ (50 Hz, ablacion 100 h) | Base | no disponible | LS-100 | 7,24 | 9,55 | no disponible | no disponible |

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto: este es un modelo de audio, no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia congelada: aproximadamente 0,4-0,7 GB en fp32/fp16 considerando los 88,56 M de parametros; en el repo los pesos ocupan 0,4 GB en safetensors.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia y fine-tuning por el tamano reducido; para entrenamiento de alto throughput con lotes grandes se recomiendan A100-80GB o H100.
- Cabe en GPU consumer: si, en cualquier GPU con >= 2 GB de VRAM (RTX 3050, GTX 1660, etc.), ya que el modelo es pequeno y la ram de trabajo depende del tamano del lote.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `transformers>=4.57,<5`, `torch`, `torchaudio` y `speechbrain>=1.0.3`), y el paquete `seprq` (`pip install seprq`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La model card no publica tiempos; en una GPU media el calculo es trivial, pero no hay medida oficial.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto / tasa | Licencia | DER (SD ↓) | SI-SDRi (SS ↑) | Disponibilidad |
|---|---|---|---|---|---|---|
| BestRQ (50 Hz) | 88,56 | 50 Hz (no informado) | Apache 2.0 | no disponible (ablacion 100 h: 7,24) | no disponible (ablacion 100 h: 9,55) | Hugging Face |
| SepRQ (2 speakers) | 85,68 | 50 Hz | no disponible en la info | 2,08 | 12,10 | Hugging Face (cuenta SepRQ) |
| HuBERT Base | 94,68 | 50 Hz | no disponible en la info | 5,88 | 9,36 | Hugging Face |
| WavLM Base+ | 94,70 | 50 Hz | no disponible en la info | 3,50 | 10,85 | Hugging Face |
| C-HuBERT Base | 96,00 | 50 Hz | no disponible en la info | 2,77 | 11,08 | Hugging Face |

BestRQ se situa en la misma clase de tamano (base, ~85-96 M de parametros) que HuBERT Base, WavLM Base+ y C-HuBERT Base, todos ellos preentrenados sobre LibriSpeech 960 h o mezclas mayores (Mix-94k). El modelo hermano SepRQ es la referencia mas cercana en rendimiento reportado en tareas multi-hablante.

## Limitaciones y advertencias

- Sesgos conocidos: no informados en la informacion disponible; al entrenarse sobre LibriSpeech (ingles, audiolibros), las representaciones pueden estar sesgadas hacia voz de lectura en ingles.
- Riesgo de alucinacion: al ser un modelo de extraccion de caracteristicas, no genera texto; el riesgo de alucinacion en sentido textual no aplica, aunque las predicciones enmascaradas pueden ser imprecisas en audio fuera de dominio.
- Limitaciones de contexto o idioma: solo se reporta entrenamiento en LibriSpeech (ingles); no se documenta soporte multilingue ni generalizacion fuera de dominio. La longitud de contexto no esta declarada, aunque la tasa de 50 Hz (frame cada 20 ms) condiciona el costo creciente con la duracion del audio.
- Restricciones de licencia: licencia Apache 2.0; no se identifican restricciones no comerciales en la model card, pero conviene revisar los terminos del wrapper cuando se activa `trust_remote_code=True`.
- Caveat importante: la ejecucion de codigo personalizado requiere `trust_remote_code=True` con el consiguiente riesgo de seguridad; ademas, el snippet del autor exige `transformers>=4.57,<5` y `speechbrain>=1.0.3`.
- Caveat importante: el checkpoint publicado (960 h) no tiene puntuacion en las tablas del paper; la fila de BestRQ corresponde a una ablacion de 100 h. No se debe comparar directamente ese resultado con los modelos de 960 h.
- No se documenta compatibilidad con cuantizaciones de bajo bit (GGUF, int8/int4) ni con servidores de inferencia de alto nivel (vLLM, TGI, Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SepRQ/bestrq-50hz
- Proyecto SepRQ (modelo relacionado y tareas aguas abajo): https://huggingface.co/SepRQ/SepRQ
- Checkpoint original: https://huggingface.co/SepRQ/SepRQ/tree/9268e650fc222336cc8b944f3b4cf7effc704573/BestRQ_50Hz
- Paper SepRQ (arXiv): https://arxiv.org/abs/2610.04690
- Version HTML del paper: https://arxiv.org/html/2610.04690#S3
- Paquete Python `seprq`: `pip install seprq` (no se proporciona URL en la informacion)
- Ejemplo de audio del autor: https://huggingface.co/SepRQ/SepRQ/blob/main/ex/mix.wav
