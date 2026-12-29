# Xylolabs/ETA0-preview-27B-1204-MLX-4bit

## Resumen

ETA0-preview-27B-1204-MLX-4bit es una cuantización MLX de 4 bits, publicada por Xylolabs, del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204 (Apache-2.0). El modelo base deriva de Qwen3.8-27B y se entrenó durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en formato XML, partiendo del checkpoint step6000 de ETA0-preview-27B. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto y genera texto, con capacidad de invocar herramientas.

La relevancia de esta versión radica en que comprime los pesos BF16 (18 shards safetensors) a un solo repositorio de 17,382 GB, manteniendo los 333 tensores de visión `qwen3_5_vision` de 27 capas en BF16 sin pérdida, lo que preserva la fidelidad multimodal. La cuantización es OBS/GPTQ con soporte de la librería `mlx` (mlx-lm 0.32.2), y está pensada para ejecución en hardware Apple silicon con MLX, aunque el autor indica que la variante de 3 bits se ha ejecutado con el build CUDA 0.33.0 de MLX sobre una NVIDIA H200.

Con un contexto configurado de 262.144 tokens y una ficha que reporta métricas de divergencia KL frente a la referencia BF16 (KL 0,016096 en WikiText-2 y 0,027406 en held-out, con una tasa de acuerdo top-1 del 94,54 % y 93,90 % respectivamente), el modelo está orientado a despliegues donde el ahorro de memoria y la compatibilidad con MLX pesan más que la fidelidad absoluta. El repositorio acumula 246 descargas y fue actualizado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de visión `qwen3_5_vision` (333 tensores en 27 capas); configuración `Qwen3_5ForConditionalGeneration` de Transformers 5.12.1 |
| Parametros totales | 27B segun la nomenclatura del ID; recuento de parametros de la cuantizacion sin verificar (no disponible) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado; el propio autor advierte que no equivale a evaluacion de comportamiento en todas las longitudes) |
| Tipos de cuantizacion | 4-bit (OBS/GPTQ, MLX); torre de visión en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx; repo de 17,382 GB) |

## Arquitectura y entrenamiento

El modelo base es un sistema conditional generation multimodal con componente de visión `qwen3_5_vision` de 27 capas y 333 tensores, que en esta cuantizacion se conserva íntegramente en BF16 para no degradar la percepción visual. El flujo de entrenamiento del modelo base parte de Qwen3.8-27B, pasa por ETA0-preview-27B (checkpoint step6000) y continúa durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en formato XML, produciendo el checkpoint `hf-step-0001575`. No se declara el número de tokens de preentrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

La cuantización de esta ficha aplica un esquema OBS/GPTQ a 4 bits sobre los pesos del export BF16 en 18 shards safetensors, usando la herramienta Tensix de Xylolabs y MLX como librería de ejecución. El README indica que el modelo "piensa antes de responder" y recomienda no omitir `--max-tokens` en mlx-lm, porque por defecto la generación se detiene a los 100 tokens; el ejemplo de slowstart lanza una petición con hasta 2048 tokens generados.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat y processor propios; debe usarse el chat template suministrado.
- Razonamiento con modo de pensamiento previo a la respuesta, según la nota de la model card sobre el límite de 100 tokens de mlx-lm sin `--max-tokens`.
- Entrada multimodal image-text-to-text: procesa imágenes junto a texto.
- Tool calling en formato XML, verificado en la fila de 4 bits ("XML tool-call OK").
- Capacidades de agentes en pipelines de mlx-lm, con instrucciones de inicio rápido que pueden pasarse a un agente de programación.
- Contexto nominal de hasta 262.144 tokens, sujeto al runtime y a la memoria disponible.
- Capacidades multilingües: no disponible (no se enumeran idiomas en la ficha).

## Casos de uso

- Agentes de llamada a herramientas en local: el modelo se entrenó 1.575 pasos adicionales con datos de tool calling XML y la cuantizacion de 4 bits conserva "XML tool-call OK", por lo que es adecuado para orquestar function calling en un entorno MLX sin dependencias de nube.
- Automatización de tareas de oficina sobre documentos escaneados: al combinar entrada de imagen y texto con 262.144 tokens de contexto configurado, permite procesar documentos extensos en una sola sesión en un Mac con memoria unificada.
- Asistente de programación con MLX: el arranque rápido está pensado para lanzar el modelo desde un agente de programación vía `mlx_lm.generate`, útil en flujos de edición de código con tool calling.
- Atención al cliente automatizada multi-turno: la ventana de contexto configurada de 262.144 tokens permite mantener conversaciones largas con historial extenso, siempre que el despliegue MLX tenga memoria suficiente.
- Extracción estructurada de información desde capturas y formularios: el pipeline image-text-to-text y el tool calling XML permiten devolver campos estructurados a partir de entradas visuales.
- Evaluación y experimentación en investigación: el repositorio incluye métricas de KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, Chat, Held-out), lo que facilita comparar presupuestos de cuantizacion (4, 6, 8 bits y 3 bits) en un mismo banco.
- Despliegue con presupuesto de memoria ajustado: la versión de 4 bits ocupa 17,382 GB frente a 29,704 GB de la de 8 bits, adecuada cuando se necesita un equilibrio entre tamaño y fidelidad.

## Benchmarks y rendimiento

Datos publicados en la model card frente a la referencia BF16 (no se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54 % | 0,216285 | 91,34 % | 0,027406 | 93,90 % |
| Xylolabs MLX 3-bit | 14,573 GB | 0,060999 | 89,34 % | 0,409673 | 85,56 % | 0,093208 | 88,63 % |
| Xylolabs MLX 6-bit | 23,419 GB | 0,001779 | 97,98 % | 0,057379 | 96,24 % | 0,002524 | 98,19 % |
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47 % | 0,033274 | 97,48 % | 0,000532 | 98,68 % |

Notas del autor: la fila de 3 bits está indicada por debajo de 4,5 bits por peso y recomendada para uso con memoria limitada. El modelo base advierte que se trata de un release de entrenamiento continuado y que no deben atribuírsele las puntuaciones del checkpoint original step6000 sin una evaluación propia.

## Requisitos de hardware

- VRAM/memoria para inferencia: el repo de pesos de 4 bits ocupa 17,382 GB, por lo que se requiere al menos esa cifra de memoria unificada o dedicada, más margen para KV cache y el estado de ejecución.
- Librería de referencia: `mlx-lm` 0.32.2 (según el quickstart); el autor indica que la variante de 3 bits ha funcionado con el build CUDA 0.33.0 de MLX sobre una NVIDIA H200.
- GPU recomendadas: no disponible (la ficha no publica una lista de GPU validadas; el caso documentado de MLX CUDA es H200).
- Consumo en GPU de consumo: no disponible; no se confirma soporte en RTX 4090 ni en tarjetas consumer por parte del autor.
- Opciones de despliegue: MLX / mlx-lm (documentado). Otras alternativas (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este repo y no se confirma su compatibilidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Xylolabs ETA0-preview-27B-1204 MLX 4-bit (esta ficha) | 17,382 GB | 262.144 tokens | Apache-2.0 | 4-bit OBS/GPTQ, visión BF16, top-1 WikiText-2 94,54 % |
| Xylolabs ETA0-preview-27B-1204 MLX 3-bit | 14,573 GB | 262.144 tokens | Apache-2.0 | Menos de 4,5 bits por peso; top-1 89,34 % |
| Xylolabs ETA0-preview-27B-1204 MLX 6-bit | 23,419 GB | 262.144 tokens | Apache-2.0 | top-1 97,98 % |
| Xylolabs ETA0-preview-27B-1204 MLX 8-bit | 29,704 GB | 262.144 tokens | Apache-2.0 | top-1 98,47 % |
| OpenMOSS-Team/ETA0-preview-27B-1204 (BF16) | no disponible (export en 18 shards) | 262.144 tokens | Apache-2.0 | Modelo de referencia sin cuantizar |
| OpenMOSS-Team/ETA0-preview-27B (step6000) | no disponible | no disponible | Apache-2.0 | Checkpoint previo al entrenamiento continuado con tool calling XML |

No se dispone de comparativas con modelos de otro proveedor en la información proporcionada; la comparación disponible es interna a la familia de cuantizaciones de Xylolabs del mismo modelo base.

## Limitaciones y advertencias

- Es un release de entrenamiento continuado: las puntuaciones del step6000 original no deben atribuirse a este checkpoint sin evaluación separada, según el propio autor del modelo base.
- El límite de contexto de 262.144 tokens es una configuración y no una evaluación de comportamiento en todas las longitudes; la capacidad real de servicio depende del runtime, la memoria y los ajustes de despliegue.
- La cuantizacion a 4 bits introduce divergencia medible frente a BF16 (KL de 0,016096 en WikiText-2 y 0,216285 en Chat), con un top-1 mínimo del 91,34 % en Chat; no es fiel al modelo original.
- La torre de visión se conserva en BF16; si se combinan cuantizaciones o se modifica el repositorio, puede perderse esa garantía.
- La ficha no enumera idiomas soportados ni sesgos conocidos; el riesgo de alucinación no está cuantificado.
- La licencia Apache-2.0 permite uso comercial, con la obligación de incluir el aviso y la licencia del modelo base; la versión cuantizada hereda los términos.
- El soporte de despliegue está documentado únicamente para MLX / mlx-lm; la compatibilidad con otros runtimes no está verificada.
- Sin `--max-tokens` en mlx-lm, la generación se trunca a 100 tokens, lo que puede cortar el bloque de pensamiento antes de la respuesta final.
- No se ha verificado el recuento real de parámetros de esta cuantizacion, ni el consumo de VRAM fuera de las cifras de tamaño de fichero.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Herramienta de cuantización Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit/blob/main/BENCHMARKS.md
