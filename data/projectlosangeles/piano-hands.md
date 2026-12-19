# projectlosangeles/piano-hands

## Resumen

Piano Hands es un modelo pequeno y rapido desarrollado por Project Los Angeles (Tegridy Code) que separa interpretaciones de piano solista en dos partes diferenciadas: mano izquierda y mano derecha. El modelo trabaja sobre datos MIDI, no sobre audio, y esta disenado para dividir una pista de piano mezclada en sus componentes de manos, una tarea util para transcripcion, analisis musical y generacion condicionada por mano en flujos de musica asistida por IA.

El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo de muy baja huella de almacenamiento, coherente con la descripcion del autor ("blazing fast tiny model"). Se distribuye bajo licencia Apache 2.0 y se entreno con el dataset Monster-MIDI-Dataset, con el subconjunto Piano-Hands como referencia principal.

La relevancia actual reside en su nicho: la separacion por manos en MIDI es un paso previo habitual en pipelines de musica simbolica (transcripcion, rearmonizacion, entrenamiento de modelos generativos de piano). No se dispone de informacion publica sobre arquitectura, parametros ni contexto en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles, segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. La descripcion del autor lo presenta como un modelo "tiny" y "blazing fast", orientado a la separacion de partes de mano izquierda y derecha en interpretaciones de piano solista en formato MIDI. El tamano del repositorio (0,1 GB) es consistente con un modelo pequeno, aunque no se especifica si se trata de una red neuronal, un modelo basado en transformers, o un sistema de reglas aprendidas.

El entrenamiento se realizo con el dataset Monster-MIDI-Dataset de Project Los Angeles, y la model card enlaza al subconjunto Piano-Hands del repositorio Tegridy-MIDI-Dataset en GitHub. La metrica declarada en los metadatos es "accuracy", pero no se publican valores numericos ni detalles sobre el proceso de entrenamiento (tokens, epocas, funcion de perdida, tecnicas de ajuste como RLHF o DPO). No se mencionan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Separacion de interpretaciones de piano solista en partes de mano izquierda y mano derecha.
- Procesamiento de datos MIDI (no audio), orientado a musica simbolica.
- Salida en formato MIDI con partes diferenciadas.
- Etiquetado y manipulacion de "piano-parts" y "MIDI-parts" segun los tags del repositorio.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue mas alla de la etiqueta "en" en los metadatos.

## Casos de uso

- Transcripcion y edicion de piano: el modelo permite dividir una pista MIDI de piano solista en manos izquierda y derecha, lo que facilita la revision y correccion manual de transcripciones antes de publicarlas o archivarlas.
- Entrenamiento de modelos generativos de piano: la separacion por manos genera datos etiquetados que pueden usarse para entrenar modelos de generacion condicionada por mano (por ejemplo, generar solo la mano izquierda dado un contexto armonico).
- Analisis musicologico: permite estudiar la distribucion de notas, intervalos y voicings entre manos en un corpus de interpretaciones, facilitando analisis cuantitativos de estilo.
- Rearmonizacion y arreglos: al aislar la mano izquierda, un musico o sistema puede sustituir el acompanamiento sin alterar la melodia de la mano derecha, agilizando arreglos y versiones alternativas.
- Educacion musical: la separacion por manos permite generar ejercicios o visualizaciones didacticas en las que el estudiante practica una mano mientras la otra se reproduce o se muestra como referencia.
- Pipelines de musica asistida por IA: el modelo puede integrarse como paso de preprocesado en flujos que combinan transcripcion, separacion por manos y generacion, aprovechando su baja huella (0,1 GB) y su rapidez declarada.
- Archivado y catalogacion de MIDI: en bases de datos grandes de MIDI, la separacion automatica por manos facilita la indexacion y la busqueda por tipo de parte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica "accuracy" en los metadatos, pero no proporciona valores numericos ni conjuntos de evaluacion comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (0,1 GB) sugiere que el modelo cabe holgadamente en cualquier GPU consumer, pero no se especifica el consumo real.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es previsible que funcione en CPU y en GPUs consumer de gama baja, aunque no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,1 GB, aunque no se confirma en la documentacion.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el autor enlaza un codebase legacy en GitHub (Piano-Hands) que probablemente contiene el codigo de inferencia.
- Latencia y throughput estimados: no disponible, mas alla de la descripcion cualitativa "blazing fast" del autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La tarea (separacion de manos en MIDI de piano) es especifica y no se han identificado alternativas con datos verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piano Hands | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al tratarse de un modelo entrenado con un dataset MIDI concreto (Monster-MIDI-Dataset), su comportamiento puede estar sesgado hacia el estilo y la distribucion de ese corpus.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero si puede producir asignaciones erroneas de notas a manos en pasajes ambiguos o tecnicamente complejos.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto; el modelo opera sobre MIDI, no sobre texto, por lo que la etiqueta "en" de los metadatos no implica capacidades linguisticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: no hay informacion publica sobre arquitectura, formato de pesos, requisitos de inferencia ni metricas de calidad; antes de usar en produccion conviene revisar el codebase legacy en GitHub y validar el comportamiento con datos propios.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo reciente y con poca validacion comunitaria.
- La fecha de creacion (2026-12-13) y actualizacion (2026-12-13) son las unicas referencias temporales disponibles; no se documenta versionado del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/projectlosangeles/piano-hands
- Dataset de entrenamiento (Piano-Hands, Tegridy-MIDI-Dataset): https://github.com/asigalov61/Tegridy-MIDI-Dataset/tree/master/Piano-Hands
- Codebase legacy (Piano-Hands): https://github.com/asigalov61/Piano-Hands
- Dataset Monster-MIDI-Dataset: https://huggingface.co/datasets/projectlosangeles/Monster-MIDI-Dataset
