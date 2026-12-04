# xl-24/gemma4-26b-atc-finetune-32-64-v5-merged-16bit

## Resumen

`xl-24/gemma4-26b-atc-finetune-32-64-v5-merged-16bit` es un ajuste fino (finetune) del modelo `unsloth/gemma-4-26B-A4B-it`, publicado por el usuario xl-24 bajo licencia Apache 2.0. El nombre del repositorio sugiere un ajuste orientado a una tarea concreta (el segmento "atc" y los valores "32-64" podrian referirse a una configuracion de entrenamiento, aunque el autor no lo documenta), con los pesos fusionados en precision de 16 bits para su distribucion directa.

El modelo hereda la arquitectura de la familia Gemma 4 en su variante 26B-A4B, es decir, un transformer de tipo mezcla de expertos (MoE) con aproximadamente 26 mil millones de parametros totales y unos 4 mil millones activos por token, segun la convencion de nombres del modelo base. La pipeline declarada es `image-text-to-text`, lo que indica capacidades multimodales de entrada de imagen y texto.

La relevancia de esta ficha es limitada: se trata de un ajuste comunitario con cero descargas y cero likes, sin model card tecnica detallada, sin datos de entrenamiento publicados y con un repositorio de tamano reportado de 0.0 GB (probablemente por un problema de indexacion en el momento de la consulta). Debe tratarse como un artefacto experimental del que se desconoce el procedimiento exacto de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Gemma 4 26B-A4B) |
| Parametros totales | 26B (segun nombre del modelo base) |
| Parametros activos | ~4B (segun nombre del modelo base, A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits; el modelo base admite cuantizaciones GGUF/Unsloth, no confirmadas para este ajuste) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 4 en variante MoE 26B-A4B, es decir, un transformer con capa de mezcla de expertos en la que solo se activan aproximadamente 4 mil millones de parametros por token. Esta configuracion busca reducir el coste computacional de inferencia manteniendo la capacidad de representacion de un modelo de 26B. El modelo base `unsloth/gemma-4-26B-A4B-it` es una version instruct ajustada para conversacion, presumiblemente con tecnicas de RLHF o DPO, aunque el autor no lo detalla.

El ajuste fino se realizo con la libreria Unsloth y TRL de Hugging Face, segun indica la model card, lo que tipicamente implica entrenamiento LoRA/QLoRA de bajo rango seguido de una fusion (merge) de los adaptadores con los pesos base y su conversion a 16 bits. Los datos de entrenamiento, el numero de tokens, la composicion del dataset y la existencia de etapas de RLHF adicionales no estan documentados. Tampoco se especifica la tarea concreta a la que responde el sufijo "atc" ni el significado de "32-64" y "v5".

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instruct base.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con capacidad de describir o razonar sobre imagenes.
- Razonamiento de multiples pasos y respuesta a instrucciones, segun el comportamiento esperado del modelo base instruct.
- Soporte de tool calling y function calling: no confirmado para este ajuste; el modelo base Gemma 4 lo soporta de forma nativa, pero el ajuste fino puede haber alterado este comportamiento.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base podria tener cobertura adicional no declarada.
- Modo de razonamiento extendido (etiquetas think): no confirmado para este ajuste.

## Casos de uso

- Prototipado de asistentes multimodales en ingles: el modelo acepta pares imagen-texto y puede usarse para construir demos de descripcion de imagenes o respuesta a preguntas visuales, aprovechando la herencia de Gemma 4.
- Experimentacion academica con ajustes finos MoE: util como punto de partida para comparar el efecto de un finetune comunitario frente al modelo base en tareas concretas.
- Generacion de texto en ingles para tareas de dominio especifico: si el ajuste "atc" corresponde a un dominio vertical, podria emplearse en ese nicho, aunque el autor no lo documenta.
- Evaluacion de tecnicas de fusion de adaptadores: sirve como ejemplo practico de flujo Unsloth + TRL con merge a 16 bits.
- Base para nuevos ajustes: al estar en safetensors y licencia Apache 2.0, puede reutilizarse como punto de partida para finetunes adicionales.
- Despliegue en entornos de investigacion con TGI o transformers: compatible con `text-generation-inference` segun los tags, adecuado para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 52 GB solo para pesos (26B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se requieren GPUs de 80 GB para contexto largo.
- Cuantizacion a 8 bits: ~26 GB de pesos, viable en una A100 40GB o en configuraciones multi-GPU consumer.
- Cuantizacion a 4 bits: ~13-15 GB de pesos, potencialmente ejecutable en una RTX 4090 (24 GB) con contexto moderado, siempre que existan pesos GGUF/AWQ para este ajuste (no confirmados).
- GPU recomendadas: A100 80GB, H100 80GB para 16 bits; A100 40GB o 2x RTX 4090 para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), vLLM (compatible con arquitecturas Gemma, sujeto a soporte de la variante MoE), llama.cpp/Ollama solo si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xl-24/gemma4-26b-atc-finetune-32-64-v5-merged-16bit | 26B | ~4B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/gemma-4-26B-A4B-it (base) | 26B | ~4B | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 (otras variantes de la familia) | variable | variable | no disponible | Apache 2.0 | Hugging Face |
| Alternativas MoE abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base es la mas relevante: este ajuste anade un finetune no documentado sobre `unsloth/gemma-4-26B-A4B-it`, por lo que su rendimiento en tareas generales podria degradarse respecto al base si el ajuste se realizo sobre un dataset estrecho.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, hiperparametros, tarea objetivo ni evaluacion.
- Riesgo elevado de sobreajuste o degradacion en capacidades generales si el finetune se realizo sobre un dataset pequeno o de dominio muy concreto.
- Idioma limitado al ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Posible perdida de capacidades de tool calling o de razonamiento multimodal tras el ajuste, al no haberse evaluado.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de benchmarks.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el origen y la calidad de los datos de ajuste.
- El tamano reportado del repo (0.0 GB) sugiere que los pesos podrian no estar correctamente subidos o indexados; conviene verificar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xl-24/gemma4-26b-atc-finetune-32-64-v5-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
