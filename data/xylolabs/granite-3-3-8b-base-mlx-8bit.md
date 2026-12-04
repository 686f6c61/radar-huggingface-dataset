# Xylolabs/granite-3.3-8b-base-MLX-8bit

## Resumen

Granite-3.3-8b-base-MLX-8bit es una cuantizacion en 8 bits del modelo base IBM Granite 3.3 8B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. Se trata de una conversión de pesos, no de un modelo entrenado desde cero: el autor toma el checkpoint oficial `ibm-granite/granite-3.3-8b-base` (commit `cfb7adb4`) y lo cuantiza con precision afin de 8 bits y grupos de 64, manteniendo normas, escalas y sesgos en BF16.

El modelo resuelve el problema de desplegar un LLM de 8.170 millones de parametros en equipos Mac con memoria unificada, sin necesidad de GPU dedicada. Con un tamano de repositorio de 8,7 GB, el peso cuantizado ocupa 8,68 GB, lo que permite cargarlo en MacBook Air o Mac mini de 16 GB con contexto de 8K, y en equipos de 24 GB o mas con contexto de 32K.

Es relevante ahora porque la cuantizacion 8-bit preserva casi intacta la distribucion de salida del modelo original: segun la model card, la divergencia KL media frente a la referencia BF16 es de 0,000957 en WikiText-2 y la coincidencia top-1 es del 98,05%, con cifras similares en prosa held-out (KL 0,001078, top-1 97,97%). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 3.3 8B base) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K en equipos con 24 GB o mas; 8K en equipos de 16 GB segun la model card |
| Tipos de cuantizacion | 8-bit affine con grupos de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento. La arquitectura subyacente es la del modelo base IBM Granite 3.3 8B, un transformer decoder-only denso de 8.170 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: pesos en 8 bits con esquema affine y tamano de grupo 64, manteniendo en BF16 las normas, escalas y sesgos para preservar estabilidad numerica. La model card reporta metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2 y prosa held-out, y menciona que la calibracion OBS con informacion de Hessian se empleo en la variante de 4 bits emparejada (`Xylolabs/granite-3.3-8b-base-MLX-4bit`), no en esta de 8 bits.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no instruido): no incluye alineamiento conversacional ni formato de chat predefinido.
- Razonamiento y generacion de codigo y matematicas en la medida en que lo soporte el checkpoint base de IBM Granite 3.3 8B; no se detallan capacidades especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint base.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base, requiere prompting o fine-tuning para estos flujos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con `mlx_lm.generate` en un MacBook con 16 GB para experimentar con generacion de texto sin depender de la nube, gracias a los 8,68 GB de peso cuantizado.
- Fine-tuning y adaptacion posterior: al ser un modelo base Apache 2.0, sirve como punto de partida para ajuste supervisado o LoRA en tareas especificas (clasificacion, extraccion, resumen) sobre Apple Silicon.
- Generacion aumentada por recuperacion (RAG) en local: con contexto de hasta 32K en equipos de 24 GB o mas, se puede inyectar documentacion extensa y generar respuestas citando el contexto.
- Evaluacion de tecnicas de cuantizacion: util como referencia practica para medir el impacto de 8 bits frente a BF16 y frente a la variante de 4 bits del mismo autor, usando las metricas KL y top-1 reportadas.
- Desarrollo de asistentes de codigo offline: el modelo puede completar y explicar fragmentos de codigo en un portatil Apple, sin enviar codigo propietario a servicios externos.
- Educacion e investigacion: reproduccion de experimentos de generacion de texto con un checkpoint de pesos abiertos y licencia permisiva, en entornos sin GPU NVIDIA.
- Generacion de borradores y texto tecnico: redaccion asistida de documentacion o notas tecnicas en local, con control total sobre los datos.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 en normas/escalas/sesgos) | 8,68 GB | 0,000957 | 98,05% | 0,001078 | 97,97% |
| MLX 4-bit OBS (mixta 4/6/8 bits, affine g=64) | 5,99 GB | 0,023402 | 92,66% | 0,019255 | 92,45% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8,68 GB de pesos; con overhead de runtime, la model card indica que cabe en equipos de 16 GB (contexto 8K) y de 24 GB o mas (contexto 32K).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer GPU: si, en equipos Apple consumer (MacBook Air, Mac mini, MacBook Pro) segun la tabla de la model card.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/granite-3.3-8b-base-MLX-8bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/granite-3.3-8b-base-MLX-8bit | 8.170 M | 32K (24 GB+) / 8K (16 GB) | 8-bit affine g=64 | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/granite-3.3-8b-base-MLX-4bit | 8.170 M | No disponible | Mixta 4/6/8 bits OBS | Apache 2.0 | Hugging Face, MLX |
| ibm-granite/granite-3.3-8b-base (BF16) | 8.170 M | No disponible en la informacion | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros autores; la comparacion se limita a parametros, formato, licencia y fidelidad de cuantizacion.

## Limitaciones y advertencias

- Al ser un modelo base, no esta alineado para conversacion: puede generar contenido inapropiado o repetitivo sin un prompting y filtrado adecuados.
- Riesgo de alucinacion inherente a los LLM; no hay datos especificos de mitigacion en la informacion disponible.
- Idiomas soportados no documentados en esta publicacion; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Restriccion de plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base de IBM; conviene revisar la model card original.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni limitaciones de contexto mas alla de las tablas de hardware.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Variante 4-bit emparejada: https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
