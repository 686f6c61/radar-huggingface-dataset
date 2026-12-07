# OpenMOSS-Team/ETA0-preview-27B-1204-NVFP4

## Resumen

ETA0-preview-27B-1204-NVFP4 es un checkpoint cuantizado de posentrenamiento derivado del modelo BF16 ETA0-preview-27B-1204, desarrollado por OpenMOSS-Team. Se trata de un modelo de visión-lenguaje orientado a robótica y uso de herramientas (tool calling), construido sobre la arquitectura Qwen3_5ForConditionalGeneration y entrenado con datos de llamadas a herramientas en formato XML. El checkpoint BF16 de origen continuó el entrenamiento desde el paso 6000 de ETA0 durante 1.575 pasos adicionales.

La relevancia de esta versión radica en su receta de cuantización mixta: combina NVFP4 (W4A4) en las proyecciones MLP del modelo de lenguaje, FP8 (W8A8) en las proyecciones de atención y atención lineal, y mantiene en BF16 el codificador visual, los embeddings, la cabeza de salida y ciertas proyecciones sensibles del Gated DeltaNet. Esto reduce el peso del repositorio a 22,9 GB frente al checkpoint BF16 original, manteniendo una fidelidad numérica alta en las comprobaciones realizadas.

El modelo está pensado para despliegues en producción con vLLM sobre hardware Hopper o superior, y hereda la configuración de contexto de 262.144 tokens del modelo base, aunque la validación realizada se limita a ventanas de 8.192 tokens y a un conjunto reducido de ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con atención lineal Gated DeltaNet y codificador visual) |
| Parametros totales | 18.800.348.400 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración heredada; validación real limitada a 8.192 tokens) |
| Tipos de cuantizacion | Mixta: NVFP4 W4A4 en MLP del LM, FP8 W8A8 en atención y atención lineal, BF16 en visión, embeddings, cabeza de salida y proyecciones sensibles del Gated DeltaNet; sin cuantización de KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis shards empaquetados, ~22,9 GB), configuración ModelOpt MIXED_PRECISION |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 para generación condicional, que combina capas de atención estándar con capas de atención lineal basadas en Gated DeltaNet, además de un codificador visual para entradas imagen-texto. El checkpoint BF16 de partida continuó el entrenamiento desde el paso 6000 de ETA0 durante 1.575 pasos adicionales utilizando datos de llamadas a herramientas en formato XML.

La cuantización se realizó con NVIDIA Model Optimizer 0.48.0, empleando calibración Local-Hessian y una receta de precisión mixta adaptada de la receta de NVIDIA para Qwen3.8-27B. La calibración utilizó 128 ejemplos multimodales de uso de herramientas XML del split de entrenamiento. Se conservaron los 1.184 nombres de tensores originales y se añadieron tensores adicionales para las escalas de cuantización. Los 431 tensores mantenidos deliberadamente en BF16 se verificaron como idénticos bit a bit respecto al modelo fuente.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada imagen-texto).
- Llamadas a herramientas y function calling, con salida en formato XML parseable.
- Razonamiento multi-paso orientado a agentes y robótica.
- Procesamiento de imágenes mediante codificador visual en BF16.
- Soporte de modo de razonamiento (reasoning parser qwen3 en vLLM).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes robóticos con uso de herramientas: el modelo genera acciones XML parseables a partir de instrucciones multimodales, adecuado para pipelines de control donde el agente debe invocar funciones externas de forma estructurada.
- Automatización de tareas visuales con tool calling: integración de percepción visual y ejecución de funciones en flujos de trabajo que requieren interpretar una imagen y emitir una llamada a herramienta concreta.
- Despliegue en producción con vLLM: el checkpoint se carga directamente en vLLM 0.33.0 o superior con detección automática de cuantización mixta, lo que facilita su integración en infraestructuras existentes sobre GPUs Hopper.
- Servicio de inferencia con contexto corto y alta fidelidad: para aplicaciones que no requieren ventanas largas, el límite de servicio de 8.192 tokens validado permite despliegues con menor uso de memoria.
- Prototipado de agentes multimodales: la licencia Apache 2.0 y el formato safetensors permiten experimentar y ajustar el modelo sin restricciones comerciales.
- Evaluación de recetas de cuantización: sirve como referencia para estudiar el impacto de NVFP4/FP8 mixto en modelos de visión-lenguaje con atención lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible. La model card reporta únicamente comprobaciones numéricas frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 con BF16 (8 ejemplos, 64 tokens finales) | 96,48 % |
| Incremento medio de NLL | 0,0378 |
| Divergencia KL media respecto a BF16 | 0,1415 |

Estas métricas son comprobaciones a nivel de token, no medidas de éxito en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 22,9 GB en pesos empaquetados; se requiere memoria adicional para activaciones, KV cache y el codificador visual en BF16.
- GPU validadas: una H200 única con vLLM 0.33.0 y backend HummingNvFp4LinearKernel.
- En Hopper, la ejecución de pesos NVFP4 puede usar un backend no nativo; el rendimiento FP4 nativo en Blackwell no se ha validado para esta versión.
- Capacidad de despliegue en RTX 5090: no evaluada según la model card.
- Opciones de despliegue: vLLM (recomendado, con detección de modelopt_mixed). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-NVFP4 | 18,8 B | 262.144 (config.) | Mixta NVFP4/FP8/BF16 | Apache 2.0 | Hugging Face |
| ETA0-preview-27B-1204 (BF16) | no disponible | 262.144 (config.) | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (receta de referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de fidelidad reportadas (96,48 % de acuerdo top-1) son comprobaciones limitadas a nivel de token, no medidas de éxito en tareas.
- No se han evaluado las tasas de éxito en simulación, el comportamiento en contexto largo, el rendimiento nativo en Blackwell, la capacidad de despliegue en RTX 5090 ni la compatibilidad con DFlash2 para este checkpoint cuantizado.
- Los resultados del modelo original en el paso 6000 o del checkpoint BF16 no deben atribuirse a esta versión sin una evaluación separada.
- El límite de contexto configurado de 262.144 tokens no garantiza que el checkpoint se haya evaluado a esa longitud ni que quepa en una GPU concreta.
- No se añadió cuantización de KV cache, lo que puede limitar el ahorro de memoria en despliegues con contexto largo.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero se hereda a través de ETA0-preview-27B y Qwen3.8-27B; conviene revisar las condiciones de la cadena de modelos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204-NVFP4
- Modelo base BF16: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- NVIDIA Model Optimizer: no disponible en la información proporcionada
