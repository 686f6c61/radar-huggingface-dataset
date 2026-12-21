# Xylolabs/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF es la version cuantizada en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base pertenece a la familia GLM-4 de Zhipu AI (Z.ai) y esta orientado a generacion de texto conversacional, con un total de 31.221.488.576 parametros en los pesos completos. El repositorio ocupa 33,7 GB e incluye cuantizaciones como IQ4_XS e IQ4_XS-imat, junto con un fichero imatrix de 144,88 MB para calibracion.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de ~31B parametros en GPUs de consumo de 24 GB o en Apple Silicon, manteniendo una fidelidad alta respecto a BF16: la cuantizacion IQ4_XS logra un top-1 de acuerdo del 90,907% en WikiText-2 y un KL de 0,072493. El modelo se distribuye bajo licencia MIT, lo que facilita su integracion en proyectos comerciales y de investigacion.

La model card solo declara soporte para ingles y coreano, y no proporciona detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks de tareas (MMLU, HumanEval, etc.), por lo que esta ficha se limita a los datos disponibles en el repositorio y en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-4.7-Flash; familia GLM-4) |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K segun la model card (configuracion recomendada con IQ4_XS) |
| Tipos de cuantizacion | IQ4_XS, IQ4_XS-imat (y otras variantes en BENCHMARKS.md) |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base zai-org/GLM-4.7-Flash en la documentacion proporcionada. La model card de la cuantizacion no describe el tipo de transformer, si emplea mezcla de expertos, ni el numero de capas o dimensiones de atencion. Tampoco se indican datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplicaron tecnicas de RLHF, DPO o similares.

La innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: Xylolabs reconstruyo IQ4_XS con proyecciones y expertos de precision mixta, e IQ4_XS-imat con OBS/GPTQ por bloques. Se incluye un fichero imatrix (144,88 MB) para calibracion de la cuantizacion y se recomienda usar llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. La model card menciona que la cuantizacion IQ4_XS-imat emplea OBS/GPTQ por bloques, lo que sugiere que el modelo base podria contener componentes tipo MoE (expertos), aunque no se confirma explicitamente.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Ejecucion en llama.cpp mediante `llama-cli` y `llama-server`, con soporte de plantilla Jinja (`--jinja`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Cuantizacion con precision mixta en proyecciones y expertos (IQ4_XS) y OBS/GPTQ por bloques (IQ4_XS-imat).
- No se documentan capacidades de vision, audio, tool calling, agentes, modo thinking ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede desplegarse con `llama-server` y una ventana de hasta 32K tokens, adecuado para chatbots de escritorio o prototipos que no requieran salida a la nube.
- Inferencia en equipos con GPU de 24 GB: gracias a la cuantizacion IQ4_XS (16,9 GB), es posible ejecutar el modelo en tarjetas como RTX 4090 o en Macs con Apple Silicon, habilitando prototipado rapido de aplicaciones de generacion de texto.
- Evaluacion de cuantizaciones en investigacion: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que permite estudiar el impacto de distintas cuantizaciones en tareas de lenguaje.
- Generacion de texto en entornos sin GPU: la compatibilidad con CPU de llama.cpp permite desplegar el modelo en servidores sin acelerador, con la latencia asociada a un modelo de ~31B.
- Integracion en pipelines de CI/CD para pruebas de regresion de calidad de cuantizaciones: usando los ficheros imatrix y las metricas publicadas como referencia.
- Aplicaciones multilingues limitadas a ingles y coreano: traduccion, resumen o generacion de contenido en esos dos idiomas, aprovechando el contexto de hasta 32K tokens.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT facilita el uso comercial y la redistribucion en productos derivados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs IQ4_XS | 16,864 GB | 0,072493 | 90,907% | 0,065111 | 90,912% |
| Xylolabs IQ4_XS-imat | 16,692 GB | 0,100028 | 89,593% | 0,071899 | 90,020% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~16,9 GB para IQ4_XS (16,864 GB) y ~16,7 GB para IQ4_XS-imat (16,692 GB), mas overhead de contexto KV.
- GPU recomendadas: GPUs con 24 GB o mas (RTX 4090, A100, H100) segun la model card; tambien Apple Silicon Macs.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y modelos equivalentes, con hasta 32K de contexto segun el autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en CUDA, Metal o CPU; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de la misma categoria (mismo tamano o misma tarea) en parametros, contexto, rendimiento y licencia. La model card referencia un fichero BENCHMARKS.md con "rivals", pero su contenido no esta incluido en la informacion disponible.

## Limitaciones y advertencias

- Idiomas limitados a ingles y coreano segun la model card; el rendimiento en castellano no esta documentado.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking; no asumir su disponibilidad.
- La cuantizacion IQ4_XS-imat muestra mayor divergencia KL que IQ4_XS (0,100028 frente a 0,072493 en WikiText-2), por lo que IQ4_XS es preferible si prima la fidelidad.
- El contexto maximo de 32K esta indicado para IQ4_XS en GPUs de 24 GB o Apple Silicon; contextos mayores no estan confirmados.
- La licencia MIT aplica a la cuantizacion publicada por Xylolabs; conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior para un funcionamiento correcto.
- El repositorio ocupa 33,7 GB, lo que implica requisitos de almacenamiento considerables si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.7-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
