# openmuse/sample_r2006_llama3.2-3B

## Resumen

`openmuse/sample_r2006_llama3.2-3B` es un ajuste fino completo (full fine-tuning) del modelo `meta-llama/Llama-3.2-3B` de Meta, publicado por el usuario openmuse en Hugging Face. Se trata de un modelo de generación de texto de 3.606.752.256 parámetros (3,6 mil millones) entrenado con la librería LLaMA-Factory sobre un dataset interno denominado `sample_r2006`. La model card identifica el experimento como "Llama-3.2-3B-RegMix-MT-r2006-seed42", lo que sugiere una mezcla de datos de registro y multilingües (MT) con semilla 42.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con una ventana de contexto nativa de 128.000 tokens (según la especificación del modelo base de Meta). El ajuste se realizó durante 250 pasos con una tasa de aprendizaje de 2e-05, batch efectivo de 512 y 4 GPUs, alcanzando una pérdida de validación de 1,0474 tras procesar aproximadamente 1.044 millones de tokens de entrada.

Su relevancia radica en ser un ejemplo de experimento de ajuste fino reproducible con LLaMA-Factory sobre Llama 3.2, útil para investigadores que quieran evaluar el efecto de un entrenamiento corto (1,28 épocas) sobre un modelo base pequeño. No obstante, la documentación es mínima y no se han publicado benchmarks ni detalles del dataset, por lo que su uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizaciones estándar de Llama, pero no declaradas) |
| Idiomas soportados | No disponible (el nombre "MT" sugiere multilingüe, sin confirmar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B |
| Libreria | transformers 4.51.0, PyTorch 2.7.1+cu128 |
| Fecha de creacion | 2026-11-27 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama 3.2 3B, un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El entrenamiento se realizó con LLaMA-Factory en modalidad `full` (no LoRA), con 4 dispositivos en modo multi-GPU, batch total de 512 (batch 1 × acumulación 128 × 4 GPUs), optimizador AdamW (betas 0,9/0,999, epsilon 1e-08), scheduler lineal y 250 pasos totales. La semilla fue 42.

Se procesaron 1.044.942.252 tokens de entrada, equivalentes a 1,28 épocas sobre el dataset `sample_r2006`. La pérdida de entrenamiento descendió de 1,8798 (paso 50) a 1,8061 (paso 250), mientras que la pérdida de validación se mantuvo prácticamente plana entre 1,0448 y 1,0487, lo que indica un ajuste muy superficial y sin señales claras de sobreajuste ni de mejora significativa. No se documenta composición del dataset, uso de RLHF/DPO, ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional en inglés (idioma principal del modelo base).
- Razonamiento básico y respuesta a instrucciones, heredado de Llama 3.2 3B.
- Generación de código y matemáticas a nivel de modelo pequeño (capacidad limitada por el tamaño).
- Soporte de tool calling y function calling: no confirmado en la model card, pero el modelo base Llama 3.2 lo soporta de forma nativa.
- Capacidades multilingües: el nombre del experimento incluye "MT", pero no hay confirmación ni evaluación.
- Modo "thinking": no disponible en esta variante.
- Visión: no disponible (Llama 3.2 3B es solo texto; la variante 11B es la multimodal).

## Casos de uso

- Experimentación académica con ajuste fino: sirve como referencia reproducible de un full fine-tuning de Llama 3.2 3B con LLaMA-Factory, útil para comparar hiperparámetros y estrategias de entrenamiento.
- Generación de texto en dominios específicos: si el dataset `sample_r2006` corresponde a un dominio concreto (registro, multilingüe), el modelo puede emplearse para tareas de generación en ese dominio, previa validación empírica.
- Prototipado rápido de asistentes conversacionales: al ser un modelo de 3,6B, puede desplegarse en una sola GPU consumer para pruebas de concepto de chatbots.
- Clasificación y etiquetado de texto: mediante prompting, puede usarse para tareas de extracción o categorización en pipelines de datos.
- Generación aumentada por recuperación (RAG): su contexto nativo de 128k tokens (heredado) permite incluir documentación extensa, aunque la calidad real a contextos largos no está evaluada.
- Fine-tuning posterior (continued pretraining): al ser un checkpoint completo en safetensors, puede servir como punto de partida para nuevos ajustes con LoRA o full fine-tuning.

## Benchmarks y rendimiento

La model card declara un `model-index` con nombre `sample_r2006` y una lista de resultados vacía. No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento son de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Loss de entrenamiento (paso 50) | 1,8798 |
| Loss de entrenamiento (paso 250) | 1,8061 |
| Loss de validacion (paso 50) | 1,0448 |
| Loss de validacion (paso 250) | 1,0474 |
| Tokens de entrada vistos | 1.044.942.252 |
| Epocas | 1,28 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (10-14 GB en total según longitud de contexto).
- VRAM estimada en cuantización 8 bits: ~4 GB para pesos; en 4 bits (GGUF Q4_K_M): ~2,2 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia a contexto largo; RTX 4090, RTX 3090, RTX 4080 para inferencia en FP16.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superiores en FP16; en GPUs de 8 GB mediante cuantización 4/8 bits.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (tag `text-generation-inference` presente), llama.cpp/Ollama (previa conversión a GGUF), LLaMA-Factory para reentrenamiento.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| openmuse/sample_r2006_llama3.2-3B | 3,6B | 128k (heredado, no confirmado) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B | 3,2B | 128k | llama3.2 | Hugging Face |
| Qwen2.5-3B | 3,1B | 32k (128k en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini | 3,8B | 128k | MIT | Hugging Face |

El modelo de openmuse no aporta mejoras documentadas frente al Llama 3.2 3B original; su interés es experimental. Qwen2.5-3B y Phi-3.5-mini ofrecen licencias más permisivas (Apache 2.0 y MIT) y benchmarks públicos, lo que los hace más adecuados para producción.

## Limitaciones y advertencias

- Documentación mínima: la model card carece de descripción, usos previstos, composición del dataset y evaluación, lo que impide conocer el dominio real del ajuste.
- Sin benchmarks: no hay evidencia de mejora sobre el modelo base; la pérdida de validación plana sugiere un ajuste superficial.
- Riesgo de alucinación: inherente a los modelos de 3B, especialmente en tareas de razonamiento y datos factuales.
- Sesgos: no evaluados; el modelo hereda los sesgos de Llama 3.2 3B y del dataset `sample_r2006` (desconocido).
- Idiomas: no confirmados; el sufijo "MT" sugiere multilingüe, pero no hay evaluación.
- Licencia llama3.2: permite uso comercial con restricciones (política de uso aceptable, atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licenciatarios).
- Contexto largo: aunque el modelo base soporta 128k tokens, no se ha validado el comportamiento a contextos extensos tras el ajuste.
- Reproducibilidad: se desconoce el dataset y el proceso de mezcla de datos, lo que dificulta replicar el experimento.

## Enlaces

- Hugging Face: https://huggingface.co/openmuse/sample_r2006_llama3.2-3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Documentación de Llama 3.2 en Meta: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
