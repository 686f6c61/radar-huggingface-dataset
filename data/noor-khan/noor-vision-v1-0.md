# Noor-Khan/noor-vision-v1.0

## Resumen

Noor Vision v1.0 es un Vision Transformer (ViT) de 4.771.082 parámetros entrenado desde cero (inicialización aleatoria, sin preentrenamiento ni destilación) para clasificación de imágenes de 32x32 píxeles en las 10 clases de CIFAR-10. Lo desarrolla Noorullah Zamindar bajo el alias Noor-Khan, dentro de una cartera de modelos diminutos que incluye Noor Nano v1.0 (10,5 M, texto) y Noor Mini v1.0 (25,2 M, texto); este es el primer modelo de visión de la serie.

El modelo no es un sistema de visión de propósito general: su alcance declarado es la clasificación de imágenes pequeñas y el valor didáctico de documentar el entrenamiento de un ViT de principio a fin. La arquitectura sigue el diseño canónico de ViT con parches de 4x4, 6 capas, dimensión 256, 8 cabezas de atención, MLP GELU de 1024, embedding posicional aprendido, token de clase y pre-LayerNorm.

Es relevante ahora únicamente como referencia educativa y como ejemplo de modelo reproducible en hardware de consumo (una RTX 4060). Conviene señalar una advertencia importante: según su propia model card, el modelo **aún no ha sido entrenado**; la ejecución de entrenamiento estaba planificada para el 28 de noviembre de 2026 y los resultados de evaluación figuran como TBD (pendientes). Los pesos publicados, por tanto, no corresponden a un clasificador con rendimiento verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT): 6 capas, d_model 256, 8 cabezas, MLP GELU 1024, parche 4x4, embedding posicional aprendido, token de clase, pre-LayerNorm |
| Parámetros totales | 4.771.082 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes; entrada fija 32x32 px) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (solo nombres de clase en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch); el código de inferencia del repo espera checkpoints .pt |

## Arquitectura y entrenamiento

Transformer de visión estándar aplicado a imágenes de 32x32 con parches de 4x4 (64 tokens por imagen), dimensión de modelo 256, 6 capas de encoder con pre-LayerNorm, 8 cabezas de atención y MLP de 1024 con activación GELU. Usa embedding posicional aprendido y token de clase para la cabeza de clasificación sobre 10 clases. No incorpora innovaciones como atención lineal, decodificación especulativa o arquitecturas híbridas SSM.

El entrenamiento declarado parte de inicialización aleatoria con AdamW (lr 3e-3), scheduler coseno, 500 pasos de warmup, precisión bf16, batch 256 y 50 épocas sobre CIFAR-10 (45.000 imágenes de train, 5.000 de validación, 10.000 de test). El hardware objetivo es una NVIDIA GeForce RTX 4060 con Windows 11, Python 3.11 y PyTorch con CUDA. No hay RLHF, DPO, instrucción tuning ni alineación de seguridad. El tiempo de entrenamiento figura como TBD.

## Capacidades

- Clasificación de imágenes de 32x32 píxeles en 10 clases: airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck.
- Única tarea soportada: image-classification; no genera texto ni descripciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüismo: no disponible; las etiquetas de clase están solo en inglés.
- Sin modo thinking, sin visión de alta resolución, sin audio, sin OCR.
- Valor didáctico: código de entrenamiento e inferencia reproducibles en una GPU de consumo.

## Casos de uso

- Docencia y aprendizaje de ViT: reproducción completa del pipeline (carga de CIFAR-10, definición del modelo, bucle de entrenamiento con AdamW y scheduler coseno) en una sola GPU de consumo, útil para cursos de deep learning.
- Prototipado de clasificadores de imágenes minúsculas: como punto de partida para datasets propios de 32x32 (iconos, miniaturas, señales simples), sustituyendo la cabeza de clasificación.
- Experimentos de ablación a pequeña escala: comparar variantes de parche, número de capas o schedule de learning rate con un coste computacional mínimo.
- Benchmark de infraestructura: medir throughput y latencia de un ViT de 4,8 M de parámetros en GPUs modestas (RTX 4060 y similares) antes de escalar a modelos mayores.
- Pruebas de integración de pipelines de clasificación: validar el cableado de un servicio de inferencia (preprocesado, batch, salida de logits) con un modelo ligero y de licencia permisiva.
- Base para fine-tuning en clasificación de imágenes de bajo coste: al ser MIT y entrenado desde cero, sirve como inicialización en dominios con imágenes de 32x32 cuando no se quiere depender de pesos con licencias más restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la evaluación está pendiente (TBD) porque el modelo aún no se ha entrenado; la línea base aleatoria es del 10 % de accuracy en 10 clases.

| Split | Accuracy |
|---|---|
| Validación | TBD |
| Test | TBD |

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB en fp32 (4,77 M de parámetros ≈ 19 MB de pesos); en bf16 ≈ 10 MB. El cuello de botella es el batch de imágenes, no los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA; el entrenamiento de referencia se hizo en una RTX 4060.
- Cabe holgadamente en GPU de consumo: RTX 4060, RTX 3060, GTX 1660, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (scripts del repo); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Vision v1.0 | 4,77 M | 32x32 px | Clasificación CIFAR-10 | MIT | Hugging Face (25 descargas) |
| ViT-tiny (referencia estándar) | ~5,7 M | 224x224 px (parche 16) | Clasificación ImageNet | según implementación | Amplia |
| DeiT-tiny | ~5,7 M | 224x224 px | Clasificación ImageNet | Apache 2.0 | Hugging Face |
| ResNet-18 | ~11,7 M | 224x224 px | Clasificación ImageNet | BSD-3 | Amplia |

La comparación es aproximada: Noor Vision opera a 32x32 px y solo sobre CIFAR-10, mientras que los modelos de referencia se entrenan en ImageNet a 224x224 y cuentan con pesos preentrenados verificados. No se dispone de métricas de Noor Vision para comparar rendimiento.

## Limitaciones y advertencias

- El modelo no está entrenado según su propia model card: los pesos publicados no tienen accuracy verificada; no debe usarse en producción.
- Capacidad muy limitada: 4,8 M de parámetros y solo imágenes de 32x32 px; confundirá clases similares (cat/dog, automobile/truck).
- Sin preentrenamiento, sin instrucción tuning y sin alineación de seguridad.
- Sesgos: los hereda de CIFAR-10 (composición, etiquetado y posibles sesgos de representación del dataset original).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones erróneas con alta confianza por falta de calibración.
- Solo etiquetas en inglés; no soporta otros idiomas.
- Licencia MIT para el modelo, pero el dataset CIFAR-10 tiene su propia licencia: la model card recomienda consultarla antes de un uso comercial.
- No apto para decisiones sensibles (médicas, legales, de seguridad) según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-vision-v1.0
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados corresponden a la cantante Noor, a la enciclopedia Wikipedia y a aplicaciones no relacionadas).
