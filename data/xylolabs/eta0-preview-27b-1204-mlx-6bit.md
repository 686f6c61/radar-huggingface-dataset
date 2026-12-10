# Xylolabs/ETA0-preview-27B-1204-MLX-6bit

## Resumen

ETA0-preview-27B-1204-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base parte de Qwen3.8-27B y ha pasado por un entrenamiento de continuación de 1.575 pasos adicionales sobre datos de entrenamiento de tool calling en XML, partiendo del checkpoint step6000 de ETA0-preview-27B. La arquitectura declarada es Qwen3_5ForConditionalGeneration con un límite de contexto configurado de 262.144 tokens y una torre de visión de 27 capas.

El interés de esta variante concreta reside en el método de cuantización: Xylolabs aplica Full-Hessian OBS con refit de escalas y sesgos mediante Gauss-Seidel, y preserva las 333 tensores de la torre de visión `qwen3_5_vision` en BF16 sin pérdida. Según la model card, el resultado mantiene una divergencia KL de 0,001779 en WikiText-2 y un 97,98% de acuerdo top-1 respecto a la referencia BF16 en GPU, con un tamaño de 23,419 GB.

La relevancia práctica es doble: permite ejecutar un modelo de 27.356 millones de parámetros con capacidades de imagen-texto en equipos con memoria unificada de Apple, y ofrece una alternativa cuantizada que conserva la precisión de la torre visual, algo que no siempre ocurre en cuantizaciones agresivas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite configurado) |
| Tipos de cuantizacion | 6 bits (esta variante); existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 23,4 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo vision-language construido sobre Qwen3_5ForConditionalGeneration, con una torre de visión de 27 capas identificada como `qwen3_5_vision` que suma 333 tensores. El export original en BF16 se distribuye en 18 shards de safetensors junto con configuración, tokenizer, processor y chat template, y registra la versión de Transformers 5.12.1. El límite de contexto configurado es de 262.144 tokens, aunque la propia model card advierte que ese límite no constituye una evaluación del comportamiento en todas las longitudes y que la capacidad real depende del runtime y de la memoria disponible.

El entrenamiento del modelo base consistió en una continuación de 1.575 pasos sobre el checkpoint step6000 de ETA0-preview-27B, utilizando datos de tool calling en formato XML. El checkpoint liberado es `hf-step-0001575`. La model card subraya que se trata de una release de entrenamiento continuado y que las puntuaciones del modelo step6000 original no deben atribuirse a este checkpoint sin una evaluación separada. La cuantización de Xylolabs aplica Full-Hessian OBS con refit de escalas y sesgos por bloques (Gauss-Seidel) y mantiene la torre de visión en BF16 íntegra, sin cuantizar.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Tool calling y function calling, con entrenamiento específico sobre datos XML y verificación de tool-call en formato XML según la model card.
- Razonamiento multi-paso y uso como agente, derivado del entrenamiento de continuación en tool calling.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.
- Procesamiento de contexto largo hasta 262.144 tokens configurados, sujeto a limitaciones de memoria del runtime.

## Casos de uso

- Asistente multimodal en local para macOS: el modelo puede recibir capturas de pantalla o imágenes junto a texto y responder en un equipo Apple Silicon con memoria unificada suficiente, gracias a la torre de visión preservada en BF16 y al formato MLX.
- Automatización de agentes con tool calling: el entrenamiento adicional sobre datos XML permite integrar el modelo en flujos donde deba emitir llamadas a herramientas estructuradas, con verificación de tool-call XML reportada como correcta en la model card.
- Análisis de documentos con imágenes: extracción y razonamiento sobre capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales, aprovechando el contexto de 262.144 tokens para documentos extensos.
- Prototipado de asistentes conversacionales de contexto largo: la ventana configurada permite mantener conversaciones o expedientes largos, siempre que el despliegue en MLX disponga de memoria suficiente.
- Evaluación de cuantizaciones en investigación: la model card publica métricas de KL y acuerdo top-1 frente a la referencia BF16, lo que permite usar esta variante como objeto de estudio reproducible en experimentos de compresión.
- Despliegue en estaciones de trabajo Apple para demos internas: al requerir `mlx-lm` 0.32.2 o superior, encaja en entornos de desarrollo macOS sin GPU dedicada, con un peso de 23,4 GB que condiciona el hardware.
- Fine-tuning o experimentación sobre el modelo base: la licencia Apache 2.0 y la disponibilidad del export BF16 original permiten derivar variantes, usando esta cuantización como referencia de precisión.

## Benchmarks y rendimiento

La model card de la variante 6 bits publica métricas de fidelidad frente a la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | MLX 6-bit | MLX 8-bit | MLX 4-bit | MLX 3-bit |
|---|---:|---:|---:|---:|
| Tamano | 23,419 GB | 29,704 GB | 17,382 GB | 14,573 GB |
| WikiText-2 KL | 0,001779 | 0,000521 | 0,016096 | 0,060999 |
| WikiText-2 top-1 | 97,98% | 98,47% | 94,54% | 89,34% |
| Chat KL | 0,057379 | 0,033274 | 0,216285 | 0,409673 |
| Chat top-1 | 96,24% | 97,48% | 91,34% | 85,56% |
| Held-out KL | 0,002524 | 0,000532 | 0,027406 | 0,093208 |
| Held-out top-1 | 98,19% | 98,68% | 93,90% | 88,63% |
| Answer check | 33/33, 6/7 | 33/33, 6/7 | 32/33, 7/7 | 32/33, 7/7 |
| Notas | XML tool-call OK | - | - | por debajo de 4,5 bits por peso |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 23,4 GB solo para los pesos en 6 bits; hay que sumar overhead de contexto KV y del runtime MLX, por lo que en la práctica se recomienda bastante más memoria que el tamaño del repositorio.
- Hardware objetivo: Apple Silicon con `mlx-lm` 0.32.2 o superior; no se indica soporte para GPU NVIDIA en esta variante.
- GPU consumer: no aplica directamente, al ser un formato MLX para memoria unificada de Apple; encaja en equipos con 32 GB o más de memoria unificada, aunque el margen para contexto largo será limitado.
- Opciones de despliegue: `mlx-lm` como runtime principal; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-preview-27B-1204-MLX-6bit | 27,36 B | 262.144 | 6 bits MLX | apache-2.0 | Hugging Face, MLX |
| Xylolabs/ETA0-preview-27B-1204-MLX-4bit | 27,36 B (base) | 262.144 | 4 bits MLX | apache-2.0 | Hugging Face, MLX |
| Xylolabs/ETA0-preview-27B-1204-MLX-8bit | 27,36 B (base) | 262.144 | 8 bits MLX | apache-2.0 | Hugging Face, MLX |
| OpenMOSS-Team/ETA0-preview-27B-1204 | 27,36 B | 262.144 | BF16 | apache-2.0 | Hugging Face |

La comparación con modelos de otros autores no está disponible en la información proporcionada. Dentro de la familia, la variante 6 bits ofrece un equilibrio entre tamaño (23,4 GB) y fidelidad (KL 0,001779 en WikiText-2), mientras que la 8 bits mejora ligeramente la precisión a costa de 6,3 GB adicionales y la 4 bits reduce el tamaño a 17,4 GB con un aumento notable de la divergencia en chat (KL 0,216285).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de 27 B, es esperable, pero no hay datos publicados.
- La model card advierte explícitamente de que las evaluaciones del checkpoint step6000 original no deben atribuirse a este checkpoint sin una evaluación separada.
- El límite de contexto de 262.144 tokens es una configuración, no una garantía de comportamiento correcto en todas las longitudes; la capacidad real depende del runtime y de la memoria.
- Idiomas soportados no especificados, lo que impide garantizar calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones heredadas del modelo base y del linaje Qwen3.8-27B.
- Dependencia de `mlx-lm` 0.32.2 o superior y de hardware Apple Silicon; no hay soporte declarado para otros runtimes ni GPUs.
- No se han publicado resultados de benchmarks de tareas estándar, solo métricas de fidelidad de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo de la familia: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
