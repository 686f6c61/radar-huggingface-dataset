# shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

SpectraMind Q Muse Glimmer 1.5 30B Uncensored GGUF es un fine-tune en formato GGUF del modelo AtomicChat/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario shafire. Se trata de una adaptacion orientada a preguntas de investigacion en ingles: verificacion de evidencia, interpretacion de fuentes contradictorias, calculo de probabilidades cuanticas y redaccion de respuestas breves en Python. El modelo base deriva, a su vez, de Muse Glimmer 1.5 30B de Meta, del que se ha eliminado el codificador de vision para producir una variante solo de texto.

El autor distribuye cuatro cuantizaciones GGUF (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) con el fine-tune y la plantilla de chat integrados en un unico archivo, ejecutables con llama.cpp en configuraciones de CPU y GPU mixtas. La variante Q5_K_M obtuvo la mejor puntuacion en una prueba interna de 200 preguntas de respuesta corta (143/200), seguida de Q4_K_M (141/200). El modelo se publica bajo licencia Apache 2.0 y esta etiquetado como "uncensored" y "abliterated".

La relevancia actual radica en su enfoque de investigacion reproducible: el autor publica un articulo en PDF, un dataset de evaluacion, registros de entrenamiento y sumas SHA256 para verificar las descargas, lo que permite auditar el proceso de fine-tune y las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Muse Glimmer 1.5 30B, sin codificador de vision) |
| Parametros totales | 27,85 mil millones (texto); el visor puede mostrar 28B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa 2.048 tokens |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (revision 726ee5fe760f14ab5cc2e28851e680cf5bdf96a9), una version sin censura del Muse Glimmer 1.5 30B de Meta. La variante de texto contiene 27,85 mil millones de parametros y prescinde del codificador de vision presente en el modelo original. No se dispone de informacion sobre el numero de tokens de preentrenamiento ni sobre la composicion del dataset del modelo base.

El fine-tune de SpectraMind Q se realizo en Kaggle con dos GPU Tesla T4 durante una epoca de ajuste supervisado. Se leyo el archivo Q8_0 verificado de AtomicChat, se expandieron los pesos a FP16 para el calculo y se aplico LoRA de rango 8 con alpha 16 sobre las proyecciones query, key, value y output de las capas 40 a 51. Solo las respuestas del asistente y las llamadas a herramientas contribuyeron a la perdida. El conjunto de entrenamiento consta de 406 ejemplos (28 de desarrollo), con 3.391.488 parametros entrenables y 150 actualizaciones del optimizador. El autor indica que los cuatro archivos GGUF comparten la misma actualizacion entrenada.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat integrada (formato Jinja).
- Razonamiento orientado a investigacion: verificacion de evidencia, interpretacion de fuentes contradictorias y sintesis de informacion.
- Calculo de probabilidades cuanticas y normalizacion de amplitudes (incluye el ejemplo de amplitudes 5 y 12i con probabilidad 144/169).
- Generacion de codigo Python breve, con funciones y pruebas sencillas.
- Soporte de llamadas a herramientas (tool calling), segun la model card ("assistant responses and tool calls").
- Modo de razonamiento configurable mediante el parametro `--reasoning-effort` de llama-server.
- Capacidad multilingue limitada al ingles.
- No incluye vision ni audio (variante solo de texto).

## Casos de uso

- Asistente de investigacion en ingles: el modelo responde preguntas sobre evidencia y fuentes contradictorias; su fine-tune se entreno especificamente con ejemplos de verificacion de evidencia, por lo que es adecuado para revisiones documentales.
- Calculo de probabilidades cuanticas: puede normalizar amplitudes y calcular probabilidades de medida, como muestra el ejemplo de la model card; util en docencia y ejercicios de mecanica cuantica.
- Generacion de utilidades Python: produce funciones cortas (por ejemplo, mediana de listas de longitud impar) con pruebas incluidas; adecuado para prototipado rapido.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q2_K (11,81 GB) y Q3_K_M (14,73 GB) caben en GPU de consumo con memoria suficiente o en configuraciones CPU+GPU mixtas mediante llama.cpp.
- Evaluacion de modelos y reproducibilidad: el autor publica dataset de 200 preguntas, registros de entrenamiento y sumas SHA256; util para equipos que quieran replicar o auditar cuantizaciones.
- Chat conversacional offline: la plantilla integrada y el servidor llama-server permiten montar un chat local sin adaptadores ni shards adicionales.
- Investigacion sobre modelos sin censura: al estar etiquetado como "abliterated", puede usarse en estudios academicos sobre comportamiento de modelos sin filtros, con las advertencias correspondientes.

## Benchmarks y rendimiento

| Prueba | Q2_K | Q3_K_M | Q4_K_M | Q5_K_M |
|---|---|---|---|---|
| Prueba interna de 200 preguntas de respuesta corta | no disponible | no disponible | 141/200 | 143/200 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ARC) en la informacion disponible, pese a que las etiquetas del repositorio mencionan gsm8k y arc-challenge.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, en GB decimales): Q2_K 11,81 GB; Q3_K_M 14,73 GB; Q4_K_M 17,93 GB; Q5_K_M 20,72 GB. Hay que dejar memoria adicional para el sistema operativo, buffers de inferencia y contexto.
- GPU recomendadas: no se especifican en la model card; el entrenamiento se realizo en dos Tesla T4. Para inferencia, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPU de 24 GB (RTX 3090/4090, A5000) con contexto moderado; Q2_K y Q3_K_M pueden caber en GPU de 16 GB.
- Configuraciones CPU+GPU mixtas: soportadas por llama.cpp, segun el autor.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de Muse Glimmer; el ejemplo usa `--jinja`, `--parallel 1`, `-c 2048`, `--fit on`, `--fit-target 1408` y `--reasoning-effort low`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SpectraMind Q Muse Glimmer 1.5 30B Uncensored GGUF | 27,85B (texto) | no disponible | Apache 2.0 | GGUF | Fine-tune LoRA sobre AtomicChat; 4 cuantizaciones |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo base del fine-tune |
| Muse Glimmer 1.5 30B (Meta) | no disponible | no disponible | no disponible | no disponible | Original con codificador de vision |

Los datos de contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como "uncensored" y "abliterated": puede producir contenido sin los filtros habituales, lo que exige revisiones de seguridad antes de usarlo en produccion.
- Sesgos conocidos: no disponibles en la model card; al derivar de un modelo sin censura, es esperable una menor alineacion de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; el fine-tune se entreno con solo 406 ejemplos, lo que limita la generalizacion.
- Idioma: solo ingles; el rendimiento en castellano no esta evaluado.
- Contexto: la model card recomienda empezar con 2.048 tokens e incrementar solo si hay memoria disponible; la longitud maxima no se especifica.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- Los benchmarks publicados son una prueba interna de 200 preguntas, no evaluaciones estandar; no hay datos de MMLU, HumanEval ni GSM8K.
- El recuento de parametros del repositorio esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.
- El autor no especifica requisitos de hardware ni latencias; las estimaciones de VRAM se basan en el tamano de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Articulo (PDF): https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/SpectraMind-Q-Muse-Glimmer-Uncensored-GGUF-study.pdf
- Zenodo: https://doi.org/10.5281/zenodo.25502516
- GitHub: https://github.com/ResearchForumOnline/research/tree/main/papers/spectramind-q-uncensored-gguf-2.0/
- Academia.edu: https://www.academia.edu/184518833
- Sumas SHA256: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/SHA256SUMS
- llama.cpp (releases con soporte Muse Glimmer): https://github.com/ggml-org/llama.cpp/releases
