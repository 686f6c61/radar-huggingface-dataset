# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Phi-4-reasoning-GGUF es un repositorio de cuantizaciones GGUF del modelo microsoft/Phi-4-reasoning, publicadas por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) especializado en razonamiento, y estas cuantizaciones permiten ejecutarlo en hardware de consumo con perdidas de calidad medidas y documentadas.

El repositorio cubre un rango completo de cuantizaciones, desde formatos de 1 bit (`IQ1_S`, 3,58 GB) hasta `Q8_0` (15,58 GB), calibradas con imatrix. El autor publica metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16/F16 sobre WikiText-2 y un conjunto retenido, de modo que el usuario puede elegir el equilibrio entre tamano y fidelidad con datos concretos en lugar de estimaciones.

Es relevante porque el modelo base es de tipo "reasoning" y las cuantizaciones agresivas degradan especialmente el razonamiento en cadena; disponer de tablas de fidelidad por cuantizacion permite descartar los formatos de 1-2 bits (top-1 por debajo del 80%) y quedarse en `Q4_K_M` (9,06 GB, 95% top-1) para GPUs de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning); cuantizacion GGUF para llama.cpp |
| Parametros totales | 14.659.507.200 (segun metadatos del Hub) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `IQ1_S`, `IQ1_M`, `IQ2_XXS`, `IQ2_S`, `IQ2_XS`, `IQ2_M`, `IQ3_XXS`, `Q2_K`, `IQ3_S`, `IQ3_M`, `Q3_K_M`, `IQ4_XS`, `IQ4_NL`, `Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors, para el modelo base) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning, un transformer denso de unos 14,7 mil millones de parametros orientado a tareas de razonamiento. El repositorio de Xylolabs no altera los pesos originales: genera cuantizaciones GGUF calibradas con imatrix, con el rango habitual de llama.cpp que va de `IQ1_S` a `Q8_0`. El tamano total del repositorio, 131,7 GB, corresponde a la suma de todos los ficheros de cuantizacion publicados.

La fidelidad se evalua mediante divergencia KL media y coincidencia top-1 frente a la referencia BF16/F16, medida con `-ngl 99 -c 512` sobre 80 fragmentos de WikiText-2 (calibracion) y 40 fragmentos retenidos. Los datos de la model card muestran una degradacion gradual: `Q8_0` presenta KL 0,0003 y 99,12% de top-1; `Q4_K_M` baja a KL 0,0110 y 95,03% de top-1; `IQ2_M` cae a KL 0,2629 y 77,58% de top-1; e `IQ1_S` se situa en KL 1,2028 y 55,58% de top-1 (47,67% en el conjunto retenido). No se documentan en la informacion disponible los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional, marcada en el Hub con la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento: el modelo base es Phi-4-reasoning, orientado a tareas que requieren cadenas de pensamiento.
- Segun la model card, el uso previsto de estas cuantizaciones incluye agentes de programacion que ejecutan llama.cpp desde la linea de comandos.
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en los tags del repo).
- Al ser un modelo de texto sin modalidades adicionales declaradas, no se documentan vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Ejecucion local de razonamiento en estaciones de trabajo con GPU de 12 GB: con `Q4_K_M` (9,06 GB) y 95% de coincidencia top-1, se puede mantener la capacidad de razonamiento del modelo base en una RTX 3060/4070 o en un Mac con Apple Silicon unificado.
- Agentes de programacion en local: la model card proporciona un prompt listo para que un agente de codigo instale y ejecute el modelo con `llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`, util como backend de bajo coste en pipelines de asistencia al desarrollo.
- Servidores con presupuesto de VRAM de 24 GB o mas: con `Q8_0` (15,58 GB) se obtiene KL 0,0003 y 99,12% de top-1, lo que permite servir una calidad practicamente indistinguible del modelo BF16 sin salir del ecosistema GGUF.
- Entornos sin GPU: las cuantizaciones de 4 a 8 GB (`Q3_K_M` en adelante) pueden ejecutarse en CPU con llama.cpp para pruebas de concepto, prototipos y pipelines de evaluacion offline.
- Seleccion de cuantizacion basada en datos: el repositorio publica `accuracy-by-size.csv` y `BENCHMARKS.md`, que permiten fijar un umbral de fidelidad minimo (por ejemplo, top-1 superior al 90%) y elegir el fichero mas pequeno que lo cumpla, reduciendo costes de almacenamiento y de ancho de banda.
- Despliegue en clusters con muchas instancias: la diferencia de tamano entre `Q4_K_M` (9,06 GB) y `Q8_0` (15,58 GB) permite aumentar la densidad de instancias por nodo cuando la tolerancia a perdida de fidelidad del 5% es aceptable.
- Integracion en herramientas de terceros compatibles con GGUF: Ollama, llama.cpp y servidores que consuman GGUF pueden cargar estos ficheros directamente sin conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada es la fidelidad de cuantizacion frente a BF16/F16:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Retenido KL | Retenido top-1 |
|---|---:|---:|---:|---:|---:|
| `Q8_0` | 15,581 GB | 0,0003 | 99,12% | 0,0002 | 99,16% |
| `Q6_K` | 12,030 GB | 0,0014 | 98,18% | 0,0010 | 98,42% |
| `Q5_K_M` | 10,500 GB | 0,0035 | 97,16% | 0,0027 | 97,53% |
| `Q4_K_M` | 9,059 GB | 0,0110 | 95,03% | 0,0094 | 95,58% |
| `Q4_K_S` | 8,788 GB | 0,0110 | 95,16% | 0,0094 | 95,42% |
| `IQ4_NL` | 8,381 GB | 0,0154 | 94,10% | 0,0128 | 94,34% |
| `IQ4_XS` | 8,187 GB | 0,0136 | 94,40% | 0,0113 | 94,85% |
| `Q3_K_M` | 7,373 GB | 0,0337 | 91,42% | 0,0298 | 91,83% |
| `IQ3_M` | 6,911 GB | 0,0423 | 90,44% | 0,0354 | 90,86% |
| `IQ3_S` | 6,714 GB | 0,0444 | 90,15% | 0,0370 | 90,46% |
| `Q2_K` | 5,916 GB | 0,1273 | 84,08% | 0,1167 | 84,89% |
| `IQ3_XXS` | 5,842 GB | 0,0917 | 86,41% | 0,0807 | 87,05% |
| `IQ2_M` | 5,106 GB | 0,2629 | 77,58% | 0,2902 | 76,58% |
| `IQ2_XS` | 4,915 GB | 0,2352 | 78,35% | 0,2222 | 78,85% |
| `IQ2_S` | 4,727 GB | 0,2852 | 76,64% | 0,2983 | 76,51% |
| `IQ2_XXS` | 4,269 GB | 0,5391 | 69,16% | 0,6421 | 65,42% |
| `IQ1_M` | 3,831 GB | 0,9470 | 60,42% | 1,0404 | 54,95% |
| `IQ1_S` | 3,580 GB | 1,2028 | 55,58% | 1,3336 | 47,67% |

## Requisitos de hardware

- VRAM estimada: el peso del modelo ocupa entre 3,58 GB (`IQ1_S`) y 15,58 GB (`Q8_0`). Hay que sumar la KV cache y el overhead de llama.cpp, que dependen del contexto configurado (no detallado en la informacion disponible).
- GPU recomendadas: la model card indica que funciona en GPUs de 12 GB o mas con `Q4_K_M` (9,06 GB) y en GPUs de 24 GB o mas con `Q8_0` (15,58 GB).
- GPU de consumo: cabe en tarjetas de 12 GB (por ejemplo, RTX 3060 12 GB o RTX 4070) con `Q4_K_M`; en tarjetas de 16 GB se puede usar `Q6_K` (12,03 GB); en tarjetas de 24 GB, `Q8_0`.
- Apple Silicon: la model card menciona explicitamente compatibilidad con Macs de Apple Silicon para `Q4_K_M`, al depender de la memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M`) es el motor de referencia; el repositorio esta etiquetado como `endpoints_compatible` en el Hub. No se documentan otros motores especificos (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles. Las mediciones publicadas son de calidad (KL y top-1), no de rendimiento, y se realizaron con `-ngl 99 -c 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-GGUF (este) | 14,66 B (denso) | No disponible | Fidelidad KL y top-1 por cuantizacion; sin benchmarks de tarea | MIT | Hugging Face, 15.304 descargas |
| microsoft/Phi-4-reasoning (modelo base) | 14,66 B (denso) | No disponible | No disponible en esta ficha | No disponible en la informacion proporcionada | Hugging Face |
| Otras cuantizaciones GGUF de Phi-4-reasoning | 14,66 B (denso) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (`IQ1_S`, `IQ1_M`, `IQ2_XXS`, `IQ2_S`, `IQ2_XS`, `IQ2_M`) tienen perdidas severas: coincidencia top-1 entre el 55% y el 78%. No son adecuadas para tareas de razonamiento, que es precisamente el proposito del modelo base.
- Riesgo de alucinacion: aunque el modelo base esta orientado a razonamiento, no se publican evaluaciones de veracidad en la informacion disponible. Las perdidas de fidelidad de la cuantizacion se suman al riesgo propio del modelo.
- La evaluacion de fidelidad se ha realizado con contexto de 512 tokens y 80+40 fragmentos de WikiText-2; no informa sobre el comportamiento en contextos largos ni en tareas de razonamiento multi-paso.
- La longitud de contexto del modelo no esta documentada en la informacion disponible, lo que impide dimensionar la KV cache sin consultar el modelo base.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano sin pruebas propias.
- No se documentan capacidades de tool calling, agentes o vision en la informacion disponible, aunque el modelo base se use en flujos con agentes de codigo.
- La licencia MIT del repositorio aplica a las cuantizaciones; conviene verificar la licencia del modelo base microsoft/Phi-4-reasoning antes de usos comerciales.
- El repositorio ocupa 131,7 GB en total: si solo se necesita una cuantizacion, conviene descargar el fichero concreto y no el repositorio completo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guia en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/phi-4-reasoning-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de referencia de Xylolabs (imagenes y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF/blob/main/accuracy-by-size.csv
