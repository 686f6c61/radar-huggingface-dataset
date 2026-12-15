# shahji007/multicrm-script-writer-gguf

## Resumen

`multicrm-script-writer-gguf` es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3B) derivado de Qwen2.5-3B-Instruct y ajustado mediante fine-tuning por el usuario shahji007, con el objetivo aparente de especializarse en la redacción de guiones o scripts para CRM (Customer Relationship Management), según se deduce del nombre del repositorio. El modelo se distribuye exclusivamente en formato GGUF, listo para su uso con llama.cpp y con un Modelfile de Ollama incluido para despliegue sencillo.

El ajuste fino y la conversión a GGUF se realizaron con Unsloth, una herramienta que acelera el fine-tuning de modelos de lenguaje y su exportación a formatos cuantizados. La única cuantización disponible en el repositorio es `Q4_K_M`, con un tamaño de repositorio de 1.9 GB, lo que lo hace adecuado para ejecución en hardware de consumo.

El modelo es relevante principalmente para desarrolladores que necesiten un asistente conversacional especializado en tareas de CRM y que prefieran un despliegue local ligero. No obstante, la ausencia de licencia declarada, de benchmarks publicados y de documentación detallada sobre el dataset de entrenamiento limita seriamente su evaluación rigurosa y su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, según las etiquetas del repositorio (`qwen2`) y el nombre del archivo (`Qwen2.5-3B-Instruct.Q4_K_M.gguf`), lo que indica que parte de la familia Qwen2.5-3B-Instruct de Alibaba. Se trata de un transformer decoder-only de aproximadamente 3.000 millones de parámetros. El fine-tuning se realizó con Unsloth, según la model card, y posteriormente se convirtió a formato GGUF para su uso con llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning, ni si se aplicaron técnicas de RLHF, DPO u otras. La model card no documenta innovaciones técnicas adicionales ni detalles del proceso de ajuste más allá de la mención a Unsloth.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja` en llama-cli).
- Redacción de guiones o scripts orientados a CRM, según el nombre del modelo y su propósito declarado.
- Capacidad de razonamiento y generación de código heredada de la base Qwen2.5-3B-Instruct (no verificada en esta versión ajustada).
- Soporte multilingüe heredado de Qwen2.5 (no documentado en la model card).
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Redacción de guiones para llamadas comerciales y seguimiento de clientes: el modelo puede generar scripts de conversación para equipos de ventas o atención al cliente en flujos de CRM, aprovechando su ajuste específico para este dominio.
- Generación de plantillas de correo y mensajes personalizados: útil para automatizar comunicaciones con clientes en campañas de marketing o retención, integrado en un backend que llame al modelo vía llama.cpp u Ollama.
- Asistencia en la creación de flujos de onboarding de clientes: el modelo puede redactar secuencias de mensajes y guiones para procesos de alta de usuarios en plataformas CRM.
- Prototipado local de asistentes conversacionales: gracias a su tamaño de 3B y cuantización Q4_K_M, cabe en GPUs de consumo y permite desarrollar y probar asistentes sin depender de APIs externas.
- Documentación de procesos de CRM: puede generar descripciones de flujos de trabajo, guías internas y material formativo para equipos comerciales.
- Integración en pipelines de automatización con Ollama: el Modelfile incluido facilita desplegar el modelo como servicio local para tareas de generación de texto en herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2.5 GB con cuantización Q4_K_M (archivo de 1.9 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3050, RTX 3060, RTX 4060 y superiores. También puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf shahji007/multicrm-script-writer-gguf --jinja`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF (llama-cpp-python, Jan, LM Studio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| multicrm-script-writer-gguf | ~3B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-3B-Instruct | ~3B | 32K (según documentación oficial de Qwen) | Apache 2.0 (según Qwen) | safetensors, GGUF | Hugging Face |
| Llama 3.2 3B Instruct | ~3B | 128K (según Meta) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Phi-3.5-mini | ~3.8B | 128K (según Microsoft) | MIT | safetensors, GGUF | Hugging Face |

Nota: los datos de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; se incluyen como referencia orientativa. El modelo objeto de esta ficha carece de benchmarks propios que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en el repositorio, lo que impide determinar si el uso comercial está permitido. Es un riesgo legal importante para producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del modelo tras el fine-tuning.
- Dataset de entrenamiento no documentado: se desconoce la composición, tamaño y calidad de los datos usados en el ajuste, lo que dificulta evaluar sesgos y riesgos de alucinación.
- Contexto no documentado: no se indica la longitud de contexto soportada; se asume la de Qwen2.5-3B-Instruct, pero no está confirmado.
- Modelo de nicho con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en tareas factuales.
- Posibles sesgos heredados de Qwen2.5-3B-Instruct y del dataset de fine-tuning no documentado.
- Solo una cuantización disponible (Q4_K_M), lo que limita opciones de precisión para entornos con más o menos VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shahji007/multicrm-script-writer-gguf
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
