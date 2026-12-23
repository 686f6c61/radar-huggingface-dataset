# Outlier-Ai/outlier-flagship-qwen36-35b-a3b-v1

## Resumen

`outlier-flagship-qwen36-35b-a3b-v1` es un checkpoint de investigación publicado por Outlier-Ai, derivado del modelo base Qwen/Qwen3.6-35B-A3B mediante técnicas de destilación y adaptadores LoRA. Se trata de un modelo de mezcla de expertos (MoE) orientado a generación de texto y conversación, etiquetado explícitamente como experimental y con un fallo de entrenamiento documentado por el propio autor.

El repositorio está marcado como obsoleto y superado ("superseded") por la propia model card: no forma parte de la línea de producto actual de Outlier (Nano 4B, Lite 9B, Quick 26B, Core 27B) y se conserva únicamente por reproducibilidad e interés histórico. El tamaño del repositorio es de 349,4 GB, lo que sugiere que contiene múltiples variantes de pesos o adaptadores, aunque el autor advierte que el recuento de parámetros no está verificado.

Su relevancia es limitada desde el punto de vista práctico: no se recomienda su descarga para producción, y la documentación disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y resultados de evaluación. Resulta útil como referencia de un linaje experimental de modelos MoE destilados sobre Qwen3.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo `qwen3_5_moe_text` |
| Parametros totales | No disponible (el autor indica que el recuento no está verificado; el nombre sugiere 35B totales) |
| Parametros activos | No disponible (el nombre sugiere A3B, es decir, ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) heredada de Qwen/Qwen3.6-35B-A3B, según la etiqueta `qwen3_5_moe_text` y el campo `base_model`. El autor indica que se aplicaron técnicas de destilación y adaptadores LoRA sobre el modelo base, pero no se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La model card menciona explícitamente un "training-failure-documented" (fallo de entrenamiento documentado) y advierte que el artefacto puede contener adaptadores, superposiciones o variantes de cuantización experimentales que no llegaron al producto final. No se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés y conversación multi-turno (pipeline `text-generation`).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.6, aunque no verificadas en este checkpoint.
- Soporte de tool calling / function calling: no disponible de forma explícita en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponible. El autor menciona "etiquetas think" solo de forma genérica en el ecosistema Qwen, sin confirmación para este checkpoint.

## Casos de uso

- Reproducibilidad de investigación: el repositorio se conserva para reproducir experimentos de destilación y LoRA sobre Qwen3.6-35B-A3B, útil para investigadores que estudien fallos de entrenamiento en modelos MoE.
- Estudio de fallos de entrenamiento: al estar etiquetado como `training-failure-documented`, sirve como caso de análisis de qué salió mal en un pipeline de destilación con adaptadores.
- Referencia histórica de linaje: permite comparar la evolución de la familia Outlier (de este flagship experimental a los modelos Nano, Lite, Quick y Core actuales).
- Evaluación de adaptadores LoRA: investigadores que quieran inspeccionar cómo se comportan adaptadores sobre un MoE de ~35B pueden usar este checkpoint como punto de partida.
- Base para experimentos de cuantización: el tamaño del repositorio (349,4 GB) sugiere múltiples variantes; puede servir para probar pipelines de cuantización sobre pesos MoE.
- Docencia y formación: ejemplo práctico de model card que documenta un fallo de entrenamiento y marca un checkpoint como obsoleto, útil para enseñar buenas prácticas de documentación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los números de experimentos internos no corresponden a pruebas de release y no los incluye.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explícitamente que no se infiera el tamaño de pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| outlier-flagship-qwen36-35b-a3b-v1 | No verificado (~35B MoE según nombre) | No disponible | Apache 2.0 | Obsoleto / experimental |
| Outlier Quick 26B | 26B (según nombre) | No disponible | No disponible | En producción (Pro, Mac) |
| Outlier Core 27B | 27B (según nombre) | No disponible | No disponible | En producción (Pro, Mac) |
| Qwen/Qwen3.6-35B-A3B | ~35B MoE (según nombre) | No disponible | No disponible | Modelo base |

Los modelos de la línea actual de Outlier (Nano 4B, Lite 9B, Quick 26B, Core 27B) se distribuyen en formato MLX 4-bit y están orientados a ejecución local en Mac, mientras que este checkpoint es un artefacto de investigación en safetensors. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Checkpoint obsoleto: la propia model card lo declara superado y no recomendado para descarga ni producción.
- Fallo de entrenamiento documentado: el autor etiqueta el modelo como `training-failure-documented`, lo que implica que el entrenamiento no completó los objetivos previstos.
- Recuento de parámetros sin verificar: no se deben inferir tamaño de pesos ni requisitos de VRAM a partir del nombre o del tamaño del repositorio.
- Solo inglés: el campo `language` restringe el soporte a inglés.
- Sin benchmarks publicados: no hay evidencia de rendimiento verificable.
- Riesgo de alucinación: no evaluado; al ser un checkpoint experimental con fallo de entrenamiento, el riesgo es potencialmente elevado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y obsoleto desaconseja su uso en producción.
- Posibles adaptadores y variantes no graduadas: la model card advierte que puede contener artefactos experimentales no integrados en el producto final.
- Sesgos conocidos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/outlier-flagship-qwen36-35b-a3b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del producto: https://outlier.host/
- Red de expertos Outlier (posible entidad relacionada, no confirmada como la misma): https://outlier.ai/
