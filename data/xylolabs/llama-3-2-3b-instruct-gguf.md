# Xylolabs/Llama-3.2-3B-Instruct-GGUF

## Resumen

Llama-3.2-3B-Instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.2-3B-Instruct, publicadas por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una distribucion optimizada del modelo instructivo de 3.212.749.888 parametros desarrollado por Meta, calibrada con matrices de importancia (imatrix) para preservar la calidad en cada nivel de compresion.

El paquete ofrece una escalera completa de cuantizaciones que va desde Q2_K (1,36 GB) hasta Q8_0 (3,42 GB), cubriendo el rango habitual de llama.cpp. La relevancia de esta publicacion radica en que incluye una evaluacion cuantitativa de la divergencia KL y la coincidencia top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion con datos objetivos en lugar de estimaciones.

El modelo base es un transformer denso de 3B parametros con una ventana de contexto de 128.000 tokens (32K segun la tabla de hardware de la model card) y licencia Llama 3.2. Esta orientado a generacion de texto conversacional, razonamiento ligero y despliegue en hardware de consumo, donde el formato GGUF y llama.cpp permiten ejecucion en CPU, GPU o configuraciones hibridas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama 3.2) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (el modelo base soporta 128K) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base es multilingue) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (calibrado con imatrix) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B Instruct, un transformer denso con atencion por grupos (GQA) y tokenizador BPE, entrenado por Meta y afinado con instrucciones. Esta publicacion no reentrena el modelo: parte del checkpoint `0cb88a4f` de meta-llama/Llama-3.2-3B-Instruct y genera cuantizaciones GGUF mediante llama.cpp con calibracion por imatrix, un proceso que pondera los pesos segun su importancia estadistica para reducir la perdida de calidad en niveles de compresion agresivos.

La innovacion tecnica de esta ficha es la evaluacion de fidelidad: el autor publica la divergencia KL media y la coincidencia top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out). Estos datos permiten cuantificar el coste de cada nivel de cuantizacion. No se dispone de informacion sobre el dataset de calibracion mas alla de que se emplearon matrices de importancia, ni sobre procesos de RLHF o DPO especificos de esta version, que hereda los del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en el estilo instructivo de Llama 3.2.
- Razonamiento basico y respuesta a instrucciones en lenguaje natural.
- Generacion de codigo y explicaciones tecnicas, limitada por el tamano de 3B parametros.
- Aritmetica y matematicas simples; el modelo base no destaca en razonamiento matematico complejo.
- Soporte de plantillas de chat instructivas propias de Llama 3.2 (system, user, assistant).
- Capacidad multilingue heredada del modelo base, aunque no documentada en esta model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en esta publicacion.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: con la cuantizacion Q4_K_M (2,02 GB) el modelo cabe en GPUs de consumo y permite conversaciones multi-turno sin conexion, adecuado para prototipos y demos.
- Clasificacion y etiquetado de texto por lotes en CPU: la version Q2_K (1,36 GB) permite ejecutar inferencia en servidores sin GPU para tareas de extraccion de entidades o categorizacion simple, aceptando la perdida de calidad documentada (KL 0,325 en WikiText-2).
- Generacion de borradores y resumenes en herramientas de escritorio: integrable en editores o clientes de correo mediante llama.cpp, con contexto de 32K suficiente para documentos medianos.
- Chatbot de soporte interno en entornos con recursos limitados: el modelo puede gestionar dialogos guiados con contexto moderado y desplegarse en una unica GPU de 24 GB con Q8_0 (3,42 GB) dejando margen para el contexto.
- Educacion y experimentacion: sirve como banco de pruebas para comparar el efecto de cada cuantizacion en la calidad, gracias a las metricas KL y top-1 publicadas.
- Filtrado y moderacion de contenido en pipelines ligeros: su tamano permite ejecutarlo junto a otros servicios en la misma maquina, aunque su fiabilidad en tareas de juicio critico es limitada.
- Prototipado de agentes sencillos con llama.cpp: aunque no se documenta tool calling nativo, puede usarse con prompts estructurados para tareas de un solo paso.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). En su lugar, ofrece metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,325052 | 74,29% | 0,491366 | 66,85% |
| Q3_K_M | 1,69 GB | 0,059207 | 88,29% | 0,090798 | 84,63% |
| IQ4_XS | 1,83 GB | 0,026521 | 91,81% | 0,041784 | 89,55% |
| Q4_K_S | 1,93 GB | 0,022471 | 92,53% | 0,033763 | 90,36% |
| Q4_K_M | 2,02 GB | 0,020474 | 92,72% | 0,031131 | 90,67% |
| Q5_K_M | 2,32 GB | 0,007542 | 95,61% | 0,012022 | 94,28% |
| Q6_K | 2,64 GB | 0,003542 | 97,02% | 0,005878 | 95,75% |
| Q8_0 | 3,42 GB | 0,000587 | 98,68% | 0,001137 | 98,23% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 1,36 GB (Q2_K) hasta 3,42 GB (Q8_0) solo para los pesos; hay que sumar el espacio para la cache KV segun el contexto.
- GPU recomendadas segun la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y otros runners compatibles con GGUF; no se documenta soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-GGUF | 3,21B | 32K (segun model card) | GGUF (Q2_K a Q8_0) | llama3.2 | Cuantizaciones con imatrix y metricas KL publicadas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K | safetensors | llama3.2 | Modelo base oficial en BF16 |
| Otras cuantizaciones GGUF del mismo modelo base | 3,21B | 128K | GGUF | llama3.2 | Depende del autor; no se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: Q2_K reduce la coincidencia top-1 al 74,29% en WikiText-2 y al 66,85% en held-out, por lo que no es recomendable para tareas sensibles.
- El modelo base de 3B parametros tiene capacidad limitada de razonamiento complejo, matematicas avanzadas y codigo de produccion; puede alucinar hechos y citas.
- La model card no documenta los idiomas soportados ni evaluaciones multilingues; el rendimiento fuera del ingles puede degradarse.
- La ventana de contexto practica indicada es de 32K, inferior a los 128K del modelo base, y el consumo de memoria de la cache KV crece con el contexto.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta, que incluyen restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- No se documenta soporte de tool calling ni de agentes; no asumir capacidades de function calling sin validacion previa.
- El repositorio tiene pocas descargas (604) y cero likes en el momento de la consulta; conviene verificar la integridad de los archivos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de la herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
