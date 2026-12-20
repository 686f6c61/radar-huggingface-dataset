# Xylolabs/Sophon-Realtime-32B-Flash-GGUF

## Resumen

Sophon-Realtime-32B-Flash-GGUF es la version cuantizada en formato GGUF del decodificador de texto (el "thinker") del modelo Sophon-Realtime-32B-Flash-BF16, desarrollado originalmente por adventists-ai y convertido a GGUF por Xylolabs para su uso con llama.cpp. El modelo base tiene 32.762.123.264 parametros (aproximadamente 32,76 mil millones) y esta orientado a generacion de texto conversacional en chino e ingles.

Esta ficha describe la distribucion GGUF, que incluye multiples niveles de cuantizacion (desde Q8_0 de 34,82 GB hasta Q3_K_M de 15,97 GB) con metricas de fidelidad respecto al modelo BF16 original (divergencia KL y acuerdo top-1 sobre WikiText-2, datos de chat y datos held-out). La licencia Apache 2.0 declarada por el autor original permite uso comercial.

Su relevancia actual radica en que ofrece una via de despliegue local y en hardware de consumo para un modelo de 32B con contexto de hasta 32K tokens, con cuantizaciones calibradas mediante imatrix y compatibilidad con el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es un decodificador de texto tipo transformer; la model card no detalla la arquitectura interna) |
| Parametros totales | 32.762.123.264 (aproximadamente 32,76B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en la linea de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO o innovaciones como decodificacion especulativa). Lo unico documentado es que se trata de un decodificador de texto ("thinker text decoder only") de 32,76B de parametros, con soporte para etiquetas think segun la nomenclatura del modelo base, y que el proceso de cuantizacion emplea una matriz de importancia (imatrix) de 30,60 MB para mejorar la fidelidad de las cuantizaciones de baja precision.

La contribucion tecnica de esta distribucion es la cuantizacion sistematica con evaluacion cuantitativa de fidelidad: para cada nivel de cuantizacion se reporta la divergencia KL media y el acuerdo top-1 frente al modelo BF16 en fragmentos de 512 tokens, sobre 40 muestras de WikiText-2, 20 de chat y 20 held-out. Los datos muestran que Q8_0 mantiene un acuerdo top-1 superior al 98,4% en las tres categorias, mientras que Q3_K_M cae al 91,6% en WikiText-2.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento y modo "thinking" (etiquetas think, segun la nomenclatura del modelo base).
- Compatibilidad con llama.cpp mediante `llama-server` con plantilla Jinja (`--jinja`).
- Soporte de contexto largo de hasta 32K tokens (configurable en la linea de ejecucion).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local de un modelo de 32B en estaciones de trabajo con GPU consumer: con la cuantizacion Q4_K_M (19,76 GB) o IQ4_XS (17,69 GB) el modelo cabe en GPUs de 24 GB de VRAM, permitiendo inferencia local sin dependencia de la nube.
- Asistentes conversacionales en chino e ingles: el modelo esta entrenado para generacion conversacional y soporta contexto de 32K tokens, adecuado para dialogos multi-turno con historial extenso.
- Procesamiento de documentos largos en llama.cpp: la ventana de 32K tokens permite resumir o analizar documentos extensos mediante `llama-server` con `-c 32768`.
- Integracion en pipelines de CI/CD o servicios backend: la compatibilidad con endpoints y con llama.cpp facilita exponer el modelo como API HTTP local mediante `llama-server`.
- Evaluacion de cuantizaciones en produccion: las metricas KL y top-1 publicadas permiten elegir el nivel de cuantizacion segun el compromiso entre calidad y huella de memoria (por ejemplo, Q5_K_M con 97,5% de acuerdo top-1 en WikiText-2 frente a Q8_0 con 98,8%).
- Investigacion sobre fidelidad de cuantizacion: el repositorio incluye BENCHMARKS.md con comparativas frente a cuantizaciones rivales, util para estudiar el impacto de imatrix y esquemas K-quant en modelos de 32B.
- Prototipado de aplicaciones de razonamiento en entornos sin acceso a GPU de datacenter: el modelo puede ejecutarse en CPU o GPU consumer con llama.cpp, usando cuantizaciones de 15,97 GB (Q3_K_M) en equipos con menos VRAM.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a BF16 en fragmentos de 512 tokens; 40 WikiText-2, 20 chat, 20 held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 34,82 GB | 0,000685 | 98,81% | 0,000573 | 99,02% | 0,000611 | 98,41% |
| Xylolabs Q6_K | 26,88 GB | 0,002299 | 98,08% | 0,001711 | 98,31% | 0,001823 | 97,84% |
| Xylolabs Q5_K_M | 23,21 GB | 0,004594 | 97,50% | 0,003465 | 97,96% | 0,003409 | 97,31% |
| Xylolabs Q4_K_M | 19,76 GB | 0,013806 | 95,73% | 0,011394 | 96,18% | 0,009583 | 95,72% |
| Xylolabs Q4_K_S | 18,77 GB | 0,016686 | 95,29% | 0,012971 | 96,10% | 0,011656 | 95,14% |
| Xylolabs IQ4_XS | 17,69 GB | 0,020251 | 94,75% | 0,013146 | 96,16% | 0,014480 | 95,06% |
| Xylolabs Q3_K_M | 15,97 GB | 0,050523 | 91,61% | 0,033689 | 93,35% | 0,038118 | 91,82% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El archivo BENCHMARKS.md del repositorio contiene comparativas adicionales frente a cuantizaciones rivales, no detalladas en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q8_0 ocupan 34,82 GB; la cache KV en f16 consume 262.144 bytes por token, es decir, 8,59 GB a 32K de contexto. Para Q4_K_M (19,76 GB) y Q5_K_M (23,21 GB) la VRAM total debe sumar pesos mas cache KV segun el contexto configurado.
- GPU recomendadas: no se especifican en la model card. Por tamano de pesos, Q4_K_M e IQ4_XS caben en GPUs de 24 GB (por ejemplo, RTX 4090) con contexto moderado; Q8_0 requiere al menos 40-48 GB (A100 40GB/80GB, H100) para contexto largo.
- Cabe en GPU consumer: si, con cuantizaciones de Q4_K_M o inferiores en GPUs de 24 GB, siempre que el contexto se ajuste para no exceder la VRAM disponible.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--jinja -ngl 99 -c 32768`; requiere llama.cpp `cd959bae` o posterior. La model card menciona tambien una guia de Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tarea del modelo base ni de modelos comparables en la informacion proporcionada. La model card referencia un BENCHMARKS.md con cuantizaciones rivales, pero no se incluyen sus cifras en esta ficha.

| Aspecto | Sophon-Realtime-32B-Flash-GGUF | Alternativas comparables |
|---|---|---|
| Parametros | 32,76B | no disponible |
| Contexto | 32.768 tokens | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Formatos | GGUF (7 cuantizaciones) | no disponible |
| Benchmarks de tarea | no publicados | no disponible |

## Limitaciones y advertencias

- Solo se distribuye el decodificador de texto ("thinker"); otras componentes del modelo base no estan incluidas en este repositorio GGUF.
- Idiomas soportados limitados a chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion introduce degradacion medible: Q3_K_M baja al 91,61% de acuerdo top-1 en WikiText-2 y Q4_K_M al 95,73%; para aplicaciones sensibles a la fidelidad se recomienda Q6_K o Q8_0.
- La cache KV en f16 consume 8,59 GB a 32K de contexto, lo que puede exceder la VRAM disponible en GPUs consumer junto con los pesos.
- Riesgo de alucinacion y sesgos: no documentados en la model card; deben asumirse los riesgos habituales de un modelo de lenguaje de 32B sin evaluacion publicada de tareas.
- Requiere una version concreta de llama.cpp (`cd959bae` o posterior) para el correcto funcionamiento de la plantilla Jinja.
- La licencia Apache 2.0 la declara el autor original (adventists-ai); Xylolabs solo realizo la conversion y cuantizacion. Verificar los terminos del modelo base antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-GGUF
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Model card del modelo original: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash/blob/c1707df90481566d21bf99afef5fbc2a39da0fc6/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion: BENCHMARKS.md (en el repositorio del modelo)
