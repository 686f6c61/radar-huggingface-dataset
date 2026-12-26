# pnpdd/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-Q4_K_M-GGUF

## Resumen
Esta ficha describe la cuantización GGUF Q4_K_M del modelo Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated, publicada por el usuario pnpdd (el README interno menciona maerong3). Se trata de una conversión del checkpoint abliterated de huihui-ai, que a su vez deriva de la serie Mistral Small 3.2 de 24B de parámetros orientada a instrucciones.

El modelo resuelve el despliegue local y en servidores con recursos contenidos de un LLM de 23,57 mil millones de parámetros multimodal (pipeline image-text-to-text), eliminando los mecanismos de rechazo mediante ablación de direcciones en los pesos. La versión Q4_K_M reduce el peso a aproximadamente 14,3 GB, lo que permite ejecutarlo con llama.cpp en GPUs de consumo con 16-24 GB de VRAM.

Es relevante por combinar tres factores poco frecuentes en un mismo artefacto: cuantización GGUF de 4 bits con buen equilibrio calidad/tamaño, una ventana nativa de Mistral Small 3 2 con capacidades de visión y 24 idiomas, y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. Su autoría comunitaria y la escasa tracción (0 descargas, 0 likes en el momento del registro) aconsejan tratarlo como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3.2 24B Instruct); multimodal image-text-to-text |
| Parametros totales | 23.572.403.200 (~23,57 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en este repo) |
| Idiomas soportados | 24: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 14,3 GB) |

## Arquitectura y entrenamiento
El modelo subyacente es una variante densa de tipo transformer de Mistral Small 3.2 24B Instruct (versión 2506), adaptada a tareas de imagen-texto a texto. Sobre ese checkpoint, huihui-ai aplicó la técnica de abliteration, que identifica las direcciones de activación asociadas con el comportamiento de rechazo y las elimina ortogonalmente de las matrices de pesos. Esta intervención reduce la tasa de negativas del modelo a cambio de una cierta pérdida de coherencia en dominios sensibles.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si la versión base incluyó RLHF o DPO. La conversión a Q4_K_M se realizó con llama.cpp a través del espacio GGUF-my-repo de ggml-org, aplicando cuantización de 4 bits con mezcla K-quants que preserva con más precisión ciertas capas (attention y embeddings) frente a otras.

## Capacidades
- Generación de texto conversacional multi-turno y seguimiento de instrucciones.
- Razonamiento y matemáticas de nivel general, heredados de Mistral Small 3.2.
- Generación y completado de código.
- Visión-language: entrada de imágenes junto con texto (pipeline image-text-to-text), útil para descripción, OCR y preguntas sobre imágenes.
- Multilingüismo en 24 idiomas, con cobertura de lenguas europeas, asiáticas, árabes y del sur de Asia.
- Respuestas sin filtros de rechazo en contenido sujeto a moderación en modelos alineados (efecto de la abliteration).
- Soporte de tool calling / function calling heredado del modelo base, aunque no se documenta explícitamente en la model card.
- Compatible con llama.cpp (CLI y servidor) y con vLLM según los metadatos de la librería.

## Casos de uso
- Despliegue local en estación de trabajo con GPU RTX 4090 o RTX 3090: el GGUF Q4_K_M de 14,3 GB cabe holgadamente en 24 GB de VRAM y permite un servidor llama-server con contexto de 8K-32K sin cuantización adicional.
- Asistente de visión en dispositivo: el modelo acepta imágenes y texto, por lo que puede usarse para describir capturas, extraer texto de capturas de pantalla o responder preguntas sobre fotografías en una aplicación de escritorio.
- Aplicaciones multilingües europeas: con 24 idiomas y licencia Apache 2.0, es adecuado para traducción, resumen y atención al cliente en España, Francia, Alemania, Italia, Portugal y mercados nórdicos sin costes de licencia.
- Generación de código asistida en IDE: integrable mediante llama.cpp server o vLLM en flujos de autocompletado y revisión, con tool calling para invocar herramientas de build o test.
- Investigación sobre seguridad y alineación: la variante abliterated es útil para estudiar el efecto de eliminar direcciones de rechazo sobre la tasa de cumplimiento, la toxicidad y la utilidad, comparando contra la versión Mistral Small 3.2 original.
- Prototipado de agentes con razonamiento paso a paso y uso de herramientas, donde el coste de inferencia en una sola GPU A100/H100 o en dos RTX 4090 es manejable.
- Pipelines de moderación y análisis de contenido sensible en los que un modelo censurado daría falsos negativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de vision, y no hay comparativas publicadas específicas para la versión abliterated cuantizada en Q4_K_M.

## Requisitos de hardware
- VRAM estimada para inferencia con Q4_K_M: entre 15 y 17 GB considerando el peso del modelo (14,3 GB) y el KV cache; con contexto de 32K y 8K de KV cache en fp16 el requisito se acerca a 20 GB.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para producción con contextos largos; RTX 4090 24 GB, RTX 3090 24 GB, RTX 4080 Super 16 GB y RTX 4070 Ti Super 16 GB para uso individual.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 con contexto moderado; en RTX 4080/4070 Ti Super (16 GB) es ajustado y obliga a limitar el contexto o desactivar la embebición de imágenes.
- Sin GPU: ejecución en CPU con llama.cpp a velocidades bajas (estimación no disponible en la información proporcionada).
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama mediante Modelfile personalizado, vLLM y TGI con adaptaciones (los metadatos declaran vllm).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| pnpdd/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-Q4_K_M-GGUF | 23,57 B | No disponible | Q4_K_M (GGUF) | Apache 2.0 | Abliterated, multimodal, 24 idiomas |
| huihui-ai/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated | 23,57 B | No disponible | Pesos completos | Apache 2.0 | Modelo base sin cuantizar; requiere ~48 GB en fp16 |
| Mistral Small 3.2 24B Instruct 2506 (original) | 23,57 B | No disponible | Pesos completos | Apache 2.0 | Versión alineada oficial, con filtros de seguridad |
| Gemma 3 27B Instruct | ~27 B | No disponible | GGUF disponible | Términos Gemma | Alternativa multimodal comparable en tamaño |

## Limitaciones y advertencias
- La abliteration elimina parte de los mecanismos de rechazo, lo que aumenta la probabilidad de producir contenido sensible, dañino o ilegal sin advertencia; no es adecuado para aplicaciones orientadas al público sin una capa de moderación externa.
- La eliminación de direcciones de activación reduce la calidad en dominios que dependían de las capas afectadas; se espera una ligera degradación en seguimiento de instrucciones y coherencia larga.
- El checkpoint Q4_K_M introduce una pérdida adicional de precisión respecto al modelo en fp16, apreciable en tareas de matematicas y codigo con razonamiento extenso.
- El contexto máximo real no está documentado en la información disponible; debe verificarse antes de configurar ventanas superiores a las usadas en pruebas.
- Diseñado y validado principalmente para inglés; el comportamiento en los 24 idiomas declarados puede degradarse notablemente en lenguas de recursos bajos (p. ej. ne, bn, sr).
- Licencia Apache 2.0 permitida para uso comercial, pero la responsabilidad legal por contenido generado recae en el integrador, dado el carácter abliterated.
- La viabilidad técnica del GGUF multimodal en llama.cpp depende de la versión y de si el repositorio incluye el proyector de visión; no se especifica en la model card.
- Artifacto con cero descargas y cero likes en el momento de la ficha: recomienda verificar checksums y reproducir la conversión antes de usar en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/pnpdd/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated-Q4_K_M-GGUF
- Modelo base en HF: https://huggingface.co/huihui-ai/Huihui-Mistral-Small-3.2-24B-Instruct-2506-abliterated
- Espacio gguf-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Privacidad de Mistral AI (heredado del modelo base): https://mistral.ai/terms/
