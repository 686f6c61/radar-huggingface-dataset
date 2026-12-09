# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la versión cuantizada en formato GGUF del modelo DualMind, un transformer de 2.031.739.904 parámetros (aproximadamente 2B) desarrollado por Convergent Intelligence LLC (Research Division) y publicado por el usuario reaperdoesntknow. El modelo implementa una arquitectura de "doble cognición" en la que un único conjunto de pesos aprende a razonar libremente, autocriticar su propio razonamiento de forma adversarial y, finalmente, sintetizar una respuesta limpia a partir de ese diálogo interno. Esta estructura se articula mediante tres etiquetas de control: explore, examine y response.

El modelo deriva de la familia Qwen3-1.7B y se ha construido mediante una cadena de destilación de conocimiento (knowledge distillation) que pasa por DistilQwen3 (sin censura), Disctil (refinado con DISC) y una destilación TKD desde Qwen3-30B-A3B-Thinking, seguida de un ajuste supervisado (SFT) sobre el dataset LogicInference_OA. El resultado es un modelo pequeño orientado a edge y a ejecución local, con licencia Apache 2.0 y soporte exclusivo del idioma inglés.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece cuatro niveles de cuantización (F16, Q8_0, Q5_K_M y Q4_K_M) que permiten desplegar el modelo desde CPU hasta GPU de consumo, con un tamaño mínimo de aproximadamente 1,1 GB. El pipeline de Hugging Face no está declarado y el modelo no cuenta con likes pese a sus 3.395 descargas, lo que sugiere un interés práctico por encima del reconocimiento comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-1.7B, con bucle de razonamiento explore/examine/response |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (el modelo base DualMind se distribuye en BF16/SafeTensors) |

## Arquitectura y entrenamiento

DualMind es un transformer decoder-only basado en Qwen3-1.7B que ha sido sometido a una cadena de destilación en varias etapas: Qwen3-1.7B, DistilQwen3 (variante sin censura), Disctil (refinada con la técnica DISC), destilación TKD desde Qwen3-30B-A3B-Thinking y, finalmente, SFT sobre el dataset LogicInference_OA. La innovación principal es la arquitectura de doble cognición, que fuerza al modelo a producir primero un razonamiento exploratorio sin restricciones (etiqueta explore), después una autocrítica adversarial orientada a detectar errores (etiqueta examine) y por último una síntesis limpia (etiqueta response). El autor describe este esquema como una dialéctica multi-modelo colapsada en pesos compartidos.

La model card menciona fundamentos matemáticos propios (Discrepancy Calculus y Topological Knowledge Distillation) documentados en la ficha del modelo base, con un operador de discrepancia y una descomposición BV que, según el autor, quedan fijados en los pesos y se preservan tras la cuantización. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO más allá del SFT mencionado.

## Capacidades

- Generación de texto y razonamiento estructurado mediante el bucle explore/examine/response.
- Autocrítica adversarial: el modelo detecta y corrige errores en su propio razonamiento antes de responder.
- Razonamiento matemático y demostraciones formales (el ejemplo de la model card es una prueba de que toda sucesión convergente es de Cauchy).
- Razonamiento lógico, apoyado por el entrenamiento sobre LogicInference_OA.
- Modo de deliberación extendida heredado del profesor Qwen3-30B-A3B-Thinking mediante destilación TKD.
- Soporte de conversación multi-turno (etiqueta conversational en los tags del repo).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso en la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Ejecución local en portátiles y equipos de sobremesa: con la cuantización Q4_K_M (unos 1,1 GB) el modelo cabe en CPU y en GPU de consumo con 6 GB de VRAM, lo que permite razonamiento con autocorrección sin conexión a la nube.
- Despliegue en dispositivos edge y entornos con recursos limitados: la variante Q4_K_M está pensada explícitamente para CPU/edge, útil en robots, sistemas embebidos o gateways IoT que necesiten razonamiento ligero.
- Tutoría y asistencia educativa en matemáticas y lógica: el bucle explore/examine permite mostrar al estudiante no solo la respuesta, sino también el proceso de derivación y la detección de errores, adecuado para explicar demostraciones paso a paso.
- Verificación de razonamientos en pipelines internos: la fase examine actúa como capa de autocrítica que puede filtrar respuestas inconsistentes antes de que lleguen a un sistema posterior.
- Prototipado rápido con Ollama o LM Studio: el modelo está publicado en Ollama (reaperdoesntrun/DualMinded-1.7B) y es compatible con llama.cpp, lo que facilita pruebas de concepto sin infraestructura GPU dedicada.
- Investigación en destilación de conocimiento y arquitecturas de autocorrección: al estar toda la cadena de destilación documentada (colección DistilQwen), sirve como caso de estudio reproducible para experimentos de TKD y DISC.
- Generación de borradores con revisión integrada en herramientas de escritura técnica: la separación entre exploración y respuesta final permite obtener texto ya autoevaluado en un solo paso de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en F16, 1,8 GB en Q8_0, 1,3 GB en Q5_K_M y 1,1 GB en Q4_K_M (tamaños de fichero indicados por el autor; la VRAM real añade overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para las cuantizaciones Q5_K_M y Q4_K_M; Q8_0 requiere del orden de 2-3 GB y F16 en torno a 4 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales con 6 GB o más, e incluso en CPU para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo está etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponible. El autor recomienda temperature 0.6, top_p 0.9, repeat_penalty 1.3 y num_predict entre 512 y 1024, advirtiendo que el repeat_penalty es importante para evitar bucles de enumeración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DualMind-GGUF | 2,03B | no disponible | GGUF | Apache 2.0 | Bucle explore/examine/response, solo inglés |
| Qwen3-1.7B (modelo base de la familia) | 1,7B | no disponible en esta ficha | SafeTensors/GGUF | Apache 2.0 | Sin el esquema de doble cognición; multilingüe |
| DualMinded-Qwen3-1.7B | ~1,7B | no disponible | BF16 y GGUF | Apache 2.0 | Variante entrenada con trazas de razonamiento de Opus 4.6, misma familia |
| Dualmind-Qwen-1.7B-Thinking | ~1,7B | no disponible | BF16 | Apache 2.0 | Variante con deliberación extendida del profesor thinking |

La comparación con modelos de otras familias (por ejemplo, Llama 3.2 1B o Gemma 2 2B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de bucles de enumeración: el propio autor recomienda un repeat_penalty de 1,3 para prevenirlos, lo que indica una tendencia conocida del modelo.
- Al ser un modelo de 2B parámetros, su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor escala; es esperable una tasa de alucinación superior en dominios especializados.
- No se documentan evaluaciones de sesgo ni de seguridad; el linaje incluye una variante "uncensored" (DistilQwen3), lo que puede implicar una menor alineación en temas sensibles.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se distribuye sin garantías y sin benchmarks publicados que respalden afirmaciones de rendimiento.
- El pipeline de Hugging Face no está declarado, lo que puede complicar la integración automática en algunas herramientas.
- Las afirmaciones sobre fundamentos matemáticos propios (Discrepancy Calculus) provienen del autor y no se han validado de forma independiente en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante Opus GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Metodología (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- DOI metodología: https://doi.org/10.57967/hf/8184
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Colección DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Modelo en Ollama: reaperdoesntrun/DualMinded-1.7B
