# SoundOfAILabs/MuSymJEPA

## Resumen

MuSymJEPA es un modelo de representación auto-supervisada para música simbólica desarrollado por SoundOfAI Labs. No es un modelo generativo de texto ni de audio: es un codificador (encoder) que transforma piano-rolls binarios extraídos de ficheros MusicXML/MXL en embeddings densos utilizables como features para tareas de comprensión musical (clasificación de emoción, estimación de tonalidad, reconocimiento de acordes, etc.).

Sigue el paradigma JEPA (Joint-Embedding Predictive Architecture): un encoder de contexto y un predictor aprenden a predecir las representaciones de un encoder objetivo (EMA) sobre vistas enmascaradas de la entrada, sin reconstruir la señal original. La innovación principal es una jerarquía musical de tres niveles (nota, compás, frase) con dos variantes de agrupación de tokens: `register_first` y `phrase_first`.

Se publican dos checkpoints de 29,4 M de parámetros cada uno (14,3 M de encoder + 15,1 M de predictor), con licencia MIT. Es relevante para investigadores de MIR (Music Information Retrieval) que necesiten un backbone preentrenado ligero y reutilizable en lugar de entrenar desde cero sobre datasets musicales pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (encoder jerárquico + predictor, con target encoder EMA); encoder tipo transformer sobre parches de piano-roll |
| Parametros totales | 29,4 M (14,3 M encoder + 15,1 M predictor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de piano-roll 88×256, 256 pasos de semicorchea) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints PyTorch Lightning en precisión de entrenamiento) |
| Idiomas soportados | no aplica (música simbólica) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch Lightning (`.ckpt`), no safetensors ni GGUF |
| Entrada | tensor `(B, 1, 88, 256)` binario, 88 alturas A0–C8, 256 pasos de semicorchea |
| Salida | tokens `(B, 176, 384)`, un embedding por parche 8×16; embedding de clip por mean-pooling `(B, 384)` |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

MuSymJEPA opera sobre piano-rolls binarios de 88 alturas por 256 pasos temporales, divididos en parches de 8×16 (176 parches por ejemplo). El encoder procesa estos parches y los agrupa en una jerarquía musical de tres niveles. Las dos variantes difieren únicamente en el orden de agrupación: `register_first` agrupa compases dentro de una banda de alturas en frases y luego colapsa las frases de cada banda en un token resumen de registro, manteniendo las bandas separadas en todos los niveles; `phrase_first` agrupa primero todas las bandas de alturas dentro de una ventana de compases en un token de frase cruzado y después coarsena solo en el tiempo.

El entrenamiento es auto-supervisado al estilo JEPA: un encoder de contexto y un predictor se entrenan para predecir las representaciones del target encoder (copia EMA congelada) sobre vistas enmascaradas. El checkpoint incluye el encoder de contexto, el predictor, el target encoder y el estado de optimizador y scheduler, de modo que el entrenamiento puede reanudarse. Para inferencia solo se necesitan los pesos del target encoder (claves con prefijo `target_encoder.`); el predictor y la copia EMA no se usan en producción. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Extracción de embeddings de música simbólica a partir de piano-rolls binarios.
- Representaciones jerárquicas de tres niveles (nota/parche, compás, frase) con dos esquemas de agrupación.
- Clasificación de emoción musical (evaluado en EMOPIA).
- Estimación de tonalidad y modo (evaluado en tareas de key).
- Reconocimiento de acordes y raíz armónica (evaluado en tareas de chord/root).
- Clasificación de género/estilo y etiquetado de metadatos (evaluado en TopMAGD y Humdrum).
- Clasificación de intérprete/compositor (evaluado en CIPI).
- Uso como backbone congelado para tareas downstream mediante fine-tuning de una cabeza ligera.
- No soporta tool calling, agentes, generación de texto, visión ni audio.

## Casos de uso

- Recuperación de música por similitud: usar el embedding de clip (mean-pooling de los 176 tokens) para indexar un catálogo de partituras y construir un sistema de búsqueda por vecinos más cercanos sobre representaciones simbólicas.
- Etiquetado automático de emoción en partituras: entrenar una cabeza lineal sobre los embeddings para clasificar EMOPIA, útil en plataformas de streaming o bibliotecas musicales que necesitan metadatos emocionales sin audio.
- Análisis armónico asistido: usar los embeddings para predecir acordes y tonalidad en herramientas de análisis musical o de generación de acompañamientos, aprovechando que `register_first` lidera en tareas de armonía.
- Clasificación de estilo y género: alimentar un clasificador downstream con los embeddings para organizar archivos MusicXML/MXL en bibliotecas o catálogos editoriales.
- Identificación de compositor o intérprete: usar las representaciones para tareas de atribución estilística o detección de autoría en corpus simbólicos.
- Investigación en MIR: servir como baseline preentrenado y ligero (29,4 M de parámetros) para comparar arquitecturas jerárquicas en tareas de comprensión musical sin partir de cero.
- Preentrenamiento de features para modelos generativos: usar los embeddings como condicionamiento en sistemas de generación simbólica o de acompañamiento.

## Benchmarks y rendimiento

Evaluados con BenchMIR (frame-mode para POP909, song-mode con mean-pooling para el resto). La línea "Uniform chance" es el baseline aleatorio.

| Modelo | Params (M) | CIPI (acc/bal-w1) | EMOPIA (acc/F1) | TopMAGD (acc/bal) | Humdrum (acc/macro-F1) | Chord (acc/mirex) | Root (acc) | Key (acc/wtd) |
|---|---|---|---|---|---|---|---|---|
| Uniform chance | -- | .111/-- | .250/-- | .077/-- | .050/-- | .009/-- | .077 | .038/-- |
| register_first | 29,4 | .270/.620 | .591/.590 | .343/.223 | .583/.570 | .508/.582 | .610 | .779/.832 |
| phrase_first | 29,4 | .281/.667 | .625/.616 | .394/.217 | .603/.589 | .486/.551 | .581 | .740/.803 |

`register_first` lidera en tareas de armonía (chord/root/key); `phrase_first` lidera en tareas de clasificación (CIPI/EMOPIA/TopMAGD/Humdrum).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el encoder de 14,3 M de parámetros ocupa del orden de decenas de MB en FP32. No requiere GPU dedicada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es más que suficiente; también funciona en CPU para lotes pequeños.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: el código oficial usa PyTorch y PyTorch Lightning con configuración gin (`uv sync`, `load_pretrained.py`). No hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder pequeño, el coste dominante será el preprocesado de MusicXML a piano-roll.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos JEPA para música simbólica en la información proporcionada. Alternativas conceptuales del mismo espacio (MIR simbólico auto-supervisado) serían modelos como MusicBERT o MidiBERT, pero no se aportan datos de rendimiento comparables en esta ficha.

| Modelo | Params | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MuSymJEPA (register_first) | 29,4 M | piano-roll 88×256 | MIT | Hugging Face + GitHub |
| MuSymJEPA (phrase_first) | 29,4 M | piano-roll 88×256 | MIT | Hugging Face + GitHub |
| Alternativas MIR simbólico | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, audio ni partituras; solo embeddings.
- Solo acepta piano-rolls binarios de 88×256 extraídos de MusicXML/MXL; no procesa audio ni MIDI directamente sin conversión previa.
- La entrada es de tamaño fijo (88×256); piezas más largas requieren segmentación.
- El rendimiento en tareas downstream depende de entrenar una cabeza específica; los benchmarks reportados son congelando el encoder.
- Riesgo de sesgo derivado de los datasets de entrenamiento (no detallados en la información disponible); puede infrarepresentar géneros o tradiciones musicales ausentes del corpus.
- No hay datos publicados sobre robustez ante piano-rolls ruidosos, cuantización temporal distinta a la semicorchea o polifonías densas.
- Licencia MIT permite uso comercial, pero conviene revisar las licencias de los datasets de evaluación (POP909, EMOPIA, etc.) si se redistribuyen derivados.
- El checkpoint incluye optimizador y scheduler; para producción debe extraerse únicamente el target encoder para evitar cargar pesos innecesarios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria aún inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/SoundOfAILabs/MuSymJEPA
- Código: https://github.com/Sound-of-AI-Lab-Open-Science/MuSymJEPA
- BenchMIR: https://github.com/inesbroto/BenchMIR
