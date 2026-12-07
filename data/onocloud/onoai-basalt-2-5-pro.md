# onocloud/onoai-basalt-2.5-pro

## Resumen

OnoAI Basalt 2.5 Pro es un modelo de generación de texto especializado en código y entornos ERP, desarrollado por OnoCloud bajo su licencia propietaria "OnoCloud Sovereign License". Se construye a partir de un ajuste fino del modelo Qwen2.5-Coder-7B-Instruct (en su variante cuantizada a 4 bits de Unsloth) y se distribuye en formato safetensors con la librería propietaria `basalt`. El modelo está etiquetado como "soberano" y "empresarial", lo que sugiere un enfoque en despliegues controlados y cumplimiento normativo dentro de organizaciones.

Con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones), se posiciona en la categoría de modelos de tamaño medio, adecuado para inferencia en hardware de gama alta consumer o GPUs de centro de datos de una sola unidad. El repositorio ocupa 29,4 GB, lo que indica que los pesos se distribuyen probablemente en precisión completa (fp16/bf16) o en múltiples archivos safetensors.

La relevancia actual del modelo radica en su especialización vertical: frente a modelos generalistas, Basalt 2.5 Pro declara capacidades orientadas a código y ERP, un nicho donde los equipos de desarrollo empresarial necesitan asistentes que comprendan dominios de negocio específicos. Sin embargo, la información pública disponible es muy limitada: no hay model card extendida, benchmarks publicados ni documentación técnica accesible sin aceptar las condiciones de acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2, según tag `qwen2`) |
| Parametros totales | 7.615.616.512 (≈7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base se distribuye en bnb-4bit, pero no se confirman cuantizaciones del modelo final) |
| Idiomas soportados | Inglés (`en`); el tag `ar` aparece pero no se confirma árabe en la información de idiomas |
| Licencia | OnoCloud Sovereign License (propietaria, `license:other`) |
| Formato de pesos | Safetensors |
| Libreria | `basalt` (propietaria) |
| Acceso | Restringido (gated) |
| Tamano del repo | 29,4 GB |
| Pipeline | text-generation |
| Modelo base | unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, según el tag `qwen2` y el modelo base declarado (Qwen2.5-Coder-7B-Instruct). Qwen2.5-Coder-7B emplea atención con RoPE, normalización RMSNorm y activación SwiGLU, con un diseño estándar de transformer denso. El ajuste fino se realizó presumiblemente sobre la variante cuantizada a 4 bits de Unsloth, lo que sugiere un proceso de entrenamiento eficiente en memoria (QLoRA o similar), aunque no se documenta el método exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. La librería `basalt` es propietaria y no está documentada públicamente en la información proporcionada. Tampoco se confirman innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. La etiqueta `onospark` podría referirse a un componente o framework interno de OnoCloud, pero no hay detalles disponibles.

## Capacidades

- Generación de texto conversacional en inglés.
- Especialización declarada en código (tag `code`) y entornos ERP (tag `erp`).
- Orientación a uso empresarial y despliegue "soberano" (tag `sovereign`, `enterprise`).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: solo inglés confirmado; el tag `ar` no se traduce en soporte documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Integración con la librería propietaria `basalt` y posible ecosistema `onospark`.

## Casos de uso

- Asistencia en desarrollo sobre sistemas ERP: el modelo puede generar y explicar código de integración con plataformas ERP, gracias a su ajuste específico sobre Qwen2.5-Coder y su etiqueta `erp`. Adecuado para equipos que trabajan con módulos de negocio (facturación, inventario, contabilidad).
- Autocompletado y generación de código en IDE: al derivar de Qwen2.5-Coder-7B, mantiene capacidades sólidas de generación de código en múltiples lenguajes, útil para asistentes integrados en editores.
- Documentación técnica automatizada: generación de docstrings, comentarios y documentación de APIs internas a partir de código fuente, aprovechando el contexto conversacional del modelo.
- Chatbot interno de soporte a desarrolladores: despliegue dentro de la infraestructura de la organización (dado el carácter "soberano") para responder dudas sobre APIs y procedimientos internos sin enviar datos a terceros.
- Migración y refactorización de código legacy: el modelo puede proponer transformaciones y explicar diferencias entre versiones de código, útil en proyectos de modernización de sistemas ERP.
- Generación de consultas y scripts de base de datos: creación de SQL y scripts de automatización para tareas de integración de datos empresariales.
- Evaluación controlada en entornos regulados: su licencia propietaria y acceso restringido permiten a las organizaciones negociar términos de uso compatibles con requisitos de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~7,6 B parámetros, en fp16/bf16 requiere aproximadamente 15-16 GB de VRAM; en cuantización 8 bits, ~8-9 GB; en 4 bits, ~4-5 GB (estimaciones basadas en el tamaño, no confirmadas para este modelo).
- GPU recomendadas: A100 40GB, H100, L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantizaciones.
- Cabe en GPU consumer: sí, en RTX 4090 en fp16 y en GPUs con 8-12 GB usando cuantización (si se publican pesos GGUF, no confirmado).
- Opciones de despliegue: la librería `basalt` es propietaria; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. El acceso restringido limita la evaluación de opciones estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Especializacion |
|---|---|---|---|---|---|
| OnoAI Basalt 2.5 Pro | ≈7,6 B | No disponible | OnoCloud Sovereign (propietaria) | Restringido | Código + ERP |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 tokens (según model card pública de Qwen) | Apache 2.0 | Abierto | Código |
| CodeLlama-7B-Instruct | 6,7 B | 16.384 tokens | Llama 2 Community | Abierto | Código |
| DeepSeek-Coder-6.7B-Instruct | 6,7 B | 16.384 tokens | DeepSeek License | Abierto | Código |

La comparativa se basa en características públicas de los modelos alternativos; los datos de contexto y rendimiento de Basalt 2.5 Pro no están disponibles. Frente a sus alternativas abiertas, la principal diferencia es la licencia propietaria y el acceso restringido, que limitan la reproducibilidad y la comparación directa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que impide su uso sin aprobación explícita de OnoCloud.
- Licencia propietaria: la OnoCloud Sovereign License puede imponer restricciones al uso comercial, redistribución o despliegue; es imprescindible revisar los términos antes de usarlo en producción.
- Idiomas: solo inglés confirmado; no apto para aplicaciones en castellano u otros idiomas sin evaluación previa.
- Sesgos: no documentados; al derivar de Qwen2.5-Coder, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: no evaluado; como todo modelo generativo, puede producir código o afirmaciones incorrectas, especialmente en dominios ERP específicos.
- Contexto: longitud no disponible, lo que dificulta planificar casos de uso con documentos largos.
- Ecosistema propietario: la librería `basalt` y el posible framework `onospark` no están documentados públicamente, lo que eleva el coste de integración.
- Sin benchmarks: no hay evidencia pública de rendimiento que respalde las afirmaciones de especialización.
- Madurez: con 62 descargas y 0 likes, el modelo tiene muy poca adopción y validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-basalt-2.5-pro
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
