# spentfor/spentfor-intelligence

## Resumen

Spentfor Intelligence es un modelo de lenguaje en formato GGUF publicado por el usuario spentfor, diseñado como asistente conversacional que se ejecuta íntegramente en el dispositivo (on-device), concretamente en teléfonos móviles, para la aplicación Spentfor. El modelo deriva de Qwen3-0.6B del equipo Qwen, mantiene la licencia Apache 2.0 y se distribuye como un único archivo GGUF de 610 MB con SHA-256 verificado.

El repositorio ocupa 1,3 GB y los metadatos del Hub indican 596.049.920 parámetros de pesos completos, coherentes con un modelo de la familia 0.6B. La propuesta es un asistente ligero y privado: la aplicación descarga el archivo una sola vez, cuando la persona usuaria lo elige, y toda la inferencia ocurre localmente sin enviar datos personales al repositorio ni a servidores externos.

Su relevancia radica en el patrón de despliegue: un modelo pequeño, cuantizado en GGUF y empaquetado para consumo en móvil, con etiquetas de compatibilidad con endpoints y orientación conversacional. No hay información pública sobre benchmarks, idiomas soportados ni detalles de entrenamiento más allá de la filiación con Qwen3-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-0.6B (transformer); detalles internos no disponibles |
| Parametros totales | 596.049.920 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantización concreta no especificada; archivo de 610 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-0.6B, desarrollado por el equipo Qwen y publicado bajo Apache 2.0. La model card no documenta el proceso de ajuste realizado por spentfor: no se especifica si hubo fine-tuning supervisado, RLHF, DPO ni qué datos se emplearon. Tampoco se detalla la arquitectura interna más allá de la herencia de Qwen3-0.6B.

La única innovación operativa documentada es el empaquetado: un GGUF único de 610 MB con hash SHA-256 publicado, pensado para descarga de una sola vez en el móvil y ejecución local. No se mencionan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto de carácter conversacional, según la etiqueta `conversational` del repositorio.
- Ejecución on-device en teléfono móvil, sin envío de datos personales a servidores.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Visión, audio o modo de pensamiento explícito: no disponible.

## Casos de uso

- Asistente personal en la app Spentfor: el modelo gestiona conversaciones con la persona usuaria dentro de la aplicación, ejecutándose en el propio teléfono para evitar el envío de datos personales a la nube.
- Procesamiento de consultas sensibles en local: al no salir los datos del dispositivo, es adecuado para preguntas sobre información personal o financiera que la persona usuaria no querría transmitir a un servicio externo.
- Funcionamiento sin conexión: al residir el GGUF en el almacenamiento del móvil, el asistente puede responder en escenarios sin cobertura o con conectividad intermitente.
- Despliegue embebido en aplicaciones móviles: su tamaño de 610 MB y su formato GGUF permiten integrarlo mediante runtimes de inferencia local en iOS y Android.
- Clasificación y respuestas cortas en flujos de la app: tareas de respuesta breve o resumen de entradas del usuario dentro de la interfaz de Spentfor.
- Prototipado de asistentes privados: como base para desarrolladores que quieran un asistente conversacional pequeño con licencia Apache 2.0 y ejecución local, partiendo de la familia Qwen3-0.6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo GGUF ocupa 610 MB, por lo que la inferencia requiere del orden de 0,6 a 1 GB de memoria según el runtime y el contexto.
- GPU recomendadas: no disponible; el caso de uso declarado es ejecución en CPU de teléfono móvil.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: runtimes compatibles con GGUF (por ejemplo, llama.cpp y derivados) en el dispositivo; no se documentan opciones de servidor como vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spentfor Intelligence | 596.049.920 | No disponible | Apache 2.0 | GGUF | Derivado de Qwen3-0.6B, on-device |
| Qwen3-0.6B | 0.6B (familia) | No disponible en esta ficha | Apache 2.0 | Safetensors / GGUF (según distribución) | Modelo base del que deriva |
| Alternativas de 0.5B-1B on-device | No disponible | No disponible | Variable | GGUF | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo ni sobre la composición de los datos de ajuste.
- Riesgo de alucinación no evaluado: no se publican benchmarks ni evaluaciones de fiabilidad.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; al derivar de Qwen3-0.6B, deben respetarse también las condiciones de ese modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del rendimiento ni de la calidad del ajuste.
- La model card no detalla el proceso de cuantización ni la configuración de inferencia recomendada, lo que dificulta reproducir resultados en producción.
- El caso de uso declarado es específico de la app Spentfor; su comportamiento fuera de ese dominio no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/spentfor/spentfor-intelligence
- Modelo base referenciado: Qwen3-0.6B del equipo Qwen (no se proporciona URL en la información disponible)
