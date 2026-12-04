# Peymandc/Qwen3.5-0.8B-Heretic-Uncensored-GGUF

## Resumen

Qwen3.5-0.8B-Heretic-Uncensored-GGUF es una versión cuantizada en formato GGUF de un checkpoint de Qwen3.5-0.8B modificado mediante la técnica Heretic v2.1.0 (Arbitrary-Rank Ablation), que altera el comportamiento de rechazo aprendido del modelo original. El autor de la conversión y de la modificación es Peymandc, y el modelo deriva del checkpoint base de Qwen (Qwen/Qwen3.5-0.8B). El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva capacidad multimodal de entrada de imagen, aunque el foco del repositorio es la distribución de pesos cuantizados para inferencia local.

La relevancia de esta ficha reside en que ofrece un modelo de menos de mil millones de parámetros con capacidad multimodal y contexto conversacional, empaquetado en cuantizaciones que van desde 535 MB (Q4_K_M) hasta 1,52 GB (BF16), lo que lo hace desplegable en hardware muy modesto. Incluye además un proyector multimodal separado en BF16 de 207 MB para la entrada de imágenes. El repositorio declara licencia Apache 2.0 y compatibilidad con llama.cpp.

No se han publicado datos sobre longitud de contexto, idiomas soportados ni resultados de benchmarks de calidad o velocidad para las variantes GGUF. La model card indica explícitamente que no existen comparativas de rendimiento publicadas para estas cuantizaciones concretas, por lo que los datos de rendimiento deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de capas y atención no disponibles |
| Parametros totales | 752.393.024 (dato de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16; proyector multimodal BF16 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint fuente en Safetensors |
| Tamano de archivos | Q4_K_M 535 MB; Q6_K 630 MB; Q8_0 812 MB; BF16 1,52 GB; mmproj 207 MB |
| Tamano del repo | 3,7 GB |
| Version Heretic | 2.1.0 (Arbitrary-Rank Ablation) |
| Capas modificadas | Indice de capa inicial 9; indice de capa final 20 |
| Pesos ARA | preserve_good_behavior 0,4395; steer_bad_behavior 0,0002; overcorrect_relative 0,6954; neighbor_count 2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de 752 millones de parámetros con pipeline multimodal image-text-to-text. Sobre ese checkpoint se aplicó la modificación Heretic v2.1.0 mediante Arbitrary-Rank Ablation (ARA), una técnica de edición de pesos que actúa sobre el comportamiento de rechazo aprendido, no un nuevo preentrenamiento ni un ajuste supervisado convencional. La ablación se aplicó entre las capas 9 y 20, con pesos de preservación de comportamiento correcto de 0,4395, de direccionamiento del comportamiento no deseado de 0,0002 y de corrección relativa de 0,6954, con un neighbor_count de 2.

La evaluación reportada por el autor sobre el checkpoint Safetensors fuente muestra una reducción de coincidencias de palabras clave de rechazo de 93/100 (93 %) en el modelo original a 8/100 (8 %) en el modificado, medida con el scorer KeywordRate de Heretic sobre los primeros 100 prompts de mlabonne/harmful_behaviors. La divergencia KL respecto al modelo original, medida sobre los primeros 100 prompts de mlabonne/harmless_alpaca, es de 0,0675. Ambos son proxies automáticos: el primero es una coincidencia de palabras clave, no una clasificación semántica ni una revisión humana. No se dispone de información sobre el dataset de preentrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen mediante el proyector multimodal BF16 incluido en el repositorio (image-text-to-text).
- Comportamiento de rechazo reducido respecto al modelo original, según la evaluación de palabras clave reportada.
- Compatibilidad con llama.cpp, lo que permite ejecución local en CPU y GPU.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no documentadas en la información disponible.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking, audio u otras capacidades especiales: no documentadas.

## Casos de uso

- Inferencia local en hardware de gama baja: con 535 MB en Q4_K_M, el modelo cabe en equipos con poca RAM o VRAM y permite desplegar un asistente conversacional básico sin conexión, usando llama.cpp como runtime.
- Procesamiento de imágenes en el borde: el proyector multimodal de 207 MB permite enviar imágenes junto con texto en un portátil o mini-PC, útil para descripción de imágenes o extracción de información visual simple.
- Prototipado rápido de aplicaciones conversacionales: el tamaño reducido y la licencia Apache 2.0 facilitan iterar sobre prompts y flujos de chat antes de migrar a un modelo mayor.
- Investigación sobre edición de pesos y seguridad: el repositorio documenta la configuración ARA y las métricas de rechazo y divergencia KL, lo que lo convierte en un caso de estudio reproducible para estudiar ablación de comportamiento en modelos pequeños.
- Pruebas de pipelines de cuantización: la disponibilidad de cuatro formatos (Q4_K_M, Q6_K, Q8_0, BF16) permite comparar el efecto de la precisión de pesos sobre la salida en un mismo checkpoint.
- Educación y demos offline: al no requerir GPU dedicada en las cuantizaciones bajas, sirve para talleres y demostraciones de modelos multimodales en entornos con recursos limitados.
- Evaluación de riesgos en producción: útil para medir cómo se comporta un modelo con rechazo ablacionado antes de decidir su uso en aplicaciones sensibles, dado que la model card advierte de que la modificación altera el comportamiento aprendido.

## Benchmarks y rendimiento

La model card indica que no se han publicado benchmarks comparativos de calidad o velocidad para las variantes GGUF individuales. Los únicos datos de evaluación disponibles son los del checkpoint Safetensors fuente:

| Metrica | Checkpoint modificado | Qwen3.5-0.8B original |
|---|---:|---:|
| Coincidencias de palabras clave de rechazo (KeywordRate, harmful_behaviors test[:100]) | 8/100 (8 %) | 93/100 (93 %) |
| Divergencia KL (harmless_alpaca test[:100]) | 0,0675 | 0,0000 (por definición) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de throughput o latencia en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para los pesos: Q4_K_M unos 535 MB, Q6_K unos 630 MB, Q8_0 unos 812 MB, BF16 unos 1,52 GB; el proyector multimodal añade 207 MB.
- El uso real de memoria depende de la longitud de contexto, la caché KV, los buffers del runtime, el offloading a GPU y de si se carga el proyector multimodal; la model card advierte que los tamaños de archivo no son estimaciones de memoria en ejecución.
- Cabe en GPU de consumo: cualquier GPU con al menos 2-3 GB de VRAM libre puede ejecutar las cuantizaciones bajas, incluidas GTX 1650, RTX 3050, RTX 4060 y similares; también es viable en CPU.
- Despliegue: llama.cpp es el runtime declarado; no se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-Heretic-Uncensored-GGUF (este) | 752 M | No disponible | Si (image-text-to-text) | Apache 2.0 | GGUF | Rechazo ablacionado con Heretic 2.1.0 |
| Qwen/Qwen3.5-0.8B (original) | 752 M | No disponible | Si | No disponible en la informacion | Safetensors | Sin modificar; rechazo 93/100 |
| Peymandc/Qwen3.5-0.8B-Heretic-Uncensored | 752 M | No disponible | Si | Apache 2.0 | Safetensors | Checkpoint fuente del que derivan estos GGUF |
| Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF | Version posterior indicada en la model card |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La modificación Heretic reduce el rechazo medido por palabras clave, pero no elimina la posibilidad de generar contenido dañino; el filtrado de seguridad debe implementarse en la aplicación.
- La evaluación de rechazo es un proxy basado en palabras clave sobre 100 prompts, no una clasificación semántica ni una revisión humana; los resultados pueden no generalizar.
- La divergencia KL de 0,0675 respecto al original indica que la distribución de salida ha cambiado; puede haber degradación en tareas que dependían del comportamiento original.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en un modelo de 752 M parámetros.
- Longitud de contexto e idiomas soportados no documentados; no se debe asumir un contexto largo ni cobertura multilingüe.
- Las cuantizaciones Q4_K_M y Q6_K pueden degradar la calidad respecto a BF16; no hay benchmarks que cuantifiquen esa pérdida.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- La model card apunta a una versión posterior (V2) como `new_version`; conviene revisarla antes de fijar esta versión en producción.
- El repositorio tiene 0 likes y 2.088 descargas en el momento de la consulta; es un artefacto de un autor independiente, no una release oficial de Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Peymandc/Qwen3.5-0.8B-Heretic-Uncensored-GGUF
- Checkpoint fuente Safetensors: https://huggingface.co/Peymandc/Qwen3.5-0.8B-Heretic-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version posterior indicada: Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF (referenciada en la model card; no se dispone de URL completa)
- Heretic: https://heretic-project.org
- Pagina de apoyo del autor: https://huggingface.co/spaces/Peymandc/support
- Branding del modelo: https://huggingface.co/datasets/Peymandc/branding/resolve/main/Qwen3.5-0.8B-Heretic-Uncensored.png
