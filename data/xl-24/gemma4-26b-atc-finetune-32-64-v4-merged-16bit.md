# xl-24/gemma4-26b-atc-finetune-32-64-v4-merged-16bit

## Resumen

`xl-24/gemma4-26b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (fine-tuning) del modelo `unsloth/gemma-4-26B-A4B-it`, publicado por el usuario xl-24 bajo licencia Apache 2.0. El nombre del repositorio sugiere un entrenamiento orientado a tareas de control de tráfico aéreo (ATC, del inglés Air Traffic Control), aunque la model card no documenta explícitamente el dataset ni el objetivo del ajuste. Se distribuye en formato safetensors de 16 bits y es compatible con el pipeline `image-text-to-text`, lo que indica que conserva la capacidad multimodal del modelo base.

El modelo base pertenece a la familia Gemma 4 de Google y, por la nomenclatura A4B, se trata presumiblemente de una arquitectura de mezcla de expertos (MoE) con 26 000 millones de parámetros totales y aproximadamente 4000 millones activos por token. El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según indica la propia model card.

La relevancia de esta ficha es limitada por la escasez de documentación: el repositorio no incluye detalles sobre el dataset de entrenamiento, hiperparámetros, benchmarks ni instrucciones de uso específicas. Cualquier evaluación en producción debería partir de una validación empírica propia contra el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), derivada de Gemma 4 (inferido de la nomenclatura A4B) |
| Parametros totales | 26 000 millones (inferido del nombre del modelo base) |
| Parametros activos | ~4000 millones (inferido de la nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se publica en 16 bits; el modelo base admite cuantizaciones estándar tipo GGUF/AWQ, pero no se documenta) |
| Idiomas soportados | en (inglés), según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 bits) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B de Google, un transformer multimodal con mezcla de expertos que procesa entradas de imagen y texto. La nomenclatura A4B indica activación de aproximadamente 4000 millones de parámetros por token sobre un total de 26 000 millones, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño.

El ajuste fino se realizó con Unsloth y TRL, según la model card, lo que sugiere el uso de técnicas de entrenamiento eficiente en memoria (LoRA o QLoRA) y posterior fusión de adaptadores en pesos de 16 bits, coherente con el sufijo `merged-16bit` del repositorio. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá de las propias del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`), presumiblemente conservado del Gemma 4 original.
- Razonamiento y generación de código: capacidades del modelo base, no verificadas tras el ajuste.
- Soporte de tool calling y function calling: no documentado en este repositorio; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: limitado al inglés según la model card, aunque el modelo base podría soportar más idiomas.
- Capacidad especial de dominio: el nombre sugiere especialización en control de tráfico aéreo (ATC), pero no se detalla en la documentación.

## Casos de uso

- Asistencia en control de tráfico aéreo: el sufijo `atc` del repositorio sugiere un ajuste orientado a tareas de este dominio; podría emplearse para generar borradores de instrucciones o resumir comunicaciones, siempre con supervisión humana y validación frente al modelo base.
- Procesamiento de documentación técnica aeronáutica: al conservar la multimodalidad, podría extraer información de capturas de pantalla de radar o paneles y combinarla con texto.
- Prototipado de asistentes conversacionales en inglés: el modelo puede desplegarse en pipelines de `text-generation-inference` para pruebas de concepto.
- Investigación sobre ajuste fino eficiente: sirve como ejemplo de flujo Unsloth + TRL + fusión de adaptadores para estudiar el impacto del fine-tuning en modelos MoE multimodales.
- Evaluación comparativa contra el modelo base: útil para medir la degradación o mejora en tareas generales tras el ajuste de dominio.
- Generación de código y razonamiento general en inglés: capacidades heredadas del base, aplicables a tareas de desarrollo si la validación empírica lo confirma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 52 GB solo para pesos (26 000 millones × 2 bytes), más overhead de activaciones y KV cache; no cabe en GPUs de consumo de 24 GB sin cuantización.
- GPU recomendadas para 16 bits: A100 80 GB, H100 80 GB, o múltiples RTX 4090/6000 Ada con paralelización.
- GPU de consumo: posible con cuantizaciones de 4-8 bits (no publicadas en este repo), estimándose ~14-28 GB de VRAM según esquema.
- Opciones de despliegue: `text-generation-inference` (etiqueta presente en el repo), transformers con `accelerate`, y presumiblemente vLLM y llama.cpp si se generan cuantizaciones GGUF a partir de los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xl-24/gemma4-26b-atc-finetune-32-64-v4-merged-16bit | 26B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face |
| unsloth/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 26B-A4B (original de Google) | 26B totales / ~4B activos | no disponible | Apache 2.0 (según repo) | Hugging Face / Google |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Documentación mínima: no se especifican dataset, hiperparámetros ni evaluación, lo que impide garantizar el comportamiento del ajuste.
- Riesgo de olvido catastrófico: el fine-tuning sobre un dominio específico (presuntamente ATC) puede degradar capacidades generales del modelo base.
- Sesgos: no documentados; hereda los del modelo base y los del dataset de ajuste, que se desconoce.
- Alucinación: riesgo inherente a los modelos generativos, especialmente crítico en un dominio de seguridad como el control aéreo.
- Idioma: la model card declara únicamente inglés, lo que limita su uso en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y de los datos de ajuste, no documentados.
- No apto para producción en dominios críticos sin validación exhaustiva y supervisión humana.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/xl-24/gemma4-26b-atc-finetune-32-64-v4-merged-16bit)
- [Modelo base: unsloth/gemma-4-26B-A4B-it](https://huggingface.co/unsloth/gemma-4-26B-A4B-it)
- [Unsloth (GitHub)](https://github.com/unslothai/unsloth)
- [TRL de Hugging Face](https://github.com/huggingface/trl)
