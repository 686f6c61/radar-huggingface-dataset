# xl-24/gemma4-26b-atc-finetune-32-64-v5

## Resumen

`xl-24/gemma4-26b-atc-finetune-32-64-v5` es un ajuste fino (finetune) del modelo `unsloth/gemma-4-26B-A4B-it`, publicado por el usuario `xl-24` en Hugging Face. Se trata de un modelo de la familia Gemma 4 en su variante de 26B de parametros totales con arquitectura Mixture of Experts (MoE), segun se deduce de la nomenclatura "A4B" (aproximadamente 4B de parametros activos por token). El ajuste se ha realizado con la libreria Unsloth, que el autor indica que acelera el entrenamiento 2x.

El modelo hereda las capacidades del Gemma 4 26B A4B instruct de Google, pero ha sido especializado mediante un finetune del que no se detalla la composicion del dataset ni el objetivo concreto (el sufijo "atc" y "32-64" sugiere posiblemente un contexto de entrenamiento de 32k a 64k tokens, aunque no se confirma). El repositorio ocupa 4.1 GB, lo que indica que probablemente se han subido pesos en cuantizacion o en precision reducida, o bien solo una parte de los pesos del modelo completo.

La relevancia de esta ficha es limitada: se trata de un modelo con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada, sin benchmarks publicados y sin documentacion sobre el proceso de entrenamiento. Se recomienda precaucion antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Gemma 4 |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | ~4B (segun nomenclatura "A4B" del modelo base) |
| Longitud de contexto | no disponible (el sufijo "32-64" sugiere 32k-64k, sin confirmar) |
| Tipos de cuantizacion | no disponible (repo de 4.1 GB, probablemente cuantizado, sin confirmar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 4.1 GB |
| Modelo base | unsloth/gemma-4-26B-A4B-it |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 4 en su variante MoE de 26B parametros totales con aproximadamente 4B activos, segun la nomenclatura del modelo base `unsloth/gemma-4-26B-A4B-it`. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, numero de expertos ni mecanismo de enrutamiento, ya que la model card del finetune no incluye estos datos y no se ha proporcionado la model card del modelo base.

El proceso de entrenamiento se realizo con Unsloth, segun indica el autor, lo que sugiere un ajuste fino eficiente en memoria (posiblemente con LoRA o QLoRA, aunque no se especifica). No se detalla el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni ninguna innovacion tecnica adicional. El sufijo "32-64" en el nombre del modelo podria referirse a la longitud de contexto usada durante el entrenamiento, pero es una especulacion no confirmada.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y respuesta a instrucciones, heredadas del modelo base instruct.
- Capacidades de codigo y matematicas presumiblemente heredadas del modelo base, aunque no verificadas en este finetune.
- Soporte de tool calling / function calling: no confirmado en este finetune (el modelo base podria soportarlo).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede emplearse para generar respuestas en dominios generales, aunque al ser un finetune sin documentacion se recomienda validar su calidad antes de usarlo.
- Experimentacion con arquitecturas MoE en entornos de investigacion: util para estudiar el comportamiento de un modelo de 26B totales con ~4B activos en tareas de generacion.
- Base para nuevos ajustes finos: al estar bajo licencia Apache 2.0 y en formato safetensors, puede servir como punto de partida para finetunes especificos.
- Evaluacion comparativa de finetunes comunitarios: util para medir el impacto de ajustes no documentados frente al modelo base.
- Generacion de texto en pipelines de transformers: compatible con la libreria transformers y con text-generation-inference segun las etiquetas.
- Despliegue en entornos con recursos moderados: si los 4.1 GB del repo corresponden a una cuantizacion, podria ejecutarse en GPU de consumo, aunque esto no esta confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio ocupa 4.1 GB, lo que sugiere pesos cuantizados; en ese caso podria caber en GPU de consumo con 8-12 GB de VRAM, pero no se confirma.
- GPU recomendadas: no disponible. Para un modelo de 26B totales en precision completa se requeririan varias GPU (A100 80GB, H100), pero la cuantizacion podria reducirlo.
- ¿Cabe en GPU de consumo? Posiblemente en RTX 3090/4090 si los pesos estan cuantizados a 4 bits, sin confirmar.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta), potencialmente llama.cpp u Ollama si se generan GGUF, aunque no se proporcionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xl-24/gemma4-26b-atc-finetune-32-64-v5 | 26B totales / ~4B activos | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| unsloth/gemma-4-26B-A4B-it (modelo base) | 26B totales / ~4B activos | no disponible | no disponible | Hugging Face |
| Gemma 4 26B A4B instruct (Google) | 26B totales / ~4B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documenta el dataset de entrenamiento, el objetivo del finetune ni los hiperparametros.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Solo declarado para ingles; el rendimiento en otros idiomas es incierto.
- Riesgo de alucinacion y sesgos heredados del modelo base, no evaluados en este finetune.
- El sufijo "atc" y "32-64" no esta explicado; podria indicar un dominio o contexto especifico no documentado.
- El tamano del repo (4.1 GB) es inferior al esperado para un modelo de 26B en precision completa (que rondaria 50 GB en bf16), lo que sugiere cuantizacion o pesos parciales; conviene verificar la integridad antes de usarlo.
- Licencia Apache 2.0 permite uso comercial, pero al ser un finetune de un modelo base cuyas condiciones no se detallan, conviene revisar la licencia del modelo base.
- No apto para produccion sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/xl-24/gemma4-26b-atc-finetune-32-64-v5
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
