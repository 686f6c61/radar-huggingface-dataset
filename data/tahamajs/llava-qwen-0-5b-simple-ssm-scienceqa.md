# tahamajs/llava-qwen-0.5b-simple-ssm-scienceqa

## Resumen

`llava-qwen-0.5b-simple-ssm-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario tahamajs dentro del proyecto NeuralOps, un "zoo" de cirugía de atención que sustituye bloques de atención cuadrática por operadores alternativos en modelos ya preentrenados. En concreto, parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024) y reemplaza la atención de 18 de las 24 capas por un operador SSM simplificado denominado `simple_ssm`, manteniendo seis capas de atención cuadrática como anclas.

El objetivo del experimento es doble: por un lado, evaluar si un operador de espacio de estados puede sustituir a la atención estándar en un VLM pequeño sin colapsar el rendimiento; por otro, reducir drásticamente el tamaño del artefacto en disco. El resultado es un delta de pesos de 147,62 MB (frente a los 1,66 GB del modelo base, un 91,3 % menos) que alcanza un 43,12 % de exactitud en el subconjunto con imagen de ScienceQA (validación), tras un proceso de destilación de conocimiento que eleva la exactitud desde el 32,50 % inicial.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para investigar híbridos atención-SSM en modelos multimodales y para desplegar prototipos de razonamiento visual en hardware muy limitado, aunque su rendimiento queda lejos del profesor original (63,75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: VLM LLaVA (SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas) con 18/24 capas de atención sustituidas por `SimpleSSM` (patrón `hybrid_3_1`) y 6 capas de atención cuadrática ancla en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base es de ~0,5 B de parámetros en el decodificador y el artefacto guardado contiene 336 tensores en FP16 (147,62 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en FP16 safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, `weights_format=attention_only_fp16`) más `surgical_manifest.json` y ficheros de tokenizador/procesador |

## Arquitectura y entrenamiento

El checkpoint se construye mediante cirugía sobre `llava-hf/llava-interleave-qwen-0.5b-hf`. La torre de visión SigLIP (27 capas), el proyector multimodal y las MLP y embeddings del decodificador permanecen congelados; solo se modifican y guardan las proyecciones Q/K/V/O de 18 capas del decodificador, sustituidas por `SimpleSSM`. Este operador se describe como un bloque de atención de espacio de estados con proyecciones Q/K/V/O alineadas con GQA, decaimiento exponencial selectivo y acotado, escaneo causal paralelo por chunks y inicialización residual con skip de valores. Las seis capas de atención cuadrática restantes actúan como anclas para preservar capacidad de recuperación exacta.

El entrenamiento se realizó sobre el dataset `derek-thomas/ScienceQA` en dos etapas (68 pasos la primera, 114 la segunda; 182 pasos en total) con destilación de conocimiento desde el modelo profesor, en una única NVIDIA RTX 3090 de 24 GB, con un pico de VRAM de 13.523 MB y una duración total de 120,6 segundos. La destilación reduce la perplejidad de 204,30 (cero-shot tras la cirugía) a 2,97 y sube la exactitud del 32,50 % al 43,12 %, todavía por debajo del 63,75 % del profesor. No se documentan detalles sobre el dataset de destilación, la función de pérdida ni hiperparámetros más allá de los pasos y el tiempo.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a pregunta-respuesta visual.
- Razonamiento visual sobre figuras STEM (ciencia, tecnología, ingeniería y matemáticas) en el dominio de ScienceQA.
- Respuesta en formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito, audio ni vídeo.
- La ventana de contexto no está especificada, por lo que no se puede asumir soporte para conversaciones multi-turno largas.

## Casos de uso

- Investigación en híbridos atención-SSM: el checkpoint permite reproducir el experimento de sustitución de atención por `SimpleSSM` en un VLM de 0,5 B y comparar curvas de exactitud y perplejidad frente al modelo base, gracias a que el manifiesto quirúrgico y el artefacto delta están versionados.
- Evaluación de técnicas de compresión de modelos multimodales: con 147,62 MB de pesos frente a 1,66 GB del base, sirve para medir el coste en calidad de reducir el artefacto un 91,3 % en escenarios de despliegue con almacenamiento restringido.
- Prototipado de asistentes educativos de ciencias en inglés: para preguntas de opción múltiple sobre figuras de ScienceQA, el modelo puede generar la letra de la opción con una exactitud del 43,12 %, adecuada para demos internas pero no para uso en producción con estudiantes.
- Destilación de conocimiento como caso de estudio: los datos de telemetría (182 pasos, 120,6 s, 13,5 GB de VRAM pico en una RTX 3090) permiten estimar el coste de aplicar KD a un VLM pequeño en una GPU de consumo.
- Banco de pruebas para pipelines de inferencia: al ser un checkpoint de 0,2 GB de repositorio, es útil para validar integraciones con la librería `neuralops` y el cargador `load_surgeried_model` en entornos de CI.
- Enseñanza de arquitecturas SSM: el código de `neuralops/layers/ssm/simple_ssm.py` y el manifiesto `surgical_manifest.json` (schema `neuralops.surgery/v2`, 336 tensores) documentan de forma explícita qué componentes se modificaron y cuáles se congelaron, lo que facilita su uso como material didáctico.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados):

| Metrica | Profesor (base) | Cero-shot tras cirugía | Final tras KD | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) en ScienceQA (subconjunto STEM con imagen, validación) | 63,75 | 32,50 | 43,12 | +10,62 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validación) | 2,45 | 204,30 | 2,97 | -201,33 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 147,62 MB en FP16 y el modelo base completo ronda 1,66 GB, por lo que la inferencia completa (torre de visión + decodificador) debería caber holgadamente en GPUs de 8 GB o menos, aunque no se documenta una medición.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 13.523 MB; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, dado el tamaño del modelo base, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato delta (`attention_only_fp16` con manifiesto quirúrgico) probablemente no sea compatible con esos motores sin conversión previa.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (120,6 s para 182 pasos en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-simple-ssm-scienceqa` | ~0,5 B (decodificador) | No disponible | 43,12 % exactitud, PPL 2,97 (validación, subconjunto con imagen) | MIT | Hugging Face, 58 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | ~0,5 B (decodificador) | No disponible | 63,75 % exactitud, PPL 2,45 (según la model card del checkpoint) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5 B (p. ej. variantes LLaVA-Qwen) | ~0,5 B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento muy inferior al profesor: 43,12 % frente a 63,75 % de exactitud en ScienceQA, una caída de más de 20 puntos porcentuales pese a la destilación.
- El checkpoint es un delta quirúrgico, no un modelo autónomo: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto mediante `neuralops`; no es un `AutoModelForVision2Seq` estándar.
- Solo inglés: no hay soporte multilingüe documentado.
- Dominio muy restringido: entrenado y evaluado únicamente en ScienceQA; el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación no evaluado: no se han publicado métricas de fidelidad, calibración ni tasas de alucinación.
- Métricas no verificadas: el `model-index` marca `verified: false` en exactitud y perplejidad, por lo que los números proceden únicamente del autor.
- Longitud de contexto no especificada: no se puede garantizar el manejo de entradas largas ni conversaciones multi-turno extensas.
- Licencia MIT con enlace al repositorio NeuralOps: permite uso comercial, pero conviene revisar el LICENSE del repositorio y la licencia del modelo base, que no se detalla en la información disponible.
- Repositorio con 0 likes y 58 descargas: proyecto de investigación con poca validación comunitaria; no apto para producción sin evaluación propia.
- La información de la búsqueda web no aporta fuentes adicionales relevantes (el único resultado fue la web de WhatsApp), por lo que no hay documentación externa que respalde las afirmaciones de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-simple-ssm-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación `simple_ssm`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/simple_ssm.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
