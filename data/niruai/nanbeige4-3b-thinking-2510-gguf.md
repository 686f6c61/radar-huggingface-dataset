# niruai/Nanbeige4-3B-Thinking-2510-GGUF

## Resumen

Nanbeige4-3B-Thinking-2510-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2510, un modelo de lenguaje de 3.933 millones de parametros desarrollado por el equipo Nanbeige y orientado a razonamiento paso a paso (chain-of-thought) en matematicas, logica y programacion. Esta publicacion concreta la mantiene niruai (NIRU AI), un laboratorio independiente con sede en India centrado en cuantizacion eficiente para hardware de baja capacidad.

El modelo base emplea una arquitectura transformer de tipo Llama con 3.000 millones de parametros nominales y genera su razonamiento intermedio entre etiquetas think antes de emitir la respuesta final, lo que produce salidas mas largas que las de un modelo de chat convencional. Soporta ingles y chino, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece cuatro niveles de cuantizacion (Q8_0, Q6_K, Q4_K_M y Q3_K_M) que permiten ejecutar el modelo en CPU, portatiles y GPUs de consumo, con tamanos de archivo entre 1,8 GB y 4,2 GB. Es una opcion practica para quienes necesitan capacidades de razonamiento en entornos con memoria limitada sin renunciar a la licencia permisiva del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (no se detallan capas ni dimensiones en la informacion disponible) |
| Parametros totales | 3.933.637.120 (3,93 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q3_K_M |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un transformer de tipo Llama con 3.933 millones de parametros y un modo de razonamiento explicito: el modelo escribe su cadena de pensamiento entre etiquetas think antes de dar la respuesta final. No se han publicado en la informacion proporcionada detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion de esta publicacion se realizo con llama.cpp: primero se convirtieron los pesos originales de Hugging Face a un GGUF en F16 y despues se cuantizaron a cada formato ofrecido. El autor indica que los archivos han sido verificados con varias muestras de prompts y se han considerado fiables, aunque no se detallan metricas de degradacion por nivel de cuantizacion.

## Capacidades

- Generacion de texto con razonamiento paso a paso (chain-of-thought) en matematicas, logica y programacion.
- Modo de pensamiento explicito: el modelo emite su razonamiento entre etiquetas think antes de la respuesta final, lo que alarga las salidas.
- Generacion de codigo y resolucion de problemas de programacion.
- Conversacion multi-turno en formato chat.
- Capacidades multilingues limitadas a ingles y chino.
- Compatible con llama.cpp y herramientas que consumen GGUF, incluida la ejecucion en CPU y la descarga parcial a GPU (offloading).
- No se mencionan soporte de tool calling, function calling, vision, audio ni capacidades de agentes en la informacion disponible.

## Casos de uso

- Asistencia en resolucion de problemas matematicos: el modelo puede mostrar el desarrollo paso a paso antes de la respuesta final, lo que resulta util en entornos educativos o de verificacion de calculos, con la ventaja de ejecutarse en portatiles gracias a las cuantizaciones Q4_K_M (2,3 GB) y Q3_K_M (1,8 GB).
- Generacion y revision de codigo en local: al ser un modelo de 3,9 mil millones de parametros en GGUF, puede integrarse en editores o scripts de linea de comandos mediante llama.cpp para autocompletar, explicar o depurar fragmentos de codigo sin depender de la nube.
- Razonamiento logico en dispositivos de baja memoria: las cuantizaciones Q6_K y Q4_K_M permiten ejecutar el modelo en telefonos, Raspberry Pi o portatiles sin GPU dedicada, cubriendo tareas de analisis y respuesta a preguntas con razonamiento intermedio.
- Prototipado de pipelines de razonamiento en investigacion: el formato GGUF y la licencia Apache 2.0 facilitan experimentar con tecnicas de chain-of-thought y comparar el efecto de la cuantizacion sobre la calidad del razonamiento.
- Chat conversacional bilingue ingles-chino: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, util para equipos que trabajan con documentacion o usuarios en chino e ingles.
- Despliegue en entornos sin conexion o con requisitos de privacidad: al ejecutarse completamente en local con llama.cpp, el modelo procesa datos sensibles sin enviarlos a servicios externos, algo relevante en entornos sanitarios, legales o industriales.
- Evaluacion comparativa de cuantizaciones: los cuatro niveles publicados permiten medir en un mismo modelo la relacion entre tamano de archivo (1,8 GB a 4,2 GB) y calidad de salida en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, GSM8K, HumanEval ni de ninguna otra evaluacion, ni para el modelo base ni para las versiones cuantizadas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamano del archivo mas 1-2 GB para la ventana de contexto, segun indica el autor. En concreto: Q8_0 (4,2 GB de archivo) requiere en torno a 5,2-6,2 GB; Q6_K (3,2 GB) en torno a 4,2-5,2 GB; Q4_K_M (2,3 GB) en torno a 3,3-4,3 GB; Q3_K_M (1,8 GB) en torno a 2,8-3,8 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El autor indica que el modelo funciona en CPU y que el offloading a GPU funciona si la compilacion de llama.cpp incluye soporte GPU.
- Cabe en GPU de consumo: si, las cuantizaciones Q4_K_M y Q3_K_M caben en GPUs de consumo con 4-6 GB de VRAM (por ejemplo, series RTX 3050, RTX 4060 o superiores); Q6_K y Q8_0 requieren 6-8 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), y cualquier herramienta compatible con GGUF. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor recomienda empezar por Q6_K y bajar a Q4_K_M si el rendimiento o la memoria no son suficientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. A nivel de categoria, el modelo compite con otros modelos de razonamiento de ~3-4 mil millones de parametros distribuidos en GGUF bajo licencias permisivas, pero no se han encontrado en la informacion disponible cifras que permitan comparar parametros, contexto, rendimiento y disponibilidad de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2510-GGUF | 3,93 mil millones | No disponible | Apache 2.0 | GGUF |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse solo con datos en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: como todo modelo de lenguaje de 3,9 mil millones de parametros, puede generar contenido incorrecto, especialmente en tareas de conocimiento factual; el modo de razonamiento explicito no elimina este riesgo.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a ingles y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: las salidas son mas largas de lo habitual debido al razonamiento intermedio entre etiquetas think, lo que incrementa el consumo de tokens y la latencia; la calidad puede degradarse en las cuantizaciones mas agresivas (Q3_K_M); no se documentan ajustes de muestreo recomendados en esta publicacion (se remite a la model card del modelo base); el autor recomienda verificar el comportamiento en el hardware propio antes de desplegar.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/niruai/Nanbeige4-3B-Thinking-2510-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2510
- Instagram de NIRU AI: https://www.instagram.com/niruailab
