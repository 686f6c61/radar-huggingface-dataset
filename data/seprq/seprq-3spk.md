# SepRQ/seprq-3spk

## Resumen

SepRQ (3 speakers) es un modelo de aprendizaje autosupervisado para representaciones de audio y voz, desarrollado por el autor SepRQ (Séverin Baroudi, Hervé Bredin y Ricard Marxer en el paper asociado). Está preentrenado con mezclas de tres hablantes y expone la tarea `feature-extraction`, es decir, se usa como extractor de características congelado o como base para fine-tuning. La idea central es entrenar el modelo sobre mezclas multi-hablante para que las representaciones sean útiles en tareas de separación, diarización y reconocimiento de hablante.

Arquitectura basada en transformer de 88,5 millones de parámetros (88.557.584 según los metadatos del Hub), entrenada sobre mezclas de tres hablantes generadas al vuelo a partir del conjunto de entrenamiento de LibriSpeech (960 horas), con posibles contaminantes de ruido WHAM! y voz adicional. La salida es una secuencia de 576 dimensiones con un frame cada 20 ms y hasta 13 hidden states.

Es relevante porque ataca el problema de aprender representaciones en escenarios "cocktail party" (varios hablantes simultáneos): en los benchmarks reportados sobre SUPERB multi-hablante, DIHARD 3 y WSJ0-2/3mix obtiene mejores métricas que líneas base genéricas como HuBERT Base o WavLM Base+, con un número de parámetros inferior al de las variantes Base de 94 M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalle detallado en el diagrama de arquitectura del repo); salida de 576 dims, frame cada 20 ms, 13 hidden states |
| Parámetros totales | 88.557.584 (88,56 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de entrada en muestras de audio no especificada en la tarjeta) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (metadato Hub vacío; entrenado con LibriSpeech) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`, requiere `trust_remote_code=True`) |
| Tarea / pipeline | feature-extraction (audio, 16 kHz mono) |
| Dependencias | `torch`, `torchaudio`, `speechbrain>=1.0.3`, `transformers>=4.57,<5` |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

SepRQ se basa en un backbone transformer que procesa waveform mono a 16 kHz y produce representaciones de 576 dimensiones con un frame cada 20 ms (50 Hz), junto con 13 capas de hidden states. El código personalizado debe cargarse con `trust_remote_code=True`. Los detalles exactos de escalado, número de capas y mecanismo de atención están ilustrados en el diagrama de arquitectura del repositorio y en la sección 3 del paper (arXiv:2610.04690), no reproducidos en la tarjeta.

El preentrenamiento es autosupervisado y específico para mezclas: se construyen mezclas de tres hablantes al vuelo a partir de las 960 horas de LibriSpeech, pudiendo añadir ruido WHAM! y voz adicional de LibriSpeech. El objetivo técnico destacado es un esquema de enmascaramiento y separación multi-escala sin máscaras ("mask-free, multi-scale source separation"), que según el título del paper constituye la innovación principal. La evaluación del paper reporta la variante de 2 hablantes en SUPERB multi-hablante y la variante de 3 hablantes en los benchmarks fuera de dominio (DIHARD 3 y WSJ0-2/3mix).

## Capacidades

- Extracción de características de audio: produce `last_hidden_state` (1, frames, 576) y 13 hidden states, un frame cada 20 ms.
- Soporte de fine-tuning: el modelo puede descongelarse cambiando `model.requires_grad_(True)`.
- Entrada de batches irregulares mediante padding y atención enmascarada (lista de waveforms mono).
- Representaciones entrenadas para escenarios multi-hablante: separación de fuentes, diarización y reconocimiento de hablante mediante sondas o modelos aguas abajo.
- No es un modelo generativo de texto ni de audio: no genera respuestas, transcripciones ni diálogo.
- No se documentan capacidades de tool calling, agentes, visión, multimodalidad ni modo "thinking".
- Capacidades multilingües: no disponibles; el corpus de entrenamiento es LibriSpeech (inglés).

## Casos de uso

- Diarización de hablantes en reuniones y llamadas: las representaciones se emplean como entrada de un cabezal EEND; en el paper, SepRQ (3 src) alcanza DER 16,4 en DIHARD 3 frente a 17,7 de HuBERT Base y 16,6 de WavLM Base+.
- Separación de fuentes en audio de producción: sirve como upsteam para modelos tipo ConvTasNet; en WSJ0-3mix logra SDRi 17,2 frente a 13,2 de WavLM Base.
- Sistemas de reconocimiento de hablante en entornos ruidosos: extracción congelada a 50 Hz y 576 dims para clasificación o verificación de hablante con sondas ligeras.
- Preprocesado para ASR multi-hablante: características robustas a solapamiento que alimentan un back-end de reconocimiento en reuniones o transcripciones de podcast.
- Investigación en aprendizaje autosupervisado de audio: modelo base de 88,56 M con licencia Apache-2.0 para reproducir y extender experimentos de separación enmascarada multi-escala.
- Fine-tuning con SpeechBrain en tareas específicas: integración documentada con `speechbrain>=1.0.3` y `transformers>=4.57,<5` para adaptar el modelo a dominios propios.
- Análisis forense o de medios: segmentación y atribución de hablantes en grabaciones con varios interlocutores simultáneos.

## Benchmarks y rendimiento

Resultados reportados en la tarjeta (SUPERB multi-hablante). SD = speaker diarization (DER ↓), SS = speaker/source separation (SI-SDRi ↑), SE = speech enhancement (PESQ ↑, STOI ↑).

| Modelo | Clase | #Param (M) | Datos (h) | SD DER ↓ | SS SI-SDRi ↑ | SE PESQ ↑ | SE STOI ↑ |
|---|---|---|---|---|---|---|---|
| HuBERT Base | Base | 94,68 | LS-960 | 5,88 | 9,36 | 2,58 | 93,9 |
| WavLM Base | Base | 94,70 | LS-960 | 4,55 | 10,37 | 2,58 | 94,0 |
| WavLM Base+ | Base | 94,70 | Mix-94k | 3,50 | 10,85 | 2,63 | 94,3 |
| HuBERT Large | Large | 316,62 | LL-60k | 5,75 | 10,45 | 2,64 | 94,2 |
| WavLM Large | Large | 316,62 | Mix-94k | 3,24 | 11,19 | 2,70 | 94,5 |
| C-HuBERT Base | Base | 96,00 | LS-960 | 2,77 | 11,08 | 2,63 | 94,0 |
| C-HuBERT Large | Large | 318,00 | LL-60k | 2,65 | 11,24 | 2,65 | 94,3 |
| SepRQ (2 speakers) | Base | 85,68 | LS-960 | 2,08 | 12,10 | 2,67 | 94,4 |
| BestRQ (50 Hz) | Base | TODO | LS-960 | TODO | TODO | TODO | TODO |

Resultados fuera de dominio (EEND en DIHARD 3 y ConvTasNet en WSJ0-2/3mix):

| Upstream | DIHARD 3 FA / MD / SC ↓ | DIHARD 3 DER ↓ | WSJ0-2mix SDRi ↑ | WSJ0-3mix SDRi ↑ |
|---|---|---|---|---|
| w/o SSL features | 6,1 / 8,1 / 4,9 | 19,3 | 16,4 | 13,1 |
| HuBERT Base | 4,3 / 8,6 / 4,7 | 17,7 | 17,0 | 12,7 |
| WavLM Base | 4,4 / 8,3 / 4,5 | 17,3 | 17,5 | 13,2 |
| WavLM Base+ | 4,8 / 7,6 / 4,2 | 16,6 | 18,2 | 13,4 |
| SepRQ (2 src) | 4,9 / 7,4 / 3,8 | 16,1 | 19,8 | 14,5 |
| SepRQ (3 src) | 5,0 / 7,3 / 4,1 | 16,4 | 19,4 | 17,2 |

Nota: la fila de BestRQ(50 Hz) figura como TODO en la tarjeta; no se dispone de sus valores. La variante de 3 hablantes corresponde a este checkpoint y solo aparece evaluada en los benchmarks fuera de dominio.

## Requisitos de hardware

- VRAM estimada: no disponible como dato publicado. Como referencia por tamaño, un modelo de 88,56 M en fp32 ocupa en torno a 0,35 GB de pesos; en fp16/bf16 aproximadamente 0,18 GB; en int8 aproximadamente 0,09 GB. La VRAM total dependerá de la longitud de audio de entrada y del tamaño de batch, no especificados.
- GPU recomendadas: no disponibles en la tarjeta. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM (p. ej., GTX 1650, RTX 3060, RTX 4090) debería poder ejecutar inferencia en fp32/bf16; A100/H100 solo serían necesarias para batches grandes o entrenamiento.
- Cabe en GPU de consumo: sí previsiblemente, dado el tamaño de 88,56 M, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: el modelo se carga vía `transformers` con `AutoFeatureExtractor` y `AutoModel(trust_remote_code=True)`. No se documentan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos de texto; no aplican a este extractor de audio). SpeechBrain se usa para el flujo de extracción.
- Latencia y throughput: no disponibles.
- Requisitos de software: `torch`, `torchaudio`, `speechbrain>=1.0.3`, `transformers>=4.57,<5`; entrada de audio mono a 16 kHz.

## Comparativa con modelos similares

| Modelo | #Param (M) | Datos | Licencia | Enfoque | Resultado destacado |
|---|---|---|---|---|---|
| SepRQ (3 speakers) | 88,56 | LS-960 (mezclas 3 hablantes) | Apache-2.0 | SSL para mezclas multi-hablante | DER 16,4 en DIHARD 3; SDRi 17,2 en WSJ0-3mix |
| SepRQ (2 speakers) | 85,68 | LS-960 | Apache-2.0 (asumido por la familia) | SSL para mezclas 2 hablantes | DER 16,1; SDRi 19,8; SI-SDRi 12,10 |
| WavLM Base+ | 94,70 | Mix-94k | MIT (según el modelo original) | SSL genérico de voz | DER 16,6; SDRi 13,4 en WSJ0-3mix |
| HuBERT Base | 94,68 | LS-960 | Apache-2.0 (según el modelo original) | SSL genérico de voz | DER 17,7; SDRi 12,7 en WSJ0-3mix |
| C-HuBERT Base | 96,00 | LS-960 | MIT (según el modelo original) | SSL para cocktail party | DER 2,77; SI-SDRi 11,08 (SUPERB) |

La diferencia clave frente a los SSL genéricos (HuBERT, WavLM) es el entrenamiento con mezclas de varios hablantes, que mejora la separación y la diarización fuera de dominio. Frente a C-HuBERT, SepRQ (2 speakers) obtiene mejores métricas en SUPERB multi-hablante con menos parámetros (85,68 M frente a 96,00 M). Los datos de licencias de los modelos de comparación son los estándar de sus publicaciones, no se verifican en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explícita; el entrenamiento con LibriSpeech (inglés, audiolibros) puede introducir sesgos de dominio, acento y género no evaluados en la tarjeta.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto ni audio), pero las representaciones sí pueden degradar la calidad de tareas aguas abajo (p. ej., diarización) si el dominio se aleja del entrenamiento.
- Limitaciones de contexto o idioma: solo se ha documentado entrenamiento con LibriSpeech (inglés); los idiomas soportados figuran como no disponibles. No hay datos sobre longitud máxima de audio que el modelo procesa en una pasada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; debe conservarse el aviso de copyright y la licencia. El código remoto personalizado (`trust_remote_code=True`) debe revisarse antes de ejecutarlo en producción.
- Tren de dependencias restringido: `transformers>=4.57,<5`; actualizaciones a la versión 5 podrían romper la carga.
- El modelo es un extractor de características, no un pipeline completo; requiere cabezales o modelos aguas abajo para diarización, separación o reconocimiento de hablante.
- La tarjeta contiene valores TODO (BestRQ(50 Hz)) y alguna etiqueta con emoji, lo que sugiere documentación inacabada; conviene contrastar con el paper antes de decisiones de producción.
- El checkpoint de 3 hablantes no tiene resultados propios publicados en la tabla SUPERB multi-hablante; su evaluación se limita a los benchmarks fuera de dominio.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/SepRQ/seprq-3spk
- Paper en arXiv: https://arxiv.org/abs/2610.04690
- Versión HTML del paper (sección de entrenamiento y evaluación): https://arxiv.org/html/2610.04690#S3
- Repositorio GitHub del proyecto SepRQ: https://github.com/SevKod/SepRQ
- Logo (asset): https://raw.githubusercontent.com/SevKod/SepRQ/main/assets/seprq-logo-card.png
- Diagrama de arquitectura (asset): https://raw.githubusercontent.com/SevKod/SepRQ/main/assets/seprq_architecture.png
