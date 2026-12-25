# Xylolabs/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1-GGUF es la version cuantizada en formato GGUF del modelo Kolibri-1.1 de Aleph-Alpha, publicada por Xylolabs. Se trata de un modelo de generacion de texto con arquitectura MoE (mixture of experts) de aproximadamente 75.100 millones de parametros totales, orientado a conversacion e inferencia local mediante llama.cpp en CUDA, Metal o CPU.

El valor practico de esta publicacion es que ofrece ocho niveles de cuantizacion (desde Q2_K de 27,54 GB hasta Q8_0 de 79,95 GB) con datos de divergencia KL y acuerdo top-1 frente a los pesos originales en BF16, tanto en ingles como en aleman. Esto permite a un desarrollador elegir explicitamente el compromiso entre consumo de memoria y fidelidad al modelo original.

Es relevante ahora porque los archivos emplean matrices de importancia (imatrix) y requieren una compilacion especifica de llama.cpp (PR #32891), ya que la rama master solo carga Kolibri-1. El modelo soporta contextos de hasta 256K tokens en configuraciones de 48 GB o mas de memoria, lo que lo hace apto para tareas de contexto largo en hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; familia del modelo base Kolibri-1.1 |
| Parametros totales | 75.112.665.344 |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 256K tokens (segun configuracion de hardware; 32K en offload con 24 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0, sujeta a los terminos de la model card del modelo original |
| Formato de pesos | GGUF (llama.cpp), con sidecar imatrix de 839,47 MB |

## Arquitectura y entrenamiento

La model card confirma que el modelo base es un MoE con 75.112.665.344 parametros totales, cuantizado por Xylolabs a partir de los pesos en BF16 de Aleph-Alpha/Kolibri-1.1. La informacion disponible no detalla el numero de capas, el numero de expertos, la dimension de las cabezas de atencion, el regimen de entrenamiento (tokens, composicion del dataset, fases de RLHF o DPO) ni innovaciones especificas de arquitectura; esos datos corresponden a la model card del modelo original, no incluida en la informacion proporcionada.

La contribucion tecnica de esta publicacion es la cadena de cuantizacion: uso de matrices de importancia (imatrix) para calibrar la perdida de precision y una evaluacion sistematica frente a los pesos BF16. La model card reporta divergencia KL y acuerdo top-1 en cuatro conjuntos de evaluacion (WikiText-2, chat, held-out y aleman) para cada cuantizacion, lo que permite auditar la degradacion de forma cuantitativa. Los archivos se dividen en shards de 2 partes para las cuantizaciones de mayor tamano (Q6_K y Q8_0).

## Capacidades

- Generacion de texto en aleman e ingles con estilo conversacional.
- Capacidades de razonamiento y respuesta a preguntas derivadas del modelo base (no detalladas en la informacion disponible).
- Inferencia local en llama.cpp sobre CUDA, Metal y CPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Contexto largo: hasta 256K tokens en configuraciones de 48 GB o mas de memoria.
- Plantilla de chat procesada con `--jinja` en `llama-server`, lo que habilita conversaciones multi-turno.
- Soporte de tool calling y comportamiento de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas a aleman e ingles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional en aleman e ingles: `llama-server` con `--jinja` permite desplegar un chat multi-turno en local, con contexto de hasta 256K tokens en tarjetas de 48 GB o mas, adecuado para usuarios que requieren privacidad de datos sin salida a la nube.
- Analisis de documentos tecnicos largos en aleman: la ventana de 256K tokens permite cargar manuales, contratos o documentacion completa en una sola peticion sin fragmentacion ni recuperacion externa.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: la cuantizacion Q3_K_M (36,0 GB) o las opciones de offload permiten ejecutar el modelo en GPUs consumer de gama alta con contexto de 32K, util para prototipado y desarrollo.
- Validacion de calidad de cuantizacion: el repositorio publica divergencia KL y top-1 por cada cuantizacion, lo que permite a un equipo de ingenieria elegir la cuantizacion de menor tamano que mantenga el umbral de calidad exigido (por ejemplo, Q4_K_M con 91,57% de top-1 en WikiText-2).
- Procesamiento por lotes en CPU: al disponer de GGUF y matrices de importancia, un servidor sin GPU puede ejecutar cuantizaciones Q2_K o Q3_K_M para tareas de generacion no interactivas.
- Integracion en pipelines locales con restricciones normativas: al operar enteramente en llama.cpp sin llamadas a APIs externas, encaja en entornos con requisitos de residencia de datos.
- Evaluacion comparativa de cuantizaciones frente al modelo BF16 original: los datos de la model card permiten dimensionar la perdida de fidelidad antes de comprometer hardware.
- Aplicaciones de agentes: no se documenta soporte de tool calling en la informacion disponible, por lo que el uso en pipelines de agentes no puede recomendarse sin validacion adicional.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a los pesos originales en BF16 (divergencia KL y acuerdo top-1). No publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, por lo que no se incluyen.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Aleman KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 79,95 GB | 0,033185 | 93,09% | 0,027771 | 93,78% | 0,033388 | 92,47% | 0,022904 | 93,71% |
| Xylolabs Q6_K | 61,72 GB | 0,037349 | 92,38% | 0,029260 | 93,84% | 0,033871 | 92,59% | 0,023578 | 92,86% |
| Xylolabs Q5_K_M | 53,36 GB | 0,038642 | 92,38% | 0,035284 | 93,35% | 0,036133 | 92,55% | 0,024266 | 93,12% |
| Xylolabs Q4_K_M | 45,48 GB | 0,042334 | 91,57% | 0,039790 | 92,90% | 0,042232 | 91,39% | 0,029751 | 92,49% |
| Xylolabs Q4_K_S | 42,75 GB | 0,043994 | 91,62% | 0,039677 | 92,53% | 0,042005 | 91,45% | 0,033432 | 92,02% |
| Xylolabs IQ4_XS | 40,14 GB | 0,050141 | 90,99% | 0,039278 | 92,88% | 0,045060 | 91,08% | 0,037808 | 91,72% |
| Xylolabs Q3_K_M | 35,96 GB | 0,060112 | 89,98% | 0,047926 | 91,47% | 0,055180 | 89,82% | 0,046146 | 90,92% |
| Xylolabs Q2_K | 27,54 GB | 0,109661 | 85,93% | 0,082128 | 87,53% | 0,100483 | 86,69% | 0,089554 | 85,96% |

La model card indica ademas que el propio BF16 acierta 6 de 7 preguntas en un test de razonamiento (segun su nota, responde que Sally tiene 2 hermanas). No se publican datos de throughput ni latencia.

## Requisitos de hardware

- 24 GB de memoria: configuracion con offload parcial, contexto de 32K tokens.
- 48 GB de memoria: `Kolibri-1.1-Q3_K_M.gguf` (36,0 GB) con contexto de 256K tokens.
- 80 GB de memoria: `Kolibri-1.1-Q6_K-00001-of-00002.gguf` (61,7 GB) con contexto de 256K tokens (cabe en A100 80GB o H100 80GB).
- 96 GB de memoria: `Kolibri-1.1-Q8_0-00001-of-00002.gguf` (80,0 GB) con contexto de 256K tokens (H100 96GB o configuraciones multi-GPU).
- GPU consumer: no se especifica una tarjeta concreta; las cuantizaciones Q2_K (27,54 GB) y Q3_K_M (35,96 GB) exceden la VRAM de una RTX 4090 de 24 GB, por lo que requeririan offload a RAM del sistema o multiples GPU.
- Despliegue: llama.cpp (binario `llama-server`), compilado desde el PR #32891; la rama master solo carga Kolibri-1 y no es compatible. Requiere el sidecar `Kolibri-1.1.imatrix` (839,47 MB).
- Parametros de muestreo sugeridos en la model card: `--temp 1.0 --top-p 0.99 --top-k 128`, con `--jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Kolibri-1.1-GGUF | 75,1B totales (MoE) | Hasta 256K | GGUF cuantizado | Apache 2.0 | Hub de Hugging Face, 13.681 descargas |
| Aleph-Alpha Kolibri-1.1 | 75,1B totales (MoE) | No disponible | Pesos originales (BF16) | Apache 2.0 | Hub de Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo admite aleman e ingles; otros idiomas no estan cubiertos.
- Los archivos no cargan en la rama master de llama.cpp: es obligatorio compilar desde el PR #32891, con el consiguiente riesgo de cambios en la API o en la estabilidad del soporte.
- La cuantizacion Q2_K pierde notablemente fidelidad (KL de 0,109661 en WikiText-2 y 85,93% de top-1): con un 14% de desacuerdo top-1 frente a BF16, su uso en produccion con requisitos de precision es arriesgado.
- La model card advierte de que incluso el BF16 original falla en el test de razonamiento que cita (dice que Sally tiene 2 hermanas), lo que atribuye a riesgos de razonamiento y alucinacion.
- La licencia Apache 2.0 se aplica junto con los terminos de la model card del modelo original; conviene revisar ambas antes de uso comercial.
- El repositorio ocupa 387,7 GB por almacenar todos los niveles de cuantizacion: la descarga selectiva es imprescindible.
- No se documentan datos de entrenamiento, parametros activos ni tamano de expertos; la evaluacion de capacidades avanzadas (tool calling, agentes) no es posible con la informacion disponible.
- La compatibilidad con `endpoints_compatible` no garantiza que proveedores gestionados soporten la arquitectura, dado el requisito de compilacion especifica de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kolibri-1.1-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR #32891 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32891
