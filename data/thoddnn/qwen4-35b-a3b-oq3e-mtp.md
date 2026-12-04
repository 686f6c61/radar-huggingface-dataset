# thoddnn/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba. El checkpoint original combina 35B parámetros totales con 3B activos por token, a los que se suman un embedding n-gram de 20B parámetros y un módulo de predicción multi-token (MTP) de 2B, lo que eleva el total real a 56.823B parámetros. Esta versión ha sido producida por el usuario thoddnn mediante la herramienta oQ (oMLX v0.8.5), una técnica de cuantización de precisión mixta guiada por la sensibilidad medida de cada capa.

El modelo base emplea una arquitectura híbrida que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams), además de un codificador visual y una cabeza MTP para decodificación especulativa. El resultado es un checkpoint de 30.9 GB (28.7 GiB) con una media efectiva de 4.344 bits por peso en el conjunto completo y 3.808 bits por peso en el backbone lingüístico, pensado para ejecutarse en hardware Apple Silicon a través de MLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en equipos con memoria unificada relativamente limitada, gracias a técnicas como el offload de la tabla n-gram a SSD (que reduce la huella en memoria a 18.1 GB / 16.8 GiB) y la cuantización selectiva por capas. Es una opción a considerar para desarrolladores que trabajan en el ecosistema Apple y necesitan un VLM con capacidades de razonamiento y visión sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet + Qwen Sparse Attention (QSA), Gated Residual streams, con codificador visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (35.038B backbone + 20.480B n-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3/4/5/6/8 bits (grupo 64 o 128), n-gram affine 4-bit grupo 32, BF16 para escalas, sesgos y tensores no cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B parámetros totales y 3B activos, que integra componentes de atención lineal mediante Gated DeltaNet combinados con Qwen Sparse Attention (QSA), junto con flujos residuales con compuertas. Incorpora además un codificador visual (0.447B parámetros) que lo convierte en un modelo image-text-to-text, un embedding n-gram de 20.480B parámetros y una cabeza de predicción multi-token (MTP) de 0.859B parámetros que habilita decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

Esta versión concreta es una cuantización de precisión mixta realizada con oQ (oMLX v0.8.5), que asigna bits según la sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste de escala y sesgo por mínimos cuadrados ponderados. La distribución resultante concentra el 56.688% de los pesos lógicos en affine 3-bit (grupo 64) y el 36.042% en la tabla n-gram cuantizada a 4-bit (grupo 32). Los tensores restantes, incluido el codificador visual, se almacenan en BF16. La tabla n-gram se cuantiza con su propia política, con un mínimo de 4 bits, fuera del presupuesto de bits de los pesos residentes.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) gracias al codificador visual integrado.
- Procesamiento de imágenes junto con texto en una única ventana de contexto.
- Decodificación especulativa mediante la cabeza MTP, que acelera la generación prediciendo varios tokens por paso.
- Embedding n-gram de gran tamaño (20.480B parámetros) para mejorar la modelización de secuencias.
- Capacidades de razonamiento multi-paso y agentes (heredadas del modelo base, aunque no se detallan explícitamente en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imágenes en local: el modelo puede procesar capturas, diagramas o páginas escaneadas junto con texto gracias a su codificador visual y su pipeline image-text-to-text, ejecutándose en un Mac con memoria unificada suficiente.
- Prototipado de asistentes multimodales en Apple Silicon: con MLX como librería nativa, permite iterar rápidamente en un Mac Studio o MacBook Pro con 32 GB o más de memoria unificada sin necesidad de GPU dedicada.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de la cuantización mixta guiada por sensibilidad (oQ3e) en un MoE multimodal, comparando su comportamiento frente al modelo base en BF16.
- Evaluación de decodificación especulativa: la presencia de la cabeza MTP permite experimentar con técnicas de predicción multi-token y medir su impacto en latencia y throughput dentro del ecosistema MLX.
- Despliegue con offload a SSD: gracias a la opción SSD N-gram Offload de oMLX, el modelo puede ejecutarse en equipos con 18.1 GB de memoria disponible, lo que facilita su uso en portátiles de gama alta.
- Generación de descripciones y respuestas sobre imágenes en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que es adecuado para aplicaciones sensibles.
- Fine-tuning o adaptación posterior: al estar en formato MLX y safetensors con licencia Apache 2.0, puede servir de base para ajustes específicos en flujos de trabajo de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 30.9 GB (28.7 GiB) con la tabla n-gram en memoria; 18.1 GB (16.8 GiB) con SSD N-gram Offload activado. A estas cifras hay que sumar la caché KV y los buffers de ejecución.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (la librería es MLX). No se especifican modelos concretos de GPU NVIDIA en la información disponible.
- ¿Cabe en GPU de consumo? No se dispone de datos para GPUs NVIDIA de consumo; en Apple Silicon requiere al menos 32 GB de memoria unificada para el modo por defecto y en torno a 24 GB para el modo con offload (sin contar caché KV).
- Opciones de despliegue: oMLX (con soporte de SSD N-gram Offload), MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Nota importante: el modelo requiere Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (esta ficha) | 56.823B (35B backbone + 20B n-gram + 2B MTP) | 3B | no disponible | Apache 2.0 | MLX safetensors | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (+ n-gram y MTP) | 3B | no disponible | Apache 2.0 | safetensors (BF16) | Hugging Face |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | MLX | no disponible |

No se dispone de información suficiente para comparar con modelos de otras familias (por ejemplo, alternativas MoE multimodales de otros desarrolladores) en la información proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica un riesgo de seguridad si no se confía en el autor del checkpoint.
- Cuantización agresiva: el backbone lingüístico está mayoritariamente en 3 bits (56.688% de los pesos lógicos), lo que puede degradar la calidad frente al modelo base en BF16, especialmente en tareas de razonamiento complejo.
- Dependencia del ecosistema MLX: no es directamente utilizable en vLLM, llama.cpp u otros motores fuera de Apple Silicon sin conversión adicional.
- Huella de memoria elevada: incluso con offload a SSD, requiere en torno a 18 GB solo para los pesos, más caché KV y buffers.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas sin evaluación previa.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta cuantización.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene verificar las condiciones del modelo base.
- Sin datos de benchmarks: no hay evidencia publicada del impacto real de la cuantización en tareas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/thoddnn/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Pull request de mejora oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
