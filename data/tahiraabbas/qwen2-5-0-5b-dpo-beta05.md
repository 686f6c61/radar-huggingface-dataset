# TahiraAbbas/qwen2.5-0.5b-dpo-beta05

## Resumen

TahiraAbbas/qwen2.5-0.5b-dpo-beta05 es un ajuste fino del modelo Qwen2.5-0.5B de Alibaba, realizado mediante DPO (Direct Preference Optimization) con LoRA sobre el conjunto de datos trl-lib/ultrafeedback_binarized. Lo desarrolla TahiraAbbas en el contexto de un laboratorio de la Universidad de Gwadar, con el objetivo de alinear un modelo pequeno hacia respuestas mas conversacionales y preferidas por humanos. El resultado es un checkpoint de aproximadamente 494 millones de parametros publicado bajo licencia Apache 2.0.

El modelo parte de la arquitectura Qwen2 de 0.5B, un transformer decoder-only denso, y aplica un entrenamiento de preferencias con beta = 0.5, LoRA con rango 16 y alpha 32 fusionado en los pesos base. Se entrenó durante una epoca sobre 2.000 pares de preferencias, con learning rate 5e-5, batch efectivo de 16 (batch 2 con acumulacion de gradiente 8) y longitud maxima de 512 tokens.

Su relevancia es acotada: se trata de un experimento academico de alineamiento, no de un modelo de produccion. Resulta util como referencia para reproducir pipelines DPO sobre modelos pequenos, para estudiar el efecto de beta en la alineacion y como punto de partida para tareas conversacionales ligeras donde el coste computacional es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion estandar a 8 y 4 bits via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base Qwen2.5-0.5B: un transformer decoder-only denso con atencion por multi-head, normalizacion RMSNorm y activacion SwiGLU. Sobre esa base se aplico un ajuste DPO con LoRA de rango 16 y alpha 32, cuyos adaptadores se fusionaron posteriormente en los pesos del modelo, de modo que el checkpoint publicado no requiere cargar adaptadores por separado.

El entrenamiento de preferencias uso 2.000 pares del dataset trl-lib/ultrafeedback_binarized, con beta = 0.5, una epoca, learning rate 5e-5, batch 2 con acumulacion de gradiente 8 y longitud maxima de 512 tokens. No se documentan datos adicionales de preentrenamiento ni de SFT, ni innovaciones tecnicas mas alla del propio pipeline DPO con LoRA. No hay informacion sobre composicion del dataset mas alla de su origen en UltraFeedback binarizado.

## Capacidades

- Generacion de texto conversacional: respuestas multi-turno orientadas a preferencias humanas tras el ajuste DPO.
- Alineamiento de preferencias: el entrenamiento DPO busca favorecer respuestas mas utiles y menos daninas segun el dataset UltraFeedback.
- Razonamiento basico y respuesta a instrucciones: capacidades heredadas del Qwen2.5-0.5B base, limitadas por el tamano del modelo.
- Generacion de codigo y matematicas simples: capacidad limitada, propia de un modelo de 0.5B.
- Soporte de tool calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el contexto de entrenamiento de 512 tokens limita su uso en tareas largas.
- Capacidades multilingues: no documentadas para este ajuste; dependen del modelo base.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Experimentacion academica en alineamiento: sirve para reproducir y comparar el efecto de distintos valores de beta en DPO sobre un modelo pequeno, con un coste de entrenamiento minimo.
- Prototipado de chatbots ligeros: permite desplegar un asistente conversacional basico en entornos con recursos limitados, como demos o entornos de desarrollo.
- Evaluacion de pipelines DPO: util como checkpoint de referencia para medir el impacto de LoRA fusionado frente a adaptadores separados.
- Generacion de texto en dispositivos de borde: con 494 millones de parametros, puede ejecutarse en CPU o GPUs de gama baja para tareas de generacion corta.
- Filtrado y clasificacion de respuestas: puede emplearse como modelo auxiliar para puntuar o reescribir respuestas en pipelines de datos.
- Educacion e investigacion: material didactico para cursos sobre ajuste fino y alineamiento de LLM, dado su bajo coste y su documentacion de hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494 millones de parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en 8 bits: alrededor de 0,5 GB; en 4 bits, alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (el modelo incluye el tag endpoints_compatible), llama.cpp y Ollama mediante conversion a GGUF, y vLLM para servir en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TahiraAbbas/qwen2.5-0.5b-dpo-beta05 | 494 M | no disponible | Apache 2.0 | Ajuste DPO academico sobre Qwen2.5-0.5B |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens (segun model card del base) | Apache 2.0 | Modelo base sin alineamiento DPO |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun model card del base) | Apache 2.0 | Version oficial ajustada con SFT y preferencias |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (segun model card publica) | Apache 2.0 | Alternativa pequena orientada a instrucciones |

La comparativa se limita a datos publicos de los modelos base y alternativas; no hay mediciones de rendimiento especificas de este checkpoint.

## Limitaciones y advertencias

- Modelo de 0.5B: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparacion con modelos mayores; propenso a errores en tareas complejas.
- Riesgo de alucinacion: alto en preguntas factuales, especialmente por el tamano reducido y el ajuste sobre solo 2.000 pares.
- Sesgos: el dataset UltraFeedback puede introducir sesgos de estilo y contenido; no se documenta ninguna mitigacion adicional.
- Contexto de entrenamiento de 512 tokens: aunque el modelo base soporta contextos mayores, el ajuste DPO se realizo con secuencias cortas, lo que puede degradar el comportamiento en conversaciones largas.
- Idiomas: no se documenta que idiomas conserva el ajuste; el comportamiento multilingue puede diferir del modelo base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un experimento academico sin evaluacion exhaustiva, no se recomienda para produccion sin validacion previa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse su uso en esos escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TahiraAbbas/qwen2.5-0.5b-dpo-beta05
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/trl-lib/ultrafeedback_binarized
- Repositorio TRL (DPO): https://github.com/huggingface/trl
- Paper DPO: https://arxiv.org/abs/2305.18290
