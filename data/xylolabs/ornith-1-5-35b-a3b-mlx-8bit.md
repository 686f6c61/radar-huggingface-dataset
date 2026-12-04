# Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs. El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura qwen3_5_moe, 34.660.608.768 parametros totales y, segun la nomenclatura A3B, aproximadamente 3.000 millones de parametros activos por token. Esta version no introduce cambios arquitectonicos: reproduce el modelo original con pesos cuantizados en 8 bits (afin de grupo 64) y normas, escalas y sesgos en BF16, lo que permite ejecutarlo en equipos Apple con memoria unificada.

La relevancia de esta ficha es practica: ofrece una via para desplegar un MoE de 35B en un MacBook Pro o Mac Studio con 64 GB de memoria unificada, manteniendo una fidelidad alta respecto al modelo BF16 de referencia. Segun la model card, la divergencia KL media frente al BF16 es de 0,021960 en WikiText-2 y 0,015390 en prosa reservada, con una coincidencia top-1 del 93,79% y 95,05% respectivamente. El repositorio ocupa 36,8 GB y la licencia es MIT, lo que facilita su uso comercial.

El modelo esta pensado para generacion de texto y conversacion en local sobre hardware Apple, con una ventana de contexto declarada de 32K tokens en los escenarios de hardware documentados. No se dispone de informacion publicada sobre idiomas soportados ni sobre resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que esta ficha se limita a los datos verificables de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`) |
| Parametros totales | 34.660.608.768 |
| Parametros activos | aproximadamente 3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin de grupo 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS mixta 4/6/8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 36,8 GB |
| Libreria | mlx |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B (revision `10fbf86f`) |
| Fecha de publicacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) etiquetada como `qwen3_5_moe`, con 34.660.608.768 parametros totales y un subconjunto activo por token del orden de 3B, segun la convencion de nombres A3B. Esta ficha corresponde a una cuantizacion, no a un reentrenamiento: Xylolabs aplica cuantizacion afin de 8 bits con grupo de 64 sobre los pesos del modelo original, manteniendo en BF16 las normas, escalas y sesgos para preservar estabilidad numerica. La calibracion de la variante 4 bits companera utiliza OBS basado en Hessiano, segun la nota de actualizacion del 2026-12-04.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos. La evaluacion publicada se centra exclusivamente en la fidelidad de la cuantizacion: divergencia KL y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no se documentan resultados especificos en la model card.
- Ejecucion local en Apple Silicon mediante MLX, con el comando `mlx_lm.generate`.
- Ventana de contexto de 32K tokens en los escenarios de hardware documentados.
- Cuantizacion de 8 bits con alta fidelidad: 93,79% de coincidencia top-1 en WikiText-2 y 95,05% en prosa reservada frente a BF16.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Asistente de programacion en local: el modelo puede ejecutarse en un MacBook Pro con 64 GB de memoria unificada y generar codigo o explicaciones sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de aplicaciones conversacionales: con 32K tokens de contexto se pueden mantener conversaciones largas con historial extenso, util para validar productos de chat antes de invertir en infraestructura GPU.
- Procesamiento de documentos extensos en local: la ventana de 32K permite resumir o extraer informacion de contratos, informes o articulos sin fragmentarlos en exceso.
- Desarrollo en portatiles Apple: al ocupar 36,8 GB y caber en 64 GB de memoria unificada, permite a desarrolladores individuales trabajar con un MoE de 35B sin servidores dedicados.
- Evaluacion comparativa de cuantizaciones: la publicacion de metricas KL y top-1 frente a BF16 facilita estudios sobre el impacto de la cuantizacion en 8 y 4 bits para pipelines de investigacion.
- Despliegue de bajo coste en Mac Studio: con 128 GB o 256 GB de memoria unificada se puede servir el modelo en 8 bits con contexto completo de 32K para equipos pequenos o uso interno.
- Generacion de contenido asistida: redaccion y reescritura de textos con la fidelidad de un modelo de 35B, aprovechando la licencia MIT para uso comercial.

## Benchmarks y rendimiento

La model card no publica resultados de tareas estandar (MMLU, HumanEval, GSM8K). Solo documenta metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, BF16 en normas/escalas/sesgos) | 36,83 GB | 0,021960 | 93,79% | 0,015390 | 95,05% |
| MLX 4-bit OBS (mixta 4/6/8 bits, g=64) | 21,39 GB | 0,045142 | 91,28% | 0,046868 | 91,98% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB para el modelo en 8 bits con contexto de 32K (MacBook Pro o Mac Studio).
- Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: soportan el modelo en 8 bits con 32K de contexto segun la model card.
- Tamano en disco: 36,8 GB para los pesos en 8 bits; la variante 4 bits ocupa 21,39 GB.
- GPU dedicadas (A100, H100, RTX 4090): no documentadas; el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: no aplicable al formato MLX; en Apple Silicon requiere al menos 64 GB de memoria unificada.
- Despliegue: `mlx_lm.generate` (libreria MLX). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-8bit | 34,66B totales, ~3B activos | 32K | MLX safetensors | MIT | Cuantizacion 8 bits, KL 0,021960 en WikiText-2 |
| Ornith-1.5-35B-A3B-MLX-4bit | 34,66B totales, ~3B activos | no disponible | MLX safetensors | MIT | Cuantizacion mixta 4/6/8 bits, 21,39 GB, KL 0,045142 |
| ornith-ai/Ornith-1.5-35B-A3B (BF16) | 34,66B totales, ~3B activos | no disponible | safetensors | MIT | Referencia sin cuantizar; mayor huella de memoria |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La ficha corresponde a una cuantizacion: cualquier degradacion respecto al BF16 se refleja en las metricas KL y top-1 publicadas; no se garantiza equivalencia exacta en tareas generativas.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos generativos; requiere validacion en produccion.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Contexto limitado a 32K tokens en los escenarios de hardware documentados; superarlo puede degradar la calidad.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a CUDA sin conversion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B por si impone requisitos adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.
- No se documentan resultados de benchmarks de tareas, por lo que la evaluacion cualitativa queda pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 4 bits: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
