# tech006/Qwen4-35B-A3B-Turkce-LoRA

## Resumen

Qwen4-35B-A3B-Turkce-LoRA es un adaptador LoRA de cuarta iteracion para el modelo base Qwen/Qwen4-35B-A3B, orientado a mejorar la ortografia, la puntuacion y la gramatica del turco. Lo publica el usuario tech006 como parte de un proyecto personal de asistente local, y lo comparte para quienes quieran mejorar el rendimiento del modelo base en turco. El adaptador no es un modelo completo: se aplica sobre los pesos del modelo base y modifica unicamente ciertas proyecciones de atencion y el experto compartido.

La relevancia del adaptador reside en su enfoque: la cuarta ronda de entrenamiento ensena al modelo a invocar una herramienta llamada `yazim_kurali_ara`, que recupera el texto de la guia de estilo de la Asociacion de la Lengua Turca (TDK), y a fundamentar la respuesta exclusivamente en ese texto citando la fuente. De este modo se reduce la tendencia a inventar reglas ortograficas. El adaptador se distribuye en formato GGUF para llama.cpp y Ollama, con dos variantes de fichero segun el tratamiento de las capas de atencion lineal.

El modelo base es un MoE de 35B de parametros totales y 3B activos, pero el repositorio solo contiene los tensores del adaptador LoRA (50.135.040 parametros segun safetensors, ~0,2 GB). El adaptador esta entrenado con transformers y peft en bf16 sobre una GPU Colab RTX PRO 6000 de 96 GB, con rango 32 y alpha 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 50.135.040 (solo el adaptador LoRA) |
| Parametros activos | no disponible (depende del modelo base) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | adaptador en f16 (~77 MB); cuantizacion del modelo base no especificada |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); safetensors para los tensores del adaptador |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 con dropout 0,05, aplicado sobre las proyecciones de atencion completa q/k/v/o, sobre las proyecciones de atencion lineal `in_proj_qkv`, `in_proj_z` y `out_proj`, y sobre el experto compartido del modelo base. El entrenamiento se realizo con transformers y peft en bf16, sin Unsloth, con la tabla de embeddings n-gram en memoria de CPU y el resto en GPU. La perdida se calculo unicamente sobre las respuestas del asistente, con 1 epoca, tamano de lote 16 (1 x 16 de acumulacion), scheduler cosine y longitud maxima de 2048 tokens por ejemplo.

El adaptador publicado es el resultado de tres rondas de entrenamiento apiladas (rondas 1, 3 y 4; la ronda 2, un experimento separado con rango 64, se descarto por perder el manejo del apostrofo). La ronda 1 uso 9.698 ejemplos (preguntas y respuestas de articulos de la Enciclopedia del Islam, 3.000 ejemplos del corpus Aya en turco escrito por humanos y 3.762 de conversacion general, uso de herramientas y escritura), con tasa de aprendizaje 1e-4. La ronda 3 uso 6.686 ejemplos centrados en la guia de estilo TDK, ejemplos de apostrofo, letras turcas y diccionario, con tasa 5e-5. La ronda 4 uso 5.938 ejemplos para ensenar a consultar el indice TDK mediante herramienta, fundamentar la respuesta en el texto de la guia y responder preguntas de gramatica con justificacion, con tasa 5e-5. Parte de los datos se genero con IA (Qwen4 local y Google Gemini) y se filtro; los scripts se escribieron con Anthropic Claude. Los datos de entrenamiento no se publican.

## Capacidades

- Correccion ortografica en turco: apostrofo (por ejemplo, "Ankara'da"), escritura separada de "de/da" y "ki", "halâ", y errores de letras turcas como "sofor" en lugar de "sofor".
- Respuestas fundamentadas en la guia de estilo TDK mediante la herramienta `yazim_kurali_ara`, con cita de la fuente para reducir la invencion de reglas.
- Respuestas justificadas a preguntas de gramatica de opcion multiple.
- Generacion de texto, conversacion general y uso de herramientas heredados del modelo base Qwen4-35B-A3B.
- Capacidad multilingue limitada al turco en el adaptador; el modelo base conserva sus capacidades originales.
- Modo de razonamiento desactivable mediante `chat_template_kwargs` con `reasoning_effort: off` y `enable_thinking: false`.

## Casos de uso

- Correccion ortografica y de puntuacion en turco: el adaptador detecta y corrige errores de apostrofo, separacion de sufijos y letras turcas en textos de produccion, con una mejora medida de 61,8 a 82,5 sobre 100 en la prueba manual de 14 preguntas a escala 0,8.
- Asistente de escritura para redaccion formal: el modelo puede revisar correspondencia oficial y textos administrativos en turco, ambito en el que se entreno con ejemplos de escritura formal y estilo.
- Atencion al cliente en turco: el adaptador mejora la calidad linguistica de las respuestas en conversaciones multi-turno, aunque la ventana de contexto efectiva depende del modelo base.
- Respuestas fundamentadas en normativa linguistica: integrado con la herramienta `yazim_kurali_ara`, el modelo consulta el texto de la guia TDK y cita la fuente, lo que lo hace adecuado para herramientas de consulta ortografica con trazabilidad.
- Ensenanza de gramatica turca: genera respuestas justificadas a preguntas de opcion multiple, util en plataformas de aprendizaje de idiomas.
- Despliegue local en llama.cpp u Ollama: el adaptador en GGUF (~77 MB) se aplica sobre el modelo base con `--lora-scaled` a escala 0,8, lo que permite un asistente turco local sin reentrenar el modelo completo.
- Normalizacion de texto en pipelines de datos: puede emplearse para limpiar y estandarizar corpus en turco antes de indexarlos o publicarlos.

## Benchmarks y rendimiento

| Prueba | Modelo base | Ronda 4, escala 0,8 | Ronda 4, escala 1,0 |
|---|---|---|---|
| Prueba manual de 14 preguntas de escritura turca (media sobre 100, puntuada por Google Gemini) | 61,8 | 82,5 | 70,0 |

La prueba cubre ortografia, modismos, errores de expresion, traduccion, estilo, correspondencia oficial, lenguaje cotidiano, logica, seguimiento de instrucciones, apostrofo y simplificacion. A escala 1,0 se observo un bucle de repeticion en una pregunta; la escala recomendada es 0,8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 77 MB en f16 y se aplica sobre el modelo base; la VRAM necesaria la determina el modelo base Qwen4-35B-A3B, no el adaptador.
- El entrenamiento se realizo en una GPU Colab RTX PRO 6000 de 96 GB, con la tabla de embeddings n-gram en memoria de CPU.
- Para inferencia con el modelo base cuantizado se requiere hardware acorde al modelo base; no se especifican requisitos concretos en la informacion disponible.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora-scaled`) y Ollama (con el fichero `qwen4_turkce_lora_v4_birlesik.gguf` para el blob `qwen4` de Ollama).
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turkce-LoRA (este) | 50,1 M (adaptador) sobre base 35B-A3B | no disponible | Adaptador LoRA para turco | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Modelo MoE generalista | no disponible | Hugging Face |
| CohereLabs/aya_dataset | no aplica (dataset) | no aplica | Corpus multilingue usado en el entrenamiento | no disponible | Hugging Face |

No se dispone de informacion sobre otros adaptadores LoRA para turco comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador puede inventar reglas ortograficas al explicar una correccion; el uso con la herramienta `yazim_kurali_ara` y el texto de la guia reduce este problema de forma notable, pero no lo elimina.
- Las excepciones del apostrofo (nombres propios con sufijo derivativo como "Turkcenin" y nombres de instituciones como "Turkiye Buyuk Millet Meclisine") siguen confundiendose en ocasiones.
- A escala 1,0 se observo un bucle de repeticion; se recomienda usar escala 0,8.
- El adaptador esta orientado exclusivamente al turco; no mejora otros idiomas y puede degradar el rendimiento del modelo base fuera del turco.
- Parte de los datos de entrenamiento se genero con IA y se filtro, pero no se publican, lo que limita la reproducibilidad.
- La licencia apache-2.0 se aplica al adaptador; el uso comercial del modelo base queda sujeto a la licencia del modelo Qwen4-35B-A3B, no disponible en la informacion proporcionada.
- El repositorio no incluye el modelo base; es necesario descargarlo por separado y aplicar el adaptador con la herramienta adecuada.

## Enlaces

- Hugging Face: https://huggingface.co/tech006/Qwen4-35B-A3B-Turkce-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Turkish-Spelling-Dictionary: https://huggingface.co/datasets/asimokby/Turkish-Spelling-Dictionary
- Guia de estilo TDK: https://yazim.tdk.gov.tr
