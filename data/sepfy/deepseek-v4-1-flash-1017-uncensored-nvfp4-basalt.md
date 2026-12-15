# sepfy/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4-Basalt es un paquete de inferencia en formato Basalt v2, publicado por el usuario sepfy, que reempaqueta los pesos ya cuantizados del modelo dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4 para el motor Basalt, un runtime local orientado a GPU NVIDIA Blackwell. No es un fine-tune nuevo: es una conversión de formato que conserva los pesos de los expertos enrutados y transforma las proyecciones densas en FP8 a Q8_0, sin reclamar identidad numérica con el original.

El modelo subyacente pertenece a la familia DeepSeek-V4.1-Flash, una variante de tipo Mixture-of-Experts con modificaciones "uncensored" aplicadas por DealignAI sobre los pesos. El paquete hereda el tokenizador, las secciones de visión, el proyector `mmproj` y el drafter DSpark del pack oficial IQ1_M de Basalt. Su relevancia práctica es que permite ejecutar una variante sin filtros del modelo en hardware Blackwell con cuantización NVFP4, algo que los formatos GGUF o safetensors estándar no cubren directamente.

El repositorio ocupa 428,4 GB en un único archivo `.basalt` y no incluye `config.json` ni shards de safetensors, por lo que requiere el motor Basalt para cargarse. La licencia es la DealignAI Community Model License v0.3, con términos separados para las contribuciones de DealignAI y los materiales upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con proyecciones de atención densas; detalles exactos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (es MoE, pero no se indican cifras) |
| Longitud de contexto | 262.144 tokens configurados en el ejemplo de carga (`max-context`); el README menciona contexto de 512K no verificado en producción |
| Tipos de cuantización | NVFP4 en expertos enrutados, FP8 en atención/proyecciones compartidas, MXFP4 en tabla Engram; proyecciones densas FP8 convertidas a Q8_0 en este pack |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-v0.3 (con términos separados para DealignAI Contributions y Upstream Materials) |
| Formato de pesos | Basalt v2 (archivo único `.basalt`); no es safetensors ni GGUF |
| Tamaño del archivo | 428.417.220.262 bytes (~428,4 GB) |
| SHA256 | `e4e9b4fb43644a4380be76e874e10f94fd53cb472beda8d52e3756beae925d8c` |
| Librería | basalt |
| Modelo base | dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4 (revisión `652307efd6b989ed9c0bff928baf88334261b637`) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture-of-Experts, según se desprende de la mención a "routed expert weights" y a una tabla Engram en MXFP4. El modelo fuente emplea cuantización ModelOpt NVFP4 para los expertos enrutados, proyecciones de atención y compartidas en FP8, y una tabla Engram en MXFP4. El pack de sepfy conserva los pesos de los expertos enrutados y convierte las proyecciones densas FP8 aplicables a Q8_0 mediante el conversor de Basalt (commit `fc721dec25adfb0ea7fb1dcbc2bd05c6508599af`, árbol Basalt 0.7.3).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Las modificaciones "uncensored" fueron aplicadas por DealignAI directamente sobre los pesos, pero el autor de este repackage indica que no ha reverificado ese comportamiento. Las secciones de tokenizador, visión, `mmproj` y drafter DSpark se heredan del pack oficial `DeepSeek-V4.1-Flash-1017-UD-IQ1_M.basalt` (revisión `d62c217ee28330fa0ed71d932009d30bec97052b`), con digests de sección idénticos. La model card oficial de Basalt atribuye a Unsloth la cuantización Dynamic V3.1 y las secciones de tabla Engram, proyector de visión y drafter DSpark; este pack no reclama coincidencia por hash con los GGUF de Unsloth.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo DeepSeek-V4.1-Flash subyacente.
- Capacidad multimodal de visión, mediante el proyector `mmproj` heredado del pack oficial.
- Decodificación especulativa mediante el drafter DSpark, también heredado.
- Modo de contexto largo: la configuración de ejemplo fija `max-context` en 262.144 tokens, con mención a contexto de 512K no verificado en producción.
- Comportamiento "uncensored" según la model card del modelo fuente, no reverificado para este repackage.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en hardware Blackwell: el pack está diseñado para ejecutarse con el motor Basalt en GPU NVIDIA Blackwell (por ejemplo, RTX PRO 6000 Blackwell Max-Q). Es adecuado porque el formato Basalt v2 explota la cuantización NVFP4 nativa de esas GPU, algo que GGUF o safetensors no aprovechan directamente.
- Despliegue en modo peer/RAM para modelos que exceden la VRAM de una sola tarjeta: el README documenta una configuración con dos RTX PRO 6000 Blackwell Max-Q y 315 GiB utilizables, con la segunda tarjeta como peer y RAM del sistema en la misma ejecución. Sirve para servir modelos de cientos de gigabytes sin un nodo de memoria unificada.
- Procesamiento de documentos largos con contexto de 256K tokens: la configuración de ejemplo admite `max-context` de 262.144 tokens, lo que permite tareas de resumen, extracción o análisis sobre libros, expedientes o bases de código extensas en una sola pasada.
- Generación de texto en modo conversacional o prosa a velocidad interactiva: el README reporta 115 tok/s en decodificación conversacional y 99 tok/s en prosa, suficiente para asistentes locales con latencia percibida baja.
- Generación estructurada (JSON, código, plantillas): la decodificación estructurada alcanza 240 tok/s observados, más del doble que la prosa, lo que la hace adecuada para pipelines que producen salidas con formato fijo.
- Investigación sobre modelos sin filtros de contenido: al heredar las modificaciones "uncensored" de DealignAI, el pack permite estudiar el comportamiento de un modelo sin las restricciones habituales en entornos de investigación controlados, siempre dentro de los términos de la licencia.
- Evaluación de motores de inferencia alternativos: al ser un repackage en formato Basalt v2, sirve para comparar el rendimiento de Basalt frente a vLLM, SGLang o llama.cpp sobre el mismo modelo fuente cuantizado de forma equivalente.

## Benchmarks y rendimiento

El README incluye mediciones observadas en una única configuración peer/RAM (dos RTX PRO 6000 Blackwell Max-Q, 315 GiB utilizables, media de tres repeticiones):

| Medición | Valor observado |
|---|---:|
| Prefill, contexto ~16K | 2.814 tok/s |
| Prefill, contexto ~64K | 3.969 tok/s |
| Decodificación, conversacional | 115 tok/s |
| Decodificación, estructurada | 240 tok/s |
| Decodificación, prosa | 99 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte explícitamente de que no se reclama ningún resultado de producción con contexto de 512K ni con cuatro streams concurrentes.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 428,4 GB. La model card del pack oficial NVFP4 sugiere unos 320 GB o más de RAM del sistema para ejecutarse bien; el autor indica que esa cifra es una guía aproximada, no una garantía, porque los pesos de expertos provienen del modelo fuente de DealignAI.
- GPU recomendadas: NVIDIA Blackwell, en particular RTX PRO 6000 Blackwell Max-Q, que es la configuración medida en el README. El motor Basalt está orientado a GPU NVIDIA Blackwell.
- Configuración observada: dos RTX PRO 6000 Blackwell Max-Q con 315 GiB utilizables, con la segunda tarjeta en modo peer y RAM del sistema en la misma ejecución.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del archivo (428,4 GB) no es viable en tarjetas de consumo individuales.
- Opciones de despliegue: exclusivamente el motor Basalt (versión 0.7.3 probada), con configuración v2 en JSON y servidor en loopback. No es compatible con Transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: ver la tabla de benchmarks; prefill de 2.814 a 3.969 tok/s y decodificación de 99 a 240 tok/s según el tipo de salida.
- Modo peer: soportado para este pack NVFP4 en Basalt 0.7.3; la restricción de peer documentada en ese árbol solo aplica a packs STQ (v8), no a este.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sepfy/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4-Basalt | no disponible (MoE) | 262.144 configurados; 512K no verificado | Basalt v2 (428,4 GB) | dealignai-community-v0.3 | Hugging Face, 0 descargas |
| dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4 | no disponible (MoE) | no disponible | NVFP4/FP8/MXFP4 (checkpoint cuantizado) | dealignai-community-v0.3 | Hugging Face (modelo base) |
| jesdga/DeepSeek-V4.1-Flash-1017-Basalt (pack oficial IQ1_M) | no disponible (MoE) | no disponible | Basalt v2 | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo fuente porque no se dispone de datos de parámetros ni de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de Transformers ni un GGUF: no tiene `config.json` ni shards de safetensors, y no puede cargarse con Transformers, vLLM, SGLang ni llama.cpp. Solo funciona con Basalt.
- El autor no reclama identidad numérica con el modelo fuente ni con el pack oficial NVFP4 de Basalt; las proyecciones densas FP8 se convierten a Q8_0, lo que introduce diferencias numéricas.
- Las modificaciones "uncensored" se heredan del modelo fuente de DealignAI y no han sido reverificadas para este repackage; el comportamiento real puede diferir del descrito en la model card original.
- La licencia dealignai-community-v0.3 distingue entre DealignAI Contributions y Upstream Materials, con términos diferentes; es necesario revisar ambos antes de cualquier uso comercial.
- El rendimiento reportado corresponde a una única configuración de hardware (dos RTX PRO 6000 Blackwell Max-Q, 315 GiB) y a una media de tres repeticiones; no es un benchmark de producción.
- No se han publicado datos sobre sesgos, idiomas soportados, riesgo de alucinación ni evaluaciones de seguridad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 14 de diciembre de 2026; no hay evidencia de uso comunitario ni de validación independiente.
- El requisito de RAM del sistema (~320 GB como guía) no está garantizado para este pack, ya que los pesos de expertos provienen de una fuente distinta a la del pack oficial NVFP4.
- La fecha de creación del repositorio (2026) y la referencia a DeepSeek-V4.1-Flash deben tratarse con cautela; no se dispone de información independiente que confirme las características del modelo fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sepfy/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4-Basalt
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4
- Revisión fijada del modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4/tree/652307efd6b989ed9c0bff928baf88334261b637
- Motor Basalt: https://github.com/jesdga95/basalt
- Conversor Basalt (commit usado): https://github.com/jesdga95/basalt/tree/fc721dec25adfb0ea7fb1dcbc2bd05c6508599af
- Pack oficial Basalt IQ1_M: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1017-Basalt/blob/d62c217ee28330fa0ed71d932009d30bec97052b/DeepSeek-V4.1-Flash-1017-UD-IQ1_M.basalt
