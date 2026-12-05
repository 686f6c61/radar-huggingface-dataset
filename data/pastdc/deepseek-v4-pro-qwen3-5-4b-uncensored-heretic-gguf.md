# pastdc/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es una cuantización en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicada por el usuario pastdc en Hugging Face. Se trata de una distribución de pesos cuantizados pensada para inferencia local con llama.cpp y ecosistemas compatibles, derivada de un modelo base de aproximadamente 4.326 millones de parámetros (4,3B) que combina la nomenclatura de Qwen3.5 con un supuesto linaje DeepSeek-V4-Pro. El nombre del modelo sugiere una destilación con ajuste supervisado (SFT), entrenamiento orientado a matemáticas y STEM, y una variante "heretic" o "abliterated" que elimina los mecanismos de rechazo del modelo original.

El modelo base declara soporte multilingüe para inglés, chino, coreano, japonés, español y ruso, y se distribuye bajo licencia Apache 2.0. La ficha oficial incluye etiquetas que apuntan a razonamiento, destilación, tool calling implícito vía "endpoints_compatible" y un modo conversacional. El repositorio GGUF ocupa 41,0 GB, lo que indica que se han publicado múltiples niveles de cuantización, desde versiones de alta precisión hasta variantes más ligeras para hardware de consumo.

La relevancia de esta ficha es doble: por un lado, documenta un caso de cuantización de un modelo pequeño con supuestas capacidades de razonamiento y multilingüismo; por otro, sirve como ejemplo de las advertencias que rodean a los modelos "uncensored" y a las nomenclaturas que aluden a versiones de modelos que no están públicamente confirmadas. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que añade una capa de control de distribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no confirmado en detalle; el nombre sugiere linaje Qwen3.5) |
| Parámetros totales | 4.326.350.848 (4,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (niveles concretos no especificados en la información disponible) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 41,0 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta "qwen3_5" y la referencia a "DeepSeek-V4-Pro". El nombre sugiere una destilación desde un modelo mayor (posiblemente DeepSeek-V4-Pro) hacia una arquitectura Qwen3.5 de 4,3B parámetros, con un ajuste supervisado (SFT) orientado a matemáticas y STEM. Las etiquetas "reasoning", "distillation", "sft" y "mtp" (multi-token prediction) apuntan a un entrenamiento con datos de razonamiento y posiblemente predicción multi-token, aunque no se especifica el número de tokens de entrenamiento ni la composición del dataset.

La variante "heretic" o "abliterated" indica que se ha aplicado una técnica de eliminación de rechazos (abliteration) para reducir las negativas del modelo ante ciertas peticiones. No se documenta si hubo RLHF, DPO o un proceso de alineación posterior. Tampoco se detalla la innovación técnica concreta más allá de las etiquetas del repositorio. Cualquier afirmación sobre atención lineal, decodificación especulativa o arquitecturas híbridas sería especulativa y no está respaldada por la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational".
- Razonamiento y resolución de problemas matemáticos y STEM, según las etiquetas "reasoning", "math" y "stem".
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- Posible soporte de tool calling o function calling, inferido de la etiqueta "endpoints_compatible", aunque no se detalla el mecanismo.
- Modo de razonamiento explícito (etiquetas think) probable, dado el tag "reasoning", aunque no se confirma en la información disponible.
- Variante "uncensored"/"abliterated": el modelo ha sido modificado para reducir rechazos, lo que afecta a su comportamiento en dominios sensibles.
- No se confirman capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Asistencia técnica en inglés y español: el modelo puede mantener conversaciones multi-turno en ambos idiomas, aunque se desconoce la longitud de contexto exacta; adecuado para soporte de nivel básico en entornos controlados.
- Generación de código y resolución de problemas STEM: las etiquetas "math" y "stem" sugieren uso en tutoría o generación de ejercicios, pero sin benchmarks públicos no se puede garantizar su calidad frente a alternativas.
- Prototipado de chatbots multilingües: con soporte para seis idiomas, sirve para experimentar con interfaces conversacionales en coreano, japonés o ruso sin depender de APIs externas.
- Investigación sobre abliteration y seguridad: útil para estudiar cómo la eliminación de rechazos afecta a la calidad y a los sesgos del modelo en comparación con el base.
- Inferencia local en hardware de consumo: al ser GGUF y 4,3B parámetros, puede ejecutarse en GPUs consumer con cuantizaciones bajas, aunque el repo de 41 GB sugiere múltiples variantes.
- Evaluación de destilaciones: permite comparar el comportamiento de un modelo destilado de 4,3B frente a su supuesto profesor en tareas de razonamiento.
- Despliegue en entornos con requisitos de licencia permisiva: Apache 2.0 facilita su integración en productos comerciales, siempre que se respeten las condiciones de acceso gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 4,3B en GGUF, las cuantizaciones Q4 suelen requerir entre 2,5 y 3,5 GB, Q8 entre 4,5 y 5,5 GB, y FP16 alrededor de 8,6 GB, pero estos valores son estimaciones generales y no están confirmados para este modelo.
- GPU recomendadas: no disponible. Por tamaño, una RTX 3060 de 12 GB o superior podría alojar cuantizaciones medias; una RTX 4090 o A100 permitirían cuantizaciones altas o FP16.
- Cabe en GPU consumer: probablemente sí en cuantizaciones Q4/Q5 en GPUs con 6-8 GB, pero no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente vLLM o TGI si se convierte a safetensors; el repo incluye la etiqueta "text-generation-inference".
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (GGUF) | 4,3B | no disponible | Apache 2.0 | Gated en HF | Variante abliterated, multilingüe |
| Qwen2.5-4B-Instruct | 4B | 32k (típico) | Apache 2.0 | Público | Alternativa consolidada, sin abliteration |
| Llama-3.2-3B-Instruct | 3B | 128k | Llama 3.2 | Público con aceptación | Menor tamaño, contexto mayor |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Público | Enfoque STEM, sin variante uncensored |

La comparativa es orientativa: no se dispone de benchmarks del modelo analizado, por lo que no se puede establecer una comparación de rendimiento objetiva. La principal diferencia es la naturaleza "uncensored" y el linaje declarado, que no está verificado públicamente.

## Limitaciones y advertencias

- El modelo es una variante "uncensored"/"abliterated", lo que implica que puede generar contenido sensible, ofensivo o inseguro sin los filtros habituales; no es adecuado para producción sin moderación externa.
- Riesgo elevado de alucinación, especialmente en dominios STEM y matemáticas, al no haber benchmarks que validen su precisión.
- La nomenclatura "DeepSeek-V4-Pro" no está confirmada públicamente; podría tratarse de una denominación comercial o de un modelo no liberado, lo que genera incertidumbre sobre su procedencia real.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en pipelines de CI/CD.
- No se especifica la longitud de contexto, lo que impide garantizar conversaciones largas o procesamiento de documentos extensos.
- El soporte multilingüe declarado no está validado con evaluaciones; el rendimiento en español, coreano, japonés o ruso puede ser desigual.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" puede entrañar riesgos legales y reputacionales según la jurisdicción y el contexto de despliegue.
- El repositorio tiene muy pocas descargas y likes (1 y 1), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
