# VinyVan/soloba-ctc-0.6b-v2

## Resumen

`soloba-ctc-0.6b-v2` es un modelo de reconocimiento automatico del habla (ASR) en lengua bambara (codigo ISO `bm`), desarrollado por VinyVan como ajuste fino de `RobotsMali/soloba-ctc-0.6b-v0` sobre el conjunto de datos African Next Voices. Emplea una arquitectura FastConformer con decodificador convolucional y funcion de perdida CTC, con aproximadamente 600 millones de parametros.

El modelo resuelve la transcripcion de audio en una lengua de bajos recursos como el bambara, un idioma mande hablado principalmente en Mali. Su relevancia radica en que proporciona una base open source (licencia CC-BY-4.0) para aplicaciones de voz en un idioma con escasa cobertura comercial, y en que se ha entrenado sobre 100 horas de datos especificos en bambara.

Se distribuye en formato NeMo (PyTorch) y requiere la libreria NVIDIA NeMo para su carga e inferencia. Es un modelo orientado principalmente a investigacion y a esfuerzos comunitarios en curso, con mejoras previstas en futuras versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decodificador convolucional con CTC |
| Parametros totales | 0.6B (600 millones, segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de procesamiento por segmento de audio) |
| Tipos de cuantizacion | No disponible (solo pesos PyTorch/NeMo en el repositorio) |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo / PyTorch (`.nemo`); no se distribuye GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo utiliza un encoder FastConformer, una version optimizada de Conformer que incorpora submuestreo convolucional depthwise-separable con factor 8, junto con un decodificador convolucional y perdida CTC. El modelo base es `RobotsMali/soloba-ctc-0.6b-v0`, al que se aplico un ajuste fino de 165.247 pasos con NVIDIA NeMo.

El ajuste fino se realizo sobre un subconjunto de 100 horas (pre-completion) del dataset African Next Voices (`RobotsMali/afvoices`). El tokenizador se entreno con las transcripciones de texto del split de entrenamiento de afvoices. Los codigos y configuraciones de ajuste fino estan disponibles en el repositorio `RobotsMali-AI/bambara-asr`.

El modelo acepta audio mono en formato WAV y reesamplea a 16 kHz antes del forward pass. Se creo con NeMo 2.5.0; al cargarlo con versiones posteriores (por ejemplo 2.7.x) puede fallar la carga por una comprobacion estricta del esquema de decodificacion (falta de `key_phrase_items_list`), segun el issue NVIDIA-NeMo/Speech#15658.

## Capacidades

- Transcripcion de voz a texto en bambara (`bm`) a partir de audio mono WAV a 16 kHz.
- Decodificacion CTC (greedy o beam, segun la configuracion de NeMo).
- Manejo de hipotesis de transcripcion como objetos con atributo de texto (nemo>=2.3).
- Soporte de tecnicas de boosting de palabras clave en la configuracion de decodificacion (con el caveat de compatibilidad entre versiones de NeMo).
- No genera etiquetas de eventos acusticos presentes en el dataset ANV.
- No produce de forma consistente mayusculas ni puntuacion en las transcripciones.
- No dispone de capacidades de razonamiento, codigo, vision, audio-generation, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y notas de voz en bambara: dado que solo procesa un idioma y acepta WAV mono a 16 kHz, encaja en tareas de dictado y captura de reuniones en contextos comunitarios, ONG y administracion local de Mali.
- Corpus de datos lingueisticos: investigadores en linguistica pueden transcribir grabaciones de campo en bambara para construir corpus, aprovechando que el modelo esta entrenado especificamente sobre afvoices.
- Subtitulacion y accesibilidad en radio comunitaria: el modelo puede generar subtitulos automaticos para locuciones en bambara en emisoras locales, prestando servicio a poblacion con discapacidad auditiva.
- Educacion y alfabetizacion: integracion en plataformas de aprendizaje para transcribir explicaciones orales en bambara y convertirlas en material escrito para estudiantes.
- Valoracion de calidad lingueistica: mediante el calculo de WER/CER sobre grabaciones en bambara, se pueden evaluar programas de transcripcion humana y detectar segmentos problematicos.
- Investigacion sobre ASR en lenguas de bajos recursos: sirve como referencia de partida en experimentos de comparacion con otros sistemas ASR para el bambara y como base para reintrenamientos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre decoding CTC:

| Benchmark | Decoding | WER (%) | CER (%) |
|---|---|---|---|
| African Next Voices (`RobotsMali/afvoices`, test, `bm`) | CTC | 30.85 | 14.44 |
| Nyana Eval (`RobotsMali/nyana-eval`, test, `bm`) | CTC | 40.01 | 22.34 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo de 0.6B de parametros en precision fp32 ocupa alrededor de 2.4 GB de pesos, lo que suele caber en GPUs de consumo, pero el dato concreto de VRAM en inferencia no esta publicado por el autor.
- GPU recomendadas: no disponible. NeMo funciona en GPUs NVIDIA; no hay listado de modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se publican datos de latencia ni throughput.
- Opciones de despliegue confirmadas: NVIDIA NeMo (`nemo.collections.asr`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad: se recomienda NeMo 2.5.0; en versiones superiores puede requerirse un parche de configuracion (`patched_config.yaml`) segun el issue citado.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (ASR en bambara con arquitectura similar) para establecer una comparacion tecnica.

| Modelo | Arquitectura | Parametros | Contexto/ventana | Rendimiento (WER) | Licencia |
|---|---|---|---|---|---|
| soloba-ctc-0.6b-v2 | FastConformer + CTC | 0.6B | No disponible | 30.85 (afvoices) / 40.01 (nyana) | CC-BY-4.0 |
| RobotsMali/soloba-ctc-0.6b-v0 | FastConformer + CTC | 0.6B (segun nombre) | No disponible | No disponible | No disponible |
| Equivalentes de otros idiomas o lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo enfocado solo en bambara (`bm`); no esta entrenado para otros idiomas.
- No produce de forma consistente mayusculas ni puntuacion.
- No genera etiquetas de eventos acusticos presentes en el dataset ANV.
- Puede no generalizar bien entre condiciones de habla y dialectos distintos (advertencia explicita del autor).
- Riesgo de alucinacion/errores de transcripcion: los WER (30.85-40.01) y CER (14.44-22.34) son relativamente altos, por lo que no es adecuado para tareas donde la exactitud sea critica sin revision humana.
- Es parte de un esfuerzo de investigacion en curso; se esperan mejoras y refinamientos en versiones futuras, y se invita a la comunidad a contribuir.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor declara que se libera principalmente con fines de investigacion.
- Incompatibilidad conocida al cargar con versiones de NeMo posteriores a 2.5.0 sin aplicar el parche de configuracion descrito.
- No se dispone de datos de benchmarks adicionales ni de rendimiento en otros conjuntos de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/VinyVan/soloba-ctc-0.6b-v2
- Modelo base: https://huggingface.co/RobotsMali/soloba-ctc-0.6b-v0
- Dataset African Next Voices: https://huggingface.co/datasets/RobotsMali/afvoices
- Dataset Nyana Eval: https://huggingface.co/datasets/RobotsMali/nyana-eval
- Repositorio de codigo: https://github.com/RobotsMali-AI/bambara-asr/
- Manifiestos del subconjunto de entrenamiento: https://github.com/RobotsMali-AI/bambara-asr/pre-manifests
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Script de tokenizador: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
- Documentacion FastConformer: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Issue de compatibilidad NeMo: https://github.com/NVIDIA-NeMo/Speech/issues/15658
