# oneiron-dev/platos-imprint-mistral-qwen7b-v1

## Resumen

platos-imprint-mistral-qwen7b-v1 es un conjunto de ediciones de pesos, no un modelo de lenguaje entrenado desde cero, publicado por oneiron-dev como release de investigación sobre interpretabilidad mecanística e intercambio de conocimiento entre modelos. La idea central es trasplantar hechos que Mistral-7B-v0.1 «sabe» directamente a los pesos de Qwen2.5-7B, sin realizar ningún paso de gradiente ni entrenar un LoRA: se lleva la respuesta del modelo donante, se proyecta al vocabulario del receptor mediante una transformación de Procrustes y se escribe en los pesos del receptor.

La edición cubre 103 hechos de un solo token procedentes de CounterFact que Mistral conocía y Qwen no. Según la documentación, la recuperación en 206 paráfrasis de validación pasó del 23,8 % al 81,6 % con Mistral ya descargado de memoria, a costa de perder aproximadamente el 4 % de hechos no relacionados que Qwen respondía correctamente. Las ediciones son reversibles mediante operadores de borrado incluidos en el repositorio, sin necesidad de una copia de seguridad de los pesos originales.

El interés actual radica en su valor metodológico: demuestra que la transferencia cross-model de conocimiento factual se puede hacer en el espacio de pesos de forma determinista, auditable y reversible, con puentes bidireccionales FP16 que recorren las capas MLP (en particular `down_proj`) y consolidan los deltas en Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (edición de pesos sobre Qwen2.5-7B; no es una arquitectura nueva) |
| Parámetros totales | 7B (modelo receptor Qwen2.5-7B); los deltas son matrices de rango 160 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B, no documentada en la release) |
| Tipos de cuantización | no disponible; los bridges bundled son FP16 y el modelo se carga en bfloat16 |
| Idiomas soportados | inglés (respuestas de un solo token; otros idiomas no probados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (deltas de pesos; el repositorio no contiene los modelos base) |

## Arquitectura y entrenamiento

No hay entrenamiento. El procedimiento descrito consiste en tres fases ejecutadas con PyTorch y Transformers: (1) transferencia bidireccional en vivo de trayectorias ocultas entre Mistral-7B-v0.1 y Qwen2.5-7B a través de puentes publicados (versión v2, FP16, unidireccionales y bidireccionales); (2) consolidación permanente de los deltas en las 18 capas MLP `down_proj` de Qwen, con Mistral completamente descargado de memoria; (3) borrado ciego para revertir la edición sin deltas salvados, con verificación de 12 hechos del mundo no relacionados en cada etapa.

La edición se aplica con un script auxiliar (`platos_imprint_v4_load.py`) que carga deltas compactos de rango 160 y los suma a los pesos de Qwen2.5-7B. El mapeo del vocabulario de Mistral a Qwen se realiza con Procrustes ortogonal, y la transferencia se apoya en las capas 8, 10 y 12 (Arm C en la tabla de evaluación). El repositorio incluye el fichero de operadores de borrado, un ejemplo práctico (cover-identity: mover «The Prado» a París) y un cookbook ejecutable con el que se valida todo el pipeline en una única GPU de 24 GB.

## Capacidades

- Transferencia de hechos factuales de un solo token en inglés desde Mistral-7B-v0.1 hacia Qwen2.5-7B sin paso de gradiente.
- Proyección de vocabulario entre modelos mediante transformada de Procrustes ortogonal.
- Edición reversible de pesos: los operadores de borrado restauran el comportamiento previo sin copia de seguridad.
- Consolidación permanente de la edición en los `down_proj` de las 18 capas MLP, de modo que el modelo donante puede descargarse y el fact permanece.
- Transferencia bidireccional de trayectorias ocultas (puentes FP16) entre ambos modelos.
- No es un modelo para conversación: no se ha validado generación abierta, razonamiento multi-paso, tool calling, agentes ni visión.
- No tiene modo de razonamiento (thinking); no se menciona ninguna etiqueta think.

## Casos de uso

- Investigación en interpretabilidad mecanística: aislar cómo se almacena un hecho en los MLP `down_proj` de Qwen2.5-7B observando cada etapa del pipeline de transferencia y comparando con Mistral.
- Experimento controlado de identidad y memoria factual: el cookbook plantea «The Prado está en París» para verificar que la edición es la que produce la respuesta y no una respuesta memorizada, útil para diseñar réplicas de experimentos.
- Auditoría de edición de modelos en entornos de investigación: los operadores de borrado permiten verificar que cualquier cambio de pesos es reversible y que no se ha dañado el resto del modelo (se comprueban 12 hechos no relacionados en cada paso).
- Benchmark cross-model de transferencia de conocimiento: la fuente de 103 hechos y las 206 paráfrasis de CounterFact permiten comparar métodos alternativos (gradientes, LoRA, edición de factualidad) bajo el mismo protocolo.
- Investigación sobre olvido catastrófico en edición de pesos: medir el coste en hechos no relacionados (aproximadamente 4 de cada 100) y estudiar la relación entre nº de ediciones, rango y pérdida de precisión.
- Prototipado de pipelines de modelo base con逆转 reversible en laboratorio: integrar el script de aplicación en un flujo de trabajo que cargue Qwen, aplique un imprint, evalúe y borre, sin mantener copias de los pesos originales en disco.
- Docencia y demostración práctica: el cookbook en un solo fichero ejecutable sobre una GPU de 24 GB ejemplifica un ciclo completo (transferencia, consolidación, borrado) sin necesitar entrenamiento.

## Benchmarks y rendimiento

| Modelo / configuración | Recall en 206 paráfrasis (CounterFact buckets 70–99) |
|---|---|
| Qwen2.5-7B sin editar | 23,8 % |
| Este imprint (Arm C, L8/L10/L12) | 81,6 % |
| Qwen2.5-7B tras borrado | 24,3 % |

Notas de evaluación: 103 hechos de un solo token en inglés; donante (Mistral) descargado durante la inferencia; se informa una degradación del ~4 % en hechos no relacionados.

No se han publicado resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: la carga en bfloat16 de Qwen2.5-7B ronda los 14–15 GB de pesos, por lo que con el estado de activaciones y KV cache hace falta una GPU de 24 GB.
- El propio ejemplo incluido (cookbook) tiene como requisito documentado una GPU de 24 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB), A10G, L4, A100 o H100. No apto para GPUs de 16 GB o menos sin cuantizar el base.
- Modelos de cuantización: no se han publicado deltas en GGUF ni cuantizados; los deltas son matrices de rango 160 que se aplican al modelo base cargado en bfloat16.
- Opciones de despliegue: PyTorch + Transformers (`AutoModelForCausalLM.from_pretrained`) y la librería auxiliar `huggingface_hub` para descargar; no se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este release | Deltas de edición sobre Qwen2.5-7B | 7B base + deltas rango 160 | no disponible | 81,6 % recall (206 paráfrasis) | Apache 2.0 | HF oneiron-dev |
| platos-imprint-multitoken-qwen3-mistral-v1 | Edición multitoken sobre Qwen3 8B Base | 8B base + deltas | no disponible | transferencia de hechos multitoken, resultados no disponibles | no disponible | HF oneiron-dev |
| platos-imprint-1000fact-wideband-streaming-v1 | Edición sobre 1000 hechos, Mistral→Qwen | 7B base + deltas | no disponible | resultados no disponibles | no disponible | HF oneiron-dev |
| Qwen2.5-7B | Modelo base | 7B | estándar Qwen2.5-7B (no documentado aquí) | 23,8 % en este test | Apache 2.0 | Qwen/Qwen2.5-7B |
| Mistral-7B-v0.1 | Modelo base donante | 7B | estándar Mistral 7B v0.1 | fuente de los 103 hechos | Apache 2.0 | mistralai/Mistral-7B-v0.1 |

## Limitaciones y advertencias

- Es una release de investigación, no un modelo para conversación ni para producción.
- Solo se ha validado con respuestas de un token en inglés; no se han probado respuestas multitoken, generación abierta ni textos largos.
- La edición degrada aproximadamente un 4 % los hechos no relacionados; no es un intercambio «sin coste».
- Para prompts que empiezan por el sujeto hay que prefijar `\n`, porque el tokenizador de Qwen2.5 no añade token de inicio y las ediciones lo esperan.
- Licencia Apache 2.0: en principio permite uso comercial, pero el modelo es un arnés de investigación, sin soporte, sin garantías de fidelidad fuera del conjunto probado.
- El repositorio no contiene los modelos base: hay que descargar Mistral-7B-v0.1 y Qwen2.5-7B por separado y disponer de una GPU de 24 GB para reproducir el ejemplo.
- Sesgos: no se han evacuado sesgos del base ni posibles efectos colaterales de la edición en dominios no probados.
- Riesgo de alucinación: la edición hace que Qwen afirme hechos importados de Mistral; si el hecho donante es incorrecto, la edición lo propaga.
- Los puentes bundled son FP16 unidireccionales/bidireccionales (v2); su versión concreta debe verificarse en el JSON de la release.
- Sin benchmarks estándar (MMLU, HumanEval, GSM8K) publicados: no es posible comparar rendimiento general con otros modelos de 7B a partir de esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1
- JSON de la release: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1/resolve/main/oneiron-release.json
- Cookbook: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1/resolve/main/COOKBOOK.md (enlace relativo dentro del repo)
- Modelo base receptor: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo base donante: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Release multitoken: https://huggingface.co/oneiron-dev/platos-imprint-multitoken-qwen3-mistral-v1
- Release de 1000 hechos: https://huggingface.co/oneiron-dev/platos-imprint-1000fact-wideband-streaming-v1
