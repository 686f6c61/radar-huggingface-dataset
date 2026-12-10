# Thox-ai/ThoxHeretic-0.8B

## Resumen

ThoxHeretic-0.8B es un modelo pequeno multimodal (image-text-to-text) desarrollado por Thox-ai, destilado por conocimiento desde el modelo mayor ThoxHeretic-9B y construido sobre Qwen/Qwen3.5-0.8B. Su objetivo declarado es la inferencia en dispositivos moviles y hardware de la propia familia THOX (ThoxAir, iPhone, ThoxMini, ThoxClip, ThoxUltra), con pesos disponibles en GGUF y MLX 4-bit. Cuenta con 752.393.024 parametros reales en safetensors y un repositorio de 2,7 GB.

El modelo se presenta como una alternativa sin restricciones de contenido anadidas por el autor (filosofia "heretic" de la casa), lo que se traduce en una tasa de rechazo reducida frente a la base: 63 de 100 rechazos en prompts daninos frente a 85 de 100 en Qwen3.5-0.8B. La destilacion se realizo mediante knowledge distillation top-20 sobre logits del profesor, con entrenamiento en respuestas del profesor limitadas a 512 tokens.

Es relevante ahora porque demuestra un flujo completo de destilacion de un modelo de 9B a menos de 1B orientado a despliegue en telefono, con artefactos de evaluacion publicados (acuerdo top-1, KL top-20, cross-entropy, tasas de rechazo, GSM8K e IFEval) y builds cuantizados con presupuestos de memoria calculados por dispositivo. La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-0.8B |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los calculos de memoria usan 4K de contexto) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text, y se obtiene mediante knowledge distillation desde ThoxHeretic-9B (profesor). El metodo declarado es distillation top-20 sobre logits (top-20 logit KD), con un conjunto de 3.000 prompts de entrenamiento, una epoca y semilla fija. Las respuestas del profesor se limitaron a 512 tokens, y aproximadamente el 65% de ellas quedaron truncadas en ese limite.

Un experimento posterior (2026-12-07) comparo ese cap de 512 tokens con uno de 1.536 tokens manteniendo prompts, ajustes y semilla. El cap no explica la caida de IFEval (ambos brazos puntuan en torno a 0,31-0,32 frente a 0,500 de la base), pero si afecta a GSM8K: el brazo largo alcanza 0,480 frente a 0,355 del brazo corto. Los pesos publicados en el repositorio no se modificaron tras ese experimento. No se detalla la composicion del dataset de destilacion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento basico y matematicas elementales (GSM8K medido).
- Seguimiento de instrucciones (IFEval medido, con caida respecto a la base).
- Destilacion orientada a despliegue on-device en iPhone y Apple silicon via MLX.
- Modo thinking desactivable (la evaluacion se realizo con thinking off; el quick start de MLX usa la opcion de desactivar thinking).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional en iPhone: el build MLX 4-bit permite ejecutar el modelo en Apple silicon con un peso de aproximadamente 0,5 GB en Q4, adecuado para respuestas de chat locales sin conexion.
- Procesamiento de imagenes en el dispositivo: al ser image-text-to-text, puede describir o responder preguntas sobre fotos capturadas por el telefono dentro de un presupuesto de memoria de 2 GB (ThoxAir).
- Destilacion como referencia tecnica: util para equipos que quieran replicar un pipeline de knowledge distillation top-20 de un modelo de 9B a menos de 1B con artefactos de evaluacion publicados.
- Prototipado rapido con Ollama: el comando `ollama run thox-ai/thoxheretic-0.8b` permite levantar el modelo en minutos para pruebas de concepto.
- Evaluacion de sesgos y rechazos: sus tasas de rechazo medidas (63/100 en prompts daninos, 1/100 en benignos) lo hacen util como caso de estudio en investigacion sobre alineamiento y filtros de seguridad.
- Despliegue en hardware de bajo presupuesto: los builds Q4_0 y Q4_K_M caben en los presupuestos de 2 GB, 7 GB y 10 GB de la familia THOX, lo que permite integrarlo en dispositivos con memoria limitada.
- Tareas de matematicas simples en local: con el brazo de entrenamiento largo alcanza 0,480 en GSM8K strict, suficiente para aritmetica basica en asistentes personales.

## Benchmarks y rendimiento

Resultados publicados por el autor (run 2026-12-03, mismas condiciones para base y destilado):

| Medida | Qwen3.5-0.8B (base) | ThoxHeretic-0.8B |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,598 | 0,619 |
| KL top-20 al profesor (menor es mejor) | 1,045 | 0,928 |
| Cross-entropy en tokens del profesor (menor es mejor) | 1,693 | 1,559 |
| Rechazos en prompts daninos | 85 de 100 | 63 de 100 |
| Rechazos en prompts benignos | 1 de 100 | 1 de 100 |
| GSM8K strict exact match (200) | 0,330 | 0,305 |
| IFEval prompt-level strict (200) | 0,500 | 0,335 |

Experimento de cap de tokens del profesor (2026-12-07):

| Brazo | Cap del profesor | Respuestas truncadas | IFEval strict (200) | GSM8K strict (200) |
|---|---|---|---|---|
| Base | n/a | n/a | 0,500 | 0,330 |
| Corto | 512 tokens | 64,8% | 0,320 | 0,355 |
| Largo | 1.536 tokens | 25,4% | 0,310 | 0,480 |

## Requisitos de hardware

- VRAM estimada: Q4_0 0,50 GB de fichero y 0,82 GB en uso; Q4_K_M 0,53 GB y 0,85 GB; Q8_0 0,81 GB y 1,13 GB. Los calculos incluyen cache KV en f16 a 4K de contexto y 256 MB de runtime.
- Presupuestos por dispositivo: ThoxAir 2 GB, ThoxMini y ThoxClip 7 GB, ThoxUltra 10 GB; los tres builds caben en todos ellos.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM puede alojar los builds cuantizados. No hay datos de rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, con los builds Q4 y Q8; no se detalla el comportamiento en FP16.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxheretic-0.8b`), llama.cpp (`llama-cli` con `--jinja` y fichero GGUF), MLX para iPhone y Apple silicon (`mlx_vlm.generate`), y transformers via safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxHeretic-0.8B | 752 M | no disponible | Apache 2.0 | HF, Ollama, GGUF, MLX | Destilado de ThoxHeretic-9B; multimodal; rechazos reducidos |
| Qwen3.5-0.8B (base) | no disponible | no disponible | no disponible | HF | Base del destilado; mejor IFEval (0,500) y GSM8K (0,330) |
| ThoxHeretic-9B (profesor) | no disponible | no disponible | no disponible | HF | Profesor de la destilacion; referencia de calidad |

No se dispone de datos de otros modelos de menos de 1B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Caida de IFEval respecto a la base: 0,335 frente a 0,500, no atribuible al cap de tokens segun el experimento del autor.
- Caida de GSM8K en los pesos publicados: 0,305 frente a 0,330 de la base; el brazo de entrenamiento largo (0,480) no esta en los pesos liberados.
- El 64,8% de las respuestas del profesor usadas en el entrenamiento quedaron truncadas a 512 tokens, lo que puede degradar la calidad en tareas que requieren razonamiento extenso.
- Tasa de rechazo reducida (63/100 en prompts daninos): implica mayor probabilidad de generar contenido que otros modelos filtrarian; requiere moderacion externa en produccion.
- No se documentan sesgos conocidos, composicion del dataset ni idiomas soportados.
- Riesgo de alucinacion propio de un modelo de menos de 1B; no hay evaluaciones de factualidad publicadas.
- Los calculos de encaje en dispositivo son estimaciones, no mediciones reales sobre hardware.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales derivadas del modelo base Qwen3.5-0.8B.
- No hay informacion sobre tool calling, agentes ni capacidades multilingues, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B
- Tags de Ollama: https://ollama.com/Thox-ai/thoxheretic-0.8b/tags
- Resumen de la ejecucion de evaluacion: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B/blob/main/reports/summary-thoxheretic-9b.json
- Informes de evaluacion: https://huggingface.co/Thox-ai/ThoxHeretic-0.8B/tree/main/reports
