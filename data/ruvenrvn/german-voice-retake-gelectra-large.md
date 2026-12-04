# RuvenRVN/german-voice-retake-gelectra-large

## Resumen

`german-voice-retake-gelectra-large` es un modelo de clasificación de tokens en alemán derivado de `deepset/gelectra-large` (un encoder bidireccional tipo ELECTRA) y afinado por el autor RuvenRVN para detectar tomas falsas, reinicios y disfluencias en transcripciones de audio. Su tarea concreta es marcar qué palabras de una transcripción con marcas de tiempo (formato WhisperX) deben eliminarse en un proceso de edición de vídeo o voiceover: falsos comienzos, repeticiones en cascada, cortes de palabra, ruido de ASR, correcciones numéricas, muletillas y alucinaciones de silencio de Whisper.

El modelo no es un generador de texto ni un LLM: es un etiquetador token a token con esquema BIO (`KEEP`, `B-CUT`, `I-CUT`) que además codifica las pausas entre palabras como tokens especiales (`[P_SHORT]`, `[P_MED]`, `[P_LONG]`) en función de la duración del silencio. Se distribuye cuantizado a INT8 en formato ONNX y está pensado para ejecutarse íntegramente en CPU con `onnxruntime`, sin GPU ni servidor de inferencia.

Es relevante porque resuelve un paso muy específico de los pipelines de edición automática de vídeo en alemán con un coste computacional mínimo (unos 0,17 s para un vídeo corto de 60 s y entre 3 y 5 s para un vídeo largo de 15-16 minutos) y una licencia MIT que permite uso comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional tipo ELECTRA (`deepset/gelectra-large`) |
| Parámetros totales | no disponible (modelo base `gelectra-large`; el repo contiene pesos ONNX INT8 de 434,8 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 dinámica por canal solo en `MatMul` (`QUInt8`), exportada a ONNX |
| Idiomas soportados | alemán (`de`) |
| Licencia | MIT |
| Formato de pesos | `model_int8.onnx` (ONNX Runtime), tokenizer de Hugging Face, `label_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `deepset/gelectra-large`, un encoder bidireccional ELECTRA preentrenado en alemán, y se afina como clasificador de tokens con tres etiquetas BIO (`KEEP`, `B-CUT`, `I-CUT`). Antes de la tokenización, el pipeline inserta tokens especiales de pausa (`[P_SHORT]` para silencios de al menos 180 ms, `[P_MED]` para al menos 350 ms y `[P_LONG]` para al menos 850 ms) intercalados entre las palabras de la transcripción WhisperX; estos tokens de pausa se ignoran en la pérdida y en la inferencia (se marcan con `-100` durante el entrenamiento).

El autor declara el uso de los datasets `emilpartow/german-parliament-speeches`, `HuggingFaceFW/fineweb-2` y `wikimedia/wikipedia`, aunque la model card no detalla la composición exacta del conjunto de entrenamiento ni el número de tokens. El umbral de decisión recomendado es 0,60, calibrado sobre transcripciones reales de creadores alemanes. La cuantización INT8 se verificó contra la versión PyTorch original con un 99,87 % de acuerdo en el argmax y una F1 de verificación de 0,9671 frente a 0,9622 del modelo sin cuantizar.

## Capacidades

- Detección de tomas falsas y reinicios de frase (retakes) en transcripciones alemanas con marcas de tiempo.
- Detección de cortes de palabra, tartamudeos y reinicios en cascada.
- Identificación de muletillas y ruido de ASR.
- Detección de correcciones numéricas en el habla.
- Detección de alucinaciones de silencio generadas por Whisper en pasajes sin habla real.
- Codificación explícita de pausas por duración (180 ms, 350 ms, 850 ms) como tokens especiales.
- Salida token a token en formato BIO (`KEEP`, `B-CUT`, `I-CUT`) lista para filtrar palabras.
- Inferencia 100 % local en CPU mediante `onnxruntime`, sin GPU ni API en la nube.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador de tokens.

## Casos de uso

- Edición automática de vídeo para creadores de contenido en alemán: el modelo marca las palabras que deben cortarse en la transcripción y el editor elimina esos fragmentos del audio, reduciendo el tiempo de montaje manual de vídeos largos (15-16 minutos procesados en 3-5 s en CPU).
- Limpieza de transcripciones de voiceover: tras pasar WhisperX, se aplica el modelo para eliminar tomas falsas y repeticiones antes de publicar subtítulos o guiones.
- Subtitulado profesional: al eliminar las disfluencias marcadas como `B-CUT`/`I-CUT`, los subtítulos resultantes son más legibles y reflejan el discurso final deseado.
- Preprocesado de corpus de habla para investigación: filtrado de tomas falsas en grabaciones de discurso parlamentario o entrevistas antes de análisis lingüístico.
- Control de calidad de pipelines ASR: detección de alucinaciones de silencio de Whisper en pasajes sin habla, que de otro modo introducirían texto espurio en la transcripción.
- Herramientas de accesibilidad: generación de transcripciones limpias para personas con discapacidad auditiva, eliminando ruido de ASR y repeticiones involuntarias.
- Automatización de postproducción en estudios pequeños: al ejecutarse solo en CPU y sin dependencias de nube, puede integrarse en estaciones de trabajo modestas o en contenedores sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Transcripciones reales de creadores alemanes (3 vídeos, umbral 0,60) | Word Precision | 0,7941 |
| Transcripciones reales de creadores alemanes (3 vídeos, umbral 0,60) | Word Recall | 0,7788 |
| Transcripciones reales de creadores alemanes (3 vídeos, umbral 0,60) | Word F1 | 0,7864 |
| Transcripciones reales de creadores alemanes (3 vídeos, umbral 0,60) | Word F0.5 | 0,7910 |
| Validación sintética y hard-negative (3.000 pasajes) | Word F1 | 0,9988 |
| Validación sintética y hard-negative (3.000 pasajes) | Falsos positivos en hard-negatives | 8 / 25.088 palabras (0,032 %) |

Evaluación sobre vídeos reales no vistos (4 vídeos, `model_int8.onnx` en CPU):

| Vídeo | Palabras | Inferencia CPU | Resultado |
|---|---:|---:|---|
| Explicativo financiero de 16 min (tema no visto) | 2.287 | 4,96 s | 12/12 (100 %) de recall en benchmark de retakes; 57 tramos de corte (~77,5 s) |
| Ensayo largo de gaming (limpio) | 1.445 | 3,04 s | 0/1.445 (0,00 %) falsos positivos |
| Short #1 (limpio) | 151 | 0,18 s | 0/151 (0,00 %) falsos positivos |
| Short #2 (limpio) | 147 | 0,17 s | 0/147 (0,00 %) falsos positivos |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU de consumo: no aplica, ya que la distribución es ONNX INT8 para CPU; el tamaño del artefacto es de 434,8 MB.
- Opciones de despliegue: `onnxruntime` con `CPUExecutionProvider` (proveedor recomendado por el autor), integración en pipelines Python con `huggingface_hub` y `transformers` para el tokenizer.
- Latencia y throughput estimados: ~0,17-0,18 s para un vídeo corto de ~150 palabras y ~3,0-5,0 s para un vídeo largo de 1.445-2.287 palabras en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `german-voice-retake-gelectra-large` | Clasificador de tokens ELECTRA alemán, INT8 ONNX | no disponible (base `gelectra-large`) | no disponible | MIT | Hugging Face |
| `deepset/gelectra-large` | Encoder ELECTRA alemán base | no disponible | no disponible | MIT | Hugging Face |
| `deepset/gelectra-base` | Encoder ELECTRA alemán base | no disponible | no disponible | MIT | Hugging Face |

No se dispone de información sobre otros modelos especializados en detección de retakes y disfluencias en alemán en la documentación proporcionada, por lo que la comparativa se limita al modelo base y su variante `base`.

## Limitaciones y advertencias

- El modelo solo está entrenado y validado para alemán; no se garantiza su comportamiento en otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La evaluación sobre transcripciones reales muestra una F1 de 0,7864, con precisión y recall en torno a 0,78-0,79; en producción pueden aparecer errores en pasajes ambiguos.
- Depende de la calidad de la transcripción WhisperX y de las marcas de tiempo; errores de ASR o desalineaciones temporales pueden degradar las predicciones.
- El umbral de decisión (0,60) está calibrado sobre un conjunto específico de creadores alemanes; puede requerir reajuste en otros dominios.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de falsos positivos en repeticiones enfáticas intencionadas o pausas dramáticas; el autor reporta un 0,032 % de falsos positivos en hard-negatives, pero el riesgo persiste en dominios no cubiertos.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las licencias de los datasets de entrenamiento citados.

## Enlaces

- Hugging Face: https://huggingface.co/RuvenRVN/german-voice-retake-gelectra-large
- Modelo base: https://huggingface.co/deepset/gelectra-large
- Dataset de discursos parlamentarios alemanes: https://huggingface.co/datasets/emilpartow/german-parliament-speeches
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- ONNX Runtime: https://onnxruntime.ai/
- WhisperX: https://github.com/m-bain/whisperX
