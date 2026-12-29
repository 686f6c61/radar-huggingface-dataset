# Xylolabs/Llama-3.1-8B-Instruct-GGUF

## Resumen
Llama-3.1-8B-Instruct-GGUF es la version cuantizada en formato GGUF de Llama 3.1 8B Instruct de Meta, publicada por Xylolabs dentro de su Model Zoo. El objetivo es ofrecer pesos optimizados para llama.cpp que puedan ejecutarse en CUDA, Metal o CPU, reduciendo el espacio en disco y la VRAM necesaria sin reentrenar el modelo original.

El repositorio cubre un rango amplio de cuantizaciones, desde Q8_0 (8,537 GB) hasta IQ1_S (2,020 GB), con metricas de fidelidad frente a BF16 medidas en KL divergence y top-1 sobre WikiText-2 y un conjunto held-out. La cuantizacion Q5_K_M fue reconstruida con block OBS/GPTQ y Q2_K se corrigio el 28 de diciembre de 2026, pasando de una KL media de 0,3590 a 0,1553.

Es relevante porque permite desplegar un modelo de 8.030 millones de parametros en GPU de consumo (por ejemplo, Q8_0 en una GPU de 16 GB con 32K de contexto) manteniendo alta fidelidad respecto al original, con integracion directa en llama.cpp y llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura de Llama 3.1; el repositorio distribuye pesos GGUF cuantizados) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens en el modelo base; el autor documenta una configuracion de ejemplo con `-c 8192` y situa Q8_0 en 32K de contexto dentro de 16 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en) y coreano (ko) segun los metadatos del repositorio; el modelo base de Meta declara soporte multilingue mas amplio |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy en `USE_POLICY.md`) |
| Formato de pesos | GGUF (safetensors como formato de origen en el modelo base de Meta) |

## Arquitectura y entrenamiento
El modelo subyacente es Llama 3.1 8B Instruct, un transformer decoder-only denso de 8.030 millones de parametros con el paper tecnico de la familia Llama 3 en arXiv:2407.21783. Xylolabs no entrena el modelo: convierte los pesos originales de `meta-llama/Llama-3.1-8B-Instruct` a GGUF y aplica cuantizacion por bloques, con variantes IQ que utilizan imatrix y, para Q5_K_M, block OBS/GPTQ.

Las metricas de fidelidad frente a BF16 se ajustan de forma monotona a la agresividad de la cuantizacion: Q8_0 alcanza una KL de 0,000677 y un top-1 del 98,647% en WikiText-2; Q4_K_M baja a 0,013757 y 94,721%; Q2_K se situa en 0,142719 y 83,618%; e IQ1_S llega a 2,050134 y 42,667%. El autor recomienda Q2_K frente a IQ3_XXS por ser mas pequeno y estar mas cerca del original. No se detalla en la informacion disponible un proceso adicional de RLHF o DPO por parte del cuantizador: ese entrenamiento corresponde al modelo Instruct original de Meta.

## Capacidades
- Generacion de texto conversacional y seguimiento de instrucciones, heredadas de Llama 3.1 8B Instruct.
- Razonamiento, generacion de codigo y tareas de matematicas propias del modelo base Instruct.
- Compatibilidad con llama.cpp (`llama-cli` y `llama-server`) con flag `--jinja` para plantillas de chat.
- Despliegue en CUDA, Metal y CPU, con offload completo (`-ngl 99`) y endpoints compatibles segun los tags del repositorio.
- Soporte de coreano segun los metadatos de idioma del repositorio, ademas de ingles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling o modo de razonamiento extendido especificas de esta cuantizacion.

## Casos de uso
- Asistente conversacional local en portatil con GPU de 8-12 GB: el uso de Q4_K_M (4,994 GB) o Q4_K_S (4,685 GB) mantiene metricas de fidelidad superiores al 91% en top-1 held-out, suficiente para chat multi-turno sin infraestructura de servidor.
- Prototipado rapido con llama-cli: el flujo documentado (`llama-cli -hf Xylolabs/Llama-3.1-8B-Instruct-GGUF:Q5_K_M --jinja -c 8192 -ngl 99`) permite validar prompts e instrucciones en minutos sin descargar los pesos completos en safetensors.
- Servidor de inferencia ligero con llama-server: los mismos flags permiten levantar una API HTTP compatible con clientes de chat para aplicaciones internas o entornos sin acceso a servicios en la nube.
- Despliegue en GPU de 16 GB con contexto de 32K: Q8_0, la cuantizacion con menor perdida (KL 0,000677), cabe con 32K de contexto segun el autor, adecuada para tareas que requieren alta fidelidad.
- Entornos con memoria muy restringida: IQ2_M (2,948 GB) o Q2_K (3,178 GB) permiten ejecutar el modelo en equipos de gama baja a costa de una KL de 0,14-0,26 y top-1 del 77-83%.
- Evaluacion de impacto de la cuantizacion: los datos de KL y top-1 por archivo permiten a un equipo elegir el punto de equilibrio tamano-fidelidad antes de pasar a produccion.
- Aplicaciones en coreano o ingles: los idiomas declarados en el repositorio (en, ko) orientan su uso a interfaces en estas lenguas, con advertencia sobre otras lenguas.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad de cada cuantizacion frente a BF16, no benchmarks de tarea (MMLU, HumanEval, GSM8K) especificos de esta version cuantizada.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,537 GB | 0,000677 | 98,647% | 0,000880 | 98,549% |
| Q6_K | 6,594 GB | 0,003118 | 97,245% | 0,003774 | 96,922% |
| Q5_K_M | 5,733 GB | 0,006656 | 96,235% | 0,008190 | 95,206% |
| Q4_K_M | 4,994 GB | 0,013757 | 94,721% | 0,017192 | 93,922% |
| Q4_K_S | 4,685 GB | 0,023826 | 92,892% | 0,030007 | 91,549% |
| IQ4_NL | 4,677 GB | 0,025548 | 92,676% | 0,033011 | 91,245% |
| IQ4_XS-imat | 4,448 GB | 0,026609 | 92,353% | 0,034046 | 90,961% |
| Q3_K_M | 4,012 GB | 0,064559 | 88,387% | 0,086122 | 86,078% |
| IQ3_M | 3,785 GB | 0,080567 | 87,485% | 0,109095 | 84,108% |
| IQ3_S | 3,682 GB | 0,085581 | 87,010% | 0,121445 | 83,010% |
| IQ3_XXS | 3,275 GB | 0,147650 | 82,985% | 0,204729 | 78,824% |
| Q2_K | 3,178 GB | 0,142719 | 83,618% | 0,167819 | 81,471% |
| IQ2_M | 2,948 GB | 0,264734 | 77,373% | 0,375642 | 71,696% |
| IQ2_S | 2,758 GB | 0,351512 | 73,343% | 0,530607 | 67,461% |
| IQ2_XS | 2,606 GB | 0,455993 | 70,495% | 0,725378 | 62,402% |
| IQ2_XXS | 2,399 GB | 0,678817 | 63,676% | 1,071558 | 55,431% |
| IQ1_M | 2,162 GB | 1,218936 | 54,108% | 1,929748 | 40,206% |
| IQ1_S | 2,020 GB | 2,050134 | 42,667% | 3,021455 | 26,529% |

## Requisitos de hardware
- Q8_0 (8,537 GB de pesos): cabe en una GPU de 16 GB con 32K de contexto segun el autor.
- Q5_K_M (5,733 GB) y Q4_K_M (4,994 GB): aptos para GPU de consumo de 8-12 GB en cuantizaciones medias y para RTX 4090 o similares con contexto amplio.
- Q2_K (3,178 GB) o IQ2_M (2,948 GB): permiten ejecucion en GPU de 8 GB o incluso en CPU con memoria RAM moderada, con perdida notable de fidelidad.
- GPU profesionales (A100, H100): no son necesarias para este tamano; el modelo esta pensado para inferencia local y de borde.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o commit posterior; otros motores como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-GGUF | 8.030 M | 131.072 (base) / 8K-32K documentado | GGUF (18 cuantizaciones) | Llama 3.1 Community | Metricas KL/top-1 por cuantizacion publicadas |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 131.072 | safetensors | Llama 3.1 Community | Modelo original en BF16; requiere mas VRAM |
| Cuantizaciones GGUF de la comunidad (varios autores) | 8.030 M | 131.072 (base) | GGUF | Llama 3.1 Community | No se dispone de metricas comparativas en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos comparativos con modelos de otros fabricantes del mismo tamano.

## Limitaciones y advertencias
- La exactitud cae de forma abrupta por debajo de Q3_K_M: IQ3_XXS, IQ2_X y superiores tienen top-1 held-out por debajo del 70%; IQ1_S no es recomendable para uso general.
- El autor recomienda Q2_K frente a IQ3_XXS, lo que indica que la nomenclatura de cuantizacion no se corresponde estrictamente con la fidelidad esperada.
- Los metadatos de idioma del repositorio listan solo ingles y coreano; el rendimiento real en espanol u otras lenguas no esta documentado y puede degradarse.
- El repositorio ocupa 72,5 GB por contener todas las cuantizaciones; conviene descargar solo el archivo necesario mediante `--hf` o acceso directo al archivo.
- Licencia Llama 3.1 Community: el uso comercial esta permitido con condiciones, incluye la Acceptable Use Policy y requiere atribucion "Built with Llama"; revisar `LICENSE` y `USE_POLICY.md` antes de desplegar.
- Riesgo de alucinacion inherente al modelo base Instruct, no mitigado por la cuantizacion.
- Se requiere una version concreta de llama.cpp o posterior para compatibilidad con las plantillas de chat y la cuantizacion por bloques.
- Los archivos se han modificado despues de su publicacion inicial (Q5_K_M el 6 de diciembre de 2026 y Q2_K el 28 de diciembre de 2026); conviene verificar hashes si se usa en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper tecnico Llama 3: https://arxiv.org/abs/2407.21783
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Metricas completas del autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF/blob/main/BENCHMARKS.md
