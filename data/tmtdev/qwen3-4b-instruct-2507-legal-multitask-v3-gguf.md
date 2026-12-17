# tmtdev/Qwen3-4B-Instruct-2507-Legal-Multitask-V3-gguf

## Resumen

Qwen3-4B-Instruct-2507-Legal-Multitask-V3-gguf es un ajuste fino del modelo Qwen3-4B-Instruct-2507, especializado en tareas legales de tipo multitarea y distribuido en formato GGUF para su ejecución con llama.cpp y Ollama. Lo publica el usuario tmtdev en Hugging Face, empleando Unsloth para el entrenamiento y la conversión a GGUF.

El modelo parte de la familia Qwen3 de Alibaba, con 4.022.468.096 parámetros totales según los metadatos del Hub (aproximadamente 4.000 millones), lo que lo sitúa en la categoría de modelos pequeños aptos para GPU de consumo. El repositorio ocupa 2,5 GB e incluye una única cuantización Q4_K_M junto con un Modelfile de Ollama.

Su relevancia radica en ofrecer una alternativa ligera y desplegable localmente para tareas legales, aunque la información pública disponible es muy escasa: no se documentan datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507; detalles no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros. La model card indica que el ajuste fino y la conversión a GGUF se realizaron con Unsloth, una librería orientada a entrenamiento eficiente en memoria. No se especifican detalles sobre la arquitectura interna, el número de capas, la dimensión de los embeddings ni si se emplearon técnicas como atención lineal o decodificación especulativa.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset legal utilizado, ni si hubo fases de RLHF, DPO o ajuste supervisado. La nomenclatura "Legal-Multitask-V3" sugiere una versión 3 de un ajuste orientado a múltiples tareas legales, pero no se aporta información verificable sobre dichas tareas.

## Capacidades

- Generación de texto conversacional (el tag "conversational" aparece en los metadatos).
- Ajuste específico para tareas legales de tipo multitarea, según el nombre del modelo; el detalle de las tareas no está disponible.
- Compatibilidad con llama.cpp y Ollama mediante el formato GGUF.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de plantilla de chat mediante la opción `--jinja` en llama-cli.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Asistencia en consultas legales básicas: el modelo puede responder preguntas sobre conceptos jurídicos en conversaciones de un solo turno o multi-turno, aprovechando su ajuste específico en dominio legal.
- Clasificación y resumen de documentos legales: al estar ajustado en tareas legales multitarea, puede emplearse para resumir contratos o extraer cláusulas relevantes en un pipeline local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama en hardware local, permite procesar documentación legal sensible sin enviar datos a servicios externos.
- Prototipado de asistentes jurídicos: su tamaño de 4.000 millones de parámetros y cuantización Q4_K_M facilitan pruebas rápidas en GPU de consumo antes de escalar a modelos mayores.
- Integración en aplicaciones de escritorio: el formato GGUF y el Modelfile de Ollama incluido permiten empaquetar el modelo en herramientas locales de consulta legal.
- Generación de borradores de texto jurídico: puede utilizarse como primer paso para redactar borradores que un profesional revise posteriormente, dado su ajuste en dominio legal.
- Evaluación comparativa de ajustes finos: sirve como referencia para comparar el efecto de ajustes específicos sobre la base Qwen3-4B-Instruct-2507 en tareas legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización Q4_K_M incluida en el repositorio (tamaño del repo: 2,5 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf tmtdev/Qwen3-4B-Instruct-2507-Legal-Multitask-V3-gguf --jinja`), Ollama (Modelfile incluido) y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Legal-Multitask-V3-gguf | 4.022.468.096 | no disponible | no disponible | GGUF (Q4_K_M) | Ajuste legal multitarea de tmtdev |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 millones | no disponible en esta ficha | no disponible en esta ficha | safetensors / GGUF | Modelo base oficial de Alibaba |
| Otros ajustes legales de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de información sobre alternativas equivalentes en la búsqueda realizada.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; debe verificarse antes de cualquier uso comercial.
- No se documentan los idiomas soportados; el ajuste podría degradar el rendimiento multilingüe respecto al modelo base.
- No hay benchmarks publicados, por lo que no es posible evaluar su calidad frente al modelo base ni frente a otros ajustes legales.
- Riesgo de alucinación inherente a modelos de 4.000 millones de parámetros, especialmente en un dominio de alta precisión como el legal.
- El ajuste en dominio legal puede introducir sesgos derivados del dataset de entrenamiento, que no se documenta.
- La longitud de contexto no está indicada; no debe asumirse la del modelo base sin verificación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- Uso en producción: requiere evaluación propia, ya que no hay evidencia pública de rendimiento ni de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tmtdev/Qwen3-4B-Instruct-2507-Legal-Multitask-V3-gguf
- Unsloth (repositorio): https://github.com/unslothai/unsloth
