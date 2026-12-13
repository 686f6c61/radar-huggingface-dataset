# Thox-ai/ThoxHeretic-0.8B

## Resumen

ThoxHeretic-0.8B es un modelo pequeno de tipo image-text-to-text desarrollado por Thox-ai (THOX.ai), destilado por destilacion de conocimiento a partir del modelo profesor ThoxHeretic-9B. Se construye sobre el modelo base Qwen/Qwen3.5-0.8B y esta disenado especificamente para su despliegue en dispositivos moviles y hardware propio de la compania, concretamente los dispositivos ThoxAir y el iPhone. El modelo cuenta con 752.393.024 parametros reales (segun los safetensors del repositorio) y se distribuye bajo licencia Apache 2.0.

La propuesta del modelo es ofrecer un asistente conversacional multimodal (acepta imagen y texto como entrada) que quepa en presupuestos de memoria muy ajustados, desde 2 GB en el dispositivo ThoxAir hasta 10 GB en el ThoxUltra. Para ello se publican cuantizaciones GGUF y MLX de 4 bits, con tamanos de fichero de entre 0.50 GB (Q4_0) y 0.81 GB (Q8_0). La destilacion se realizo con una metodologia de destilacion de logits top-20 sobre el profesor de 9B.

El modelo resulta relevante ahora por su enfoque en inferencia en dispositivo (on-device) con licencia permisiva, soporte de tooling estandar (Ollama, llama.cpp, MLX) y una documentacion de evaluacion inusualmente transparente: la model card publica resultados comparativos frente al modelo base e incluso un experimento de seguimiento que reconoce una caida en IFEval. No obstante, los propios datos del autor muestran compromisos claros en instrucciones y matematicas respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); no se detalla mas en la model card |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (la estimacion de memoria usa una cache KV a 4K de contexto) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer pequeno derivado de Qwen3.5-0.8B, con 752 millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion) ni la composicion del dataset de entrenamiento. Lo que si se especifica es el metodo: destilacion de conocimiento desde el profesor ThoxHeretic-9B mediante destilacion de logits top-20 (top-20 logit KD), con el objetivo de transferir el comportamiento del profesor a un modelo que quepa en dispositivos moviles.

El conjunto de entrenamiento consta de 3.000 prompts, con respuestas del profesor limitadas a 512 tokens; segun el experimento de seguimiento del 7 de diciembre de 2026, aproximadamente el 65% de esas respuestas quedaron truncadas por el limite. El entrenamiento se realizo durante una epoca sobre el modelo base. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; de hecho, el modelo se presenta explicitamente como "heretic", orientado a reducir el numero de rechazos ante prompts daninos (de 85 a 63 sobre 100 en el conjunto de evaluacion del autor). No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), aunque la model card no detalla el alcance de la comprension visual.
- Razonamiento basico y matematicas elementales (evaluado en GSM8K).
- Seguimiento de instrucciones (evaluado en IFEval), con rendimiento inferior al base.
- Modo thinking opcional: los ejemplos de MLX usan el flag `--no-enable-thinking`, lo que implica soporte de etiquetas think.
- Reduccion de rechazos ante prompts daninos respecto al base (politica "heretic" del autor).
- Despliegue en dispositivo: soporte de Ollama, llama.cpp (con flag `--jinja`) y MLX en Apple silicon e iPhone.
- No se documenta soporte explicito de tool calling ni de razonamiento agente multi-paso.

## Casos de uso

- Asistentes conversacionales en iPhone: el modelo cabe en el presupuesto de memoria de un telefono con la cuantizacion MLX 4-bit (0.50-0.81 GB de fichero) y permite conversaciones multi-turno sin conexion, usando `mlx_vlm.generate` como runtime.
- Aplicaciones de compania en dispositivos ThoxAir: con un presupuesto de 2 GB, el build Q8_0 (1.13 GB estimados en uso) deja margen para el resto del sistema, lo que permite integrar un asistente local en hardware de gama baja.
- Procesamiento de imagenes y texto en el borde: al ser un modelo image-text-to-text, puede usarse para describir o responder preguntas sobre capturas, fotos o documentos escaneados directamente en el dispositivo, evitando enviar datos a la nube.
- Prototipado rapido de agentes conversacionales: su integracion con Ollama (`ollama run thox-ai/thoxheretic-0.8b`) permite levantar un endpoint conversacional en minutos para pruebas de concepto.
- Filtrado y clasificacion de contenido local: el comportamiento "heretic" y la baja tasa de rechazos en prompts benignos (1 de 100) lo hacen adecuado para tareas de generacion sin friccion en entornos controlados, siempre con supervision.
- Despliegue en pipelines de CI/CD o entornos de desarrollo: al pesar menos de 1 GB en GGUF, puede ejecutarse en runners modestos para tareas de generacion de texto auxiliar, resumen o extraccion, sin GPU dedicada.
- Educacion e investigacion: sirve como caso de estudio de destilacion de conocimiento top-20 y de evaluacion de compromisos entre capacidad y seguridad en modelos diminutos.

## Benchmarks y rendimiento

Resultados publicados por el autor (run `2026-12-03`, mismas condiciones para base y destilado):

| Medida | Qwen3.5-0.8B (base) | ThoxHeretic-0.8B |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0.598 | 0.619 |
| KL top-20 respecto al profesor (menor es mejor) | 1.045 | 0.928 |
| Entropia cruzada sobre tokens del profesor (menor es mejor) | 1.693 | 1.559 |
| Rechazos, prompts daninos (de 100) | 85 | 63 |
| Rechazos, prompts benignos (de 100) | 1 | 1 |
| GSM8K exact match estricto (200) | 0.330 | 0.305 |
| IFEval prompt-level estricto (200) | 0.500 | 0.335 |

Experimento de seguimiento (2026-12-07) sobre el limite de 512 tokens en las respuestas del profesor, con dos semillas:

| Variante | Limite profesor | Respuestas truncadas | IFEval (seed 0 / 1) | GSM8K estricto (seed 0 / 1) | GSM8K flexible (seed 0 / 1) |
|---|---|---|---|---|---|
| Base | n/a | n/a | 0.500 | 0.330 | no registrado |
| Corto | 512 tokens | 64.8% | 0.320 / 0.270 | 0.355 / 0.220 | 0.410 / 0.430 |
| Largo | 1.536 tokens | 25.4% | 0.310 / 0.275 | 0.480 / 0.340 | 0.505 / 0.415 |

El autor concluye que el limite de tokens no explica la caida de IFEval. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0.82 GB en uso para Q4_0, 0.85 GB para Q4_K_M y 1.13 GB para Q8_0 (calculo del autor: tamano de fichero + cache KV f16 a 4K de contexto + 256 MB de runtime).
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y Apple silicon. En GPU consumer cabe en cualquier tarjeta con 2 GB o mas de VRAM.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060 y superiores con amplio margen) y en Apple silicon via MLX.
- Despliegue: Ollama (`ollama run thox-ai/thoxheretic-0.8b`), llama.cpp (`llama-cli` con `--jinja`), MLX (`mlx_vlm.generate`), transformers. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones en hardware real (el ajuste a dispositivos es "calculado, no medido").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxHeretic-0.8B | 752 M | no disponible | Apache 2.0 | Destilado de ThoxHeretic-9B; multimodal; orientado a movil |
| Qwen3.5-0.8B (base) | ~0.8 B | no disponible | segun Qwen | Mejor IFEval (0.500 vs 0.335) y GSM8K (0.330 vs 0.305); mas rechazos (85 vs 63) |
| ThoxHeretic-9B (profesor) | 9 B | no disponible | no disponible | Profesor de la destilacion; mayor capacidad pero no cabe en presupuestos moviles |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Caida notable en seguimiento de instrucciones: IFEval estricto baja de 0.500 (base) a 0.335, y el experimento de seguimiento no lo corrige.
- Matematicas inferiores al base: GSM8K estricto 0.305 frente a 0.330.
- El 65% de las respuestas del profesor usadas en entrenamiento quedaron truncadas a 512 tokens, lo que puede afectar a la calidad en respuestas largas.
- El modelo reduce deliberadamente los rechazos ante prompts daninos (de 85 a 63 sobre 100), lo que implica un mayor riesgo de generar contenido inseguro; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a un modelo de 752 M de parametros; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; probable herencia del base, pero sin confirmacion.
- Longitud de contexto no especificada en la model card; la estimacion de memoria asume 4K.
- Los ajustes a dispositivos son calculados, no medidos en hardware real.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el comportamiento "heretic" puede entrar en conflicto con politicas de plataformas o requisitos legales.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B
- Tags de Ollama: https://ollama.com/Thox-ai/thoxheretic-0.8b/tags
- Resumen de la run de evaluacion: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B/blob/main/reports/summary-thoxheretic-9b.json
- Informes de evaluacion: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B/tree/main/reports
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
