# Neurobrix/Qwen3-Omni-30B-A3B-Instruct-nbx

## Resumen

Neurobrix/Qwen3-Omni-30B-A3B-Instruct-nbx es una conversión del modelo multimodal Qwen3-Omni-30B-A3B-Instruct de Qwen (Alibaba) al formato y runtime propios de Neurobrix (etiquetado como "nbx"), pensada para inferencia local acelerada con Triton. El modelo subyacente es un transformer multimodal "any-to-any" de tipo Mixture-of-Experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, tal como indica el sufijo 30B-A3B. Su pipeline en Hugging Face es any-to-any, lo que implica entrada y salida en varias modalidades (texto, imagen, audio y vídeo, según la nomenclatura del modelo base).

El interés de esta ficha radica en que ofrece una vía de despliegue local y optimizada (runtime neurobrix + Triton) de un modelo omni de gran tamaño, con licencia Apache 2.0 y acceso restringido en el repositorio. El repositorio ocupa 70,7 GB, coherente con pesos multimodales en precisión alta (varios componentes: LLM, encoder de visión, encoder de audio y vocoder). Se trata de un finetune/conversión sobre el modelo oficial de Qwen, no de un entrenamiento desde cero.

No hay información pública en la ficha sobre composición del dataset, número de tokens de entrenamiento, benchmarks propios ni idiomas soportados; todo lo que no figure explícitamente se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any con Mixture-of-Experts (MoE); runtime propietario Neurobrix con kernels Triton |
| Parametros totales | 30B (según nomenclatura 30B-A3B del modelo base) |
| Parametros activos | aproximadamente 3B (según nomenclatura 30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato nbx; cuantizaciones concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | nbx (runtime Neurobrix); tamaños de repo 70,7 GB; no se indica GGUF ni safetensors |
| Modelo base | Qwen/Qwen3-Omni-30B-A3B-Instruct |
| Pipeline | any-to-any |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Libreria | neurobrix |
| Descargas / likes | 1.016 descargas / 0 likes |
| Fecha de creacion / actualizacion | 2026-11-13 / 2026-12-30 |

## Arquitectura y entrenamiento

El modelo es una conversión de Qwen3-Omni-30B-A3B-Instruct, un transformer multimodal de tipo Mixture-of-Experts. La nomenclatura 30B-A3B indica 30.000 millones de parámetros totales y alrededor de 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de 30B. Al tratarse de un modelo omni ("any-to-any"), incorpora componentes adicionales al LLM: codificadores de modalidades no textuales (visión y audio, típicamente) y un decodificador/vocoder para salida de audio; el detalle exacto de estos componentes no está documentado en la información disponible.

La conversión a formato nbx empaqueta los pesos para el runtime Neurobrix, que emplea kernels Triton para acelerar la inferencia local. No se dispone de información sobre el proceso de alineación (RLHF, DPO), la composición del dataset, el número de tokens de entrenamiento ni innovaciones técnicas concretas más allá de lo que implica el formato de despliegue. Cualquier afirmación adicional sobre entrenamiento sería especulativa.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3-Omni-30B-A3B-Instruct.
- Modalidad "any-to-any": procesamiento y generación en múltiples modalidades (texto, imagen, audio y vídeo de acuerdo con la familia Qwen3-Omni), aunque los detalles exactos no están desglosados en la ficha.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información; el modelo base de la familia Instruct suele incluirlo, pero no se confirma aquí.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): el modelo base es omni, pero esta conversión no detalla qué capacidades se conservan ni si el runtime nbx las expone todas.

## Casos de uso

- Asistentes multimodales locales: el modelo puede recibir texto e imagen y responder en texto (o audio si el runtime lo soporta) en una máquina local, lo que resulta adecuado para entornos con requisitos de privacidad donde no se quieren enviar datos a APIs externas.
- Análisis de documentos con imágenes: procesar capturas, escaneos o infografías junto con preguntas de texto; su naturaleza any-to-any permite fusionar contexto visual y textual en una sola petición.
- Subtitulado o transcripción con salida textual: si el runtime expone la entrada de audio del modelo base, se puede usar para transcribir y resumir grabaciones sin depender de servicios en la nube.
- Generación y revisión de código asistida: usar el LLM interno del modelo para tareas de programación y documentación técnica en pipelines internos, con inferencia local para evitar fuga de IP.
- Investigación sobre eficiencia MoE: el ratio 30B/3B hace de este modelo un buen sujeto para experimentos de routing, comparación de cuantizaciones y estudio de latencia con kernels Triton frente a implementaciones estándar.
- Integración en aplicaciones con Triton: para equipos que ya trabajan con kernels Triton, el runtime nbx ofrece una vía directa de servir un modelo multimodal de 30B con menor sobrecarga de despliegue, siempre que la GPU lo permita.
- Prototipado de pipelines any-to-any: validar arquitecturas de aplicaciones que mezclan imagen, audio y texto antes de decidir si se escala a modelos más grandes o a servicios gestionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con modelos similares, y no se dispone de mediciones de latencia o throughput del runtime nbx en la ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 30B parámetros totales en precisión alta (FP16/BF16) se superarían los ~60 GB de pesos solo para el LLM, más los codificadores multimodales; el repo de 70,7 GB es consistente con ello. Cuantizaciones como 4 bits o 8 bits reducirían significativamente el requisito, pero no están documentadas.
- GPU recomendadas: no disponibles en la ficha. Por tamaño, cabría esperar GPUs profesionales como A100/H100 de 80 GB para precisión completa, y tarjetas consumer de 24 GB (RTX 4090) solo con cuantización agresiva.
- Cabe en GPU consumer: no confirmado; probablemente solo con cuantización reducida y siempre que el runtime nbx la soporte.
- Opciones de despliegue: runtime Neurobrix con kernels Triton (librería `neurobrix`, formato nbx). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix/Qwen3-Omni-30B-A3B-Instruct-nbx | ~30B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Gated en HF, formato nbx (Neurabrix/Triton) | Conversión optimizada del base de Qwen |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | ~30B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Repositorio oficial de Qwen | Modelo base original; mayor compatibilidad con stacks estándar (transformers, vLLM) |
| Otros modelos omni de 30B de la misma familia | no disponible | no disponible | no disponible | no disponible | Sin datos suficientes en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la ficha; al heredar del modelo base, sus sesgos dependerán de los datos de entrenamiento de Qwen, no documentados aquí.
- Riesgo de alucinación: inherente a los LLM; no hay mediciones específicas para esta conversión.
- Limitaciones de contexto e idioma: el contexto y los idiomas no están documentados, lo que impide garantizar el rendimiento multilingüe o en ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Dependencia del runtime: al usar un formato nbx propietario, la portabilidad se limita al ecosistema Neurobrix/Triton; migrar a vLLM, llama.cpp u Ollama puede requerir reconversión.
- Fecha de actualización reciente y escasa adopción (0 likes, 1.016 descargas): el soporte y la comunidad son limitados comparados con el repositorio oficial de Qwen.
- No se documentan cuantizaciones compatibles ni requisitos exactos de VRAM, lo que dificulta planificar despliegues en producción sin pruebas previas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurobrix/Qwen3-Omni-30B-A3B-Instruct-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Organización Neurobrix en Hugging Face: https://huggingface.co/Neurobrix
- Repositorio de Qwen (GitHub): https://github.com/QwenLM (referencia general de la familia Qwen)
