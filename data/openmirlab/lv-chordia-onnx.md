# openmirlab/lv-chordia-onnx

## Resumen

LV-Chordia ONNX es una exportación derivada, realizada por OpenMIRLab, del sistema de transcripción de acordes de vocabulario amplio presentado por Junyan Jiang, Ke Chen, Wei Li y Gus Xia en ISMIR 2019 bajo el título "Large-Vocabulary Chord Transcription via Chord Structure Decomposition". No es un modelo de lenguaje ni un transformer generativo: es un ensemble acústico de cinco redes neuronales que descompone cada acorde en componentes estructurales (tríada, bajo, séptima, novena, undécima y decimotercera) y emite probabilidades por fotograma sobre un diccionario de 301 estados de acorde.

El artefacto publicado en el Hub es un grafo ONNX (opset 17, exportador legacy de PyTorch con `dynamo=False`, sin cuantización) que consume características CQT híbridas nativas de forma `[frames, 288]` y devuelve seis tensores de probabilidades promediadas sobre los cinco modelos del ensemble. La lógica de preprocesado —afinación automática, CQT híbrida de 288 bins con 36 bins por octava, hop 512 a 22050 Hz— y la decodificación HMM viven en una entrada JavaScript mantenida por separado, no en el grafo.

Su relevancia es de nicho pero clara: permite ejecutar análisis armónico completo en el navegador o en entornos sin Python, con verificación criptográfica de los checkpoints originales y tablas DSP deterministas. El repositorio ocupa 0,0 GB según el Hub y no registra descargas ni likes en el momento de la consulta, lo que refleja un artefacto recién publicado y de audiencia muy especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cinco redes convolucionales con InstanceNorm2d sobre características CQT híbridas; seis cabezas de clasificación (tríada, bajo, séptima, novena, undécima, decimotercera) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de fotogramas dinámica sin dimensión de batch, ventana completa de audio analizada de una vez |
| Tipos de cuantizacion | ninguna (el autor indica explícitamente que no se aplica cuantización) |
| Idiomas soportados | en (etiqueta del Hub; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, exportador PyTorch legacy con `dynamo=False`) |

## Arquitectura y entrenamiento

El sistema original descompone la etiqueta de acorde en seis componentes independientes y entrena cinco redes en ensemble, cada una con sus seis cabezas de clasificación. La exportación ONNX conserva esa estructura: el grafo recorta internamente los bins de entrada `18:270`, ejecuta las cinco redes, aplica softmax por cabeza y promedia los cinco vectores de probabilidad. Las dimensiones de salida son 73 clases de tríada, 13 de bajo, 4 de séptima, 4 de novena, 3 de undécima y 3 de decimotercera.

La innovación técnica de esta exportación no está en el entrenamiento sino en la fidelidad numérica. Los 50 módulos InstanceNorm2d no afines ni con running stats de las cinco copias se reescriben con momentos centrados en float64, varianza redondeada a float32 al estilo nativo y coeficientes afines, seguidos de multiplicación/suma en float64 y un único redondeo a float32. Esto emula el redondeo FMA de la CPU nativa que ONNX InstanceNormalization no reproduce con precisión suficiente en este modelo. La procedencia está fijada por revisión: upstream `481f4ce703f8822b99f4037e9104ba1760e21ea3` y exportador `dc661f553003db2ca96892cab80356284b4a3020`, con SHA-256 registrados para cada uno de los cinco checkpoints originales.

## Capacidades

- Reconocimiento de acordes musicales por fotogramas a partir de audio monofónico a 22050 Hz en Float32Array.
- Descomposición estructural del acorde en seis componentes (tríada, bajo, séptima, novena, undécima, decimotercera) con probabilidades independientes por cabeza.
- Cobertura de vocabulario amplio: diccionario de envío de 301 estados de acorde, el único soportado por el JS fuente.
- Afinación automática dependiente del audio y CQT híbrida nativa (288 bins, 36 bins por octava, mínimo F#0, hop 512).
- Decodificación HMM nativa sobre las probabilidades del ensemble, ejecutada fuera del grafo ONNX.
- Salida en tres formatos: seis arrays de probabilidad frame-major, intervalos crudos `[start, end, chord]` e intervalos compatibles con Python `{ start_time, end_time, chord }` redondeados a dos decimales.
- Ejecución en navegador mediante la entrada JavaScript `createLVChordia({ ort })` con ONNX Runtime Web.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio general ni generación de texto: es un clasificador acústico especializado.

## Casos de uso

- Anotación automática de acordes en bibliotecas musicales: el modelo procesa el audio completo de una pista y devuelve intervalos con marcas de tiempo, lo que permite generar archivos de acordes sincronizados sin intervención manual.
- Herramientas web de análisis armónico: al ejecutarse sobre ONNX Runtime Web con la entrada JS, puede integrarse en un editor o reproductor del navegador que muestre la progresión de acordes en tiempo real sobre la reproducción, sin backend Python.
- Investigación en recuperación de información musical: los seis vectores de probabilidad por fotograma permiten analizar la incertidumbre del modelo por componente (por ejemplo, distinguir tríadas ambiguas de séptimas claras) en estudios de estructura armónica.
- Educación musical asistida: la salida con intervalos `{ start_time, end_time, chord }` alimenta ejercicios de identificación de acordes o visualizaciones didácticas de progresiones en una aplicación de escritorio o web.
- Preetiquetado para conjuntos de datos: dado su vocabulario de 301 estados, sirve para generar anotaciones iniciales de acordes que luego se revisan manualmente, reduciendo el coste de anotación en corpus nuevos.
- Análisis de catálogos en pipelines sin Python: al ser un grafo ONNX sin cuantización y con tablas DSP deterministas, encaja en servicios Node.js o aplicaciones Electron que necesiten extracción de características armónicas sin dependencias de PyTorch.
- Verificación de reproducibilidad en investigación: los hashes SHA-256 de checkpoints y el `verification.json` permiten auditar que una implementación propia coincide con la referencia nativa en CPU.

## Benchmarks y rendimiento

La model card declara un `model-index` con la entrada "LV-Chordia ONNX five-model ensemble" pero sin resultados asociados (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio figura como 0,0 GB y no se detalla el número de parámetros del ensemble.
- GPU recomendadas: no disponible. El destino principal declarado es el navegador mediante ONNX Runtime Web, lo que sugiere ejecución en CPU o WebGPU del cliente.
- Compatibilidad con GPU de consumo: no confirmada por falta de datos de tamaño; el grafo es un ensemble de cinco redes convolucionales, por lo que previsiblemente es ligero, pero no se aportan cifras.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web en navegador) con la entrada JavaScript `createLVChordia({ ort })`; el host debe encargarse de la decodificación de archivos, la mezcla a mono y la conversión a PCM canónico. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La rejilla temporal es de `512 / 22050` segundos por fotograma y el análisis es de audio completo, sin streaming ni troceado arbitrario.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LV-Chordia ONNX (este) | Ensemble convolucional ONNX, 5 redes, 6 cabezas | 301 estados | Audio completo, CQT 288 bins, hop 512 a 22050 Hz | MIT | Hugging Face (openmirlab/lv-chordia-onnx) |
| LV-Chordia original (ISMIR 2019) | Ensemble PyTorch con CQTV2 y HMM | 301 estados | Igual, referencia nativa | no disponible en la información | Repositorio music-x-lab en GitHub |
| Alternativas de reconocimiento de acordes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- El grafo ONNX no implementa un pipeline de Transformers ni acepta audio crudo: requiere características CQT ya calculadas y un host que decodifique y convierta el audio a PCM mono a 22050 Hz.
- La etiqueta `audio-classification` del Hub es solo categoría de descubrimiento; no debe interpretarse como compatibilidad con `transformers`.
- Las probabilidades de las cabezas no son una confianza calibrada del acorde final; la decisión real la toma el decodificador HMM externo.
- Solo se soporta el diccionario de envío de 301 estados que acompaña al JS fuente; no se admite un diccionario arbitrario.
- El análisis es de audio completo, sin streaming, sin padding oculto de duración y sin troceado arbitrario del modelo; el último intervalo crudo puede extenderse ligeramente más allá de la duración de entrada.
- No se aplica recorte adicional, ajuste a tiempo de negra ni desplazamiento de media ventana.
- El modelo no procesa texto ni otros idiomas; la etiqueta `en` del Hub no implica capacidades lingüísticas.
- La licencia MIT permite uso comercial, pero la procedencia de los checkpoints originales y de las grabaciones de prueba (caché de fixtures con licencia de librosa) debe respetarse por separado.
- No hay datos publicados de sesgos, tasas de alucinación (concepto no aplicable a un clasificador) ni rendimiento en géneros o instrumentaciones fuera del conjunto de evaluación original.
- El artefacto registra 0 descargas y 0 likes, sin validación de la comunidad más allá de la verificación interna del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openmirlab/lv-chordia-onnx
- Repositorio del exportador e inferencia: https://github.com/openmirlab/lv-chordia/tree/dc661f553003db2ca96892cab80356284b4a3020
- Repositorio upstream del paper: https://github.com/music-x-lab/ISMIR2019-Large-Vocabulary-Chord-Recognition/tree/481f4ce703f8822b99f4037e9104ba1760e21ea3
