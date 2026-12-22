# VcherifFIT/stark-3b

## Resumen

Stark 3B es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,1B) desarrollado por VcherifFIT (Victor) y publicado en Hugging Face. Se trata de un ajuste fino orientado a asistente conversacional en español, con personalidad inspirada en Tony Stark, pensado para ciencia, tecnología y programación. El modelo está diseñado para funcionar como el núcleo de una aplicación de escritorio con voz, por lo que sus respuestas priorizan la brevedad y la aptitud para síntesis de voz.

El modelo se distribuye únicamente en formato GGUF con cuantización Q4_K_M (unos 1,9 GB) y una configuración de Ollama (`Modelfile`), lo que facilita su despliegue local. Soporta function calling mediante un servidor MCP de sistema de archivos, con la regla explícita de no inventar contenido de archivos y consultar primero la herramienta. Su ventana de contexto es de 8192 tokens, adecuada para historial de conversación y memoria a largo plazo con PostgreSQL y pgvector.

Su relevancia radica en ser un ejemplo de ajuste fino pequeño, en español y con soporte de herramientas, orientado a despliegue en hardware de consumo. La licencia es no comercial (Qwen Research License), lo que restringe su uso en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Qwen, según la licencia; arquitectura base no especificada) |
| Parametros totales | 3.085.938.688 (~3,1B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Español (es) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura base del modelo; únicamente indica que está construido sobre Qwen ("Built with Qwen") y distribuido bajo la Qwen Research License. No se especifica si se trata de un transformer denso estándar ni se aportan datos sobre atención, positional encoding u otras innovaciones.

El entrenamiento consistió en un ajuste fino con QLoRA en precisión 4-bit NF4, con LoRA de rango r=16 y alpha=32, durante 3 épocas, sobre un dataset propio de conversaciones con la personalidad de Stark. Posteriormente se cuantizó a GGUF Q4_K_M. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en español, con respuestas breves aptas para síntesis de voz.
- Explicación de conceptos de ciencia, tecnología y programación.
- Soporte de tool calling / function calling mediante un servidor MCP de sistema de archivos (leer, listar, crear, mover y buscar archivos).
- Regla de comportamiento para herramientas: consultar primero la herramienta y responder solo con lo devuelto, sin inventar contenido de archivos.
- Mantenimiento de contexto multi-turno con ventana de 8192 tokens.
- Integración con memoria a largo plazo mediante PostgreSQL y pgvector (a nivel de aplicación, no del modelo).
- Personalidad definida (tono ingenioso, directo, con humor) configurada en el `Modelfile`.
- No se documentan capacidades de visión, audio, razonamiento matemático avanzado ni modo de razonamiento explícito.

## Casos de uso

- Asistente de escritorio con voz: el modelo genera respuestas cortas y claras pensadas para ser leídas por un motor de síntesis de voz, lo que encaja con su diseño original en la aplicación Stark.
- Gestión de archivos por lenguaje natural: gracias al tool calling sobre un servidor MCP de sistema de archivos, el usuario puede pedir "lista los archivos de esta carpeta" o "mueve este archivo a Documentos" y el modelo invoca la herramienta correspondiente.
- Tutor de programación en español: explica funciones, recursividad y conceptos de código con un tono accesible, adecuado para estudiantes hispanohablantes.
- Chatbot de divulgación científica: responde preguntas sobre ciencia y tecnología en español con respuestas breves, útil en interfaces de voz o asistentes embebidos.
- Asistente personal con memoria: combinado con PostgreSQL y pgvector en la capa de aplicación, puede recordar preferencias y conversaciones previas dentro de la ventana de 8192 tokens.
- Despliegue local en equipos modestos: al distribuirse en GGUF Q4_K_M (~1,9 GB), puede ejecutarse con Ollama en portátiles sin GPU dedicada, sirviendo como asistente offline.
- Integración vía API compatible con OpenAI: el endpoint de Ollama expone `/v1/chat/completions`, lo que permite conectarlo a clientes y frameworks existentes sin adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB con cuantización Q4_K_M (pesos ~1,9 GB más overhead de contexto de 8192 tokens).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más de VRAM es suficiente (por ejemplo, RTX 3050, RTX 4060, GTX 1660).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (soporte oficial mediante `Modelfile`), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF. El autor documenta el uso con Ollama y su API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Stark 3B | ~3,1B | 8192 | Español | Qwen Research (no comercial) | GGUF Q4_K_M | Ajuste fino con personalidad y tool calling MCP |
| Qwen2.5-3B | ~3,1B | 32K (según versión) | Multilingüe | Apache 2.0 / Qwen (según variante) | Safetensors, GGUF | Modelo base de la familia Qwen; más contexto y licencia permisiva en algunas variantes |
| Llama 3.2 3B | ~3,2B | 128K | Multilingüe | Llama Community License | Safetensors, GGUF | Mayor contexto; licencia con restricciones para grandes empresas |
| Gemma 2 2B | ~2,6B | 8K | Multilingüe | Gemma Terms of Use | Safetensors, GGUF | Tamaño similar; licencia con condiciones de uso |

Nota: los datos de los modelos comparables corresponden a información general de sus familias y pueden variar según la versión concreta; no se dispone de comparativas de rendimiento publicadas para Stark 3B.

## Limitaciones y advertencias

- Modelo pequeño (3,1B): puede equivocarse en datos concretos y en razonamientos largos; el propio autor recomienda verificar la información importante.
- Riesgo de alucinación en preguntas factuales; el autor mitiga el riesgo en el uso de herramientas obligando a consultar primero la herramienta, pero no hay garantía general.
- Solo soporta español; no se documenta multilingüismo.
- Ventana de contexto limitada a 8192 tokens, inferior a la de modelos comparables de la misma familia.
- Licencia Qwen Research: uso no comercial; no apto para producción comercial sin autorización.
- Única cuantización publicada (Q4_K_M); no hay versiones en safetensors ni cuantizaciones alternativas.
- El mensaje de sistema del `Modelfile` hace referencia a rutas de Linux del creador; debe adaptarse al equipo del usuario antes de usar las herramientas de archivos.
- Sin benchmarks publicados, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/VcherifFIT/stark-3b
- Licencia Qwen Research: https://huggingface.co/VcherifFIT/stark-3b/blob/main/LICENSE (referenciada en la model card)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
