# VinyVan/soloba-ctc-0.6b-v3

## Resumen

`soloba-ctc-0.6b-v3` es un modelo de reconocimiento automático del habla (ASR) para **bambara** (`bm`), una de las lenguas más habladas de Malí. Lo publica el usuario VinyVan como un ajuste fino del modelo `RobotsMali/soloba-ctc-0.6b-v2` de RobotsMali, entrenado con el toolkit NVIDIA NeMo sobre el corpus `RobotsMali/kunkado` (unas 40 horas de audio transcrito y revisado por humanos).

El modelo emplea una arquitectura **FastConformer-CTC** de 0,6B parámetros: un encoder FastConformer con downsampling convolucional 8x y un decoder convolucional entrenado con pérdida CTC. Acepta audio mono a 16 kHz y devuelve transcripciones de texto en bambara, sin etiquetas de eventos acústicos ni puntuación consistente.

Es relevante porque cubre una lengua de bajos recursos poco representada en los sistemas ASR comerciales y porque se distribuye bajo licencia **CC-BY-4.0**, con código de entrenamiento público en `RobotsMali-AI/bambara-asr`. El autor lo describe explícitamente como un esfuerzo de investigación en curso, con WER en torno al 38-39 % en los conjuntos de evaluación declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + decoder convolucional con pérdida CTC (NeMo) |
| Parametros totales | 0,6B (600M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana depende del encoder y de la duración del audio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint NeMo (`.nemo`), distribuido en safetensors/torch dentro de la librería `nemo`; repo de 2,4 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `RobotsMali/soloba-ctc-0.6b-v2` realizado con **NVIDIA NeMo 2.5.0** durante **39.000 pasos** con batch size 32. La arquitectura base es un **FastConformer**, una versión optimizada del Conformer que incorpora downsampling convolucional depthwise-separable 8x, seguido de un decoder convolucional con CTC. El tokenizador se entrenó sobre las transcripciones de texto del split de entrenamiento de `RobotsMali/kunkado` mediante el script oficial de tokenizadores de NeMo (`process_asr_text_tokenizer.py`).

Los datos de entrenamiento proceden del subconjunto revisado por humanos de `RobotsMali/kunkado`, con aproximadamente **40 horas** de habla bambara transcrita. Antes del entrenamiento, el texto se normalizó con la librería `bambara-normalizer`: normalización de números, eliminación de puntuación y eliminación de etiquetas. No se indica en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens de audio procesados. Los scripts y configuraciones de ajuste fino están publicados en el repositorio `RobotsMali-AI/bambara-asr`.

## Capacidades

- Reconocimiento automático del habla en bambara a partir de audio mono en WAV remuestreado a 16 kHz.
- Transcripción offline por lotes mediante `ASRModel.transcribe()` de NeMo.
- Decodificación codiciosa y con beam search (la configuración exportada incluye ambas).
- Salida como objeto hipótesis con atributo de texto (NeMo >= 2.3).
- Normalización previa de texto: el modelo genera transcripciones sin puntuación sistematizada y sin etiquetas de eventos acústicos.
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la tarea ASR.
- No es un modelo de lenguaje generativo: no hay razonamiento, código ni matemáticas.

## Casos de uso

- **Subtitulado y transcripción de contenido en bambara**: útil para radios comunitarias, podcasts o vídeos en bambara donde no existen servicios ASR comerciales fiables; el modelo procesa audio mono a 16 kHz y devuelve transcripciones directamente.
- **Investigación lingüística sobre lenguas de bajos recursos**: permite generar transcripciones de corpus orales para análisis morfológico o sociolingüístico, con la ventaja de estar bajo CC-BY-4.0 y con código de entrenamiento abierto.
- **Base para ajustes finos adicionales**: al ser un checkpoint NeMo documentado, sirve como punto de partida para dominios concretos (noticias, salud, agricultura) aplicando un finetuning con datos etiquetados propios.
- **Prototipos de atención ciudadana en Malí**: transcripción de llamadas o mensajes de voz en bambara para su posterior clasificación o enrutamiento mediante un modelo de lenguaje de texto separado.
- **Evaluación comparativa de ASR en lenguas africanas**: su integración en `model-index` con métricas WER y CER en Kunkado y Nyana Eval lo hace apto como línea base reproducible en benchmarks multilingües.
- **Accesibilidad y documentación comunitaria**: generación de actas o resúmenes escritos de reuniones comunitarias grabadas, posteriormente revisados por un hablante nativo dada la tasa de error actual.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Decoding | WER (%) | CER (%) |
|---|---|---|---|
| Kunkado (test, bm) | CTC | 38,87 | 21,65 |
| Nyana Eval (test, bm) | CTC | 38,69 | 18,92 |

Los resultados corresponden al `model-index` oficial del repositorio. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: un modelo de 0,6B parámetros en precisión completa (FP32) ocupa unos 2,4 GB de pesos; en FP16/BF16, alrededor de 1,2-1,5 GB, más el estado del encoder para audios largos.
- **GPU recomendadas**: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en FP16 (RTX 3060, RTX 4060, RTX 4090, A10, L4). Para entrenamiento o ajuste fino, se recomienda A100/H100 o GPUs con 24 GB o más.
- **Consumer GPU**: sí cabe cómodamente en GPUs de consumo con 6 GB o más; en 4 GB puede ser ajustado con audios muy largos.
- **Opciones de despliegue**: principalmente mediante el toolkit NVIDIA NeMo (`nemo-toolkit['asr']`) y `ASRModel.from_pretrained`. No se documentan exportaciones a ONNX, GGUF ni integración con vLLM ni llama.cpp (orientados a LLMs, no a este formato).
- **Latencia y throughput**: no disponibles en la información proporcionada. El downsampling 8x del FastConformer reduce la secuencia en la salida, lo que suele traducirse en inferencias rápidas incluso en GPUs modestas, pero no hay cifras publicadas.
- **Compatibilidad NeMo**: el checkpoint se creó con NeMo 2.5.0; con versiones más recientes (2.7.x) puede fallar por la expectativa de `key_phrase_items_list` en el esquema estricto de decodificación (issue `NVIDIA-NeMo/Speech#15658`). La model card incluye un parche documentado para aplicar antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Idioma | WER declarado | Licencia |
|---|---|---|---|---|---|
| `VinyVan/soloba-ctc-0.6b-v3` | 0,6B | FastConformer-CTC | Bambara | 38,87 % (Kunkado) | CC-BY-4.0 |
| `RobotsMali/soloba-ctc-0.6b-v2` | 0,6B | FastConformer-CTC | Bambara | No disponible | No disponible |
| Otros modelos ASR para bambara | No disponible | No disponible | Bambara | No disponible | No disponible |

La única comparación directa posible es con el modelo base `RobotsMali/soloba-ctc-0.6b-v2`, del que este es un ajuste fino; la model card no detalla las métricas de la versión v2, por lo que no se puede cuantificar la mejora. No se han identificado en la información disponible otros modelos públicos de ASR en bambara de tamaño y arquitectura comparables (como Whisper o wav2vec2 ajustados a `bm`) que aporten cifras verificables.

## Limitaciones y advertencias

- **Tasa de error alta**: el WER ronda el 38-39 % en los conjuntos de evaluación declarados, lo que implica que aproximadamente 4 de cada 10 palabras transcritas contienen errores; no es adecuado para uso en producción sin post-procesado o revisión humana.
- **Sin puntuación ni mayúsculas sistemáticas**: la model card advierte de que el modelo no produce puntuación ni mayúsculas de forma consistente.
- **No genera etiquetas de eventos acústicos**: aunque el dataset Kunkado las contiene, el modelo no las emite en sus transcripciones.
- **Generalización limitada**: el autor advierte explícitamente de que el modelo puede no generalizar bien entre todos los dialectos y condiciones de grabación.
- **Estado de investigación**: se trata de un modelo en desarrollo activo; el autor indica que se espera una evaluación humana y nuevas versiones.
- **Ámbito lingüístico estrecho**: solo bambara; no está entrenado ni evaluado en castellano ni en otras lenguas.
- **Sin datos sobre sesgos**: no disponible información sobre sesgos por género, edad o acento.
- **Compatibilidad de dependencias**: la carga con NeMo 2.7.x requiere aplicar el parche descrito en la model card para evitar fallos de esquema.
- **Uso comercial permitido pero condicionado**: la licencia CC-BY-4.0 exige atribución; no hay cláusula de uso no comercial, pero el autor recomienda prudencia dado el estado experimental.

## Enlaces

- [Hugging Face: VinyVan/soloba-ctc-0.6b-v3](https://huggingface.co/VinyVan/soloba-ctc-0.6b-v3)
- [Modelo base: RobotsMali/soloba-ctc-0.6b-v2](https://huggingface.co/RobotsMali/soloba-ctc-0.6b-v2)
- [Dataset: RobotsMali/kunkado](https://huggingface.co/datasets/RobotsMali/kunkado)
- [Dataset de evaluación: RobotsMali/nyana-eval](https://huggingface.co/datasets/RobotsMali/nyana-eval)
- [Repositorio de entrenamiento: RobotsMali-AI/bambara-asr](https://github.com/RobotsMali-AI/bambara-asr/)
- [NVIDIA NeMo](https://github.com/NVIDIA/NeMo)
- [Documentación de FastConformer en NeMo](https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer)
- [Script de tokenizador de NeMo](https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py)
- [Librería bambara-normalizer](https://pypi.org/project/bambara-normalizer/)
- [Issue de compatibilidad NeMo: NVIDIA-NeMo/Speech#15658](https://github.com/NVIDIA-NeMo/Speech/issues/15658)
