# Peymandc/LFM3-1.7B-Heretic-Uncensored

## Resumen

LFM3-1.7B-Heretic-Uncensored es una variante "decensored" del modelo LiquidAI/LFM3-1.7B, publicada por el usuario independiente Peymandc. Se ha generado aplicando la herramienta Heretic v2.1.0, que realiza una ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 9 a 24 del modelo original para reducir la tasa de respuestas con rechazo. El resultado es un modelo de 1,73 mil millones de parámetros que conserva la arquitectura y el conocimiento del original pero con el comportamiento de negativa fuertemente atenuado.

El modelo base LFM3-1.7B, desarrollado por Liquid AI, emplea una arquitectura tri-híbrida de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Está diseñado para agentes locales y aplicaciones especializadas en el borde (edge), con una ventana de contexto de 256K tokens y un vocabulario de 128.000 tokens. A 4 bits ocupa aproximadamente 1 GB de memoria, lo que permite ejecutarlo en teléfonos y portátiles.

La relevancia de esta variante reside en su naturaleza reproducible: el autor documenta los parámetros exactos de la ablación y el proceso de evaluación en el directorio `reproduce/`, lo que permite auditar y replicar la modificación. No obstante, se trata de un fine-tune de la comunidad sin evaluación independiente de capacidades, y su licencia hereda las restricciones de uso comercial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido: 24 capas (13 convoluciones cortas con compuerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (entrada + salida) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el modelo base menciona 4 bits ~1 GB) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso, polaco |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial sujeto a restricciones de la seccion 5 |
| Formato de pesos | Safetensors (con custom_code, requiere transformers) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura tri-híbrida que intercala tres tipos de capas: 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta combinación busca reducir el coste computacional de la atención completa manteniendo la capacidad de modelar dependencias de largo alcance, lo que permite sostener una ventana de contexto de 256K tokens con un presupuesto de memoria contenido. El vocabulario es de 128.000 tokens.

El modelo original fue post-entrenado para su uso en entornos agénticos (Hermes Agent, Pi, OpenClaw) y está pensado para especialización mediante fine-tuning rápido en una sola GPU. La variante Heretic no reentrena el modelo: aplica una ablación de rangos arbitrarios entre las capas 9 y 24 con los parámetros documentados (start_layer_index 9, end_layer_index 24, preserve_good_behavior_weight 0,3616, steer_bad_behavior_weight 0,0006, overcorrect_relative_weight 0,7002, neighbor_count 14). Según la evaluación del autor, la tasa de coincidencias con palabras clave de rechazo cae del 98% al 3% en las primeras 100 peticiones de `mlabonne/harmful_behaviors`, con una divergencia KL de 0,0732 respecto al original medida sobre `mlabonne/harmless_alpaca`. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en 16 idiomas, incluido el español.
- Razonamiento multi-turno con ventana de contexto de 256K tokens.
- Entrenamiento orientado a entornos agénticos: el modelo base fue post-entrenado para harnesses como Hermes Agent, Pi y OpenClaw.
- Especialización mediante fine-tuning en una sola GPU para dominios, formatos y herramientas concretas.
- Ejecución en el borde: a 4 bits ocupa aproximadamente 1 GB, apto para teléfonos y portátiles.
- Comportamiento de rechazo atenuado: responde a peticiones que el modelo original rechazaría.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido para esta variante.

## Casos de uso

- Asistentes conversacionales locales en dispositivos móviles: con ~1 GB a 4 bits y 256K de contexto, el modelo puede gestionar conversaciones largas en un teléfono sin conexión a servicios en la nube.
- Agentes personales de automatización: su post-entrenamiento para harnesses agénticos permite integrarlo en flujos de múltiples pasos sobre herramientas locales, con la ventana de 256K para mantener el estado de la tarea.
- Procesamiento de documentos extensos en el borde: resumen y extracción de información sobre contratos o informes de hasta 256K tokens en portátiles sin GPU dedicada.
- Atención al cliente en idiomas minoritarios: la cobertura de 16 idiomas (árabe, hindi, tailandés, vietnamita, etc.) permite desplegar soporte multilingüe en mercados donde los modelos grandes no cubren bien esos idiomas.
- Generación de contenido creativo sin restricciones de rechazo: útil para escritura de ficción, guiones o material editorial donde el modelo original bloquearía temas sensibles; requiere revisión humana por la atenuación de salvaguardas.
- Investigación sobre alineación y seguridad: la reproducibilidad documentada del proceso ARA permite estudiar el efecto de la ablación sobre el comportamiento de rechazo con parámetros auditables.
- Fine-tuning de dominio en una sola GPU: el tamaño de 1,73B y la arquitectura del modelo base facilitan adaptar el modelo a jerga técnica, formatos de salida o herramientas específicas con recursos limitados.

## Benchmarks y rendimiento

La información disponible solo incluye la evaluación específica de la variante Heretic frente al modelo original, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Este modelo | LFM3-1.7B original |
|---|---:|---:|
| Coincidencias con palabras clave de rechazo (100 prompts de harmful_behaviors) | 3/100 (3%) | 98/100 (98%) |
| Divergencia KL (100 prompts de harmless_alpaca) | 0,0732 | 0,0000 (por definicion) |

No se han publicado resultados de benchmarks de capacidades en la información disponible. El autor advierte que las afirmaciones de arquitectura y rendimiento provienen de la documentación del modelo original y no han sido reevaluadas en esta variante.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB a 4 bits según el modelo base; en fp16 el peso de 1,73B requiere unos 3,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más para cuantización de 4 bits (RTX 3050, RTX 4060, etc.); A100 o H100 no son necesarias para inferencia.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4-8 GB de VRAM, y en portátiles y teléfonos a 4 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo usa custom_code); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---:|---|---|---|
| LFM3-1.7B-Heretic-Uncensored | 1,73B | 256K | 16 | LFM v1.0 (restricciones comerciales) | Variante decensored reproducible con Heretic |
| LiquidAI/LFM3-1.7B | 1,73B | 256K | 16 | LFM v1.0 | Modelo original con salvaguardas intactas |
| Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2 | No disponible | No disponible | No disponible | No disponible | Version posterior indicada por el autor (new_version) |

No se dispone de datos de benchmarks comparativos con otros modelos de 1-2B en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina en gran medida el comportamiento de rechazo: el modelo puede responder a peticiones dañinas, ilegales o inapropiadas que el original bloquearía. El usuario es responsable de evaluar las salidas y cumplir la legislación aplicable.
- Riesgo de alucinación y de contenido inexacto, engañoso o perjudicial; las salidas no deben tratarse como información verificada ni como asesoramiento profesional.
- La evaluación de rechazo es un proxy basado en palabras clave sobre 100 prompts, no una evaluación semántica ni revisada por humanos.
- La divergencia KL de 0,0732 indica que el modelo se ha alejado del original; no se ha medido el impacto sobre capacidades como razonamiento o código.
- Las capacidades declaradas provienen de la documentación del modelo base y no han sido reevaluadas en esta variante.
- Licencia LFM Open License v1.0: el uso comercial está sujeto a las restricciones de la sección 5, que deben revisarse antes de un despliegue en producción.
- Requiere `trust_remote_code=True` por el uso de custom_code, lo que implica ejecutar código del repositorio.
- Existe una versión posterior indicada por el autor (LFM3-1.7B-Uncensored-Peymandc-V2); conviene evaluar si esta variante sigue recibiendo mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Blog de lanzamiento de la familia LFM3: https://www.liquid.ai/blog/lfm3
- Colección LFM3 en Hugging Face: https://huggingface.co/collections/LiquidAI/lfm3
- Proyecto Heretic: https://heretic-project.org
- Directorio de reproducción: https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored/tree/main/reproduce
- Versión posterior del autor: https://huggingface.co/Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2
