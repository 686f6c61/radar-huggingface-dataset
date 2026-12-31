# skypro1111/lilstressor-uk

## Resumen

lilstressor-uk es un modelo neuronal de etiquetado de tokens (token classification) especializado en la colocación de acentos (stress) en palabras del ucraniano. Lo desarrolla el usuario skypro1111 y se distribuye en formato ONNX con una licencia Apache 2.0. Su función principal es resolver la posición del acento léxico en texto ucraniano, incluyendo el caso difícil de los homógrafos, palabras que se escriben igual pero se acentúan de forma distinta según el contexto y el significado.

La versión destacada, v22_pure dense de 8 capas, cuenta con 22,61 millones de parámetros (22,59 millones en el grafo de inferencia) y funciona sin diccionarios externos, sin analizadores morfológicos y sin tokens desconocidos. Es relevante para sistemas de síntesis de voz (TTS) y para pipelines de procesamiento lingüístico del ucraniano, donde la posición del acento determina la prosodia correcta y, en homógrafos, el significado.

El modelo se entrenó mediante destilación a partir de un modelo profesor de 410,1 millones de parámetros y de un conjunto de datos propio de 1.347.914 frases con 14.031 formas de homógrafos y 42.014 pares entre frases. Su tamaño reducido y su formato ONNX permiten ejecución eficiente en CPU y en el navegador mediante WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 8 capas (familia LiBERTa/RoBERTa, destilado) |
| Parametros totales | 22,61 millones (22,59 millones en el grafo de inferencia) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no se indica de forma explícita en la informacion disponible) |
| Tipos de cuantizacion | No disponible de forma explicita (distribucion principal en ONNX; el autor menciona inferencia en GPU con bf16 para los modelos profesores) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafia ONNX compatible 1:1 con las versiones v17 y v21); PyTorch como libreria de origen y soporte WebAssembly |

## Arquitectura y entrenamiento

lilstressor-uk v22_pure es un transformer encoder denso de 8 capas con 22,61 millones de parámetros, orientado a token classification sobre texto ucraniano. Su innovación destacable no es arquitectónica sino de propósito: es un modelo completamente neuronal para la acentuación, sin léxico ni analizador morfológico, y sin tokens `<unk>`, de modo que la decisión sobre cada palabra se apoya en la representación contextual aprendida.

El entrenamiento se realizó mediante destilación de conocimiento. El modelo se entrenó a partir de un preentrenamiento limpio nuevo denominado v22_world_stage1, destilado del profesor Modern-LiBERTa-Large v22 (410,1 millones de parámetros, 98,88 % en UK-StressBench), y sobre el conjunto de datos cleanset v22_clean de 1.347.914 frases, con 14.031 formas de homógrafos, 42.014 pares entre frases y cero filtración (leakage). El autor indica además un profesor secundario (roberta-wechsel-large-uk-stressor, 356,7 millones de parámetros) y un ensamblado de profesores de 766,8 millones con pesos 0,65/0,35 empleado para la destilación suave (soft_v22). No se especifica en la información disponible si hubo etapas de RLHF o DPO.

## Capacidades

- Colocación automática de acentos en palabras del ucraniano mediante etiquetado de tokens a nivel de carácter o subpalabra.
- Resolución contextual de homógrafos: distingue acentuaciones alternativas de formas escritas de forma idéntica según el contexto local y el discurso.
- Manejo de palabras fuera del vocabulario (OOV) y nombres propios sin depender de diccionarios.
- Procesamiento de frases cortas con alta precisión y de pares de frases independientes mediante razonamiento entre oraciones.
- Robustez frente a ruido en el texto de entrada.
- Inferencia en CPU de forma nativa en formato ONNX y en navegador vía WebAssembly.
- Salida de etiquetado de tokens apta para integración en TTS y en pipelines de procesamiento de lengua ucraniana.
- Carga mediante las librerías de Hugging Face con pipeline de token-classification.

## Casos de uso

- Síntesis de voz (TTS) en ucraniano: el modelo proporciona la posición del acento de cada palabra, información imprescindible para generar prosodia y entonación correctas antes de pasar el texto al motor de voz.
- Resolución de homógrafos en sistemas de lectura automática: frases como las que contienen formas con dos acentaciones posibles se desambiguan por contexto, evitando lecturas erróneas y cambios de significado.
- Integración en pipelines de conversión texto-a-fonemas: la salida de etiquetado de tokens se enlaza con el léxico fonético de un TTS para producir transcripciones fonéticas acentuadas.
- Aplicaciones de navegador sin servidor: gracias al formato ONNX y al soporte WebAssembly, el modelo puede ejecutarse íntegramente en el cliente para funciones de lectura y accesibilidad en tiempo real.
- Procesamiento por lotes de documentos ucranianos: con 24,5 ms por inferencia en un hilo de CPU y 12,4 ms en cuatro hilos (según el autor), es viable acentuar grandes corpus en equipos sin GPU.
- Sistemas de lectura para personas con dificultades de lectoescritura: acentuar automáticamente textos educativos o de acceso a la información en ucraniano.
- Investigación en lingüística computacional y evaluación de acentuación: el modelo sirve de referencia reproducible para experimentos sobre el conjunto UK-StressBench y el reto UNLP 2025 de acentuación ucraniana.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark / Metrica | Valor |
|---|---|
| Composite Score (UK-StressBench v1.0.2) | 96,37 % |
| Head Homographs Macro-F1 | 99,47 % |
| Longtail Homographs Macro-F1 | 97,29 % |
| Short Phrases Accuracy | 99,38 % |
| Discourse Cross-Sentence Strict Pair | 82,42 % |
| Unambiguous Word Accuracy (UKSB) | 99,86 % |
| OOV & Names Accuracy | 99,77 % |
| Robustness (Noise) Accuracy | 99,58 % |
| Official Macro-F1 (Heteronyms, UNLP 2025) | 81,36 % |
| PR#3 Macro-F1 (Doublet-Aware, UNLP 2025) | 87,46 % |
| Heteronym Accuracy (UNLP 2025) | 93,13 % |
| Unambiguous Word Accuracy (UNLP 2025) | 99,55 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no es necesaria GPU; con 22,6 millones de parámetros el modelo cabe holgadamente en memoria RAM de cualquier equipo moderno (el repositorio completo ocupa 0,5 GB).
- GPU recomendadas: no se indica una GPU concreta; el modelo está diseñado para ejecución en CPU mediante ONNX. Los modelos profesores asociados se ejecutan en GPU con bf16.
- Cabe en GPU de consumo: sí, por su tamaño reducido, aunque su uso principal declarado es CPU y WebAssembly.
- Opciones de despliegue: ONNX Runtime (inferencia nativa), WebAssembly para navegador, y carga mediante Hugging Face con pipeline de token-classification. El autor no menciona vLLM, llama.cpp ni TGI, que no son aplicables a un modelo de token classification de este tamaño.
- Latencia y throughput estimados: según el autor, 24,5 ms con 1 hilo de CPU y 12,4 ms con 4 hilos sobre un Xeon; en el modelo relacionado discdepth la latencia es de 30,2/16,8 ms (12L) y 23,4/13,9 ms (8L_fast).

## Comparativa con modelos similares

| Modelo | Parametros | Composite UKSB | OOV | Disc Pair | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| lilstressor-uk (v22_pure) | 22,61 M | 96,37 % | 99,77 % | 82,42 % | Apache 2.0 | ONNX |
| lilstressor-uk-discdepth (12L) | 23,28 M | 96,36 % | 99,77 % | 81,21 % | No disponible en la informacion | ONNX |
| modern-liberta-large-uk-stressor | 410,1 M | 98,88 % | 99,32 % | 94,55 % | No disponible en la informacion | PyTorch/GPU bf16 |
| roberta-wechsel-large-uk-stressor | 356,7 M | 98,44 % | 98,86 % | 92,73 % | No disponible en la informacion | PyTorch/GPU bf16 |

Los dos modelos grandes de la comparativa son profesores del propio ecosistema del autor y ofrecen mayor precisión a costa de un tamaño entre 15 y 18 veces superior y de requerir GPU. lilstressor-uk-discdepth es una variante de investigación de tamaño casi idéntico con arquitectura SentenceTopicBus y 12 capas, orientada a maximizar la puntuación en UNLP 2025 (83,00 % oficial y 89,21 % PR#3) y en homógrafos de cola larga. No se dispone de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento declarado procede de benchmarks del propio autor y no está verificado de forma independiente (el campo verified es false en el model-index).
- La precisión en pares de frases independientes (Discourse Cross-Sentence Strict Pair) cae al 82,42 %, lo que indica debilidad en la desambiguación cuando la evidencia contextual está repartida entre oraciones.
- El Official Macro-F1 en el reto UNLP 2025 es de 81,36 %, sustancialmente inferior al rendimiento en palabras no ambiguas (99,55 %) y en homógrafos head (99,47 %), lo que evidencia que los heterónimos raros siguen siendo el punto débil.
- El modelo es monolingüe (ucraniano) y no está destinado a otros idiomas.
- No se detalla la longitud máxima de contexto soportada, lo que limita la previsión de comportamiento en textos muy largos.
- Aunque la licencia es Apache 2.0, las restricciones de uso comercial de los modelos profesores subyacentes no se detallan en la información disponible.
- Es un modelo de etiquetado de tokens especializado; no genera texto ni mantiene conversación, y no debe utilizarse para tareas generales de lenguaje.
- La arquitectura está optimizada para detectar estrés léxico, por lo que puede cometer errores en nombres propios extremadamente raros o en formas homógrafas de cola muy larga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilstressor-uk
- Version paralela en ingles de la model card: https://huggingface.co/skypro1111/lilstressor-uk/README.en.md
- Variante de investigacion discdepth: https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- Repositorio GitHub de lilstressor-uk: https://github.com/skypro1111/lilstressor-uk
- Repositorio GitHub de lilstressor-uk-discdepth: https://github.com/skypro1111/lilstressor-uk-discdepth
- Space de demostracion en el navegador: https://huggingface.co/spaces/skypro1111/lilstressor-uk
- Profesor Modern-LiBERTa-Large v22: https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Profesor roberta-wechsel-large: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Benchmark UK-StressBench: https://huggingface.co/datasets/skypro1111/uk-stressbench
