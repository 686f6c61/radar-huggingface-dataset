# zenvex-hf/divprune-prompt-compactor

## Resumen

divprune-prompt-compactor es un repositorio de Hugging Face publicado por zenvex-hf que combina un método de compactación de prompts (reducción de tokens de entrada antes del prefill) con un adaptador LoRA calibrado mediante QLoRA en GPUs de 8 GB. El método aplica selección MaxMin diversity (farthest-point selection) en el espacio de embeddings para quedarse con un subconjunto diverso de tokens intermedios del prompt, protegiendo los tokens sink iniciales y los tokens finales de la consulta.

El objetivo es reducir el número de tokens procesados durante el prefill de modelos de lenguaje existentes (el quickstart usa Qwen/Qwen2.5-1.5B-Instruct) sin recurrir a promediado de parches 2D. El repositorio incluye scripts para calibrar el adaptador QLoRA (4-bit NF4, LoRA con r=8 y gradient checkpointing) en tarjetas gráficas de consumo como RTX 2060 o RTX 4060, evaluar el ahorro de tokens, el pico de VRAM y la recall en tareas de needle-in-a-haystack, y publicar los artefactos.

Su relevancia ahora es operativa: la compactación de prompts es una palanca directa para reducir coste y latencia de prefill en despliegues locales o en GPUs modestas, y este repo aporta telemetría explícita (input_tokens -> kept_tokens, saved_tokens, peak_vram_mb, needle recall) en lugar de métricas sintéticas de similitud coseno. El tamaño del repositorio es de 0.0 GB y no consta tráfico ni descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo base: adaptador LoRA (PEFT) y scripts de compactación de prompts por selección MaxMin diversity sobre el modelo base configurado (Qwen/Qwen2.5-1.5B-Instruct en los ejemplos) |
| Parametros totales | No disponible (los del adaptador LoRA no se detallan; r=8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | Calibración con QLoRA 4-bit NF4 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); librería PEFT |

## Arquitectura y entrenamiento

El componente principal no es una red neuronal nueva, sino un procedimiento de compactación de prompts aplicado antes del prefill. En lugar de promediar parches bidimensionales, selecciona un subconjunto diverso de tokens intermedios mediante MaxMin diversity (farthest-point selection) en el espacio de embeddings, con la restricción de preservar los tokens sink iniciales y los tokens finales de la consulta. El resultado es un prompt más corto con una ratio de retención configurable (el quickstart muestra --keep-ratio 0.6 y evaluaciones con ratios 1.0, 0.75, 0.5 y 0.35).

El entrenamiento que acompaña al repo es una calibración QLoRA: cuantización en 4 bits NF4 del modelo base, adaptadores LoRA con rango r=8 y gradient checkpointing para que el ajuste quepa en GPUs de 8 GB. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO. Tampoco se especifica la innovación algorítmica completa del selector de tokens más allá de la selección por diversidad y de la protección de tokens iniciales y finales.

## Capacidades

- Compactación de prompts en fase de prefill: reduce el número de tokens de entrada antes de la inferencia, con control de la ratio de retención.
- Selección diversa de tokens por MaxMin diversity en el espacio de embeddings, evitando el promediado de parches 2D.
- Protección de tokens sink iniciales y de tokens de consulta finales.
- Calibración de adaptadores LoRA sobre prompts compactados con QLoRA (4-bit NF4, r=8, gradient checkpointing).
- Telemetría de ahorro: input_tokens -> kept_tokens, saved_tokens, peak_vram_mb y needle recall.
- Evaluación automática de la recall en tareas de needle-in-a-haystack para varios ratios de compactación.
- Publicación de repositorio y artefactos en Hugging Face mediante script (hf_publish.py).
- No consta soporte de tool calling, agentes, visión ni audio en la información disponible. Las capacidades generativas dependen del modelo base sobre el que se aplique el método.

## Casos de uso

- Reducción de coste de prefill en inferencia local: aplicar la compactación a prompts largos (por ejemplo, documentos de referencia) antes de pasarlos a modelos de 1.5B como Qwen2.5-1.5B-Instruct, cortando tokens intermedios irrelevantes con --keep-ratio ajustable.
- Despliegue en GPUS de 8 GB: calibrar el adaptador QLoRA en una RTX 2060 o RTX 4060 y usar prompts compactados para que el pico de VRAM (peak_vram_mb) y la longitud de entrada queden dentro del presupuesto de memoria.
- Sistemas RAG con contexto recuperado: compactar los fragmentos recuperados largos antes de pasarlos al generador, midiendo la needle recall para comprobar que la información relevante sobrevive a la compactación.
- Análisis de documentos largos en entornos sin GPU de gama alta: reducir la ventana efectiva de prefill en tareas de resumen o问答 sobre textos extensos, validando antes la recall con eval_compaction.py.
- Evaluación experimental de métodos de compresión: usar los ratios 1.0, 0.75, 0.5 y 0.35 del script de evaluación para comparar trade-off entre ahorro de tokens y recall, con las métricas saved_tokens y needle recall como criterios.
- Investigación sobre eficiencia de inferencia: servir como base reproducible para probar el efecto de la selección por diversidad (MaxMin) frente a técnicas de promediado de parches en el mismo modelo base y las mismas condiciones de GPU.
- Integración en pipelines de generación con prompts de sistema extensos: proteger los tokens iniciales del sistema y los de la consulta final mientras se descartan tokens intermedios redundantes, siempre que se valide la recall de la tarea concreta antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas internas del script de evaluación (input_tokens -> kept_tokens, saved_tokens, peak_vram_mb y needle recall) para ratios 1.0, 0.75, 0.5 y 0.35, pero no proporciona valores numéricos.

## Requisitos de hardware

- VRAM: la calibración está diseñada para GPUs de 8 GB, usando cuantización 4-bit NF4, LoRA con r=8 y gradient checkpointing.
- GPUs recomendadas para calibración: RTX 2060 o RTX 4060 (mencionadas expresamente en la model card).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB como las citadas; no se especifican requisitos para GPU de gama alta (A100, H100, RTX 4090).
- Despliegue: el repositorio es PEFT (adaptadores LoRA) más scripts de Python (train_qlora_divprune.py, eval_compaction.py, hf_publish.py); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La compactación reduce el número de tokens de prefill, pero no se aportan cifras de latencia o tokens por segundo.
- Tamaño del repo: 0.0 GB; la model card advierte de que hay que asegurar que artifacts/divprune-lora-1.5b/adapter_model.safetensors esté presente antes de subir si se quieren distribuir los pesos junto con el código.

## Comparativa con modelos similares

| Aspecto | divprune-prompt-compactor | Compactación por promediado de parches 2D | Recorte de texto por reglas o recuperación (selectivo) |
|---|---|---|---|
| Tipo | Adaptador LoRA y scripts de compactación de prompts | Técnica de compactación de tokens por promediado | Método heurístico o de recuperación |
| Selección de tokens | MaxMin diversity en espacio de embeddings, protegiendo tokens sink y de consulta finales | Promediado de parches 2D | Reglas o recuperación previa |
| Calibración | QLoRA 4-bit NF4, r=8, gradient checkpointing | No disponible | No disponible |
| Hardware objetivo | GPUs de 8 GB (RTX 2060, RTX 4060) | No disponible | No disponible |
| Telemetría | input -> kept_tokens, saved_tokens, peak_vram_mb, needle recall | No disponible | No disponible |
| Licencia | Apache-2.0 | No disponible | No disponible |
| Disponibilidad | Hugging Face (zenvex-hf/divprune-prompt-compactor; 0 descargas) | No disponible | No disponible |

No se han identificado en la información disponible modelos o repositorios comparables concretos adicionales. La comparación se plantea frente a alternativas metodológicas generales, no frente a modelos con parámetros y benchmarks verificables.

## Limitaciones y advertencias

- Compactación agresiva (ratio <= 0.35) puede eliminar información exacta (needles) o restricciones de varios saltos; la propia model card recomienda verificar la recall de la tarea antes de habilitarla en producción.
- No se han publicado benchmarks ni valores concretos de needle recall, ahorro de tokens ni pico de VRAM; sin esos datos no se puede cuantificar el trade-off real.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: aplica el del modelo base (Qwen2.5-1.5B-Instruct en los ejemplos); la compactación puede agravarlo si se eliminan tokens relevantes.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible; depende del modelo base.
- Restricciones de licencia: Apache-2.0 para el repositorio; las condiciones del modelo base dependen de su propia licencia.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB; asegurar la presencia de artifacts/divprune-lora-1.5b/adapter_model.safetensors antes de usar o distribuir los pesos.
- No hay documentación de despliegue en motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).
- Al ser un adaptador LoRA, cualquier uso en producción requiere validar compatibilidad con el modelo base elegido y con el formato de prompts de ese modelo.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/divprune-prompt-compactor
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
