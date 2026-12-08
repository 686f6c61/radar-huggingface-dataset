# Shrijanagain/SPEED-2-BLEND-SFT

## Resumen

SPEED-2-BLEND-SFT es un ajuste fino completo (full fine-tune) del modelo Speed-2, una arquitectura MoE personalizada de 746 millones de parámetros totales desarrollada por el autor Shrijanagain. El modelo parte de un checkpoint previo de Speed-2 y se entrena durante 3000 pasos con un tamaño de batch de 48 sobre una mezcla de seis conjuntos de datos que combina datos de instrucciones generales, matemáticas con cadena de pensamiento, razonamiento y contenido en hindi.

El interés del modelo reside en su naturaleza experimental: se trata de un MoE de tamaño reducido (746M parámetros totales, con un número de parámetros activos no especificado en la información disponible) entrenado con un blend heterogéneo que mezcla QWE, Sample-Recipe-6, una destilación de Qwen3.8-27B, BhashaKritika (hindi), NuminaMath-CoT y reasoning_tulu_580k. Esto sugiere un intento de cubrir simultáneamente instrucciones, matemáticas, razonamiento multi-paso y multilingüismo con un presupuesto de cómputo limitado.

La relevancia es acotada: el repositorio no declara licencia, idiomas soportados ni pipeline, y no cuenta con descargas ni likes en el momento de la consulta. Es un artefacto de investigación publicado en Hugging Face con código personalizado (`custom_code`), lo que implica que requiere confiar en la implementación del autor para cargarlo. No dispone de model card extensa ni de evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE personalizada (custom_code), base Speed-2 |
| Parametros totales | 746.280.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible (el blend incluye hindi, pero no se declara cobertura oficial) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,5 GB |
| Pasos de entrenamiento | 3000, batch 48 |
| Hardware de entrenamiento | GPUs serverless de Databricks |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Speed-2, descrito por el autor como un MoE personalizado de 746M parámetros. Al tratarse de una arquitectura con `custom_code`, la carga requiere el código remoto del repositorio; no se detalla el número de expertos, el enrutador ni la proporción de parámetros activos por token. Tampoco se especifica la longitud de contexto nativa ni la composición exacta del tokenizador.

El entrenamiento consistió en 3000 pasos con batch de 48 sobre una mezcla de seis datasets: QWE (train_500k), Sample-Recipe-6, Qwen3.8-27B-Distill, BhashaKritika (hindi), NuminaMath-CoT y reasoning_tulu_580k. El formato de chat empleado es `### User:` / `### Assistant:`. No se indica si hubo RLHF, DPO u otra fase de alineación posterior al SFT, ni el número total de tokens vistos. El blend mezcla instrucciones generales, recetas, destilación de un modelo grande, matemáticas con CoT y razonamiento, lo que apunta a un objetivo de cobertura amplia más que a una especialización.

## Capacidades

- Generación de texto conversacional con plantilla de chat `### User:` / `### Assistant:`.
- Razonamiento matemático con cadena de pensamiento, por la inclusión de NuminaMath-CoT en el blend.
- Razonamiento multi-paso, por la inclusión de reasoning_tulu_580k.
- Instrucciones generales, por QWE y Sample-Recipe-6.
- Capacidad multilingüe parcial hacia hindi, por BhashaKritika; no se declara cobertura oficial de idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible; el blend incluye datos CoT, pero no se documenta un modo de razonamiento separado.
- Visión y audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: con 746M parámetros totales y pesos de 1,5 GB, el modelo puede desplegarse en una sola GPU para experimentar con la plantilla `### User:` / `### Assistant:` en entornos de investigación.
- Investigación sobre mezclas de datos: el blend de seis datasets permite estudiar cómo interactúan instrucciones generales, matemáticas CoT y razonamiento en un MoE pequeño, comparando ablaciones del mismo checkpoint base.
- Generación de razonamiento matemático paso a paso: los datos NuminaMath-CoT del entrenamiento lo hacen adecuado para probar respuestas con cadena de pensamiento en problemas de nivel escolar y competición, siempre validando los resultados.
- Experimentos multilingües hindi-inglés: la inclusión de BhashaKritika permite evaluar la transferencia de un modelo pequeño a hindi, aunque sin garantías de calidad declaradas.
- Destilación y estudio de MoE de bajo coste: sirve como referencia para analizar el comportamiento de un MoE de 746M parámetros frente a modelos densos del mismo orden en tareas de instrucción.
- Base para ajustes finos posteriores: al ser un checkpoint SFT con licencia no declarada, puede usarse en investigación interna como punto de partida para LoRA o SFT específicos de dominio, verificando antes las condiciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5 GB para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,8-1 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,4-0,5 GB para pesos, aunque no hay GGUF publicado y requeriría conversión manual.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) debería bastar para inferencia en precisión completa; A100 o H100 no son necesarias por tamaño.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 24 GB.
- Opciones de despliegue: al usar `custom_code`, la carga estándar requiere `trust_remote_code=True` en Transformers; vLLM, TGI o llama.cpp no están confirmados para esta arquitectura y probablemente requieran adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SPEED-2-BLEND-SFT | 746M (MoE) | no disponible | no disponible | Hugging Face, custom_code |
| Qwen2.5-0.5B-Instruct | 494M (denso) | 32K | Apache 2.0 | Hugging Face, ampliamente soportado |
| SmolLM2-1.7B-Instruct | 1,7B (denso) | 8K | Apache 2.0 | Hugging Face, GGUF y vLLM |
| TinyLlama-1.1B-Chat | 1,1B (denso) | 2K | Apache 2.0 | Hugging Face, GGUF y Ollama |

La comparación es aproximada: SPEED-2-BLEND-SFT es un MoE experimental sin evaluación publicada ni licencia declarada, mientras que las alternativas son modelos densos con soporte de ecosistema, cuantizaciones oficiales y benchmarks públicos. Para producción, las alternativas ofrecen menores riesgos legales y operativos; SPEED-2-BLEND-SFT es más adecuado para investigación sobre arquitecturas MoE y mezclas de datos.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Arquitectura `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y auditar el repositorio antes de cargarlo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni otras tareas.
- Sin idiomas declarados: la cobertura multilingüe es incierta pese a incluir hindi en el blend.
- Riesgo de alucinación: al ser un modelo de 746M parámetros ajustado con SFT, la fiabilidad factual es limitada y requiere verificación.
- Contexto desconocido: no se documenta la ventana máxima, lo que dificulta planificar conversaciones largas o RAG.
- Sin cuantizaciones oficiales: la conversión a GGUF o AWQ para despliegue ligero correría por cuenta del usuario.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Fecha de creación futura en los metadatos (2026-12-07): conviene verificar la integridad y procedencia del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Shrijanagain/SPEED-2-BLEND-SFT
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
