# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base es un modelo de 3.836.021.856 parametros (aproximadamente 3,8 mil millones) especializado en tareas de razonamiento, y esta cuantizacion permite ejecutarlo en hardware de consumo.

La aportacion principal de esta publicacion es un conjunto de cuantizaciones calibradas con imatrix (matriz de importancia) que cubren desde IQ1_S (1,14 GB) hasta Q8_0 (4,08 GB), con metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada. Esto permite elegir el equilibrio entre tamano y fidelidad de forma informada, algo relevante para despliegues en GPU de 6 GB o Macs con Apple Silicon.

Es relevante ahora porque el modelo base esta orientado a razonamiento en contextos de hasta 32K tokens segun la model card de la cuantizacion, y esta version GGUF facilita su integracion en flujos locales, agentes de codigo y entornos sin acceso a API. La licencia MIT del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-reasoning; detalles de arquitectura interna no disponibles en la informacion proporcionada) |
| Parametros totales | 3.836.021.856 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 32K contexto segun la model card (con Q8_0 en 6 GB+ GPU) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), cuantizaciones calibradas con imatrix |

## Arquitectura y entrenamiento

La informacion proporcionada describe exclusivamente el proceso de cuantizacion, no la arquitectura ni el entrenamiento del modelo base. El modelo base es microsoft/Phi-4-mini-reasoning (commit 0e3b1e2d), orientado a generacion de texto y razonamiento. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

La innovacion tecnica destacable de esta publicacion es el uso de calibracion con imatrix para las cuantizaciones, con evaluacion de fidelidad frente a la referencia BF16 GGUF mediante divergencia KL media y coincidencia top-1 en WikiText-2 y prosa reservada. Esto permite cuantificar la perdida de calidad de cada nivel de cuantizacion.

## Capacidades

- Generacion de texto y tareas de razonamiento (modelo base especializado en reasoning).
- Conversacion multi-turno (tag "conversational" en la model card).
- Compatible con endpoints (tag endpoints_compatible).
- Ejecucion local con llama.cpp y motores compatibles con GGUF.
- Razonamiento con etiquetas think (el modelo base es de razonamiento; la model card de la cuantizacion no detalla el formato, pero el tipo de modelo lo implica).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento local en GPU de consumo: con Q4_K_M (2,49 GB) o Q8_0 (4,08 GB) el modelo cabe en GPUs de 6 GB o superiores, permitiendo ejecutar tareas de razonamiento sin conexion a servicios en la nube.
- Agentes de codigo locales: la model card incluye un prompt de arranque para agentes de programacion ("Run https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF in llama.cpp"), lo que indica que esta pensado para integrarse en flujos de agentes que ejecutan llama.cpp de forma automatizada.
- Despliegue en Apple Silicon: segun la model card, el modelo cabe en Macs con Apple Silicon hasta 32K de contexto con Q8_0, ideal para desarrollo local en portatiles.
- Prototipado de aplicaciones conversacionales: el tag "conversational" y el pipeline text-generation permiten usar el modelo en asistentes multi-turno con contexto largo.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 por cuantizacion permiten seleccionar el nivel optimo para un presupuesto de memoria dado en pipelines de investigacion.
- Servicio de inferencia ligero en entornos con restricciones de memoria: con IQ1_S (1,14 GB) o IQ2_XXS (1,29 GB) se puede desplegar en hardware muy limitado, aceptando la perdida de fidelidad documentada.
- Fine-tuning o experimentacion con modelos pequenos: el modelo de 3,8B con licencia MIT es adecuado para experimentos academicos o de investigacion en entornos sin GPU de gran capacidad.

## Benchmarks y rendimiento

La model card de la cuantizacion reporta metricas de fidelidad frente a la referencia BF16 GGUF (divergencia KL media y coincidencia top-1). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,14 GB | 12,106340 | 1,57% | 10,978595 | 0,86% |
| IQ1_M | 1,19 GB | 9,463273 | 5,26% | 8,843120 | 2,23% |
| IQ2_XXS | 1,29 GB | 5,120782 | 21,28% | 6,358568 | 11,43% |
| IQ2_XS | 1,39 GB | 4,241190 | 29,25% | 4,247861 | 24,12% |
| IQ2_S | 1,49 GB | 3,886928 | 34,44% | 3,264385 | 32,77% |
| IQ2_M | 1,51 GB | 3,869246 | 34,98% | 3,508120 | 31,42% |
| IQ3_XXS | 1,67 GB | 2,131815 | 46,48% | 1,820576 | 45,29% |
| Q2_K | 1,73 GB | 2,738845 | 44,01% | 2,275584 | 43,05% |
| IQ3_S | 1,90 GB | 2,341910 | 49,10% | 1,605259 | 50,26% |
| IQ3_M | 2,02 GB | 1,998590 | 51,40% | 1,425132 | 52,70% |
| Q3_K_M | 2,12 GB | 1,678286 | 55,69% | 1,173046 | 56,46% |
| IQ4_XS | 2,22 GB | 1,144482 | 63,07% | 0,820378 | 62,93% |
| IQ4_NL | 2,32 GB | 1,120643 | 63,40% | 0,816830 | 62,50% |
| Q4_K_S | 2,35 GB | 1,034189 | 64,60% | 0,714718 | 65,05% |
| Q4_K_M | 2,49 GB | 0,913769 | 65,80% | 0,679654 | 65,40% |
| Q5_K_M | 2,81 GB | 0,448501 | 75,09% | 0,394259 | 73,35% |
| Q6_K | 3,16 GB | 0,272090 | 79,91% | 0,246015 | 78,28% |
| Q8_0 | 4,08 GB | 0,042652 | 91,53% | 0,049414 | 89,51% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 1,14 GB (IQ1_S) hasta 4,08 GB (Q8_0) solo para pesos; el contexto adicional incrementa el consumo.
- GPU recomendadas: segun la model card, cabe en GPUs de 6 GB o superiores con Q8_0 (4,1 GB) hasta 32K de contexto.
- Cabe en GPU de consumo: si, en GPUs con 6 GB o mas de VRAM; tambien en Apple Silicon Macs.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf Xylolabs/Phi-4-mini-reasoning-GGUF:Q4_K_M`), y cualquier motor compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no hay benchmarks estandar ni referencias a alternativas de la misma categoria).

## Limitaciones y advertencias

- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) presentan una fidelidad muy baja frente a la referencia BF16: coincidencia top-1 de 1,57%, 5,26% y 21,28% en WikiText-2 respectivamente, lo que las hace inadecuadas para tareas que requieran precision.
- Las cuantizaciones inferiores a Q4_K_M tienen perdidas notables de calidad (top-1 por debajo del 65%).
- Riesgo de alucinacion inherente a modelos de razonamiento de 3,8B; no hay datos especificos de evaluacion de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingue correcto.
- Contexto maximo de 32K segun la model card solo verificado con Q8_0 en 6 GB+ GPU; el consumo de memoria crece con el contexto.
- Licencia MIT del modelo base: permite uso comercial con attribution, pero no se detallan restricciones adicionales en la informacion disponible.
- La model card no documenta tool calling, agentes ni vision; no asumir estas capacidades sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
