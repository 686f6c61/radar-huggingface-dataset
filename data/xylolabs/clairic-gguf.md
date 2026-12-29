# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es la distribucion cuantizada en formato GGUF de Cloudflare/clairic, un modelo multimodal de 27B de parametros (26.895.998.464 pesos segun los metadatos del Hub) afinado a partir de Qwen/Qwen3.8-27B para tareas de extraccion estructurada de informacion. Lo publica Xylolabs en su cuenta de Hugging Face y esta pensado para ejecutarse en llama.cpp con el codificador visual incluido via sidecar mmproj.

El modelo resuelve la necesidad de desplegar localmente un sistema image-text-to-text capaz de devolver JSON conforme a un esquema en entornos con memoria limitada: la familia de cuantizaciones cubre desde Q8_0 (28,62 GB) hasta Q2_K (11,10 GB), con metricas de divergencia KL y acuerdo top-1 frente a BF16 publicadas por el autor. La relevancia actual radica en que combina capacidades multimodales, salida estructurada nativa (json_schema en llama-server) y licencia Apache 2.0, lo que facilita su integracion en pipelines de extraccion documental sin dependencias de API externas.

La arquitectura corresponde a la del modelo base (Qwen3.8-27B, familia qwen3_5 segun los tags), con el AVISO de que la model card no detalla la composicion interna, datos de entrenamiento ni longitud de contexto nativa; la ficha refleja unicamente lo que la informacion proporcionada permite afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen/Qwen3.8-27B; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K segun la tabla de hardware del autor (32K con Q4_K_M, 64K con Q6_K, 128K con Q8_0) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K; imatrix incluida (clairic.imatrix.gguf, 23,38 MB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj en Q8_0 (629,25 MB) y BF16 (931,15 MB) para el codificador visual |

## Arquitectura y entrenamiento

Clairic es un fine-tune de Qwen/Qwen3.8-27B orientado a extraccion estructurada, segun se indica en la model card. La distribucion de Xylolabs convierte los pesos a GGUF y los cuantiza generando tambien ficheros mmproj para el codificador visual, lo que habilita inferencia image-text-to-text en llama.cpp. La ficha del autor no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o refuerzo de razonamiento.

Las innovaciones tecnicas documentadas son de la capa de cuantizacion: uso de una matriz de importancia (imatrix) y cuantizaciones con imatrix incluida, evaluacion contra BF16 con divergencia KL y acuerdo top-1 sobre WikiText-2 (80 x 512) y un conjunto held-out (40 x 512), y soporte de json_schema para salida estructurada conforme a esquema. Se recomienda llama.cpp version e4b620af1 o posterior para reproducir los resultados.

## Capacidades

- Generacion de texto y conversacion multimodal (pipeline image-text-to-text).
- Extraccion estructurada de informacion: salida JSON conforme a esquema mediante response_format/json_schema en llama-server o --json-schema en llama-cli.
- Procesamiento de imagenes gracias al codificador visual incluido en los sidecars mmproj (Q8_0 y BF16).
- Conversaciones multi-turno con memoria conversacional (tag conversational) hasta la ventana configurada.
- Control del modo de razonamiento mediante el parametro de chat-template enable_thinking (activado o desactivado).
- Compatibilidad con endpoints style OpenAI (tag endpoints_compatible).
- Capacidades multilingues: no disponibles, la informacion no especifica idiomas.

## Casos de uso

- Extraccion de datos de facturas y albaranes: se envia la imagen del documento junto con un json_schema que define campos (importe, IVA, fecha, proveedor) y el modelo devuelve JSON validado, eliminando parsers ad hoc; el codificador visual mmproj permite procesar el escaneo directamente.
- Digitalizacion de formularios: integracion en llama-server con response_format json_schema para alimentar una base de datos relacional con registros tipados y validables en el propio servidor.
- Procesamiento de documentos contractuales en lotes: con Q8_0 (28,62 GB) y contexto de 128K se pueden encadenar paginas o documentos largos para extraer clausulas estructuradas sin fragmentar manualmente.
- Asistente conversacional multimodal en local para soporte interno: despliegue en una workstation de 48 GB que atiende consultas sobre imagenes y texto con historial multi-turno y sin llamadas a API externas.
- Automatizacion de extraccion de metadatos de imagenes tecnicas (etiquetas, especificaciones): el modelo recibe la imagen y devuelve un JSON de atributos que un pipeline de CI/CD consume para catalogar activos.
- Evaluacion rapidamente offline con llama-cli --json-schema: util para validar la calidad de extraccion sobre un corpus propio antes de decidir la cuantizacion definitiva (Q4_K_M para 24 GB, Q6_K para 32 GB o Q8_0 para 48 GB).
- Generacion de respuestas estructuradas en agentes: el tag endpoints_compatible facilita sustituir un endpoint remoto por uno local en frameworks que esperan la API de chat completions con function/tool calling estilo OpenAI; la model card no confirma soporte explicito de tool calling, por lo que conviene validarlo con el esquema real.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente al modelo BF16 (llama.cpp e4b620af, -ngl 99) sobre WikiText-2 (80 x 512) y un conjunto held-out (40 x 512):

| Cuantizacion | Tamano | WikiText-2 KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 28.62 GB | 0.0009 | 0.0009 | 0.0009 | 98.76% |
| Xylolabs Q6_K | 22.11 GB | 0.0021 | 0.0030 | 0.0025 | 97.93% |
| Xylolabs Q5_K_M | 19.36 GB | 0.0041 | 0.0071 | 0.0056 | 97.07% |
| Xylolabs Q4_K_M | 16.78 GB | 0.0128 | 0.0252 | 0.0190 | 94.72% |
| Xylolabs Q4_K_S | 15.63 GB | 0.0157 | 0.0302 | 0.0230 | 94.29% |
| Xylolabs IQ4_XS | 15.35 GB | 0.0158 | 0.0307 | 0.0233 | 93.98% |
| Xylolabs Q3_K_M | 13.55 GB | 0.0498 | 0.0822 | 0.0660 | 90.24% |
| Xylolabs IQ3_M | 12.82 GB | 0.0671 | 0.0949 | 0.0810 | 89.36% |
| Xylolabs Q2_K | 11.10 GB | 0.1361 | 0.2139 | 0.1750 | 83.55% |

Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_M, Q2_K) estan marcadas como destinadas a hosts con memoria limitada. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, extraccion estructurada) en la informacion disponible; el repositorio enlaza BENCHMARKS.md y accuracy-by-size.csv con rivales y top-1 por texto.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M 16,78 GB; Q4_K_S 15,63 GB; IQ4_XS 15,35 GB; Q5_K_M 19,36 GB; Q6_K 22,11 GB; Q8_0 28,62 GB; Q3_K_M 13,55 GB; IQ3_M 12,82 GB; Q2_K 11,10 GB. A ello se suma el codificador visual (mmproj Q8_0 de 629,25 MB o BF16 de 931,15 MB).
- Perfiles recomendados por el autor: 24 GB con Q4_K_M y contexto de 32K; 32 GB con Q6_K y 64K; 48 GB con Q8_0 y 128K.
- GPU recomendadas: no disponibles de forma explicita; con 24 GB encaja en RTX 4090 / RTX 3090, con 32 GB en workstations como RTX A6000 o configuraciones con dos consumidoras, y con 48 GB en A6000 48 GB, L40S o A100 80 GB. La model card no cita modelos concretos.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 4090, RTX 3090) con Q4_K_M y contexto de 32K; con cuantizaciones Q3/IQ3 o Q2 se puede reducir el requisito hasta ~11-14 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con la version e4b620af1 o posterior; el comando de ejemplo es `llama-server -hf Xylolabs/clairic-GGUF:Q4_K_M --jinja -ngl 99 -c 32768 --chat-template-kwargs '{"enable_thinking":false}'`. Compatible con clientes de endpoints estilo OpenAI.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-GGUF | ~27B | Hasta 128K (segun cuantizacion) | Apache 2.0 | Hugging Face, llama.cpp | Cuantizaciones GGUF con imatrix y mmproj para vision; 20.693 descargas |
| Cloudflare/clairic (modelo base) | ~27B | No disponible en la informacion | Apache 2.0 (heredada) | Hugging Face | Fine-tune de Qwen/Qwen3.8-27B para extraccion estructurada; pesos sin cuantizar |
| Qwen/Qwen3.8-27B | ~27B | No disponible en la informacion | No disponible en la informacion | Hugging Face | Modelo original sobre el que se afina clairic |
| Otros GGUF comparables de 27B-32B | No disponible | No disponible | No disponible | No disponible | No se proporcionan alternativas concretas en la informacion |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen3.8-27B, heredaria los sesgos de su corpus y del ajuste, pero no se dispone de datos de evaluacion.
- Riesgo de alucinacion en extraccion: aunque la salida se restringe a JSON esquema, los valores pueden ser erroneos; conviene validar campos criticos con reglas de negocio.
- Capacidades multilingues no especificadas: no se puede asumir buen rendimiento fuera de los idiomas del modelo base.
- Las cuantizaciones por debajo de 4,5 bits (Q3_K_M, IQ3_M, Q2_K) degradan sensiblemente la fidelidad (top-1 entre 83,55% y 90,24% frente al BF16) y pueden romper la salida estructurada; el autor las marca para hosts con memoria limitada.
- El modo de razonamiento se controla con enable_thinking en el chat template; el ejemplo de uso lo desactiva, pero no se documenta el comportamiento por defecto.
- Requiere llama.cpp e4b620af1 o posterior; versiones anteriores pueden producir resultados distintos a los benchmarks publicados.
- No se confirma soporte de tool calling ni de function calling en la model card; el tag endpoints_compatible se refiere a la API, no a herramientas.
- Licencia Apache 2.0 permite uso comercial, pero el aviso del propio autor solo certifica la conversion y cuantizacion, no los derechos sobre el modelo base, que deben verificarse en Cloudflare/clairic.
- El repo pesa 156,9 GB por contener todas las cuantizaciones; descargar solo el fichero y los sidecars necesarios (por ejemplo, Q4_K_M + mmproj Q8_0) para no consumir disco innecesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo origen de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/clairic-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados en el repo: BENCHMARKS.md y accuracy-by-size.csv (dentro del repositorio de Hugging Face)
