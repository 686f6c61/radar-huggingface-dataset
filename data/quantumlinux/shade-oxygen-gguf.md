# quantumlinux/shade-oxygen-GGUF

## Resumen

Shade Oxygen 2.1 es un modelo de lenguaje conversacional en español afinado por la comunidad de Quantum Linux a partir de Qwen/Qwen3.5-2B (Apache 2.0) y distribuido en formato GGUF para su uso local con Ollama. El modelo está orientado al día a día: respuestas en castellano y asistencia con el propio sistema operativo Quantum Linux, funcionando íntegramente en el equipo del usuario sin conexión a internet.

El repositorio `quantumlinux/shade-oxygen-GGUF` ofrece los pesos cuantizados a Q4_K_M (1,3 GB), con aproximadamente 1.882 millones de parámetros en el modelo base. Está pensado para integrarse en la aplicación Shade, que construye el prompt con la plantilla ChatML de Qwen; fuera de esa app conviene proporcionar instrucciones de sistema explícitas.

Su relevancia radica en que permite despliegue 100 % local y privado en hardware modesto, con licencia Apache 2.0 y soporte oficial para endpoints compatibles con Ollama. El modelo se publicó el 25 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni «likes» en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parámetros. No se dispone de información detallada sobre el número de capas, dimensiones, mecanismos de atención ni sobre el corpus de entrenamiento utilizado en el ajuste.

La model card indica que el afinado lo realizó la comunidad de Quantum sobre el modelo base de Qwen (Apache 2.0), con el objetivo de responder en español y ayudar con Quantum Linux. No se documentan técnicas de alineación como RLHF, DPO o RL, ni detalles sobre número de tokens de entrenamiento, composición del dataset o innovaciones técnicas adicionales. Tampoco se especifica la longitud de contexto efectiva del modelo. Toda esta información debe considerarse no disponible hasta que el autor publique documentación adicional.

## Capacidades

- Generación de texto conversacional en español, orientada a diálogos multi-turno.
- Asistencia específica sobre Quantum Linux (comandos, configuración, uso del sistema).
- Funcionamiento completamente local y sin conexión, mediante Ollama o motores compatibles con GGUF.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Plantilla de chat ChatML heredada de Qwen (la app Shade la aplica automáticamente).
- Capacidades de razonamiento avanzado, código, matemáticas, tool calling, uso de agentes, visión o audio: no documentadas en la información disponible.

## Casos de uso

- Asistente personal en escritorio Linux: el modelo responde en español a consultas cotidianas dentro de la app Shade, sin enviar datos a la nube, gracias a su ejecución local con Ollama y a un tamaño de 1,3 GB.
- Ayuda interactiva sobre Quantum Linux: el ajuste estáorientado a tareas del sistema operativo, por lo que puede resolver dudas sobre comandos, paquetes y configuración del entorno.
- Privacidad para usuarios domésticos: al ejecutarse en el propio equipo, permite consultar información sensible sin salida de datos a terceros.
- Despliegue en portátiles y equipos sin GPU dedicada: su tamaño y cuantización Q4_K_M permiten inferencia en CPU con requisitos de memoria moderados.
- Integración como chatbot en infraestructura local: el soporte de endpoints compatibles con Ollama facilita exponerlo mediante una API interna.
- Educación y experimentación con ajuste fino comunitario: sirve como ejemplo reproducible de fine-tuning de Qwen3.5-2B para español, bajo licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en Q4_K_M: aproximadamente 1,3 GB de pesos más overhead del runtime; en torno a 2-3 GB totales en práctica.
- GPU recomendadas: no se indica ninguna en la documentación; el modelo está pensado para ejecución local en equipos de consumo.
- Compatibilidad con GPU de consumo: sí, por tamaño y cuantización es apto para GPUs domésticas con 4 GB o más de VRAM; no se detallan modelos concretos.
- Opciones de despliegue: Ollama (`ollama pull hf.co/quantumlinux/shade-oxygen-GGUF:Q4_K_M`) y otros motores compatibles con GGUF (llama.cpp, LM Studio, etc.). vLLM, TGI u otros servidores de alto rendimiento no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Shade Oxygen 2.1 (Q4_K_M) | ~1,88 mil millones | No disponible | Apache 2.0 | GGUF / Ollama | Sin benchmarks publicados |
| Qwen/Qwen3.5-2B (base) | ~1,88 mil millones | No disponible | Apache 2.0 | Pesos originales en el Hub | Sin datos en esta ficha |
| Otros ajustes comunitarios de 2B en español | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Al ser un modelo de ~1,88 mil millones de parámetros, su capacidad de razonamiento complejo, matemáticas y código es previsiblemente limitada frente a modelos de mayor tamaño.
- El ajuste está especializado en español y en Quantum Linux; fuera de ese dominio su comportamiento puede degradarse.
- Fuera de la app Shade, la plantilla ChatML de Qwen no se aplica automáticamente, por lo que conviene proporcionar instrucciones de sistema; de lo contrario las respuestas pueden ser inconsistentes.
- Riesgo de alucinación: no se han publicado evaluaciones, por lo que la fiabilidad factual no está verificada.
- No se documentan sesgos conocidos, pero al no haber evaluación publicada no puede descartarse la presencia de sesgos típicos de los modelos base.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; conviene conservar la licencia y el aviso de copyright del modelo base.
- El repo no registra descargas ni «likes», y no existe documentación sobre entrenamiento, benchmarks ni contexto máximo; debe considerarse un modelo experimental para producción.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/quantumlinux/shade-oxygen-GGUF
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio de Quantum Linux: https://quantumlinux-arch.github.io
- Uso con Ollama: `ollama pull hf.co/quantumlinux/shade-oxygen-GGUF:Q4_K_M`
