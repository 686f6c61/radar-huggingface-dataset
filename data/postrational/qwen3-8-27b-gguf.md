# postrational/Qwen3.8-27B-GGUF

## Resumen

Satyrn Qwen3.8-27B-GGUF es un ajuste fino (fine-tune) del modelo base `unsloth/Qwen3.8-27B`, desarrollado por el equipo de Satyrn y distribuido en formato GGUF por el usuario `postrational` en Hugging Face. El modelo parte de la familia Qwen3.8 (arquitectura de tipo transformer, tag `qwen3_5` en el repositorio) con 27.320.697.856 parámetros totales, lo que lo sitúa en la gama de modelos densos de ~27B. El ajuste se ha orientado a tareas agénticas, según se desprende del nombre de la configuración de entrenamiento (`py3.15-qwen3.8-27b-agentic`).

La relevancia de esta ficha radica en que se trata de una distribución cuantizada lista para inferencia local con llama.cpp y Ollama, lo que permite ejecutar un modelo de 27B en hardware de consumo con las cuantizaciones adecuadas. El repositorio ocupa 17,9 GB, coherente con un conjunto de ficheros GGUF de distintos niveles de cuantización para un modelo de este tamaño.

No obstante, la información pública es escasa: la model card no detalla la longitud de contexto, los idiomas soportados, la licencia ni los resultados de benchmarks. Los datos que siguen se limitan a lo verificable en la información proporcionada, indicando explícitamente cuando un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, tag `qwen3_5`) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors como origen del modelo base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base `unsloth/Qwen3.8-27B`, que pertenece a la familia Qwen3.8 de arquitectura transformer densa con ~27,3B parámetros. El ajuste se realizó con el pipeline de entrenamiento de Satyrn Models combinado con Unsloth, usando la configuración `experiment/py3.15-qwen3.8-27b-agentic`. Según la model card, en esta release se desactivó la etapa de dataset de RL (`datasets.rl=null`), por lo que el ajuste se apoya en las etapas supervisadas del pipeline y no en refuerzo con recompensa en esta versión concreta.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo DPO o RLHF en etapas previas del modelo base. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) más allá de las propias de la familia Qwen3.8. El entrenamiento queda trazado en un run de MLflow público y en el repositorio de GitHub de Satyrn, que es donde reside la documentación detallada de datos y protocolos.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredado del base Qwen3.8-27B.
- Orientación agéntica: la configuración de entrenamiento se denomina `agentic`, lo que sugiere ajuste para tareas de agente y multi-step reasoning, aunque la model card no detalla métricas al respecto.
- Capacidades de visión: el repositorio incluye el tag `vision-language-model`, lo que indica soporte multimodal de imagen, si bien no se especifican detalles del encoder visual ni resoluciones soportadas.
- Compatibilidad con tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la model card; dependen del modelo base.
- Modo thinking: no se menciona en la información proporcionada; si el base lo soporta, no queda documentado aquí.
- Inferencia local vía llama.cpp y Ollama, con soporte de endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con Ollama o llama.cpp en una máquina de sobremesa y gestionar conversaciones multi-turno sin depender de la nube. Es adecuado por su tamaño de 27B, que equilibra calidad y requisitos de memoria con cuantizaciones de 4-5 bits.
- Automatización de tareas agénticas en local: dado el enfoque `agentic` del ajuste, encaja en flujos de agente que ejecutan pasos encadenados (consulta de herramientas, planificación, ejecución) en entornos con requisitos de privacidad.
- Procesamiento de documentos con imagen: gracias al tag de vision-language-model, puede emplearse para extraer información de capturas, formularios o diagramas en pipelines internos, siempre que se valide el comportamiento multimodal con pruebas propias.
- Prototipado de aplicaciones de IA sin coste de API: al ser GGUF y ejecutable con llama.cpp, permite iterar en el desarrollo de productos conversacionales con hardware propio antes de escalar a infraestructura.
- Generación y revisión de código en entornos aislados: un modelo de 27B cuantizado puede integrarse en editores o scripts de CI para sugerencias y revisiones, manteniendo el código dentro de la infraestructura local.
- Investigación y evaluación de fine-tunes: útil para estudiar el efecto de un ajuste agéntico sobre un base Qwen3.8-27B, comparando respuestas del base y del fine-tune en el mismo hardware.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` sugiere que puede servirse detrás de APIs compatibles con OpenAI, lo que facilita sustituir proveedores externos en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~27,3B parámetros en GGUF, una cuantización de 4 bits ronda los 15-17 GB de pesos, por lo que se necesitan aproximadamente 16-20 GB de VRAM contando el contexto; en 5-6 bits se sube a 20-24 GB; en 8 bits, a unos 28-30 GB. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: para cuantizaciones de 4-5 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes; para 8 bits, se recomienda A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones de 4-5 bits; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizaciones más agresivas y contexto reducido, o con offload a RAM.
- Opciones de despliegue: llama.cpp (`llama cli`, `llama serve`), Ollama (`ollama pull hf.co/postrational/Qwen3.8-27B-GGUF`), y servidores compatibles con endpoints según el tag del repositorio. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Satyrn Qwen3.8-27B-GGUF (este) | ~27,3B | no disponible | no disponible | GGUF | Fine-tune agéntico de Qwen3.8-27B |
| unsloth/Qwen3.8-27B (base) | ~27,3B | no disponible | no disponible | safetensors | Modelo base sin ajuste agéntico |
| Alternativas de ~27B de otras familias | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría; los datos de benchmarks y licencia del base no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `unsloth/Qwen3.8-27B` antes de desplegarlo en producción.
- Idiomas no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos de los que soporte el base.
- Longitud de contexto desconocida: no hay dato publicado, lo que impide planificar aplicaciones con documentos largos sin pruebas empíricas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el ajuste agéntico puede aumentar la confianza en pasos intermedios incorrectos si no se valida con herramientas externas.
- Sesgos: no documentados; se heredan los del base y los del dataset de ajuste, cuya composición no se detalla.
- Trazabilidad limitada: la model card remite a MLflow y GitHub para los detalles de entrenamiento, pero no incluye evaluación propia ni comparativas.
- Naturaleza del ajuste: al haberse desactivado la etapa de RL en esta release, el comportamiento puede diferir del esperado en un modelo entrenado con refuerzo; conviene evaluarlo en las tareas objetivo antes de adoptarlo.
- Repositorio con pocas señales de comunidad (574 descargas, 1 like en el momento de la consulta): no hay evidencia de validación externa extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/postrational/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- Web de Satyrn: https://satyrn.ai/
- Repositorio de Satyrn Models: https://github.com/satyrn-ai/satyrn-models
- Configuración de entrenamiento: https://github.com/satyrn-ai/satyrn-models/blob/f4e8f25fbc77754aa54be5d6e06ffaea0076d152/trainer/unsloth/configs/experiment/py3.15-qwen3.8-27b-agentic.yaml
- Run de MLflow: https://mlflow.satyrn.ai/#/experiments/11/runs/c09305aa3974477e9bcb14d31e917c5c
- Equipo de Satyrn: https://satyrn-ai.github.io/team-compass/team/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com/
