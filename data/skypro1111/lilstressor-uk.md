# skypro1111/lilstressor-uk

## Resumen
lilstressor-uk es un modelo neuronal puro para la colocacion del acento lexico en ucraniano, desarrollado por el usuario skypro1111 y publicado en Hugging Face bajo la variante v21 Dense 8L. Resuelve un problema especifico del procesamiento del ucraniano: determinar la silaba tonica de palabras ambiguas (homografos) y de palabras fuera de vocabulario sin recurrir a diccionarios ni analizadores morfologicos.

El modelo cuenta con 22,61 millones de parametros (22,59 millones en el grafo de inferencia) y se distribuye en formato ONNX, lo que permite inferencia en CPU, en navegador via WASM y en entornos de produccion ligeros. Su ventana de contexto no se declara de forma explicita, aunque los datasets de evaluacion incluyen pruebas de discurso entre frases.

Su relevancia actual radica en que la version v21 mejora de forma notable a la v17 sobre el benchmark UK-StressBench v1.0.2 (de 90,15% a 94,93% de puntuacion compuesta) y mantiene compatibilidad total con el contrato ONNX anterior, lo que facilita su integracion en pipelines de sintesis de voz y en aplicaciones de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 8 capas con DiffRoPE, CharCNN, HashNgram y cabeza FiLM |
| Parametros totales | 22,61 M (22,59 M en el grafo de inferencia) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX y pesos PyTorch citados en las etiquetas) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo de inferencia) y PyTorch; tamano del repositorio: 0,4 GB |

## Arquitectura y entrenamiento
lilstressor-uk v21 es un modelo denso de 8 capas con 22,61 millones de parametros. La arquitectura combina codificacion posicional DiffRoPE, una capa CharCNN para caracteres, representaciones HashNgram y una cabeza de prediccion FiLM, sin tokens desconocidos (`<unk>`) y sin componentes basados en diccionarios o analisis morfologico.

El entrenamiento se realizo con un preentrenamiento nuevo sobre 420 millones de palabras y destilacion (teacher-student) desde dos modelos profesores: Modern-LiBERTa-Large (410,1 M de parametros) y RoBERTa-WECHSEL-Large (356,7 M de parametros), ambos versionados como v20_final. El dataset de entrenamiento es `skypro1111/uk-stress-dataset`, descrito por el autor como libre de fuga de datos (zero-leakage). El modelo se evalua con el benchmark abierto `skypro1111/uk-stressbench` (2.921 frases en 7 suites ortogonales) y con el conjunto UNLP 2025 Ukrainian Word Stress.

## Capacidades
- Prediccion de la silaba tonica en ucraniano (tarea de token-classification), tanto para palabras no ambiguas como para homografos.
- Resolucion de homografos frecuentes y de cola larga (longtail) a partir del contexto.
- Prediccion en frases cortas y en contextos de discurso de varias frases.
- Manejo de palabras fuera de vocabulario y de nombres propios.
- Robustez frente a ruido en la entrada (100% declarado en la suite de robustez del benchmark propio).
- Capacidad "pure-neural": no depende de diccionarios ni de analizadores morfologicos, lo que reduce el peso del despliegue.
- Ejecucion en ONNX, con rutas de inferencia en Python, Rust y WASM; interfaz de entrada/salida ONNX estable.

## Casos de uso
- Sintesis de voz (TTS) en ucraniano: el modelo marca el acento de cada palabra antes de la fase de conversacion texto-a-voz, lo que mejora la prosodia de los sintetizadores que no resuelven por si mismos la acentuacion.
- Apostillado o anotacion de textos ucranianos: se usa como paso de preprocesado para insertar marcas de acento en corpus, materiales didacticos o diccionarios en construccion.
- Aplicaciones web de pronunciacion: gracias a la distribucion ONNX y WASM, puede ejecutarse en el navegador sin servidor, ayudando a estudiantes a practicar la acentuacion correcta.
- Dentro de pipelines de OCR y postprocesado: corrige o desambigua la acentuacion de transcripciones antes de entregar el texto final.
- Integracion en herramientas de accesibilidad: refuerza la lectura en voz alta de textos ucranianos para usuarios con discapacidad visual.
- Sistemas de verificacion de calidad linguistica: se emplea como componente adicional en editores o revisores que senalan posibles errores de acentuacion en articulos y documentacion.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model-index (no verificados):

| Suite | Metrica | Valor (%) |
|---|---|---|
| UK-StressBench v1.0.2 | Composite Score | 94,93 |
| UK-StressBench v1.0.2 | Head Homographs Macro-F1 | 99,12 |
| UK-StressBench v1.0.2 | Longtail Homographs Macro-F1 | 98,44 |
| UK-StressBench v1.0.2 | Short Phrases Accuracy | 98,45 |
| UK-StressBench v1.0.2 | Discourse Cross-Sentence Strict Pair | 73,94 |
| UK-StressBench v1.0.2 | Unambiguous Word Accuracy | 99,88 |
| UK-StressBench v1.0.2 | OOV & Names Accuracy | 97,95 |
| UK-StressBench v1.0.2 | Robustness (Noise) Accuracy | 100,00 |
| UNLP 2025 Ukrainian Word Stress | Official Macro-F1 (Heteronyms) | 78,63 |
| UNLP 2025 Ukrainian Word Stress | PR#3 Macro-F1 (Doublet-Aware) | 84,88 |
| UNLP 2025 Ukrainian Word Stress | Heteronym Accuracy | 92,37 |
| UNLP 2025 Ukrainian Word Stress | Unambiguous Word Accuracy | 99,55 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 22,59 M de parametros en inferencia y un repositorio de 0,4 GB, el modelo es muy ligero y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; por su tamano no requiere GPU dedicada y es compatible con ejecucion en CPU y en entornos web.
- Cabe en GPU de consumo: previsiblemente si, dado su numero de parametros, aunque no se especifica compatibilidad con modelos concretos.
- Opciones de despliegue: ONNX Runtime; el autor cita rutas de inferencia en Python, Rust y WASM (demo en Hugging Face Space y en stressor.skravchenko.dev).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
Comparativa con los modelos del ecosistema del mismo autor, segun los datos de la model card:

| Modelo | Parametros | UK-StressBench v1.0.2 | UNLP Off (PR#3) | Formato / Uso |
|---|---:|---:|---:|---|
| lilstressor-uk v21 | 22,61 M | 94,93% | 78,63% (84,88%) | ONNX, drop-in en CPU |
| lilstressor-uk-discdepth v21 | 23,28 M | 95,59% | 79,58% (85,62%) | Arquitectura Discourse-Depth 12L |
| modern-liberta-large-uk-stressor (profesor) | 410,1 M | 98,28% | 81,78% | Teacher Model |
| roberta-wechsel-large-uk-stressor (profesor) | 356,7 M | 98,23% | 82,67% | Teacher Model |

Frente a sus profesores de 356-410 M de parametros, lilstressor-uk ofrece una calidad inferior (94,93% frente a 98,28%) pero con un tamano aproximadamente 16-18 veces menor y un formato ONNX orientado a produccion en CPU.

## Limitaciones y advertencias
- Riesgo de error en el discurso entre frases: la metrica "Discourse Cross-Sentence Strict Pair" es la mas baja (73,94%), por lo que la desambiguacion en cadenas largas de texto puede fallar.
- Los homografos heteronimos de UNLP obtenienen una Macro-F1 oficial de 78,63%, por debajo de la puntuacion compuesta general.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Sesgos conocidos: no se han documentado sesgos en la informacion disponible.
- La prediccion de acentos se limita al ucraniano; el modelo no esta disenado para otros idiomas.
- Licencia Apache-2.0: no se indican restricciones comerciales adicionales en la informacion disponible; el codigo del repositorio se publica bajo MIT.
- Al ser un modelo "pure-neural", los casos con palabras raras o nombres propios fuera de dominio dependen de los 97,95% de acierto declarados en la suite OOV & Names, con margen de error.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/skypro1111/lilstressor-uk
- Hugging Face (Space demo): https://huggingface.co/spaces/skypro1111/lilstressor-uk
- Demo en vivo (WASM): https://stressor.skravchenko.dev/
- Repositorio de codigo (MIT): https://github.com/skypro1111/lilstressor-uk
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Benchmark UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
- Modelo relacionado (discdepth): https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Modelo profesor (Modern-LiBERTa-Large): https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Modelo profesor (RoBERTa-WECHSEL-Large): https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
