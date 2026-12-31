# SoftwebGroup/Llama-Krikri-8B-Instruct-v1.5-GGUF

## Resumen

Llama-Krikri-8B-Instruct-v1.5-GGUF es la version cuantizada en formato GGUF de Llama-Krikri-8B-Instruct-v1.5, un modelo de lenguaje de 8.202.227.776 parametros (aproximadamente 8,2B) desarrollado por el Instituto de Procesamiento del Lenguaje (ILSP) del Centro de Investigacion Athena y convertido a GGUF por SoftwebGroup (Noetic AI Lab). El modelo esta especializado en griego moderno e ingles, y su proposito principal es ofrecer generacion de texto conversacional de alta calidad en griego, un idioma con menos recursos que el ingles en el ecosistema de modelos abiertos.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en herramientas como llama.cpp y LM Studio, sin necesidad de infraestructura de servidor GPU dedicada. Al estar basado en la arquitectura Llama y distribuirse bajo la Llama 3.1 Community License, hereda el ecosistema de herramientas y compatibilidad de dicha familia.

El repositorio incluye cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0), con tamanos que van de 5,0 GB a 8,7 GB, lo que permite ejecutar el modelo en GPUs de consumo de 8 GB en adelante. El modelo base fue convertido con llama.cpp build b13795 cuantizando directamente desde F16 sin matriz de importancia (importance matrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.1), segun modelo base |
| Parametros totales | 8.202.227.776 (aproximadamente 8,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea `-c 8192` |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Griego (el) e ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Este repositorio contiene exclusivamente la conversion y cuantizacion del modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5, por lo que no aporta informacion propia sobre el proceso de entrenamiento. La model card indica que la conversion se realizo con llama.cpp build b13795, partiendo de los pesos oficiales en F16, y que las cuantizaciones se generaron sin matriz de importancia. El modelo base pertenece a la familia Llama, con aproximadamente 8,2B de parametros totales y arquitectura transformer densa. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de esta publicacion no reside en la arquitectura, sino en la optimizacion del formato: los pesos en GGUF permiten inferencia en CPU y GPU de consumo mediante llama.cpp y LM Studio, con cuantizaciones de 4 a 8 bits que reducen el peso en memoria frente al F16 original (que ocuparia en torno a 16,4 GB). La model card documenta que el modelo fue evaluado por Noetic AI Lab con un test propio de generacion de emails sinteticos en griego.

## Capacidades

- Generacion de texto conversacional en griego e ingles.
- Razonamiento y respuesta a instrucciones en formato de chat (modelo Instruct).
- Generacion de correos y textos administrativos en griego, evaluada explicitamente con emails sinteticos.
- Compatibilidad con el formato de chat template de Llama 3.1.
- Ejecucion local en llama.cpp (cliente `llama-server`) y LM Studio.
- Compatibilidad con endpoints compatibles con la API de OpenAI (tag `endpoints_compatible`).
- Prompt de sistema personalizable (la model card proporciona uno en griego que identifica al modelo como Krikri, entrenado por el ILSP del Centro Athena).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Atencion al cliente en griego: el modelo puede gestionar conversaciones multi-turno en griego moderno con una ventana configurable de al menos 8192 tokens, y su cuantizacion Q4_K_M permite desplegarlo en una GPU de 8 GB para atender volumenes moderados de peticiones.
- Generacion de correos comerciales y administrativos: la evaluacion publicada por el autor se centra precisamente en redaccion de emails, y los resultados del test de palabras fuera de diccionario indican una tasa de errores lexicos inferior a la de modelos de mayor tamano.
- Traduccion asistida y localizacion griego-ingles: al soportar ambos idiomas de forma nativa, es util para tareas internas de traduccion de documentacion o comunicaciones entre equipos y clientes griegos.
- Chatbots locales en instituciones griegas: el despliegue con llama-server permite ofrecer asistencia tecnica o documental sin enviar datos a APIs externas, algo relevante para administraciones y empresas con requisitos de privacidad.
- Procesamiento de documentos en lote: la cuantizacion GGUF permite ejecutar el modelo en CPU o en GPU modestas para resumir, clasificar o extraer informacion de documentos en griego.
- Prototipado de asistentes en LM Studio: la integracion directa en LM Studio hace posible probar prompts, plantillas de sistema y flujos conversacionales antes de pasar a produccion.
- Sistemas de apoyo a la escritura: correccion y reformulacion de textos en griego con un modelo local de 8B, evitando costes por token de APIs comerciales.

## Benchmarks y rendimiento

La model card publica un test propio de evaluacion en griego basado en respuestas a emails sinteticos, contabilizando respuestas que contienen al menos una palabra fuera de diccionario (cuanto menor, mejor):

| Modelo | Tamano | Respuestas con palabra desconocida |
|---|---|---|
| Phos 14B Q5_K_M | 9,6 GB | 39 / 616 |
| Krikri 1.5 8B Q5_K_M | 5,9 GB | 82 / 616 |
| Gemma 4 26B A4B QAT Q4_0 | 14,4 GB | 210 / 616 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (datos de la model card):
  - Q4_K_M: 5,0 GB de peso, 8 GB de VRAM recomendados.
  - Q5_K_M: 5,9 GB de peso, 8 GB de VRAM recomendados.
  - Q6_K: 6,7 GB de peso, 10 GB de VRAM recomendados.
  - Q8_0: 8,7 GB de peso, 12 GB de VRAM recomendados.
- GPUs de consumo: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 8 GB como RTX 3060 Ti, RTX 3070, RTX 4060 o RTX 4070; Q6_K requiere 10 GB y Q8_0 12 GB (RTX 4070 Ti o superiores).
- GPUs de datacenter: A100, H100 o L40S pueden ejecutar el modelo sin problemas, aunque queda sobredimensionado; tambien es posible ejecutarlo en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server -hf SoftwebGroup/Llama-Krikri-8B-Instruct-v1.5-GGUF:Q5_K_M -c 8192`) y LM Studio (busqueda directa del repositorio en el catalogo). El tag `endpoints_compatible` indica compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftwebGroup/Llama-Krikri-8B-Instruct-v1.5-GGUF | aprox. 8,2B | No disponible (ejemplo con 8192 tokens) | el, en | Llama 3.1 Community License | GGUF en Hugging Face |
| ilsp/Llama-Krikri-8B-Instruct-v1.5 (base) | aprox. 8,2B | No disponible | el, en | Llama 3.1 Community License | Pesos originales en Hugging Face |
| Phos 14B (referencia del test del autor) | 14B | No disponible | Griego (segun test) | No disponible | No detallada en la informacion |
| Gemma 4 26B A4B QAT Q4_0 (referencia del test del autor) | 26B MoE (4B activos) | No disponible | Multilingue (no detallado) | No disponible en el contexto | Cuantizacion GGUF citada en el test |

En el test propio del autor, Krikri 1.5 8B Q5_K_M obtiene 82/616 frente a los 39/616 de Phos 14B y los 210/616 de Gemma 4 26B A4B, con un tamano de archivo de 5,9 GB frente a 9,6 GB y 14,4 GB respectivamente.

## Limitaciones y advertencias

- El modelo esta orientado principalmente a griego e ingles; su rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- El test de calidad publicado es propio del autor (email sintetico y conteo de palabras fuera de diccionario), no un benchmark estandar revisado por la comunidad; debe interpretarse con cautela.
- La cuantizacion se realizo sin matriz de importancia, lo que puede implicar una perdida de calidad ligeramente mayor que en cuantizaciones con imatrix, especialmente en Q4_K_M.
- Riesgo de alucinacion inherente a modelos de 8B; no se han publicado evaluaciones de factualidad.
- La licencia Llama 3.1 Community License impone restricciones y obligaciones especificas (incluida la politica de uso aceptable de Meta y clausulas de atribucion); debe revisarse el archivo LICENSE y NOTICE del repositorio antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 31 de diciembre de 2026; se trata de una publicacion reciente sin validacion de la comunidad.
- La longitud maxima de contexto del modelo base no aparece en la informacion proporcionada; el ejemplo de la model card usa 8192 tokens, pero no confirma el limite real.
- No hay informacion sobre soporte de tool calling, agentes o modo de razonamiento, por lo que no deben asumirse estas capacidades en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SoftwebGroup/Llama-Krikri-8B-Instruct-v1.5-GGUF
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Noetic AI Lab: https://noeticailab.gr/
- Softweb Group: https://softweb.group/
