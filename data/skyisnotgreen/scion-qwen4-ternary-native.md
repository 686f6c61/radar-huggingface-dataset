# SkyIsNotGreen/scion-qwen4-ternary-native

## Resumen

Scion native ternary Qwen4-35B-A3B es un conjunto de artefactos de investigación publicados por SkyIsNotGreen: modelos GGUF con cuantización ternaria nativa de precisión mixta, derivados del modelo base Qwen4-35B-A3B (arquitectura MoE, Apache-2.0). El trabajo forma parte de un programa de ternarización post-hoc del proyecto Scion y se ejecuta con el fork `sky-is-green/loom-llama.cpp`, rama `scion-native-ternary`.

El objetivo es demostrar que un modelo MoE de ~35.000 millones de parámetros puede comprimirse a representaciones ternarias (con escalas, normas y adaptadores LoRA de atención y razonamiento) manteniendo un comportamiento utilizable en chat y aritmética, con tamaños de fichero de 13 a 14,7 GB frente a los ~70 GB en precisión de 16 bits. Es relevante porque explora una vía de despliegue de bajo coste para modelos MoE grandes, aunque los propios artefactos se presentan como resultados de investigación con rendimiento débil en razonamiento complejo.

Los dos ficheros publicados son `scion-native-40l-distill-b10.gguf` (13 GB, destilación end-to-end con adaptadores EOS) y `scion-native-40l-mixed-a05.gguf` (14,7 GB, con adaptadores de razonamiento en todas las capas sobre corpus mixto, alpha 0,5). No se han publicado métricas formales de benchmarks ni información sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35.123.713.152 (~35B) |
| Parametros activos | no disponible (el nombre del modelo sugiere A3B, ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria nativa de precisión mixta (escalas, normas y adaptadores LoRA en mayor precisión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). Sobre ese base se aplica una ternarización post-hoc mediante el exportador de Scion (`--scion-native`), que genera GGUF ternarios de precisión mixta: los pesos de las matrices principales se cuantizan a ternario, mientras que escalas, normas y adaptadores LoRA de atención se mantienen en mayor precisión.

El proceso de entrenamiento posterior incluye dos variantes. La primera, `distill-b10`, añade adaptadores EOS y una destilación end-to-end con blend 1,0. La segunda, `mixed-a05`, incorpora adaptadores de razonamiento en todas las capas entrenados sobre un corpus mixto con alpha 0,5. Los datos del programa de investigación están publicados en el dataset `SkyIsNotGreen/scion-qwen4-ternary-data`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en el Hub).
- Aritmética básica: la model card indica que las pruebas de chat y aritmética son "perfectas" en la variante `distill-b10`.
- Razonamiento: la variante `mixed-a05` obtiene el mejor resultado en la prueba MATH500 del proyecto (2/6), aunque la model card califica el razonamiento complejo como débil.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue experimental en entornos con VRAM limitada: el fichero de 13 GB permite cargar un MoE de ~35B en GPUs de 24 GB (por ejemplo, RTX 4090) usando el fork de llama.cpp, algo inviable con los pesos en 16 bits.
- Investigación en cuantización ternaria: los artefactos sirven como referencia reproducible para estudiar el impacto de la ternarización post-hoc en modelos MoE, comparando las variantes `distill-b10` y `mixed-a05`.
- Chat conversacional de bajo coste en prototipos: la model card reporta resultados correctos en pruebas de chat, por lo que puede usarse en demos internas donde la calidad de razonamiento no sea crítica.
- Evaluación de pipelines de destilación con adaptadores: el repositorio Scion documenta el flujo de exportación (`--scion-native`), útil para equipos que quieran replicar el proceso sobre otros modelos base.
- Pruebas de integración con el fork Loom: permite validar la rama `scion-native-ternary` y la tabla Facet (`--ple`) con un modelo real antes de integrarla en producción.
- Benchmarking interno de aritmética y pantallas de evaluación: los scripts del repositorio Scion incluyen pruebas de chat, aritmética y MATH500 que pueden ejecutarse contra estos GGUF para medir regresiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona resultados cualitativos de pantallas internas del proyecto:

| Prueba | distill-b10 | mixed-a05 |
|---|---|---|
| Chat | correcto ("perfect") | no disponible |
| Aritmética | correcto ("perfect") | no disponible |
| MATH500 | no disponible | 2/6 |
| Razonamiento complejo | débil | débil |

## Requisitos de hardware

- VRAM estimada para inferencia: ~13 GB para `distill-b10.gguf` y ~14,7 GB para `mixed-a05.gguf`, más overhead de contexto y caché KV (no cuantificado en la información disponible).
- GPU recomendadas: no disponible en la model card; por tamaño de fichero, cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: sí, en modelos con 16 GB o más según el fichero y la longitud de contexto.
- Opciones de despliegue: exclusivamente el fork `sky-is-green/loom-llama.cpp`, rama `scion-native-ternary`, con la tabla Facet (`--ple`) y `expert_used_count` por defecto (8) leído de los metadatos del fichero. No se indica compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scion native ternary Qwen4-35B-A3B | ~35B (MoE) | no disponible | Cualitativo: chat/aritmética correctos, razonamiento débil | Apache-2.0 | GGUF en Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | ~35B (MoE) | no disponible | No disponible en esta ficha | Apache-2.0 | Modelo base referenciado por el autor |
| Alternativas ternarias de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única referencia es el modelo base Qwen4-35B-A3B, del que este proyecto es un derivado ternario.

## Limitaciones y advertencias

- Artefactos de investigación: la propia model card los describe como "research artifacts" del programa de ternarización post-hoc, no como modelos listos para producción.
- Razonamiento complejo débil: incluso la mejor variante (`mixed-a05`) solo obtiene 2/6 en MATH500 según la model card.
- Dependencia de un fork específico: requiere `sky-is-green/loom-llama.cpp` (rama `scion-native-ternary`); no hay constancia de soporte en llama.cpp upstream, vLLM, Ollama ni TGI.
- Sin métricas formales: no hay benchmarks publicados, ni datos de contexto, idiomas, sesgos o alucinación.
- Riesgo de alucinación: no evaluado en la información disponible; en un modelo ternario con razonamiento débil debe asumirse un riesgo elevado en tareas de precisión.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la model card.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SkyIsNotGreen/scion-qwen4-ternary-native
- Repositorio Scion: https://github.com/sky-is-green/scion (rama/etiqueta `qwen 4/ternary-research-2026`)
- Dataset de investigación: https://huggingface.co/datasets/SkyIsNotGreen/scion-qwen4-ternary-data
- Fork Loom de llama.cpp: https://github.com/sky-is-green/loom-llama.cpp (rama `scion-native-ternary`)
