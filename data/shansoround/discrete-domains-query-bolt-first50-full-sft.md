# shansoround/discrete-domains-query-bolt-first50-full-sft

## Resumen

`shansoround/discrete-domains-query-bolt-first50-full-sft` es un checkpoint de ajuste fino completo (full-parameter SFT, no un adaptador LoRA) del modelo Qwen/Qwen3.5-9B, publicado por el usuario shansoround. Se ha entrenado con los hiperparámetros publicados del recetario BOLT para la modalidad "query" en su variante full-SFT, empleando 491 ejemplos correspondientes a las primeras 50 tareas del conjunto de evaluación. El resultado es un modelo multimodal (image-text-to-text heredado del base) con pesos de visión conservados pero sin supervisión de imagen durante el ajuste.

El modelo tiene 9.409.813.744 parámetros en safetensors (18,8 GB de repositorio) y licencia Apache 2.0. Su relevancia es acotada: se trata de un inicializador experimental para optimización secuencial, no de un modelo de propósito general. El propio autor advierte que está "contaminado por benchmark", ya que las tareas de entrenamiento provienen de la cohorte de evaluación, por lo que el rendimiento en esas mismas tareas no constituye una medida de generalización en held-out.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B; pesos de visión conservados sin supervisión de imagen |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica un ajuste fino de parámetros completos mediante SFT supervisado con pérdida solo en las respuestas del asistente (assistant-only loss), sin packing. El entrenamiento se realizó durante cinco épocas con AdamW fusionado a una tasa de aprendizaje de 1e-5, batch por dispositivo de 4 sobre 4 GPU (batch efectivo 16), acumulación 1, decaimiento coseno con 20 pasos de calentamiento, precisión BF16, sin recorte de gradiente, con checkpointing de activaciones y offloading. Los valores por defecto de PyTorch AdamW se mantuvieron: weight decay 0,01, betas 0,9/0,999 y epsilon 1e-8.

La configuración upstream de BOLT se incluye como `bolt_upstream_recipe.yaml` con su SHA256 registrado en `training_summary.json`. Qwen3.5-9B sustituye al Qwen2.5-7B del recetario original; las plantillas de chat nativas y FSDP2 permiten un entrenamiento compatible con la arquitectura. No existe una configuración local específica de full-SFT para péptidos en BOLT, por lo que se reutilizan los hiperparámetros de "query" por petición del usuario. Los tensores auxiliares MTP no utilizados se omiten porque la arquitectura de generación condicional de Transformers no los soporta. Antes de la publicación se verificaron los pesos completos, pérdidas finitas, recarga exacta del checkpoint y una pasada forward en GPU.

## Capacidades

- Generación de texto conversacional con plantillas de chat nativas de Qwen.
- Razonamiento y generación de código heredados del modelo base Qwen3.5-9B (no evaluados específicamente en este checkpoint).
- Capacidad multimodal image-text-to-text heredada del base, aunque los pesos de visión no recibieron supervisión de imagen durante el ajuste.
- Ajuste orientado a tareas de la modalidad "query" del recetario BOLT (optimización secuencial de tareas).
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.
- Capacidades multilingües: no disponibles (los idiomas del modelo base no se detallan en la ficha).

## Casos de uso

- Inicializador experimental para optimización secuencial de tareas: el checkpoint sirve como punto de partida para continuar el ajuste con las tareas restantes del recetario BOLT, aprovechando que se ha entrenado con las primeras 50 tareas.
- Reproducción de experimentos BOLT: permite validar la receta publicada (hiperparámetros, FSDP2, plantillas nativas) sobre Qwen3.5-9B en lugar de Qwen2.5-7B.
- Investigación sobre contaminación de benchmark: útil para estudiar cómo el ajuste sobre tareas de la cohorte de evaluación afecta al rendimiento y a la generalización.
- Punto de partida para ajuste de dominio "query": puede continuarse con SFT específico de consultas o recuperación sobre datos propios.
- Evaluación de pipelines de entrenamiento distribuido: el checkpoint y su resumen de entrenamiento permiten verificar la reproducibilidad de un flujo FSDP2 con checkpointing y offloading.
- Base para experimentos de péptidos: el autor indica que los hiperparámetros de "query" se reutilizan para péptidos, por lo que puede servir como inicializador en ese dominio.
- Comparación de checkpoints intermedios: útil para analizar la evolución del ajuste entre las primeras 50 tareas y cohortes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo está contaminado por benchmark y que las pérdidas de entrenamiento y las comprobaciones de checkpoint solo acreditan la finalización funcional del entrenamiento, no el rendimiento de optimización en tareas no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB de pesos (9.409.813.744 parámetros), más overhead de activaciones y KV cache; se recomienda al menos 24 GB para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) en BF16 con margen ajustado, o RTX 3090/4080 con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16 con contexto moderado; en GPUs de 16 GB requiere cuantización a 8 bits o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shansoround/discrete-domains-query-bolt-first50-full-sft | 9,41 B | no disponible | apache-2.0 | Hugging Face (40 descargas) | Checkpoint SFT experimental, contaminado por benchmark |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | no disponible en la ficha | Hugging Face | Modelo base sin ajuste BOLT |
| Qwen2.5-7B (referencia del recetario BOLT) | ~7,6 B | no disponible | no disponible en la ficha | Hugging Face | Modelo original del recetario BOLT que este checkpoint sustituye |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contaminación de benchmark: las tareas de entrenamiento provienen de la cohorte de evaluación, por lo que el rendimiento en esas tareas no es una medida de generalización en held-out.
- Es un inicializador experimental de optimización, no un modelo listo para producción.
- Los pesos de visión se conservan sin supervisión de imagen; el rendimiento multimodal no está garantizado.
- No se han publicado datos de idiomas, contexto, cuantizaciones ni benchmarks.
- Los tensores auxiliares MTP se omiten por incompatibilidad con la arquitectura de generación condicional de Transformers.
- No se suben datos de entrenamiento, journals, identificadores de tareas ni estados del optimizador, lo que limita la reproducibilidad completa.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la contaminación de benchmark desaconsejan su uso directo en producción sin validación adicional.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shansoround/discrete-domains-query-bolt-first50-full-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
