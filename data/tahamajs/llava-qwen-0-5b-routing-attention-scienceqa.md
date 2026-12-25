# tahamajs/llava-qwen-0.5b-routing-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-routing-attention-scienceqa` es un checkpoint multimodal derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugía de atención ("attention surgery") que sustituye el mecanismo de atención cuadrático de 18 de las 24 capas del decodificador Qwen2 por un operador disperso denominado RoutingAttention (familia `sparse`). El modelo mantiene congelados el vision tower SigLIP (27 capas), el proyector MLP de 2 capas y 6 capas de atención cuadrática que actúan como anclas `[3, 7, 11, 15, 19, 23]`.

Lo desarrolla `tahamajs` dentro del proyecto NeuralOps y se ha afinado sobre el subconjunto con imagen del dataset ScienceQA (validación). Su interés principal no es el rendimiento, sino servir como artefacto experimental reproducible de compresión: los pesos serializados ocupan 53,12 MB frente a los 1,66 GB del modelo base en FP16, una reducción del 96,9 %, con 285 pasos de optimización y 120,1 s de entrenamiento en una RTX 3090.

El resultado es un modelo de investigación con precisión del 31,25 % en ScienceQA (frente al 63,75 % del profesor de referencia) y perplejidad de 3,24 tras destilación de conocimiento, apto para estudiar mecanismos de atención dispersa y no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: vision tower SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con RoutingAttention dispersa en 18/24 capas (`hybrid_3_1`) |
| Parametros totales | 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`); no disponible el desglose exacto tras la cirugía |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos almacenados en FP16 (`attention_only_fp16`); no se documentan cuantizaciones adicionales |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE) |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, 53,12 MB, 336 tensores) + `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

El modelo parte de LLaVA-Interleave con Qwen2 de 0,5B como decodificador. La cirugía sustituye la autoatención cuadrática de 18 capas del decodificador por RoutingAttention, un operador disperso basado en clustering por contenido. Se conservan congelados el vision tower SigLIP (27 capas), el proyector multimodal, las MLP y los embeddings del decodificador, así como 6 capas de atención cuadrática en las posiciones `[3, 7, 11, 15, 19, 23]`, que quedan excluidas del guardado del artefacto. Los únicos tensores entrenados y serializados son las atenciones modificadas (`language_model.model.layers.{i}.self_attn`) y los layernorms del decodificador.

El entrenamiento se dividió en dos etapas de destilación de conocimiento (129 + 156 pasos, 285 en total) sobre ScienceQA, ejecutadas en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 14.613 MB de VRAM y una duración total de 120,1 s. La destilación redujo la perplejidad de 13,20 (pre-KD) a 3,24 sin modificar la precisión final (31,25 % antes y después). El artefacto completo pesa 68,31 MB frente a los 1,66 GB del base en FP16, un factor de compresión de 32,03x.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`, tarea `visual-question-answering`).
- Respuesta a preguntas visuales de tipo STEM sobre ScienceQA, con formato de respuesta por letra de opción segun el ejemplo de la model card.
- Razonamiento visual de un solo turno con plantilla de chat incluida (`chat_template.json`).
- Atención dispersa por clustering de contenido en 18 de las 24 capas del decodificador, con 6 capas cuadráticas de anclaje.
- No se documentan tool calling, function calling, modo agente, visión en vídeo, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación sobre atención dispersa: el checkpoint permite medir el efecto de sustituir atención cuadrática por RoutingAttention en un VLM pequeño, comparando directamente con el base y con las 6 capas ancla conservadas.
- Reproducción de experimentos de destilación de conocimiento: los ficheros `training_metrics.json` y `surgical_manifest.json` registran hiperparámetros, topología y métricas para replicar el pipeline en una única RTX 3090.
- Auditoría de compresión de modelos: útil para estudiar cómo un artefacto de 53,12 MB (336 tensores FP16) puede reconstruir parcialmente un VLM de 1,66 GB sin guardar vision tower, proyector ni embeddings.
- Evaluación comparativa de operadores: banco de pruebas para comparar RoutingAttention con otras implementaciones de la familia `sparse` del registro de NeuralOps sobre el mismo subconjunto de ScienceQA.
- Docencia y prototipado de VLMs: modelo de 0,5B que cabe en GPU de consumo y permite demostrar el flujo imagen-pregunta-respuesta con la API `load_surgeried_model` de NeuralOps.
- Validación de integración de librerías: sirve para verificar que el pipeline `neuralops.hub` carga correctamente pesos quirúrgicos, manifiestos y preprocesadores antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente), sobre ScienceQA, subconjunto con imagen, split de validación:

| Metrica | Profesor (base) | Pre-KD | Post-KD (final) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 31,25 | 31,25 | +0,00 |
| Perplexity | 2,45 | 13,20 | 3,24 | -9,96 |

Telemetría de entrenamiento: 285 pasos, 120,1 s, pico de VRAM 14.613 MB en RTX 3090 (24 GB).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 14.613 MB en una RTX 3090 con el pipeline completo. Los pesos quirúrgicos son 53,12 MB en FP16, pero la carga requiere reconstruir el modelo base (1,66 GB en FP16).
- GPU recomendadas: cualquier GPU con al menos 16-24 GB para reproducir el flujo de entrenamiento documentado (RTX 3090, RTX 4090, A100, H100). Para inferencia del modelo ensamblado se espera un requisito menor, no cuantificado por el autor.
- GPU de consumo: cabe en RTX 3090 y previsiblemente en GPUs de 24 GB o menos una vez ensamblado, dado el tamaño del base (0,5B); no hay mediciones publicadas.
- Opciones de despliegue: librería `neuralops` mediante `load_surgeried_model`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-routing-attention-scienceqa` | 0,5B base; artefacto quirúrgico de 53,12 MB | No disponible | ScienceQA validación: 31,25 % accuracy, PPL 3,24 | MIT | Hugging Face (44 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | 0,5B | No disponible en la información | ScienceQA validación: 63,75 % accuracy, PPL 2,45 (según el autor) | Mit-no-documentada-licencia específica en esta ficha | Hugging Face |
| Otros modelos de la familia Attention Surgery Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT | Repositorio NeuralOps |

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 31,25 % frente a 63,75 % en ScienceQA, con un delta de 0,00 puntos tras la destilación; la mejora se limita a la perplejidad.
- Las métricas del model-index tienen `verified: false`, es decir, no han sido verificadas de forma independiente.
- El checkpoint contiene únicamente los pesos modificados (atenciones y layernorms del decodificador): no es autocontenido y requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el modelo completo.
- Solo inglés; no hay soporte multilingüe documentado.
- Diseñado para investigación en atención dispersa y destilación, no para producción; no se documentan salvaguardas, alineamiento ni evaluaciones de sesgos.
- Riesgo de alucinación y de respuestas incorrectas elevado por el bajo rendimiento en la tarea objetivo.
- Sin datos sobre longitud de contexto efectiva con RoutingAttention, lo que impide garantizar comportamiento con entradas largas.
- La licencia MIT cubre el repositorio NeuralOps; conviene revisar las condiciones del modelo base LLaVA-Interleave-Qwen-0.5B antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-routing-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de RoutingAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/routing_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
