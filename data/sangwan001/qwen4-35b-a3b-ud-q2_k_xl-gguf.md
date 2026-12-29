# sangwan001/Qwen4-35B-A3B-UD-Q2_K_XL-GGUF

## Resumen
Este repositorio aloja una cuantización GGUF de tipo dinámica (UD-Q2_K_XL) del modelo Qwen4-35B-A3B, generada con la metodología de Unsloth y publicada como espejo no oficial por el usuario sangwan001. El modelo base Qwen4-35B-A3B pertenece a la familia Qwen desarrollada por el equipo Qwen de Alibaba y tiene una arquitectura Mixture of Experts según indica su nomenclatura (35B de parámetros totales con 3B activos por token). Se distribuye bajo licencia Apache 2.0. En el momento de la consulta, el repositorio no presenta descargas ni likes, y los metadatos del Hub no enumeran los idiomas soportados.

Esta ficha se centra en la información verificable sobre la cuantización GGUF: el tamaño del repo (27.7 GB), los 56.376.690.560 parámetros de pesos completos registrados en el Hub, el uso de técnicas iMatrix/imatrix para cuantización de precisión mixta, y la distribución en archivos GGUF divididos (con tabla n-gram) que requieren su descarga completa. Es relevante para desarrolladores que necesitan ejecutar un modelo MoE de ~35B en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF, aceptando las pérdidas de precisión asociadas a una cuantización de 2 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según nomenclatura del modelo; documentación detallada no disponible |
| Parámetros totales | 56.376.690.560 (pesos completos, metadatos del Hub); 35B nominal según nombre |
| Parámetros activos | ~3B nominal según nombre; no disponible en detalle |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q2_K_XL dinámica (UD-Q2_K_XL, Unsloth); tabla n-gram incluida; archivos exportados divididos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 27.7 GB; split en partes) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un Mixture of Experts con 35B de parámetros nominales y ~3B activos por token, propuesto por el equipo Qwen. Esta cuantización es una conversión indirecta no oficial hecha por sangwan001 desde los artefactos de Unsloth (revisión `e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda`), usando su pipeline de cuantización dinámica UD-Q2_K_XL. La cuantización utiliza iMatrix/imatrix para asignar precisiones diferenciadas por tensor y reducir la degradación en un nivel de 2 bits.

El README indica que se requieren ambas partes del split y la tabla n-gram para su uso correcto. No se ofrecen detalles en la información disponible sobre datos de entrenamiento, composición del dataset, etapas de alineación (RLHF/DPO/RLVR) ni innovaciones técnicas del modelo base.

## Capacidades
- Generación de texto en modo conversacional (pipeline_tag: `text-generation`).
- Razonamiento y código: no confirmado en la información disponible; heredado del modelo base Qwen4, pero sin detalle.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados en el Hub).
- Modo "thinking": no disponible en los metadatos de esta cuantización.
- Visión y audio: no disponibles (el pipeline es solo texto).

## Casos de uso
- Inferencia local en estación de trabajo con GPU de consumo: usar el GGUF Q2_K_XL con llama.cpp u Ollama para ejecutar un MoE de ~35B en GPUs de 24 GB, aprovechando que solo ~3B de parámetros se activan por token.
- Experimentación y prototipado de agentes: integrar el GGUF mediante servidor compatible con OpenAI (por ejemplo `llama-server`) para iterar en pipelines de agentes sin costes de API.
- Evaluación de calidad de cuantizaciones de 2 bits: comparar salidas del Q2_K_XL contra el modelo base Qwen4-35B-A3B para medir impacto en tareas concretas.
- Entornos con memoria limitada (edge, portátiles): usar el tamaño de 27.7 GB del repo como referencia para planificar memoria y almacenamiento.
- Reproducción de resultados de Unsloth: validar el rendimiento de la técnica UD/imatrix en una carga específica replicando el snapshot indicado en `manifest.json`.
- Investigación de eficiencia de MoE: medir throughput real con 3B activos frente a modelos densos de tamaño similar en CPU/GPU mixto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM aproximada para inferencia: el repo pesa 27.7 GB; con cuantización Q2_K_XL cabrá en GPUs de 32-48 GB con holgura. En 24 GB puede ser ajustado dependiendo del contexto y del uso de offload; no confirmado.
- GPUs recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB); en consumo, RTX 4090/5090 (24-32 GB) con posibles limitaciones de contexto o uso de offload.
- Cabe en consumo GPU: potencialmente en RTX 4090/5090 si se reduce el contexto, no garantizado por el autor.
- Opciones de despliegue: llama.cpp, llama-server, Ollama (si se importa el GGUF), y otros motores con soporte GGUF + MoE; vLLM/TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles; se espera favorable por la activación MoE de ~3B, pero no hay mediciones publicadas en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56.376.690.560 pesos (35B nominal, 3B activos) | no disponible | Apache 2.0 | safetensors (original) | Precisión completa; requiere mucha más VRAM |
| Este repo (UD-Q2_K_XL GGUF) | Igual base, cuantizado a ~2 bits | no disponible | Apache 2.0 | GGUF dividido | Menor tamaño (27.7 GB), pérdidas de precisión |
| Otros GGUF de la misma familia | no disponible en la información | no disponible | Apache 2.0 | GGUF | Existen en el repo de Unsloth referenciado, no detallados |

## Limitaciones y advertencias
- Es una cuantización de 2 bits (Q2_K_XL): se espera degradación notable en calidad respecto al modelo base, especialmente en tareas de razonamiento largo, matemáticas y código. No hay mediciones publicadas de la pérdida.
- Repositorio no oficial: es un espejo de Unsloth publicado por un tercero; para producción conviene referenciar el snapshot exacto y verificar hashes en `manifest.json`.
- Requiere ambos splits y la tabla n-gram: un download incompleto produce fallos o salidas corruptas.
- Los idiomas soportados no están documentados en esta página; no asumir multilingual sin validar con el modelo base.
- Riesgo de alucinación habitual en modelos de lenguaje; sin documentación de alineación no confirmable.
- Licencia Apache 2.0 permite uso comercial, siempre que se cumplan los términos de la licencia (notices y atribución).
- El campo `inference` del README está puesto en `false`; el autor no activa inferencia en el Hub.
- El pipeline_tag es `text-generation`; no se asumen capacidades multimodales.

## Enlaces
- Repositorio HF: https://huggingface.co/sangwan001/Qwen4-35B-A3B-UD-Q2_K_XL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente original GGUF (Unsloth, revisión referenciada): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda
- Documentación upstream referenciada por el autor: `UPSTREAM.md` dentro del repositorio
- Manifest con checksums: `manifest.json` dentro del repositorio
- Licencia Apache 2.0: `LICENSE` dentro del repositorio y https://www.apache.org/licenses/LICENSE-2.0
