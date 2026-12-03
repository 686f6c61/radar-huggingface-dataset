# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s40

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s40 es un ajuste fino especializado del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. Se trata de un "lector" (reader) para tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones: recibe una pregunta junto con un conjunto de chunks recuperados y debe devolver un JSON con la respuesta y el identificador del chunk que la respalda. El modelo esta disenado especificamente para el pipeline de un concurso de RAG en japones y no como un modelo de proposito general.

El modelo parte de un "model soup": la media elemento a elemento de tres ajustes finos previos (r6, r11 y r8) entrenados con LoRA sobre Qwen3.5-0.8B. Sobre esa base se aplico un paso adicional de aprendizaje por refuerzo con GRPO durante 40 pasos (rl6, continuacion de rl5), con una recompensa compuesta al 50 % por coincidencia exacta de la respuesta y al 50 % por coincidencia del chunk_id de evidencia. El resultado es un modelo de 873 millones de parametros, licencia Apache-2.0, orientado exclusivamente al japones.

Su relevancia es acotada pero clara: demuestra como un modelo por debajo de los 1.000 millones de parametros puede especializarse mediante RL con recompensa verificable para una tarea estructurada de extraccion y atribucion de evidencia, un patron cada vez mas comun en pipelines RAG de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajustado con LoRA e integrado |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Metodo de ajuste | LoRA integrado (soup de r6, r11, r8) + GRPO, 40 pasos |
| Formato de salida | JSON con las claves `answer` y `chunk_id` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.5-0.8B, un transformer decoder-only de 873 millones de parametros. El autor no detalla la configuracion interna (numero de capas, dimension oculta, atencion) en la informacion disponible. El ajuste se realizo en dos fases. Primero, tres modelos independientes (r6, r11 y r8) se entrenaron con LoRA sobre el modelo base y se integraron en los pesos; despues se promediaron elemento a elemento (model soup), sin entrenamiento adicional en ese paso.

Los datos de entrenamiento combinan JSQuAD (split train, CC BY-SA 4.0), JEMHopQA (split train, CC BY-SA 4.0), JaQuAD (split train, CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0), usado como componente para construir preguntas de dos saltos. Las variantes r6, r11 y r8 anaden preguntas encadenadas generadas mecanicamente (7.048, 3.090 y un conjunto con material de distraccion, respectivamente), con negativos que incluyen chunks del mismo articulo. La segunda fase aplica GRPO durante 40 pasos con recompensa = 0,5 x coincidencia exacta de respuesta + 0,5 x coincidencia de chunk_id. El autor indica que los conjuntos de evaluacion propios y el fichero de preguntas del concurso no se usaron en entrenamiento.

## Capacidades

- Generacion de respuestas extractivas en japones a partir de contexto recuperado.
- Atribucion de evidencia: devuelve el chunk_id que respalda la respuesta en formato JSON estructurado.
- Manejo de preguntas de dos saltos (multi-hop) construidas sobre articulos de Wikipedia en japones.
- Discriminacion entre chunks relevantes y chunks de distraccion del mismo articulo.
- Salida estrictamente estructurada (`{"answer", "chunk_id"}`), adecuada para consumo programatico.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta capacidad de vision ni de audio.
- Capacidad multilingue limitada al japones segun los metadatos del modelo.

## Casos de uso

- Pipeline RAG sobre Wikipedia en japones: el modelo actua como lector final tras la recuperacion, recibiendo la pregunta y los chunks y devolviendo la respuesta con el identificador de evidencia para trazabilidad.
- Sistemas de respuesta con citas verificables: al forzar la devolucion del chunk_id, permite construir interfaces que enlazan cada respuesta a su fragmento fuente.
- Preguntas multi-hop en dominios documentales: entrenado con preguntas encadenadas, puede resolver consultas que requieren combinar informacion de dos pasos dentro de un corpus.
- Evaluacion de recuperadores: al medir la coincidencia del chunk_id predicho frente al esperado, sirve como componente para validar la calidad de un retriever en pipelines de busqueda.
- Despliegue en entornos con recursos limitados: con menos de 1.000 millones de parametros, cabe en GPUs de consumo y permite servir un lector especializado a bajo coste.
- Prototipado de asistentes documentales en japones: util para validar rapidamente la viabilidad de un flujo RAG antes de escalar a modelos mayores.
- Filtrado y verificacion de respuestas: el par answer + chunk_id permite descartar respuestas sin evidencia asociada en un paso de post-procesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1 GB para pesos; en 4 bits, alrededor de 0,5 GB, aunque el repo no distribuye pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 comodo (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6-8 GB o mas.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM y TGI para servicio con throughput alto; llama.cpp u Ollama requeririan conversion previa a GGUF, no publicada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s40 | 873 M | no disponible | ja | apache-2.0 | Lector RAG especializado con atribucion de evidencia |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | multilingue | apache-2.0 | Modelo de proposito general |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (punto de partida) | 873 M | no disponible | ja | apache-2.0 | Lector RAG previo al paso de RL |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para el formato de prompt del notebook de envio del concurso; fuera de ese formato su comportamiento no esta garantizado.
- Idioma unico: solo japones; no se debe esperar calidad en castellano ni en otras lenguas.
- Riesgo de alucinacion: aunque la recompensa penaliza la incoherencia entre respuesta y chunk, el modelo puede generar respuestas plausibles con un chunk_id incorrecto.
- Dependencia del recuperador: la calidad del chunk_id predicho depende de que el chunk correcto este presente en el contexto de entrada.
- Datos de entrenamiento con licencias CC BY-SA: JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa imponen condiciones de atribucion y comparticion derivada sobre los datos; la licencia Apache-2.0 del modelo no elimina esas obligaciones respecto al corpus fuente.
- Sin cuantizaciones oficiales ni pesos GGUF publicados, lo que limita el despliegue en herramientas como Ollama sin conversion manual.
- Sin datos publicados de benchmarks, contexto maximo ni evaluacion independiente; el rendimiento real en produccion no esta verificado.
- Popularidad muy baja (0 likes, 362 descargas) y autor individual sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s40
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
