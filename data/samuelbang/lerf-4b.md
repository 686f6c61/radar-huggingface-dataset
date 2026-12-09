# SamuelBang/LeRF-4B

## Resumen

LeRF-4B es un modelo de lenguaje y visión (VLM) de 4.539 millones de parámetros desarrollado por un equipo académico liderado por la University of Illinois Urbana-Champaign, con colaboración de Shanghai Jiao Tong University, UC Merced y Amazon AGI. Se construye mediante fine-tuning sobre Qwen/Qwen3.5-4B y aborda un problema específico y bien delimitado: la toma de perspectiva (*perspective taking*) en modelos visión-lenguaje, es decir, la capacidad de razonar sobre relaciones espaciales desde el punto de vista de otra entidad o de un observador imaginado, en lugar de caer siempre en la vista de la cámara.

La innovación central es el aprendizaje de un marco de referencia centrado en entidad (*entity-centered reference frame*). Dado un par imagen-pregunta, el modelo decide si necesita un marco de referencia; si es así, localiza la entidad y predice el origen proyectado y los ejes frontal, izquierdo y superior. Un renderizador ligero dibuja el marco sobre la imagen y el modelo razona sobre esa señal visual. No emplea modelos de percepción externos ni reconstrucción 3D, lo que lo hace autocontenido.

Es relevante porque ataca una debilidad documentada de los VLM actuales con un enfoque entrenable de extremo a extremo, combinando SFT con RL (GRPO) y un uso selectivo de herramientas. La licencia Apache 2.0 y su tamaño contenido (4B) lo hacen accesible para investigación y despliegue en hardware moderado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-4B) con tool calling de dos turnos |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens en el servicio vLLM recomendado; presupuesto de pensamiento de 10.240 tokens dentro de un turno de respuesta de 12.288 tokens |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un VLM transformer, y se especializa mediante un pipeline de dos etapas. La inferencia es de dos turnos: en el primero (sin modo pensamiento) el modelo emite una llamada `draw_reference_frame` con el objeto de referencia y las coordenadas normalizadas `[0, 1000]` de origen y ejes frontal, izquierdo y superior, o bien la cadena literal `NO_TOOL_CALL` si la pregunta se responde desde la vista de cámara. Un renderizador dibuja el marco (rojo frontal, verde izquierdo, azul superior, con marcador de profundidad para ejes muy escorzados) y en el segundo turno (con modo pensamiento) el modelo ve la imagen renderizada, razona sobre ella y responde en formato `\boxed{}`.

El entrenamiento combina SFT y RL. La etapa I (SFT) enseña el anclaje de la entidad de referencia y la predicción del marco proyectado usando datasets de pose (ImageNet3D, Omni6DPose-SOPE, BEDLAM); aproximadamente el 20 % de los datos son ejemplos sin llamada a herramienta para enseñar uso selectivo. La etapa II aplica GRPO sobre MultihopSpatial y SpatialReasoner-RL con recompensa binaria de respuesta final; el turno de predicción del marco se excluye del gradiente de política, de modo que solo el turno de razonamiento/respuesta recibe la ventaja.

## Capacidades

- Razonamiento espacial y toma de perspectiva desde el punto de vista de otra entidad (ego, alo, hipotético).
- Generación de marcos de referencia explícitos mediante tool calling (`draw_reference_frame`).
- Uso selectivo de herramientas: decide cuándo no necesita marco de referencia (`NO_TOOL_CALL`).
- Modo pensamiento (thinking) en el segundo turno, con presupuesto de tokens configurable.
- Razonamiento multi-paso sobre la imagen renderizada.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Capacidad multilingüe limitada al inglés.
- Respuestas estructuradas en formato `\boxed{}`.

## Casos de uso

- Robótica asistencial y manipulación: el modelo puede razonar qué objeto está a la izquierda de una persona en la escena, útil para planificación de agarre o asistencia desde la perspectiva del usuario.
- Navegación asistida para personas con discapacidad visual: responder preguntas del tipo "¿qué hay delante de mí?" anclando el marco de referencia en la persona fotografiada.
- Análisis de escenas en conducción autónoma: interpretar relaciones espaciales desde la perspectiva de peatones u otros vehículos, no solo de la cámara.
- Interfaces de realidad aumentada: generar marcos de referencia coherentes con la orientación del usuario para superponer instrucciones espaciales.
- Evaluación de modelos VLM en investigación: banco de pruebas reproducible para medir toma de perspectiva con OmniSpatial-PT, 3DSRBench y ViewSpatial-Bench.
- Asistentes conversacionales con contexto visual: gestionar diálogos multi-turno con imágenes y preguntas espaciales encadenadas gracias a la ventana de contexto de hasta 32K tokens.
- Anotación y verificación de datasets de pose: usar la predicción de ejes proyectados como señal auxiliar para validar anotaciones de orientación.

## Benchmarks y rendimiento

Precisión (%) en OmniSpatial perspective taking (Ego / Allo / Hypo), 3DSRBench (Orientation / Multi-Object) y ViewSpatial-Bench (Object View Orientation / Relative Direction desde perspectiva de persona). Negrita = mejor resultado open source.

| Método | Ego | Allo | Hypo | 3DSR Ori | 3DSR M-Obj | VS P-Obj | VS P-Rel |
|---|---|---|---|---|---|---|---|
| GPT-5.6-Luna (medium) | 83,33 | 49,73 | 45,78 | 60,04 | 55,34 | 46,99 | 70,07 |
| GPT-5.6-Terra (medium) | 81,37 | 55,85 | 53,01 | 63,32 | 56,39 | 45,08 | 77,20 |
| Claude Sonnet 5 (medium) | 80,39 | 42,55 | 49,40 | 34,94 | 44,77 | 51,31 | 51,43 |
| Claude Sonnet 5 (high) | 84,31 | 48,14 | 45,78 | 43,15 | 46,81 | 51,51 | 60,10 |
| Qwen3.5-4B | 74,71 | 42,55 | 44,34 | 42,28 | 43,26 | 51,01 | 57,43 |
| Qwen3.5-9B | **80,20** | 47,13 | 44,58 | 48,17 | 48,66 | 56,23 | 65,51 |
| Qwen3.5-9B + APC | 42,16 | 27,66 | 30,12 | 44,98 | 33,22 | 59,34 | 37,53 |
| SpatialReasoner | 40,39 | 35,11 | 35,66 | 52,05 | **50,64** | 42,37 | 45,61 |
| LeRF-4B (este modelo) | 72,35 | 49,36 | 46,75 | 45,88 | 44,55 | 56,26 | 67,85 |
| LeRF-9B | 74,31 | **54,04** | **55,66** | **53,76** | 50,29 | **61,91** | **74,23** |

LeRF-4B supera a su base Qwen3.5-4B en Allo (+6,81), Hypo (+2,41), 3DSR Ori (+3,60), 3DSR M-Obj (+1,29), VS P-Obj (+5,25) y VS P-Rel (+10,42), y a Qwen3.5-9B en VS P-Rel (+2,34) pese a tener menos de la mitad de parámetros.

## Requisitos de hardware

- VRAM estimada: en bf16/fp16, aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: A100 40/80 GB o H100 para servicio con vLLM y contexto de 32K; RTX 4090 (24 GB) viable para una instancia con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con cuantización y contexto reducido.
- Despliegue: vLLM (probado con vLLM 0.24.0, `--trust-remote-code`, `--limit-mm-per-prompt '{"image": 2}'`); también compatible con transformers 5.10.4. Requiere el cliente de dos turnos y el renderizador del repositorio GitHub.
- Entorno probado: Python 3.12, CUDA 13.0, PyTorch 2.11.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VS P-Rel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeRF-4B | 4.539 M | hasta 32K | 67,85 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | 57,43 | no disponible | Hugging Face |
| Qwen3.5-9B | ~9B | no disponible | 65,51 | no disponible | Hugging Face |
| SpatialReasoner | no disponible | no disponible | 45,61 | no disponible | no disponible |

Frente a su base Qwen3.5-4B, LeRF-4B mejora la toma de perspectiva de forma sustancial sin aumentar el tamaño. Frente a Qwen3.5-9B, con más del doble de parámetros, LeRF-4B es competitivo en Allo, Hypo y VS P-Rel, aunque queda por detrás en Ego y 3DSR Ori. La versión LeRF-9B del mismo equipo obtiene los mejores resultados open source en la mayoría de métricas.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- Depende de un cliente de dos turnos y del renderizador del repositorio; no funciona como un VLM estándar de un solo turno sin esa infraestructura.
- El modelo está especializado en toma de perspectiva y razonamiento espacial; su rendimiento en tareas generales de visión o lenguaje no se documenta y puede degradarse respecto al base.
- Riesgo de alucinación en la predicción de coordenadas y ejes del marco de referencia; el paper reporta métricas de estimación del marco pero no se incluyen aquí.
- El uso selectivo de la herramienta depende de que el prompt de sistema y el esquema de tool calling se mantengan exactamente como en el repositorio.
- En Ego queda por debajo de Qwen3.5-9B (72,35 frente a 80,20), por lo que no es la mejor opción para preguntas respondibles desde la vista de cámara.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de los datasets de entrenamiento.
- El repo ocupa 9,1 GB y tiene muy pocas descargas (27) y likes (1), lo que sugiere escasa validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamuelBang/LeRF-4B
- Página del proyecto: https://lerf-project.github.io/
- Paper: https://arxiv.org/abs/2609.36219
- Código: https://github.com/bangx7/LeRF
- Colección: https://huggingface.co/collections/SamuelBang/lerf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen en Hugging Face: https://huggingface.co/Qwen
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- verl: https://github.com/verl-project/verl
