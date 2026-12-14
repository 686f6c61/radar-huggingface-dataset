# racai/borg-tokenizer

## Resumen

Borg tokenizer es el componente de tokenización y segmentación de oraciones del framework BORG NLP, desarrollado por el grupo de investigación racai (Research Institute for Artificial Intelligence, Rumanía). Forma parte de una familia de adaptadores publicados como repositorios independientes en Hugging Face (tokenizer, mwt, tagger, parser, lemmatizer), que en conjunto implementan un pipeline completo de procesamiento morfosintáctico sobre el estándar CoNLL-U. El autor declara un único modelo entrenado sobre más de 300 treebanks de Universal Dependencies.

Este repositorio concreto contiene únicamente los pesos del componente tokenizer, no un modelo generativo de lenguaje. Se carga mediante la API `pipeline()` de Transformers o a través del paquete `borg-nlp`, y se apoya en `sentencepiece>=0.1.99` junto con `adapters`, `torch` y `protobuf` como dependencias de ejecución. El repositorio ocupa aproximadamente 0,1 GB y no registra descargas ni interacciones en el momento de la consulta.

Su relevancia es acotada: no compite con modelos generativos, sino que cubre la fase de preprocesado lingüístico (detección de cambio de código, segmentación y tokenización) dentro de arquitecturas de NLP clásico basadas en adaptadores sobre un modelo base compartido. La información pública disponible sobre el repositorio es muy limitada y no incluye model card propia, licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de tokenización sobre un modelo base Transformer (framework BORG NLP); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la inferencia trunca las entradas a `max_seq_length`, valor no publicado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; el modelo base se entrena sobre más de 300 treebanks de Universal Dependencies, con detección automática de idioma y cambio de código |
| Licencia | no disponible |
| Formato de pesos | adaptadores compatibles con la librería `adapters` y `sentencepiece`; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El componente se integra en el framework BORG NLP, que organiza el procesado en cinco etapas encadenadas: tokenizer, mwt (expansión de tokens multi-palabra), tagger, parser y lemmatizer. Cada etapa se publica como un adaptador independiente que se carga sobre un modelo base común; el repositorio `racai/borg` actúa como prefijo de nombres y contenedor del código remoto del pipeline, mientras que los pesos residen en repositorios separados como este `racai/borg-tokenizer`.

El entrenamiento se realiza con ficheros CoNLL-U de train y dev mediante el comando `borg train --component tokenizer`, que guarda checkpoints en `<model-directory>/tokenizer/{best,last}`. El autor cita el artículo "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training" (Boroș y Chivereanu), que compara modelos monolingües y multilingües con entrenamiento eficiente en parámetros. No se publican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La configuración de runtime se carga desde los propios adaptadores, y `BorgConfig.dtype` se guarda como cadena y se restaura como dtype de PyTorch; si el dispositivo no soporta autocast BF16, la inferencia avisa y recurre a float32.

## Capacidades

- Tokenización y segmentación de oraciones sobre texto crudo.
- Detección automática de idioma y gestión de cambio de código (code switching) dentro de un mismo texto.
- Expansión de tokens multi-palabra (componente mwt complementario).
- Etiquetado morfológico (POS tagging) y lematización mediante los adaptadores tagger y lemmatizer.
- Análisis de dependencias (dependency parsing) mediante el adaptador parser.
- Salida en formato CoNLL-U, lo que facilita su integración en pipelines de corpus anotados.
- Uso como pipeline de Hugging Face con `trust_remote_code=True` o mediante el paquete `borg-nlp`.
- Procesamiento por lotes de hasta `eval_batch_size` oraciones (32 por defecto), con barras de progreso desactivables.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo thinking.

## Casos de uso

- Preprocesado de corpus para entrenamiento de modelos: el tokenizer segmenta y normaliza texto crudo en oraciones y tokens CoNLL-U, paso previo habitual antes de construir datasets anotados.
- Anotación lingüística masiva de colecciones documentales: combinado con los adaptadores tagger y parser, permite obtener árboles de dependencias y etiquetas morfológicas sobre corpus multilingües sin entrenar modelos por idioma.
- Construcción de treebanks y evaluación de recursos: útil en proyectos de lingüística computacional que necesitan generar anotaciones compatibles con Universal Dependencies para comparar contra gold standards.
- Análisis de textos con mezcla de idiomas: la detección de cambio de código permite procesar contenido real (redes sociales, foros) donde conviven varias lenguas en una misma oración.
- Indexación y búsqueda léxica: la lematización y el etiquetado permiten normalizar términos para motores de búsqueda o sistemas de recuperación de información en dominios especializados.
- Enseñanza e investigación en PLN: el paquete `borg-nlp` y la CLI facilitan reproducir experimentos de tokenización y parsing en entornos docentes sin infraestructura pesada.
- Integración en pipelines de Hugging Face: al cargarse con `pipeline()` y `trust_remote_code`, encaja en flujos existentes de Transformers para tareas de análisis sintáctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un fichero `RESULTS.md` del repositorio de GitHub con resultados detallados por treebank, pero dichos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y el modelo base sobre el que se aplican los adaptadores no se especifica.
- GPU recomendadas: no disponible. La selección de dispositivo es automática según el hardware local; `device=-1` fuerza CPU.
- Compatibilidad con GPU de consumo: probable, dado el tamaño reducido del repositorio, pero no confirmada por el autor.
- Opciones de despliegue: paquete `borg-nlp` (PIP), CLI `borg`, API `pipeline()` de Transformers con `trust_remote_code=True`, o carga desde directorio local con `model_path`.
- Latencia y throughput: no disponibles. El procesamiento se realiza en lotes de hasta 32 oraciones por defecto, ajustable mediante `eval_batch_size` si se excede la memoria disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de tokenización multilingüe basados en Universal Dependencies.

## Limitaciones y advertencias

- El repositorio contiene solo el componente tokenizer; no es un modelo de lenguaje y no genera texto ni responde preguntas.
- No se declara licencia en la información disponible, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia antes de integrarlo en producción.
- No se especifican los idiomas cubiertos ni el rendimiento por idioma; la cobertura se infiere del entrenamiento sobre treebanks de Universal Dependencies, pero no está cuantificada.
- Las entradas se truncan a `max_seq_length`, cuyo valor no se publica; textos largos pueden perder contenido sin aviso explícito.
- El uso vía `pipeline()` requiere `trust_remote_code=True`, lo que ejecuta código del repositorio de Hugging Face; conviene revisarlo antes de habilitarlo.
- Riesgo de errores en textos con ortografía no estándar, ruido o dominios alejados de los treebanks de entrenamiento; no se documentan métricas de robustez.
- El proyecto está en fase temprana (0 descargas, 0 likes) y la documentación pública es escasa; la estabilidad de la API y de los repositorios no está garantizada.
- No se han publicado sesgos conocidos ni evaluaciones de alucinación, aunque al no ser un modelo generativo el riesgo de alucinación no aplica en el sentido habitual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/racai/borg-tokenizer
- Repositorio GitHub del framework: https://github.com/racai-ai/borg-nlp
- Paquete PIP: `borg-nlp`
- Artículo citado: https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Resultados por treebank: https://github.com/racai-ai/borg-nlp/blob/main/RESULTS.md
- Universal Dependencies: https://universaldependencies.org/
