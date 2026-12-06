# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic es un ajuste fino del modelo Mistral Small 3.2 24B Instruct (versión 2506) publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored", es decir, un modelo al que se le ha eliminado total o parcialmente el comportamiento de rechazo (refusal) mediante técnicas de modificación de pesos, con el objetivo de que responda a peticiones que el modelo original declinaría. El autor etiqueta el proceso como "reproducible" y "MPOA", aunque la model card no detalla la metodología exacta en la información disponible.

El modelo hereda la arquitectura y capacidades del Mistral Small 3.2 24B, un transformer multimodal (image-text-to-text) de 24.011.361.280 parámetros con licencia Apache 2.0 y soporte para una veintena de idiomas. Al estar basado en la versión Instruct 2506, incorpora las mejoras de instrucción, tool calling y razonamiento del modelo original, pero con las salvaguardas de seguridad reducidas o eliminadas.

Es relevante ahora porque representa un ejemplo de la creciente familia de modelos "heretic" y "abliterated" que circulan en Hugging Face, y porque combina una base sólida (Mistral Small 3.2) con una modificación controvertida. El acceso está restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo, y su licencia declarada es Apache 2.0, aunque las implicaciones de la modificación de comportamiento deben evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Mistral 3 (mistral3) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con vLLM) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 48,1 GB |
| Acceso | restringido (gated) |
| Libreria | vllm |
| Modelo base | unsloth/Mistral-Small-3.2-24B-Instruct-2506 |

## Arquitectura y entrenamiento

El modelo se basa en Mistral Small 3.2 24B Instruct 2506, un transformer multimodal de la familia mistral3 que procesa texto e imagen (pipeline image-text-to-text). La información disponible no detalla la composición del dataset de entrenamiento original ni el número de tokens utilizados, ni si hubo fases de RLHF o DPO en la versión base. Tampoco se especifica la innovación técnica concreta del ajuste "MPOA" ni el procedimiento exacto de abliteration aplicado.

El ajuste fino realizado por richardyoung se etiqueta como "heretic", "uncensored", "decensored" y "abliterated", términos que en la práctica indican la eliminación o atenuación de las direcciones de activación asociadas al rechazo de peticiones. El autor describe el proceso como "reproducible", pero no se aporta en la información disponible el detalle de los pasos, los datos utilizados ni las métricas de evaluación del ajuste.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados de Mistral Small 3.2 24B Instruct.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Generación de código y resolución de tareas de matemáticas, según las capacidades del modelo base.
- Soporte de tool calling y function calling (capacidad del Instruct 2506 original).
- Capacidades multilingües en 23 idiomas, incluyendo español, francés, alemán, portugués, italiano, japonés, coreano, ruso, chino, árabe, hindi y vietnamita, entre otros.
- Comportamiento "decensored": responde a peticiones que el modelo base rechazaría, según la etiqueta del autor.
- Compatibilidad con vLLM para despliegue de alto rendimiento.
- No se especifica en la información disponible si conserva modo "thinking" explícito ni si mantiene las capacidades de audio.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta al comportamiento de rechazo y a la calidad de las respuestas, comparándolo con el modelo base en tareas controladas.
- Generación de contenido creativo sin restricciones temáticas: útil para escritura de ficción, guiones o narrativa que aborde temas sensibles y que el modelo original declinaría.
- Red teaming y evaluación de robustez: sirve como modelo "sin salvaguardas" para probar sistemas de moderación y detectar respuestas problemáticas en pipelines de seguridad.
- Procesamiento multimodal de documentos: al heredar la capacidad image-text-to-text, puede extraer y describir información de imágenes y documentos escaneados en entornos de investigación.
- Asistencia multilingüe en 23 idiomas: adecuado para prototipos de atención al cliente o traducción en idiomas menos cubiertos por otros modelos, aunque con las cautelas de un modelo modificado.
- Experimentación con tool calling en agentes: al conservar el soporte de function calling del base, puede integrarse en prototipos de agentes que requieran respuestas sin filtros previos.
- Fine-tuning posterior: al ser un modelo abliterated, puede servir como punto de partida para ajustes que necesiten evitar el sesgo de rechazo del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 48 GB solo para pesos, más overhead de KV cache; se recomienda al menos 80 GB para contexto largo.
- En cuantización de 8 bits: en torno a 24-26 GB de VRAM.
- En cuantización de 4 bits: en torno a 13-15 GB de VRAM, viable en GPUs consumer de gama alta.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para FP16 con contexto amplio; RTX 4090 (24 GB) viable en 8 bits o 4 bits con contexto reducido.
- Cabe en GPU consumer (RTX 4090, RTX 3090) únicamente con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM (librería declarada en el repo), llama.cpp y Ollama para cuantizaciones GGUF, TGI para serving en producción.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic | 24,0 B | no disponible | Si | apache-2.0 | Gated |
| unsloth/Mistral-Small-3.2-24B-Instruct-2506 (base) | 24,0 B | no disponible | Si | apache-2.0 | Abierto |
| Mistral Small 3.1 24B Instruct | 24,0 B | no disponible | Si | apache-2.0 | Abierto |
| Otras variantes abliterated de Mistral Small 24B | 24,0 B | no disponible | Si | variable | Variable |

La comparativa se limita a la familia Mistral Small 24B porque la información disponible no incluye datos de rendimiento que permitan contrastar con modelos de otros fabricantes. La diferencia principal frente al base es la modificación del comportamiento de rechazo, no la arquitectura ni el tamaño.

## Limitaciones y advertencias

- Modelo "decensored": la eliminación de salvaguardas implica un mayor riesgo de generar contenido dañino, ofensivo o ilegal; no es apto para producción sin moderación externa.
- Riesgo elevado de alucinación y de respuestas factualmente incorrectas, agravado por la modificación de pesos que puede degradar capacidades del modelo base.
- Sesgos conocidos del modelo base Mistral Small 3.2, potencialmente amplificados por el ajuste; no se documentan evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 declarada, pero el uso comercial de un modelo abliterated puede contravenir políticas de plataformas y legislaciones sobre contenido; revisar términos antes de desplegar.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la distribución.
- No se documentan en la información disponible la longitud de contexto exacta, los tipos de cuantización oficiales ni el procedimiento "MPOA" detallado, lo que dificulta la reproducibilidad prometida.
- Solo 82 descargas y 0 likes en el momento de la consulta: escasa validación comunitaria y ausencia de evaluaciones independientes.
- El autor no publica benchmarks ni comparaciones con el modelo base, por lo que no puede verificarse la magnitud de la degradación o mejora.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic
- Modelo base: https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506
- Paper referenciado en tags (arXiv:2611.17846): https://arxiv.org/abs/2611.17846
- Repositorio de vLLM: https://github.com/vllm-project/vllm
