# nvidia/Qwen3.8-27B-SoloSpec

## Resumen

Qwen3.8-27B-SoloSpec es un adaptador LoRA (junto con una cabeza de puntuación de árbol denominada LiteTree) publicado por NVIDIA para convertir el modelo objetivo Qwen3.8-27B-NVFP4 en su propio borrador de decodificación especulativa. En una primera pasada, el adaptador predice un bloque de tokens enmascarados en paralelo con atención bidireccional; en una segunda pasada, el adaptador se desactiva y el modelo base verifica las propuestas de izquierda a derecha con atención causal, conservando el prefijo aceptado y preservando la distribución de salida del modelo original.

El adaptador aplica LoRA de rango 128 a las proyecciones de salida de las 16 capas de atención y las 48 capas Gated DeltaNet del modelo base, y la cabeza LiteTree puntúa las continuaciones candidatas usando los embeddings de tokens del modelo objetivo y los estados ocultos del borrador. El objetivo y el borrador comparten los pesos base y la caché de prefijo, lo que reduce la sobrecarga de memoria frente a esquemas de decodificación especulativa con un modelo borrador independiente.

El paquete tiene relevancia práctica para despliegues de inferencia en lotes pequeños: según la model card, sobre 71 prompts de código con batch size 1 generó 9,41 tokens completados por ronda del verificador en una RTX PRO 6000 Blackwell Max-Q, promediando dos semillas. El repositorio ocupa 1,9 GB e incluye el adaptador, la cabeza LiteTree y un manifiesto con hashes y revisión del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con LoRA sobre proyecciones de salida de atención y Gated DeltaNet; cabeza LiteTree para puntuar borradores |
| Parametros totales | 92.274.688 (adaptador de borrador) + 8.279.929 (cabeza LiteTree) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base objetivo es NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement License (licencia adicional Apache 2.0 para Qwen3.8-27B) |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `litetree/head.safetensors`) |

## Arquitectura y entrenamiento

El modelo objetivo Qwen3.8-27B combina 16 capas de atención con 48 capas Gated DeltaNet. El adaptador SoloSpec aplica LoRA de rango 128 a las proyecciones de salida de ambas familias de capas durante la fase de borrador. La cabeza LiteTree, con 8.279.929 parámetros, puntúa las continuaciones candidatas combinando los embeddings de tokens del modelo objetivo con los estados ocultos del borrador, y el vocabulario corresponde al del objetivo (248.320 tokens).

El mecanismo de decodificación es de dos pasadas: la primera usa atención bidireccional con el adaptador activo para proponer varios tokens enmascarados en paralelo; la segunda desactiva el adaptador y verifica las propuestas de izquierda a derecha con atención causal, aceptando el prefijo válido y aportando el siguiente token. Según la model card, el proceso preserva la distribución de salida del modelo base. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto asistida por decodificación especulativa sobre el modelo base Qwen3.8-27B.
- Borrador paralelo de bloques de tokens mediante atención bidireccional con LoRA activo.
- Verificación causal de propuestas con el modelo objetivo congelado (NVFP4).
- Puntuación de continuaciones candidatas mediante la cabeza LiteTree.
- Reutilización de pesos base y caché de prefijo entre borrador y verificador.
- Soporte de muestreo en SGLang con los parámetros `temperature` y `top_p`; para peticiones muestreadas se indica `min_p=0` y `top_k` entre 1 y 64, o `top_k=-1` para el vocabulario completo.
- Capacidades heredadas del modelo base (razonamiento, código y flujos de contexto largo), según la model card del objetivo.

## Casos de uso

- Servicio de generación de código en producción con lotes pequeños: el adaptador acelera la decodificación de Qwen3.8-27B-NVFP4 manteniendo la distribución del modelo base, lo que resulta adecuado para endpoints con batch size 1 donde la latencia por token es crítica.
- Asistentes de programación interactivos: la generación de 9,41 tokens completados por ronda del verificador en prompts de código reduce el número de pasos de decodificación frente a la generación autoregresiva clásica.
- Despliegue en GPU de gama profesional: al compartir pesos y caché de prefijo con el objetivo, el esquema evita cargar un segundo modelo borrador completo, lo que encaja en entornos con VRAM limitada como una RTX PRO 6000 Blackwell Max-Q.
- Integración en servidores SGLang: el soporte documentado de `temperature`, `top_p`, `min_p` y `top_k` permite incorporar el adaptador a pilas de servicio existentes sin cambiar la interfaz de muestreo.
- Evaluación y benchmarking de decodificación especulativa: el paquete incluye manifiesto con hashes y revisión del modelo base, útil para reproducir experimentos sobre SPEED-Bench.
- Flujos de razonamiento y contexto largo: al heredar las capacidades del modelo base, puede emplearse en tareas de razonamiento y análisis de documentos extensos con la ventaja de latencia del esquema SoloSpec.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tokens completados por ronda del verificador | 9,41 | 71 prompts de código, batch size 1, RTX PRO 6000 Blackwell Max-Q, promedio de dos semillas |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador y la cabeza suman aproximadamente 100,5 millones de parámetros (repositorio de 1,9 GB), a los que se añade el modelo base Qwen3.8-27B-NVFP4.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q, la única citada en la model card para las mediciones de rendimiento.
- Cabe en GPU de consumo: no disponible; no se documenta compatibilidad con GPUs consumer.
- Opciones de despliegue: SGLang (soporte documentado de parámetros de muestreo); el resto de motores no se menciona en la información disponible.
- Latencia y throughput estimados: no disponible; el único dato de rendimiento es el de 9,41 tokens completados por ronda del verificador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SoloSpec | Adaptador LoRA + cabeza LiteTree para decodificación especulativa | 92,3 M + 8,3 M | no disponible | NVIDIA Open Model Agreement | Hugging Face (nvidia) |
| Qwen3.8-27B-NVFP4 | Modelo base objetivo en NVFP4 | no disponible | no disponible | Apache 2.0 (según la model card) | Hugging Face (nvidia) |
| Qwen3.8-27B | Modelo base original | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |

No se dispone en la información proporcionada de otros adaptadores de decodificación especulativa comparables con datos de rendimiento.

## Limitaciones y advertencias

- El adaptador está diseñado específicamente para el modelo base nvidia/Qwen3.8-27B-NVFP4; no se documenta compatibilidad con otras variantes o cuantizaciones de Qwen3.8-27B.
- La model card indica que el esquema está orientado a lotes pequeños; no se documenta su comportamiento en batch size alto.
- El modelo base Qwen3.8-27B es de un tercero (Qwen) y no está desarrollado por NVIDIA; sus limitaciones y sesgos se heredan.
- Riesgo de alucinación: no se documenta de forma específica para el adaptador; aplican las limitaciones del modelo base.
- Idiomas soportados: no disponible en la información proporcionada.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: el uso se rige por la NVIDIA Open Model Agreement, con Apache 2.0 adicional para Qwen3.8-27B; conviene revisar los términos antes de uso comercial.
- Para peticiones muestreadas en SGLang se recomienda `min_p=0` y `top_k` entre 1 y 64 (o `top_k=-1` para el vocabulario completo); no se documentan otras configuraciones de muestreo.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Qwen3.8-27B-SoloSpec
- Modelo base NVFP4: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper SoloSpec (PDF): https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- Repositorio GitHub: https://github.com/NVlabs/SoloSpec
- Página del proyecto: https://nvlabs.github.io/SoloSpec/
- Colección de modelos SoloSpec: https://huggingface.co/collections/nvidia/solospec
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Dataset SPEED-Bench: https://huggingface.co/datasets/nvidia/SPEED-Bench
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Licencia Apache 2.0 de Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
