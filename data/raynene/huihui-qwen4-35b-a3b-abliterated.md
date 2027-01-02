# RayNene/Huihui-Qwen4-35B-A3B-abliterated

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una variante "abliterated" del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario RayNene (repositorio derivado del trabajo de huihui-ai). El proceso de abliteration elimina de forma selectiva las direcciones de los pesos responsables de las respuestas de rechazo (refusals), lo que da lugar a un modelo conversacional y multimodal (image-text-to-text) con restricciones de seguridad reducidas. El modelo base es un Qwen4 MoE de 35B, con 56.823.261.843 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 136,5 GB.

La relevancia de esta ficha radica en que combina un modelo de razonamiento multimodal de gran tamaño con un ajuste orientado a eliminar rechazos, lo que lo hace útil para investigación en interpretabilidad, estudios de seguridad y despliegues donde las respuestas rechazadas del modelo base suponen una limitación. La licencia Apache 2.0 facilita su uso comercial, aunque el proceso de abliteration introduce riesgos significativos de contenido inapropiado y de reducción de la calidad en tareas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (según tag `qwen4_moe`), transformer con mezcla de expertos |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura del nombre sugiere ~3B activos, sin confirmar en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos safetensors en bfloat16/float16; capas abliteradas solo en capas 3–31, indexadas desde 0) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE (tag `qwen4_moe`) con 56,8 mil millones de parámetros totales y un tamaño de repositorio de 136,5 GB. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La adaptación a abliterated se realiza con la técnica de abliteration de `remove-refusals-with-transformers` (una implementación sin TransformerLens), que proyecta los pesos para eliminar la dirección de rechazo.

Un detalle técnico relevante es que solo se ablacionan las capas 3 a 31 (indexación desde 0). El repositorio incluye un directorio `abliterated-patch-all` con parches que permiten ajustar la intensidad de la ablación y aplicarlos sobre el modelo base capa por capa; esos parches no se pueden cargar directamente como modelo. El modelo base tiene capacidad multimodal (pipeline `image-text-to-text`), por lo que el derivado hereda esa capacidad, aunque la model card no describe cómo afecta la ablación a la modalidad visual.

## Capacidades

- Generación de texto conversacional en múltiples turnos.
- Capacidad multimodal de entrada imagen-texto (`image-text-to-text`), heredada del base Qwen4-35B-A3B.
- Razonamiento y matemáticas (capacidades esperables del base Qwen, sin datos verificados en la ficha).
- Generación de código (capacidad esperable del base Qwen, sin datos verificados).
- Soporte de tool calling y function calling: no disponible explícitamente en la ficha.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la ficha; el script de ejemplo incluye métricas de "think tokens", lo que sugiere la existencia de etiquetas think en la generación.
- Respuestas con restricciones de seguridad reducidas (abliterated/uncensored), lo que cambia el comportamiento ante solicitudes que el modelo base rechazaría.
- Ajuste de intensidad de la ablación mediante los parches del directorio `abliterated-patch-all`.

## Casos de uso

- Investigación en interpretabilidad: comparar el modelo abliterado con Qwen4-35B-A3B para localizar las direcciones de pesos asociadas al rechazo y estudiar cómo afloran en capas 3–31.
- Evaluación de seguridad y red-teaming: generar respuestas que el modelo base censura para construir conjuntos de datos de ataques y extremar las pruebas de filtros de contenido antes de desplegar sistemas.
- Análisis de robustez conversacional: usar el modelo en entornos controlados para estudiar el deterioro de la calidad y la aparición de contenido sesgado tras la ablación, comparando con el base.
- Generación creativa sin cortapisas: escritura de ficción o guiones con temáticas sensibles (violencia, contenido adulto) en proyectos que la política de contenido del base bloquearía, siempre en entornos auditados.
- Fine-tuning posterior para dominios verticales: partir de un modelo sin rechazos y aplicar SFT sobre datos propios para ajustar el comportamiento, evitando que el modelo base se resista a instrucciones específicas de nicho.
- Despliegue local experimental con Ollama: la model card indica `ollama run huihui_ai/Qwen4-abliterated` con la última versión de Ollama, útil para pruebas en máquinas con GPU consumer o de gran VRAM.
- Evaluación multimodal en tareas de imagen-texto: al heredar el pipeline `image-text-to-text`, puede probarse en escenarios de descripción de imágenes, VQA o extracción de información visual, aunque la ficha no detalla el efecto de la ablación en esta modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 113,6 GB solo de pesos (56,8B × 2 bytes), más overhead de activaciones y clave-valor; requiere múltiples GPUs de 80 GB o una configuración de 2–4 tarjetas.
- Cuantización: no se publican quantizaciones GGUF/AWQ/GPTQ; el repositorio está en safetensors a bfloat16/float16. La model card ofrece el acceso vía Ollama, que permite variantes cuantizadas del modelo Qwen4 abliterado.
- GPU recomendadas: configuraciones con 2× A100/H100 de 80 GB, o 4× RTX 4090 de 24 GB en inferencia distribuida; una sola RTX 4090 de 24 GB no es suficiente en precisión completa.
- GPU consumer: cabe únicamente con cuantización de 4 bits o inferior, no disponible de forma oficial en el repositorio.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`, `trust_remote_code=True`, `device_map="auto"`, `low_cpu_mem_usage=True`), Ollama (`huihui_ai/Qwen4-abliterated`). vLLM, TGI y llama.cpp no están confirmados en la ficha.
- Latencia y throughput: no disponibles. El script de ejemplo incluye un `TextStreamer` personalizado que mide latencia del primer token y tokens por segundo, por lo que el autor sugiere medirlos localmente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RayNene/Huihui-Qwen4-35B-A3B-abliterated | 56,8B totales (MoE) | no disponible | Apache 2.0 | Hugging Face y Ollama (huihui_ai/Qwen4-abliterated) |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE, 3B activos según nombre) | no disponible | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (fuente) | 56,8B totales | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos abliterated de la familia Qwen | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteration es una técnica "cruda, proof-of-concept" según la propia model card: puede degradar la coherencia, el razonamiento y la calidad general respecto al modelo base.
- Riesgo elevado de contenido DA (dañino), sesgado o no seguro: al eliminar la dirección de rechazo, el modelo puede generar respuestas que Qwen bloquea.
- Riesgo de alucinación: no hay datos de evaluación; los modelos abliterated suelen perder precisión en tareas de razonamiento y generación factual.
- Solo se ablacionan las capas 3–31: el resto de capas mantiene el comportamiento original, lo que puede producir incoherencias de estilo o de política entre capas.
- Idiomas soportados no verificados: la ficha no aclara la cobertura multilingüe del derivado.
- Licencia Apache 2.0 permitida para uso comercial, pero el despliegue en producción sin filtros adicionales expone al operador a responsabilidades legales y de contenido.
- El directorio `abliterated-patch-all` contiene parches que no se pueden ejecutar directamente; hay que aplicar la lógica descrita en su README.
- Los metadatos del Hub indican 0 descargas y 0 likes en la fecha de consulta; el modelo no está validado por la comunidad.
- El nombre del repositorio atribuye el modelo a RayNene, pero la model card remite a huihui-ai/Huihui-Qwen4-35B-A3B-abliterated; conviene verificar la procedencia de los pesos antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RayNene/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo fuente abliterado (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- README de parches safetensors: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- Técnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Versión Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Ollama releases: https://github.com/ollama/ollama/releases
