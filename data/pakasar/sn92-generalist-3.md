# pakasar/sn92-generalist-3

## Resumen

sn92-generalist-3 es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario pakasar en Hugging Face. Con 31.273.088.876 parámetros (~31,3 mil millones) en formato safetensors, se trata de un modelo de gran tamaño orientado a tareas de propósito general dentro del ecosistema de la subred 92 (SN92) de Bittensor, según indican sus etiquetas (bittensor, sn92, reax). El repositorio tiene acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo.

La información pública disponible es muy limitada. No se especifican la longitud de contexto, los idiomas soportados, los datos de entrenamiento ni resultados de benchmarks. El modelo base declarado, karpo-decision-31B, sugiere un linaje orientado a la toma de decisiones, y la etiqueta gemma4 apunta a una arquitectura de la familia Gemma, aunque no se confirma en la model card.

Su relevancia es acotada y de nicho: interesa principalmente a participantes y evaluadores de la subred 92 de Bittensor que necesiten reproducir o inspeccionar este ajuste concreto. Para uso general en producción, la ausencia de documentación técnica y de métricas publicadas lo convierte en una opción de riesgo elevado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta gemma4; sin confirmar) |
| Parámetros totales | 31.273.088.876 (~31,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Tamaño del repositorio | 62,6 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna más allá de la etiqueta gemma4, que sugiere una base de la familia Gemma, y del modelo base declarado karpo-decision-31B. No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento en este ajuste fino.

Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, mezcla de expertos u otras). El tamaño del repositorio (62,6 GB) es coherente con pesos en precisión de 16 bits para ~31,3 mil millones de parámetros, lo que implica que no se distribuyen cuantizaciones en el propio repositorio.

## Capacidades

No se documentan capacidades específicas en la información disponible. Por el linaje (modelo base orientado a decisión y etiquetas de Bittensor/SN92) y el tamaño, es razonable esperar generación de texto y razonamiento general, pero no hay confirmación oficial de:

- Generación de texto y razonamiento multi-turno.
- Generación de código y matemáticas.
- Soporte de tool calling o function calling.
- Capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües.
- Modo de razonamiento explícito (etiquetas think), visión o audio.

Cualquier uso en estos ámbitos requiere validación empírica previa por parte del usuario.

## Casos de uso

- Evaluación de subred Bittensor SN92: el modelo puede emplearse para reproducir y auditar el comportamiento de un participante concreto de la subred, comparando sus respuestas frente a otros ajustes del mismo modelo base.
- Investigación sobre ajuste fino de modelos de ~31 B: sirve como caso de estudio para analizar cómo un finetune sobre karpo-decision-31B modifica el comportamiento del modelo base en tareas de decisión.
- Pruebas de integración en pipelines de inferencia: al estar en safetensors, puede cargarse con frameworks estándar (vLLM, TGI, transformers) para medir latencia y throughput reales en hardware propio.
- Generación de texto de propósito general en entornos controlados: uso interno para borradores y resúmenes, siempre con revisión humana dada la falta de benchmarks.
- Comparación de linajes de modelos: útil para estudiar diferencias entre ajustes derivados de la familia Gemma y modelos equivalentes de otros linajes.
- Docencia y experimentación: como ejemplo práctico de modelo gated en Hugging Face y de flujos de aceptación de licencia y descarga de pesos de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62-65 GB solo para pesos, más overhead de contexto y KV cache; se recomienda al menos 80 GB.
- Cuantización a 8 bits: ~31-35 GB de VRAM; a 4 bits: ~16-18 GB, aunque no se distribuyen cuantizaciones oficiales en el repositorio.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPUs de 24-48 GB con paralelismo de tensor.
- Consumer GPU: no cabe en FP16 en ninguna GPU de consumo; en 4 bits podría intentarse en una RTX 4090 (24 GB) con cuantización externa, con riesgo de calidad no evaluado.
- Opciones de despliegue: transformers, vLLM, TGI o llama.cpp (requiere conversión a GGUF propia).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pakasar/sn92-generalist-3 | ~31,3 B | no disponible | Apache 2.0 | gated |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B (según nombre) | no disponible | no disponible | no disponible |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | pública |

La comparación con alternativas de la misma categoría no puede completarse con rigor: no hay datos de rendimiento ni de contexto para sn92-generalist-3, y no se dispone de información verificada sobre el modelo base karpo-decision-31B.

## Limitaciones y advertencias

- Ausencia total de model card técnica: sin datos de entrenamiento, contexto, idiomas ni evaluación, lo que impide garantizar comportamiento en producción.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir benchmarks ni documentación de alineamiento.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de despliegues.
- Licencia Apache 2.0 declarada, pero conviene verificar que el modelo base karpo-decision-31B impone condiciones compatibles antes de uso comercial.
- Idiomas soportados desconocidos; no se puede asumir un buen rendimiento en castellano.
- Tamaño de 62,6 GB en safetensors: requiere infraestructura de almacenamiento y GPU de gama alta para inferencia en precisión completa.
- Sin garantías de mantenimiento ni soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/pakasar/sn92-generalist-3
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
