# racai/borg-tagger-combined

## Resumen

Borg Tagger Combined es el componente de etiquetado morfosintáctico (part-of-speech tagging) del framework BORG NLP, desarrollado por el equipo de RACAI (Instituto de Investigación para la Inteligencia Artificial, Academia Rumana). No se trata de un modelo generativo de lenguaje, sino de un componente especializado dentro de un pipeline de procesamiento lingüístico que cubre tokenización, expansión de tokens multi-palabra, etiquetado POS, análisis de dependencias y lematización. Este repositorio concreto contiene los adaptadores del etiquetador entrenados sobre la variante "combined" del modelo, pensada para operar de forma multilingüe.

El modelo se apoya en un esquema de entrenamiento con adaptadores de parámetros eficientes (parameter-efficient training) sobre los más de 300 treebanks de Universal Dependencies, lo que le permite ofrecer etiquetado morfosintáctico con detección automática de idioma y cambio de código. Se distribuye como adaptadores que se cargan mediante la librería `borg-nlp` o como pipeline de Hugging Face con código remoto, y está pensado para integrarse en flujos de análisis lingüístico más amplios junto con los demás componentes del framework.

Es relevante para investigadores y desarrolladores que necesitan un etiquetador POS multilingüe de cobertura amplia y bajo coste computacional, integrable en pipelines de NLP clásicos (anotación de corpus, preprocesado para tareas posteriores) sin recurrir a modelos generativos grandes. El repositorio ocupa 1,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de parámetros eficientes sobre un modelo base transformer (framework BORG NLP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada se trunca según `max_seq_length`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingüe (entrenado sobre más de 300 treebanks de Universal Dependencies) con detección automática de idioma y cambio de código |
| Licencia | no disponible |
| Formato de pesos | Adaptadores (checkpoints `best`/`last`) cargables con `borg-nlp` y con `transformers` vía `trust_remote_code` |

## Arquitectura y entrenamiento

El componente es un etiquetador morfosintáctico basado en adaptadores de parámetros eficientes (parameter-efficient training) sobre un modelo base transformer. Según el paper asociado ("From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training", Boroș y Chivereanu), el framework entrena un único modelo sobre todos los treebanks de Universal Dependencies, comparando variantes monolingües y multilingües. La variante "combined" corresponde a la versión combinada/multilingüe de los adaptadores.

El entrenamiento se realiza a partir de ficheros CoNLL-U de entrenamiento y desarrollo mediante la CLI de `borg-nlp` (`borg train --component tagger ...`), y los adaptadores resultantes se publican por componente (`borg upload ...`). El pipeline completo integra tokenizador, expansión de tokens multi-palabra (MWT), etiquetador, parser y lematizador, cada uno como repositorio de adaptadores independiente. La configuración en tiempo de ejecución se carga desde los adaptadores (`BorgConfig`), incluyendo el dtype; si el dispositivo no soporta autocast BF16, la inferencia avisa y recurre a float32. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un etiquetador).

## Capacidades

- Etiquetado morfosintáctico (POS tagging) multilingüe sobre más de 300 treebanks de Universal Dependencies.
- Detección automática de idioma y gestión de cambio de código (code switching) dentro del pipeline.
- Integración en un pipeline completo que incluye tokenización, separación de frases, expansión de tokens multi-palabra, análisis de dependencias y lematización (componentes separados del framework).
- Uso como pipeline de Hugging Face (`transformers.pipeline`) con `trust_remote_code=True` o mediante la librería `borg-nlp`.
- Procesamiento por lotes de frases (hasta `eval_batch_size`, por defecto 32) con truncado a `max_seq_length`.
- Interfaz de línea de comandos (CLI) para entrenamiento y publicación de adaptadores.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, matemáticas, visión ni tool calling.

## Casos de uso

- Anotación de corpus lingüísticos: el etiquetador permite añadir información morfosintáctica a corpus multilingües de forma automática, aprovechando su entrenamiento sobre los treebanks de Universal Dependencies para producir anotaciones compatibles con el estándar CoNLL-U.
- Preprocesado para pipelines de NLP posteriores: al proporcionar etiquetas POS y lemas (junto con los demás componentes del framework), sirve como etapa previa para tareas de extracción de información, análisis sintáctico o búsqueda lingüística.
- Procesamiento de textos con mezcla de idiomas: su detección automática de idioma y manejo de cambio de código lo hace adecuado para contenidos como redes sociales o documentación técnica con términos en varios idiomas.
- Investigación en procesamiento eficiente de parámetros: permite reproducir y comparar las variantes monolingüe y multilingüe descritas en el paper, útil para estudiar el rendimiento de adaptadores frente a ajuste completo.
- Enriquecimiento de motores de búsqueda o sistemas de recuperación: las etiquetas morfosintácticas y lemas permiten construir índices lingüísticos y mejorar la coincidencia de consultas con variantes morfológicas.
- Construcción de herramientas educativas o de análisis textual: análisis gramatical automático de oraciones para aplicaciones de aprendizaje de lenguas o estudio de estructuras sintácticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un fichero `RESULTS.md` con los resultados detallados por treebank, pero dichos valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 1,1 GB y el modelo base se ejecuta en float32 o BF16 según el dispositivo.
- GPU recomendadas: no disponibles; el componente es ligero y puede ejecutarse en CPU (`device=-1`) o en GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `borg-nlp` (PIP), pipeline de Hugging Face con `trust_remote_code=True`, CLI de `borg-nlp`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se procesan lotes de hasta `eval_batch_size` frases (32 por defecto).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros etiquetadores POS ni con modelos de la misma categoría (por ejemplo, Stanza, spaCy o UDPipe).

## Limitaciones y advertencias

- No es un modelo generativo: no debe emplearse para generación de texto, razonamiento, código ni tareas conversacionales.
- Licencia no especificada: antes de un uso comercial es imprescindible verificar los términos de la licencia, que no aparece en la información disponible.
- Dependencia de `trust_remote_code=True` en el pipeline de Hugging Face: ejecuta código del repositorio del Hub, por lo que conviene revisarlo antes de habilitarlo.
- Truncado de entradas a `max_seq_length`: las secuencias largas pueden perder información si no se gestionan adecuadamente.
- Riesgo de errores en textos fuera de dominio o con ortografía muy informal, dado que el entrenamiento se basa en treebanks anotados.
- El rendimiento puede variar entre idiomas según la cobertura y calidad del treebank correspondiente; no se aportan métricas por idioma en la información disponible.
- La documentación remite a un paper y a un fichero de resultados que no se incluyen aquí, por lo que las cifras de precisión no pueden confirmarse.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg-tagger-combined
- Repositorio oficial del framework: https://github.com/racai-ai/borg-nlp
- Paper citado: https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Universal Dependencies: https://universaldependencies.org/
- Referencia arXiv indicada en los tags: arxiv:2612.10975 (no verificable en la información disponible)
