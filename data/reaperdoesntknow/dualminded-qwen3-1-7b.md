# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de generacion de texto de 1.700 millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) sobre la base de Qwen3-1.7B. Su propuesta principal es un bucle cognitivo de tres fases —exploracion libre, autocritica adversarial y sintesis final— implementado mediante generacion condicionada por rol sobre los mismos pesos, sin parametros adicionales ni enrutamiento. El modelo se entrena con trazas de razonamiento de Opus 4.6 y destilacion multi-profesor desde Qwen3-30B-A3B en sus variantes Instruct, Thinking y Coder.

El modelo resulta relevante para la comunidad porque propone una alternativa de bajo coste (1,7B parametros, licencia Apache 2.0) a los enfoques de "multi-modelo" o debate entre agentes: en lugar de orquestar varios modelos, reproduce la dialectica dentro de una sola arquitectura mediante etiquetas de rol. Ademas, el autor documenta una metodologia de entrenamiento en CPU/H100 con destilacion guiada por topologia y un marco matematico propio (Discrepancy Calculus) publicado como preprint.

La ficha se basa exclusivamente en la informacion disponible en el Hub y la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (generacion condicionada por rol, sin MoE ni enrutamiento) |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03B segun metadatos del Hub; el autor lo denomina 1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de secuencia de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (GGUF); BF16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se entrena en cuatro etapas. La primera es destilacion multi-profesor desde Qwen3-30B-A3B en tres variantes (Instruct, Thinking y Coder), con knowledge distillation ponderada por prueba y amplificacion de perdida de 2,25x sobre tokens de razonamiento. La segunda etapa, denominada DISC Refinement, refina el estudiante mediante "Discrepancy Calculus" para detectar y preservar fronteras estructurales en la distribucion del profesor. La tercera, Topological Knowledge Distillation (TKD), realiza destilacion en flujo continuo con ventanas guiadas por topologia desde Qwen3-30B-A3B-Thinking, descomponiendo la salida del profesor en componente suave, saltos y deriva, amplificando posiciones de salto a 3 sigma y ordenando el curriculum en cuatro fases (facil a dificil). La cuarta etapa es un SFT sobre el dataset Opus-4.6-Reasoning-3000x-filtered, donde la columna `thinking` se mapea directamente a la etiqueta de exploracion y la columna `solution` se divide en las etiquetas de examen y respuesta.

La innovacion tecnica central es el bucle de tres fases con etiquetas propias (`explore`, `examine`, `response`), que sustituye la orquestacion de varios modelos por modos cognitivos condicionados por rol sobre pesos compartidos. El autor describe ademas un fenomeno de "ghost imprinting": residuos en el espacio de pesos tras la destilacion secuencial de varios profesores que, segun la model card, producen capacidades emergentes no presentes en ningun profesor individual. La configuracion de entrenamiento reportada incluye checkpoint base TKD checkpoint-512, dataset Opus-4.6-Reasoning-3000x-filtered al 50%, longitud maxima de secuencia 2048, batch efectivo 16 (2 x 8 de acumulacion), learning rate 5e-6 con cosine, warmup de 32 pasos, 1024 pasos maximos, precision BF16 y hardware NVIDIA H100. No se indica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento extendido en un bucle de tres fases (exploracion, autocritica, sintesis).
- Autocritica adversarial integrada: el modelo detecta errores en su propio razonamiento antes de responder.
- Razonamiento formal y pruebas estructuradas, segun la comparativa de la model card (la variante DualMind se asocia a logica formal; DualMinded a razonamiento extendido y derivacion creativa).
- Capacidades de codigo heredadas de la destilacion desde Qwen3-30B-A3B-Coder.
- Generacion de texto largo y escritura creativa, con el dataset LongWriter-6k listado entre las fuentes de datos.
- Capacidades multilingues: solo ingles declarado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente, mediante el bucle interno de tres fases; no se documenta soporte explicito de agentes con herramientas.
- Vision y audio: no disponible.

## Casos de uso

- Razonamiento matematico con verificacion interna: el modelo puede generar una derivacion en la fase de exploracion, revisarla en la fase de examen y emitir una respuesta limpia, lo que reduce errores de calculo en problemas de varios pasos sin necesidad de un segundo modelo verificador.
- Generacion de codigo en pipelines de desarrollo: al heredar destilacion desde Qwen3-30B-A3B-Coder, puede integrarse en asistentes de autocompletado o revision de codigo en entornos con recursos limitados, con cuantizacion Q4_K_M o Q5_K_M en GGUF.
- Educacion y tutoria automatizada: el formato de tres fases permite mostrar al estudiante el razonamiento, la autocritica y la respuesta final por separado, lo que resulta util en explicaciones de logica y matematicas.
- Prototipado de agentes de razonamiento en edge: con 2,03B parametros y versiones GGUF, cabe en GPUs de consumo y en CPU, lo que permite desplegar un "debate interno" sin orquestar varios modelos.
- Generacion de texto largo y redaccion tecnica: el uso del dataset LongWriter-6k apunta a tareas de escritura extendida; puede emplearse para borradores de documentacion con revision interna.
- Investigacion sobre destilacion y metodologias de entrenamiento: el modelo y sus papers asociados sirven como referencia reproducible para estudiar destilacion multi-profesor, TKD y el marco Discrepancy Calculus.
- Evaluacion de tecnicas de autocritica en modelos pequenos: util como banco de pruebas para comparar el bucle de tres fases frente a chain-of-thought estandar en modelos de menos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en BF16/F16 (2,03B parametros x 2 bytes), alrededor de 2,3 GB en Q8_0, 1,8 GB en Q5_K_M y 1,5 GB en Q4_K_M, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para BF16; NVIDIA H100 fue el hardware de entrenamiento, pero para inferencia son suficientes GPUs de consumo.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), llama.cpp y Ollama (modelo publicado como `reaperdoesntrun/DualMinded-1.7B`), y servidores compatibles con GGUF; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | ~2,03B | No disponible (entrenamiento a 2048) | Bucle de tres fases con autocritica sobre pesos compartidos | Apache 2.0 | Hugging Face y GGUF/Ollama |
| Qwen3-1.7B (base) | ~2,03B | No disponible en esta ficha | Modelo generalista de Qwen | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B (profesor) | 30B totales, MoE | No disponible en esta ficha | MoE de referencia usado como profesor en la destilacion | Apache 2.0 | Hugging Face |
| DualMind (variante hermana) | ~2,03B | No disponible | Mismo bucle, SFT con LogicInference_OA, orientado a logica formal | Apache 2.0 | Hugging Face |

La comparativa con modelos de terceros del mismo tamano no esta disponible en la informacion proporcionada; las alternativas listadas son el modelo base y variantes de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo en ingles, el rendimiento en otros idiomas sera limitado.
- Riesgo de alucinacion: presente como en cualquier modelo de 2B; la autocritica interna puede reducir pero no eliminar errores, y no hay benchmarks publicados que lo cuantifiquen.
- Limitaciones de contexto: la longitud de contexto no se documenta; el entrenamiento se realizo con secuencias de 2048 tokens, por lo que contextos mas largos pueden degradar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3 y de datos de Opus 4.6 cuyos terminos de uso pueden imponer condiciones adicionales no detalladas en la model card.
- Caveats para produccion: el modelo es experimental y de investigacion (Convergent Intelligence LLC, Research Division), con solo 5 likes y 2021 descargas en el momento de la consulta; las afirmaciones sobre "ghost imprinting" y capacidades emergentes no estan respaldadas por evaluaciones publicadas.
- El prompt requiere el formato especifico con etiquetas de rol y prefijo `##USER:`; fuera de ese formato el comportamiento puede degradarse.
- El tamano reportado en metadatos (2,03B) difiere de la denominacion comercial (1.7B), lo que puede confundir en estimaciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Version GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- DOI metodologia: https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
