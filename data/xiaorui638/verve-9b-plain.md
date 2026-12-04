# xiaorui638/VERVE-9B-plain

## Resumen

VERVE-9B-plain es un ajuste fino del modelo multimodal Qwen3.5-9B desarrollado por el autor xiaorui638 en el marco del proyecto VERVE (Verified Visual Search). El modelo resuelve un problema concreto en busqueda visual: el sesgo de los sistemas multimodales a asumir que el objeto buscado siempre esta presente en la imagen, lo que dispara las alucinaciones. VERVE-Train aplica GRPO (Group Relative Policy Optimization) para entrenar al modelo a verificar la existencia del objetivo antes de responder, y la variante *plain* incorpora consultas negativas durante el entrenamiento.

El checkpoint mantiene la arquitectura, el tokenizer, el processor y la plantilla de chat del modelo base, por lo que es un reemplazo directo en pipelines existentes de Qwen3.5-9B. Cuenta con 9.409.813.744 parametros (9,4 mil millones) y un repositorio de 18,8 GB en safetensors. Su relevancia actual radica en que aborda de forma medible el equilibrio entre capacidad de percepcion y tasa de alucinacion, un eje critico para desplegar modelos de busqueda visual en produccion.

La licencia Apache 2.0 y la compatibilidad con endpoints facilitan su adopcion comercial, aunque el modelo tiene un volumen de descargas muy bajo (30) y no dispone de resultados de benchmarks publicados fuera del paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B); tag de libreria `qwen3_5` |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 18,8 GB |
| Fecha de creacion | 2026-09-04 |
| Ultima actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo conserva integramente la arquitectura del Qwen3.5-9B original, un transformer multimodal disenado para entrada image-text-to-text. No se introduce ninguna modificacion estructural: mismo tokenizer, mismo processor y misma plantilla de chat. El cambio sustancial esta en el procedimiento de ajuste.

El entrenamiento se realiza mediante VERVE-Train, que emplea GRPO para optimizar una recompensa orientada a la verificacion. En lugar de premiar respuestas que localizan el objetivo, el entrenamiento penaliza asumir su presencia cuando no existe. La variante *plain* anade consultas negativas (preguntas sobre objetos ausentes de la imagen) al conjunto de entrenamiento, de modo que el modelo aprende explicitamente a responder que el objetivo no esta presente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Busqueda visual verificada: localiza objetos en imagenes y verifica su existencia antes de responder, reduciendo falsos positivos.
- Respuesta a consultas negativas: capacidad entrenada explicitamente para indicar que un objetivo no aparece en la imagen.
- Generacion de texto y razonamiento multimodal derivados del modelo base Qwen3.5-9B.
- Conversacion multi-turno con imagenes, segun el pipeline image-text-to-text y la plantilla de chat heredada.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite despliegue como API.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de inventario visual: el modelo recibe fotografias de estanterias o almacenes y confirma si un producto concreto esta presente, respondiendo negativamente cuando no lo esta gracias al entrenamiento con consultas negativas.
- Control de calidad en lineas de produccion: se le envian imagenes de piezas y comprueba la presencia de defectos o componentes concretos, reduciendo los falsos positivos tipicos de modelos que asumen la presencia del objetivo.
- Moderacion de contenido con imagenes: verifica si una imagen contiene un elemento prohibido antes de escalar el caso, evitando bloqueos erroneos por alucinacion.
- Asistencia a personas con discapacidad visual: responde a preguntas del tipo "¿hay una salida de emergencia en esta foto?" con verificacion explicita de presencia o ausencia.
- Busqueda en archivos fotograficos: indexa y consulta colecciones de imagenes preguntando por la presencia de objetos concretos, con respuestas fiables sobre ausencias.
- Automatizacion de inspeccion de documentos escaneados: comprueba si un formulario incluye un sello, firma o campo determinado, respondiendo de forma negativa cuando falta.
- Evaluacion comparativa de modelos visuales: al ser un checkpoint de investigacion con variantes hermanas en la coleccion VERVE-Models, sirve como referencia para medir el trade-off percepcion-alucinacion en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2612.00589) y a la coleccion VERVE-Models para consultar las comparaciones entre checkpoints, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (9,4 mil millones de parametros), en FP16 se situaria en torno a 19 GB de pesos, y en cuantizaciones de 8 y 4 bits aproximadamente 9,5 GB y 5 GB respectivamente; estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano, las cuantizaciones de 4 bits podrian caber en GPUs de 8-12 GB, pero no hay validacion oficial.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERVE-9B-plain | 9.409.813.744 | no disponible | Busqueda visual con verificacion (GRPO, consultas negativas) | apache-2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen3.5-9B (base) | 9B (aprox.) | no disponible | Modelo multimodal general | no disponible en la informacion | Hugging Face (modelo base) |
| Otras variantes VERVE | no disponible | no disponible | Variantes del framework VERVE | no disponible | Coleccion VERVE-Models |

No se dispone de datos de rendimiento ni de especificaciones completas de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo esta especializado en busqueda visual verificada; su comportamiento en tareas generales puede diferir del Qwen3.5-9B original.
- Riesgo de alucinacion reducido pero no eliminado: el entrenamiento con consultas negativas mitiga el sesgo de asumir presencia, no lo garantiza al 100 %.
- No hay informacion sobre sesgos demograficos, culturales o de otro tipo en los datos de entrenamiento.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (si el base esta centrado en el) es incierto.
- Longitud de contexto no disponible, lo que impide planificar despliegues con documentos o conversaciones largas.
- Volumen de adopcion muy bajo (30 descargas, 0 likes) y sin validacion externa publicada; conviene evaluarlo en el dominio propio antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado para confirmar que sus terminos son compatibles.
- No se confirma soporte de tool calling, agentes ni modo thinking; no deben asumirse en el diseno del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaorui638/VERVE-9B-plain
- Paper: https://huggingface.co/papers/2612.00589
- Pagina del proyecto: https://sean-xr.github.io/verve_project/
- Codigo: https://github.com/ExplainableML/verve
- Coleccion de modelos VERVE: https://huggingface.co/collections/xiaorui638/verve-models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
