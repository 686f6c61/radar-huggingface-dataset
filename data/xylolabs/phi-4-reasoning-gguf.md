# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Phi-4-reasoning-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo microsoft/Phi-4-reasoning, publicado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) orientado a tareas de razonamiento, y este repositorio ofrece versiones comprimidas desde Q2_K hasta Q8_0, lo que permite ejecutarlo en hardware de consumo y estaciones de trabajo con GPU de 24 GB o superior.

La relevancia de esta publicacion radica en que incluye una tabla de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada), lo que permite elegir el nivel de cuantizacion con datos objetivos en lugar de heuristica. El repo ocupa 131,7 GB en total y acumula 8955 descargas. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning) |
| Parametros totales | 14.659.507.200 (~14,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0 en 24 GB+ de VRAM) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de ~14,7 mil millones de parametros desarrollado por Microsoft dentro de la familia Phi-4, especializado en razonamiento. Esta ficha describe el repositorio de cuantizacion de Xylolabs, no el entrenamiento original: la model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del repositorio es el uso de calibracion imatrix para generar las cuantizaciones GGUF, lo que mejora la fidelidad respecto a cuantizaciones sin calibracion. La model card reporta metricas de divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, cubriendo desde Q2_K (5,92 GB) hasta Q8_0 (15,58 GB). El commit del modelo base referenciado es `1de18ec9`.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y resolucion de problemas multi-paso, heredados del modelo base Phi-4-reasoning.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecutable con llama.cpp mediante `llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de 24 GB: usar Q8_0 (15,58 GB) permite ejecutar el modelo con hasta 32K de contexto en una RTX 4090 o similar, segun la model card.
- Despliegue en Apple Silicon: las cuantizaciones Q4_K_M (9,06 GB) o Q5_K_M (10,50 GB) caben en Macs con memoria unificada de 16-32 GB, habilitando asistencia de razonamiento offline.
- Servicio de razonamiento en entornos con VRAM limitada: Q2_K (5,92 GB) o Q3_K_M (7,37 GB) permiten ejecutar el modelo en GPUs de 8-12 GB aceptando una perdida de fidelidad medible (84,08% y 91,42% de acuerdo top-1 en WikiText-2 respectivamente).
- Pipelines de generacion de texto por lotes con llama.cpp: la integracion nativa con `llama-cli` y el formato GGUF facilitan el procesamiento por lotes en CPU o GPU sin dependencias de frameworks pesados.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 del repositorio sirve para seleccionar el compromiso tamano/fidelidad en funcion del presupuesto de memoria del entorno de produccion.
- Prototipado de asistentes conversacionales: el tag `conversational` y la compatibilidad con endpoints permiten integrar el modelo en prototipos de chat con contexto largo (hasta 32K) antes de escalar a versiones sin cuantizar.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,127348 | 84,08% | 0,116694 | 84,89% |
| Q3_K_M | 7,37 GB | 0,033685 | 91,42% | 0,029780 | 91,83% |
| IQ4_XS | 8,19 GB | 0,013552 | 94,40% | 0,011275 | 94,85% |
| Q4_K_S | 8,79 GB | 0,011046 | 95,16% | 0,009437 | 95,42% |
| Q4_K_M | 9,06 GB | 0,011019 | 95,03% | 0,009420 | 95,58% |
| Q5_K_M | 10,50 GB | 0,003511 | 97,16% | 0,002673 | 97,53% |
| Q6_K | 12,03 GB | 0,001400 | 98,18% | 0,001043 | 98,42% |
| Q8_0 | 15,58 GB | 0,000349 | 99,12% | 0,000234 | 99,16% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,92 GB (Q2_K) y 15,58 GB (Q8_0) solo para pesos; hay que anadir el espacio de la cache KV para el contexto deseado.
- GPU recomendadas: la model card indica que el modelo cabe en GPUs de 24 GB o superiores y en Apple Silicon Macs con Q8_0 y hasta 32K de contexto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q8_0; en GPUs de 12-16 GB con Q4_K_M o Q5_K_M; en GPUs de 8 GB con Q2_K o Q3_K_M.
- Opciones de despliegue: llama.cpp (comando documentado `llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`); compatible con endpoints de inferencia segun los tags del Hub.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-GGUF | ~14,7 mil millones | hasta 32K | GGUF (8 cuantizaciones) | MIT | Cuantizacion calibrada con imatrix del Phi-4-reasoning |
| microsoft/Phi-4-reasoning | ~14,7 mil millones | no disponible en esta ficha | safetensors (modelo original) | MIT | Modelo base sin cuantizar; mayor requisito de memoria |
| Otras cuantizaciones GGUF de Phi-4-reasoning | ~14,7 mil millones | no disponible | GGUF | MIT | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la fidelidad de forma notable: Q2_K baja al 84,08% de acuerdo top-1 en WikiText-2 frente al 99,12% de Q8_0.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base esta orientado a razonamiento y debe validarse en tareas criticas.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin verificar.
- La licencia MIT del repositorio de cuantizacion se hereda del modelo base; conviene revisar los terminos de microsoft/Phi-4-reasoning antes de uso comercial.
- El contexto maximo de 32K esta condicionado al hardware (la model card lo vincula a Q8_0 en 24 GB+ de VRAM); con cuantizaciones menores o menos memoria habra que reducir la ventana.
- El repositorio ocupa 131,7 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales; no asumir su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
