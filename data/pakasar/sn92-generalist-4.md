# pakasar/sn92-generalist-4

## Resumen

sn92-generalist-4 es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario pakasar en Hugging Face. Con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones) y un repositorio de 62,6 GB en formato safetensors, se trata de un modelo de gran tamaño orientado a tareas de propósito general dentro del ecosistema de la subred 92 (SN92) de Bittensor, según indican sus etiquetas. El modelo deriva de la familia Gemma 4, tal y como sugiere la etiqueta "gemma4".

El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. Su relevancia es limitada por el momento, dado que cuenta con muy pocas descargas (9) y ningún "like", y no se ha publicado información sobre benchmarks, idiomas soportados ni detalles del entrenamiento. La información disponible en la model card es mínima y se limita a metadatos.

No se dispone de datos sobre arquitectura interna más allá de la referencia a Gemma 4, ni sobre la longitud de contexto, el proceso de entrenamiento o las capacidades concretas. Cualquier evaluación práctica requerirá descargar el modelo y realizar pruebas propias, asumiendo los riesgos habituales de un finetune con documentación escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" sugiere base Gemma 4) |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. La etiqueta "gemma4" indica que el modelo base pertenece a la familia Gemma 4 de Google, y el modelo del que deriva directamente es MachinePulseAI/karpo-decision-31B, un finetune previo. El tamaño de 31,3 mil millones de parámetros es coherente con un transformer denso de gran escala, aunque no se confirma si emplea mezcla de expertos (MoE) u otra variante.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se especifica qué técnica de ajuste se aplicó sobre el modelo base (SFT, LoRA, DPO, etc.). Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto y razonamiento general: presumiblemente heredadas del modelo base Gemma 4, aunque no se documentan capacidades específicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Generación de código y matemáticas: no disponible.

## Casos de uso

- Experimentación en la subred 92 de Bittensor: el modelo está etiquetado como "sn92" y "bittensor", por lo que su uso previsto parece ser la participación o evaluación dentro de esa subred; se emplearía como modelo candidato en tareas de la subred.
- Investigación sobre finetunes de Gemma 4: sirve como punto de partida para estudiar cómo se comporta un ajuste sobre karpo-decision-31B, comparando con el modelo base en tareas controladas.
- Evaluación comparativa de modelos de 31B: dado su tamaño, puede utilizarse en pruebas internas de calidad de generación frente a otros modelos de escala similar, siempre que se acepten las condiciones de acceso.
- Generación de texto de propósito general en entornos de investigación: con 31,3 B de parámetros, es adecuado para tareas de redacción y resumen, aunque sin garantías documentadas de calidad.
- Base para nuevos finetunes: al estar bajo Apache 2.0, puede servir como modelo inicial para ajustes posteriores en dominios específicos, sujeto a verificar el cumplimiento de la licencia del modelo base original.
- Despliegue en pipelines de inferencia con vLLM o TGI: el formato safetensors y el tamaño permiten servirlo en GPUs de 80 GB con cuantización, aunque no hay datos de rendimiento que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 B de parámetros en FP16 se necesitan aproximadamente 62,6 GB solo para los pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 31-35 GB; en 4 bits, aproximadamente 16-20 GB.
- GPU recomendadas: para FP16, una A100 80 GB o H100 80 GB; para 8 bits, una A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) podría ser suficiente, aunque no está confirmado.
- ¿Cabe en GPU de consumo? Posiblemente en una RTX 4090 con cuantización de 4 bits, pero no hay datos oficiales que lo verifiquen.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se generen cuantizaciones GGUF (no disponibles en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pakasar/sn92-generalist-4 | 31,3 B | no disponible | Apache 2.0 | Gated en HF |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B | no disponible | no disponible | no disponible |
| Gemma 4 (familia base) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación mínima: no hay model card detallada, lo que impide conocer sesgos, datos de entrenamiento y comportamiento esperado.
- Riesgo de alucinación: sin evaluación publicada, no puede descartarse un riesgo elevado en tareas factuales.
- Idiomas no especificados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en producción.
- Licencia: Apache 2.0, pero al derivar de un modelo base (karpo-decision-31B) y de la familia Gemma 4, deben verificarse las condiciones de la licencia original del modelo base, que puede imponer restricciones adicionales.
- Sin benchmarks: no hay evidencia pública de calidad, por lo que no se recomienda su uso en producción sin una evaluación previa.
- Fecha de creación futura (2026): el metadato indica una fecha de creación posterior a la actual, lo que sugiere posibles inconsistencias en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/pakasar/sn92-generalist-4
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
