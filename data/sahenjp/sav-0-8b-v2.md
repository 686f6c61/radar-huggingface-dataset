# sahenjp/Sav-0.8B-v2

## Resumen

Sav-0.8B-v2 es un modelo de decisión ligero de tipo "System-1" desarrollado por sahenjp, construido mediante ajuste fino completo (SFT) sobre Qwen/Qwen3.5-0.8B. Su propósito no es generar texto libre, sino responder preguntas estructuradas de tres tipos —`Noul` (probabilidad binaria), `Choice` (categoría) y `Score` (rúbrica ordenada)— en un único pase hacia delante. Esto lo convierte en un componente especializado para tomar decisiones rápidas y calibradas dentro de pipelines de agentes, en lugar de un modelo conversacional generalista.

El modelo se entrena con una combinación de SFT de parámetros completos, RLCD (Reinforcement Learning from Contrastive Data) y WiSE-FT con `alpha=0.40`, además de una calibración de temperatura por primitiva. Incorpora destilación de profesor desde agentscope-ai/Piccolo-4B. Con 752 millones de parámetros (según safetensors) y un tamaño de repositorio de 1,4 GB, está pensado para despliegue local en hardware modesto mediante llama.cpp y GGUF.

Es relevante ahora porque ofrece una alternativa determinista y calibrada (ECE de 0,0209 en validación) frente al uso de LLM generativos para tareas de clasificación y puntuación, reduciendo latencia y coste. Su licencia Apache-2.0 y su compatibilidad con endpoints facilitan su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (774,2 MiB), Q4_K_M (509,9 MiB) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors (merged) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen/Qwen3.5-0.8B y se somete a un ajuste fino de parámetros completos (full-parameter SFT) orientado a la formulación de decisiones estructuradas. Sobre esa base se aplica RLCD (aprendizaje por refuerzo a partir de datos contrastivos) y una fusión de pesos WiSE-FT con `alpha=0.40`, que combina los pesos ajustados con los originales para preservar capacidades del modelo base y mejorar la robustez.

La innovación principal es la calibración de temperatura por primitiva (`calibration.json` incluido en el repositorio), que ajusta la confianza de las salidas `Noul`, `Choice` y `Score` de forma independiente. Además, se emplea destilación de profesor desde agentscope-ai/Piccolo-4B. El resultado es un modelo que no genera texto libre, sino que emite respuestas estructuradas en un único pase, lo que reduce latencia y variabilidad.

## Capacidades

- Respuesta a preguntas binarias (`Noul`) con probabilidad calibrada.
- Clasificación categórica (`Choice`) en un solo pase.
- Puntuación según rúbrica ordenada (`Score`).
- Decisiones calibradas (ECE de 0,0209 en validación retenida).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: el modelo actúa como componente de decisión "System-1" dentro de sistemas de agentes, con un modelo "System-2" asociado (Sav-4B-v2).
- Capacidades multilingües limitadas a inglés y japonés.
- Sin generación de texto libre; no se documenta modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de peticiones en agentes: el modelo decide en un único pase a qué herramienta o subagente derivar una consulta, usando la primitiva `Choice` con calibración para umbralizar la confianza.
- Moderación de contenido binaria: clasifica entradas como seguras o no seguras mediante `Noul`, con la calibración de temperatura que permite fijar umbrales de rechazo fiables.
- Puntuación de calidad en pipelines de datos: asigna `Score` según rúbrica ordenada para filtrar o priorizar muestras antes de entrenamiento o publicación.
- Verificación de pasos en agentes multi-paso: dada una acción propuesta, evalúa con `Noul` si es correcta antes de ejecutarla, actuando como guardarraíl de bajo coste.
- Clasificación de intención en asistentes conversacionales en inglés y japonés: usa `Choice` para mapear la consulta a una categoría de intención con latencia mínima.
- Despliegue local en edge: gracias a sus cuantizaciones Q4_K_M (509,9 MiB) y Q8_0 (774,2 MiB) y a llama.cpp, puede ejecutarse en dispositivos con recursos limitados para decisiones en tiempo real.
- Evaluación automática de respuestas en pipelines de CI: puntúa salidas de otros modelos con `Score` para detectar regresiones antes de desplegar.

## Benchmarks y rendimiento

| Metrica | Q8_0 |
|---|---:|
| Precisión oficial JevBench-231 | 69,26% (160/231) |
| Benchmark de 60 ítems (seguridad / NSFW / JA / agente) | 96,67% (58/60) |
| ECE calibrado en validación retenida | 0,0209 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB con Q8_0 y 0,5 GB con Q4_K_M, más overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: llama.cpp / `llama-server` (soporte oficial), GGUF; integración con endpoints compatibles. No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; el diseño de un único pase sugiere baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sav-0.8B-v2 | 752 M | no disponible | Apache-2.0 | Modelo de decisión System-1 calibrado |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Modelo generativo generalista del que deriva |
| sahenjp/Sav-4B-v2 | ~4 B | no disponible | Apache-2.0 | Compañero System-2 del mismo autor |

No se dispone de datos de rendimiento comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni conversación abierta; solo respuestas estructuradas `Noul`, `Choice` y `Score`.
- Idiomas limitados a inglés y japonés; el castellano no está soportado explícitamente.
- Longitud de contexto no documentada, lo que impide planificar entradas largas con garantías.
- Riesgo de alucinación reducido por el formato estructurado, pero la calibración depende de `calibration.json`; su omisión degrada la fiabilidad de las probabilidades.
- Sesgos: no documentados en la información disponible; al derivar de Qwen3.5-0.8B puede heredar sesgos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del profesor (Piccolo-4B), ambos Apache-2.0.
- Repositorio con 0 descargas y 0 likes: ecosistema y validación externa muy limitados; usar con cautela en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/sahenjp/Sav-0.8B-v2
- Repositorio de código y serving: https://github.com/sahenjp/sav
- Modelo System-2 asociado: https://huggingface.co/sahenjp/Sav-4B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor de destilación: https://huggingface.co/agentscope-ai/Piccolo-4B
