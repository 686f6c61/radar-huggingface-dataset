# Xylolabs/Ling-3.0-tiny-MLX-4bit

## Resumen

Ling-3.0-tiny-MLX-4bit es una cuantizacion en 4 bits del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base pertenece a la familia Ling 3.0 de inclusionAI y emplea una arquitectura hibrida identificada en los metadatos como `bailing_hybrid`, con aproximadamente 7.890 millones de parametros totales. Esta version cuantizada ocupa 5,5 GB en disco y esta pensada para inferencia local en equipos Mac con memoria unificada de 16 GB o superior.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 8.000 millones de parametros en hardware de consumo de Apple, manteniendo una fidelidad razonable respecto a la referencia en BF16. Segun la model card, la cuantizacion 4-bit alcanza un acuerdo top-1 del 90,10% en WikiText-2 y del 91,90% en prosa reservada, con divergencia KL de 0,0545 y 0,0324 respectivamente. Existe una version hermana en 8 bits (8,87 GB) con mayor fidelidad.

El modelo se distribuye bajo licencia MIT y esta etiquetado para generacion de texto y uso conversacional. La informacion disponible no detalla la composicion del dataset de entrenamiento ni los resultados de benchmarks estandar, por lo que esta ficha se limita a los datos tecnicos publicados por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (tag `bailing_hybrid` en metadatos; detalles no disponibles) |
| Parametros totales | 7.893.355.648 (aprox. 7,89 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixta OBS (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16); existe version 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura etiquetada como `bailing_hybrid`, lo que sugiere una combinacion de mecanismos de atencion y posiblemente componentes de estado (SSM o similar), aunque la informacion proporcionada no detalla la composicion exacta de capas, el mecanismo de atencion ni el esquema de entrenamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: se aplica un esquema OBS (Optimal Brain Surgeon) basado en informacion de Hessiana para asignar precision mixta de 4, 6 y 8 bits, manteniendo normas, escalas y sesgos en BF16. La evaluacion de fidelidad se realizo midiendo divergencia KL y acuerdo top-1 frente a la referencia en BF16 sobre WikiText-2 y un conjunto de prosa reservada.

## Capacidades

- Generacion de texto y uso conversacional, segun el pipeline declarado (`text-generation`, `conversational`).
- Ejecucion local en Apple Silicon mediante MLX (`mlx_lm.generate`).
- Ventana de contexto de hasta 32K tokens segun la tabla de hardware del autor.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, sin depender de servicios en la nube.
- Prototipado y desarrollo en portatiles Apple: sirve para probar pipelines de generacion de texto en un MacBook Air o Mac mini antes de desplegar en infraestructura mayor.
- Procesamiento de documentos largos: con 32K de contexto puede resumir o extraer informacion de articulos, informes o transcripciones que no caben en modelos de contexto corto.
- Generacion de texto en aplicaciones de escritorio: integrable en apps macOS que requieran inferencia on-device por privacidad, al no enviar datos a servidores externos.
- Investigacion sobre cuantizacion: la publicacion incluye metricas de fidelidad (KL y top-1) que permiten estudiar el impacto de esquemas OBS mixtos en modelos hibridos.
- Evaluacion comparativa de arquitecturas hibridas: util para investigadores que quieran medir el comportamiento de un modelo `bailing_hybrid` de ~8B frente a transformers clasicos en tareas de generacion.
- Despliegue en entornos con restricciones de red: al ejecutarse localmente, encaja en escenarios con requisitos de aislamiento o compliance que impiden usar APIs externas.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 8,87 GB | 5,52 GB |
| WikiText-2 KL | 0,009448 | 0,054502 |
| WikiText-2 top-1 | 95,81% | 90,10% |
| Held-out KL | 0,006069 | 0,032411 |
| Held-out top-1 | 96,27% | 91,90% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para la version 4-bit con 32K de contexto (MacBook Air, Mac mini).
- Equipos compatibles segun el autor: MacBook Air/Mac mini (16 GB), MacBook Pro/Mac mini (24, 36, 48 GB), MacBook Pro/Mac Studio (64 GB), Mac Studio (128 GB), Mac Studio Ultra (256 GB).
- Tamano en disco: 5,5 GB (repo); pesos 4-bit de 5,52 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta orientado a Apple Silicon.
- Despliegue: `mlx_lm.generate` (libreria MLX). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---:|---|---|---|
| Ling-3.0-tiny-MLX-4bit | 7,89B | 32K | 4-bit OBS mixta | MIT | Apple Silicon (MLX) |
| Ling-3.0-tiny-MLX-8bit | 7,89B | 32K | 8-bit affine | MIT | Apple Silicon (MLX) |
| Ling-3.0-tiny (base) | 7,89B | no disponible | BF16 | MIT | Generica |

No se dispone de datos de rendimiento en tareas que permitan comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 90,10% de acuerdo top-1 en WikiText-2 frente al 95,81% de la version 8-bit.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones especificas.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- El formato MLX limita su uso a hardware Apple Silicon; no es portable a CUDA sin conversion.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base inclusionAI/Ling-3.0-tiny antes de uso comercial.
- No hay datos publicados sobre tool calling, agentes o modo de razonamiento, por lo que no debe asumirse su soporte en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Version 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
