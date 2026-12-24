# WijewardhanaNT/bx_stage1_te_10000_BLOOMZ-3B-instruct

## Resumen

`WijewardhanaNT/bx_stage1_te_10000_BLOOMZ-3B-instruct` es un adaptador LoRA publicado en Hugging Face por el usuario WijewardhanaNT sobre el modelo base `bigscience/bloomz-3b`, un transformer autoregresivo de 3.000 millones de parametros desarrollado por BigScience. El repositorio contiene pesos PEFT en formato safetensors y se distribuye con la libreria `peft`, por lo que no es un modelo autonomo: requiere cargar el modelo base y aplicar el adaptador.

El nombre del repositorio sugiere un ajuste fino de una etapa (`stage1`) con unos 10.000 pasos o ejemplos sobre un corpus no especificado, pero la model card es la plantilla por defecto de Hugging Face y no documenta datos de entrenamiento, hiperparametros ni evaluaciones. Tampoco se declara licencia ni idiomas soportados.

Su relevancia es limitada: registra 0 descargas y 0 likes en el momento de la consulta, no incluye resultados de benchmarks y la documentacion esta sin completar. Se trata, por tanto, de un artefacto experimental de investigacion mas que de un modelo listo para produccion, y cualquier evaluacion debe remitirse al comportamiento del modelo base `bloomz-3b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (familia BLOOM), adaptador LoRA sobre `bigscience/bloomz-3b` |
| Parametros totales | 3.000 millones en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BLOOMZ-3B usa 2.048 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre `bigscience/bloomz-3b`. El modelo base pertenece a la familia BLOOM, un transformer decoder-only con atencion causal y embeddings de posicion ALiBi, entrenado originalmente por BigScience en un corpus multilingue de 46 idiomas; `bloomz-3b` es la variante ajustada con instrucciones mediante tecnicas de crosslingual multitask finetuning. El adaptador congela los pesos del modelo base y anade matrices de bajo rango en las capas seleccionadas, lo que reduce drasticamente el numero de parametros entrenables.

No hay informacion sobre el dataset de ajuste, el numero de tokens procesados, la composicion del corpus, el regimen de precision (fp16, bf16, fp32) ni si se emplearon tecnicas de alineacion como RLHF o DPO. El nombre del repositorio (`bx_stage1_te_10000_BLOOMZ-3B-instruct`) apunta a una primera etapa de entrenamiento de aproximadamente 10.000 pasos o muestras, pero es una inferencia a partir del identificador, no un dato documentado. La unica version de framework declarada es PEFT 0.21.0.

## Capacidades

- Generacion de texto autoregresiva en el modelo base; las capacidades del adaptador concreto no estan documentadas.
- El modelo base BLOOMZ-3B esta ajustado para seguir instrucciones, pero no hay evidencia publicada del efecto del adaptador sobre esa capacidad.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles para el adaptador; el modelo base cubre 46 idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de adaptadores LoRA en investigacion: el repositorio sirve para reproducir o inspeccionar un ajuste fino de una etapa sobre BLOOMZ-3B, cargando el modelo base con `transformers` y el adaptador con `peft`.
- Experimentos academicos de ajuste eficiente en parametros: util como punto de partida para comparar configuraciones de LoRA (rango, capas objetivo, tasa de aprendizaje) sobre un modelo de 3.000 millones de parametros.
- Generacion de texto en entornos con recursos limitados: al combinarse con cuantizacion del modelo base, un modelo de 3.000 millones puede ejecutarse en GPU de consumo, aunque la calidad del adaptador no esta verificada.
- Prototipado de pipelines de generacion de texto con `transformers`: sirve como ejemplo de integracion de un adaptador PEFT en un pipeline de `text-generation`.
- Analisis de artefactos del ecosistema PEFT: permite estudiar la estructura de pesos safetensors de un adaptador y su trazabilidad respecto al modelo base.
- Base para un segundo ajuste fino: el adaptador podria servir como inicializacion en una etapa posterior, siempre que se documente y valide el comportamiento resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3.000 millones de parametros requiere aproximadamente 6 GB en fp16/bf16, unos 3-4 GB en cuantizacion de 8 bits y unos 2-3 GB en cuantizacion de 4 bits. El adaptador LoRA anade una sobrecarga minima, no cuantificada.
- GPU recomendadas: A100 40 GB, H100, L40S o A6000 para inferencia en fp16 con margen amplio; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en fp16 o con cuantizacion.
- GPU de consumo: cabe en tarjetas de 8-12 GB si se cuantiza el modelo base (por ejemplo, RTX 3060 12 GB o RTX 4070). En 4 bits puede ejecutarse en GPU de 6-8 GB.
- Opciones de despliegue: `transformers` con `peft` para cargar el adaptador; vLLM y Text Generation Inference para servir el modelo fusionado (requiere fusionar los pesos LoRA antes); llama.cpp y Ollama solo si se convierte y cuantiza el modelo fusionado, ya que no cargan adaptadores PEFT nativamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (sobre bloomz-3b) | 3.000 M (base) | no disponible | no disponible | Hugging Face, 0 descargas | Sin benchmarks ni documentacion |
| bigscience/bloomz-3b | 3.000 M | 2.048 tokens | BigScience BLOOM RAIL v1.0 (uso comercial con restricciones) | Ampliamente disponible | Modelo base con evaluaciones publicadas |
| bigscience/bloom-3b | 3.000 M | 2.048 tokens | BigScience BLOOM RAIL v1.0 | Ampliamente disponible | Version sin ajuste instruccional |
| Llama 3.2 3B instruct | 3.200 M | 128.000 tokens | Llama 3.2 Community License | Ampliamente disponible | Contexto mucho mayor y benchmarks publicados |
| Qwen2.5 3B instruct | 3.090 M | 32.768 tokens | Apache 2.0 | Ampliamente disponible | Licencia permisiva y buen rendimiento en codigo |

La comparacion es aproximada: el adaptador no tiene metricas propias publicadas y su rendimiento depende del modelo base y de como se aplique el LoRA.

## Limitaciones y advertencias

- Model card sin completar: todos los campos clave (autor, datos de entrenamiento, licencia, idiomas, uso previsto) estan marcados como "[More Information Needed]".
- Sin licencia declarada: no hay autorizacion explicita para uso comercial, y la licencia final puede heredar las restricciones de BLOOM RAIL v1.0 del modelo base.
- Riesgo de alucinacion: inherente a modelos de 3.000 millones de parametros sin evaluacion de fidelidad; no hay datos que lo mitiguen.
- Sesgos conocidos del modelo base BLOOMZ-3B no medidos en este adaptador.
- Capacidad multilingue del adaptador no documentada; podria degradar el rendimiento multilingue del modelo base si el ajuste se realizo en un solo idioma.
- Sin benchmarks: no existe evidencia de mejora frente al modelo base ni de regresion en tareas previstas.
- 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- No es un modelo autonomo: requiere descargar `bigscience/bloomz-3b` (varios GB) y combinar los pesos; el tamano del repo (12,3 GB) sugiere que puede incluir pesos adicionales o copias del modelo base, lo que conviene verificar antes del despliegue.
- Para produccion se recomienda fusionar el adaptador con `peft` (`merge_and_unload`) y validar el modelo resultante frente al base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WijewardhanaNT/bx_stage1_te_10000_BLOOMZ-3B-instruct
- Modelo base: https://huggingface.co/bigscience/bloomz-3b
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de BLOOM: https://arxiv.org/abs/2211.05100
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
