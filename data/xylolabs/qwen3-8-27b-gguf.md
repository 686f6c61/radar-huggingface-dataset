# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3.8-27B, preparada por Xylolabs para su ejecucion con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer denso de 27.320.697.856 parametros (unos 27,3 mil millones) con capacidad de entrada imagen-texto, es decir, acepta imagenes junto con prompts de texto y genera respuestas conversacionales. Esta version cuantizada resuelve el problema practico de ejecutar un modelo de ese tamano en hardware de consumo y estaciones de trabajo sin GPU de datacenter, manteniendo una fidelidad medible respecto a los pesos BF16 originales.

La relevancia actual del repositorio radica en su matriz de cuantizaciones, que va desde Q8_0 (29,047 GB) hasta Q2_K (9,949 GB), acompanada de una tabla de precision con divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, un conjunto de chat y un conjunto held-out. Esto permite elegir el fichero segun la VRAM disponible con datos objetivos, no estimaciones. Ademas incluye proyectores de vision separados (mmproj) en F16 y Q8_0 para habilitar la entrada de imagenes.

El modelo se publica bajo licencia Apache 2.0 y declara soporte de idiomas ingles y coreano. El repositorio acumula 76.135 descargas y fue actualizado por ultima vez el 8 de diciembre de 2026, con una revision reciente de la cuantizacion Q6_K basada en optimizacion OBS con Hessiano completo por bloques.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (entrada imagen-texto); detalles internos del modelo base no disponibles |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K segun hardware indicado en la model card; 32K en GPUs de 24-32 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyectores de vision en F16 y Q8_0 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros imatrix e imatrix asociados |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer denso de aproximadamente 27,3 mil millones de parametros con pipeline image-text-to-text, lo que implica un codificador o proyector de vision acoplado al modelo de lenguaje. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo base y no esta disponible en la informacion proporcionada. Tampoco se especifican innovaciones como atencion lineal o decodificacion especulativa.

La aportacion tecnica del repositorio es el proceso de cuantizacion. Xylolabs genera matrices de importancia (imatrix) especificas —incluyendo variantes chat, imat y chat2 de 27,30 MB, y matrices por cuantizacion de 13,64 MB— y las emplea para las variantes IQ. La revision del 9 de diciembre de 2026 actualizo Q6_K mediante optimizacion OBS (Optimal Brain Surgeon) con Hessiano completo por bloques e intra-bloque, lo que explica su baja divergencia KL (0,001277 en WikiText-2) para un fichero de 24,168 GB. El modelo soporta modo de razonamiento (thinking) activable o desactivable mediante el parametro `enable_thinking` de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con `--jinja`.
- Entrada de imagenes (image-text-to-text) mediante los proyectores mmproj en F16 o Q8_0.
- Modo de razonamiento (thinking) activable; puede desactivarse para respuestas directas sin pase de razonamiento.
- Razonamiento y resolucion de problemas en varios pasos, segun el modo thinking.
- Capacidades multilingues limitadas a ingles y coreano segun la model card.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU, con servidor compatible (`llama-server`) y endpoints compatibles.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (16,564 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, permitiendo desplegar un chatbot privado sin dependencia de API externa.
- Analisis de documentos con imagenes: usando el proyector mmproj-F16 (0,928 GB) junto con el fichero de lenguaje, el modelo puede responder preguntas sobre capturas, diagramas o documentos escaneados en un flujo image-text-to-text.
- Atencion al cliente en ingles o coreano: la ventana de contexto de hasta 256K en GPUs de datacenter permite mantener historiales de conversacion extensos y recuperar informacion de turnos anteriores.
- Procesamiento por lotes en CPU: la variante Q2_K (9,949 GB) hace viable la inferencia en servidores sin GPU, con la precision reducida que refleja su KL de 0,083321 y su acuerdo top-1 del 87,824%.
- Generacion asistida de contenido con razonamiento: activando el modo thinking se obtienen cadenas de razonamiento para tareas de analisis; desactivandolo se prioriza la latencia en respuestas simples.
- Despliegue en hardware unificado (Mac Studio M5 Max/Ultra, DGX Spark): con 128 GB o mas de memoria unificada se puede ejecutar Q8_0 (29,047 GB) con contexto de 256K, adecuado para equipos de investigacion sin acceso a clusters.
- Servicio interno con llama-server: el binario expone una API HTTP compatible con endpoints, lo que facilita integrar el modelo en herramientas internas de prototipado.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente a BF16 sobre WikiText-2, conjunto de chat y conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 98,672% | 0,002304 | 99,059% | 0,001067 | 98,794% |
| Q6_K | 24,168 GB | 0,001277 | 98,446% | 0,002421 | 98,431% | 0,002040 | 98,431% |
| Q5_K_M | 19,869 GB | 0,003144 | 97,559% | 0,006818 | 97,569% | 0,006067 | 97,255% |
| Q4_K_M | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| Q4_K_S | 15,342 GB | 0,011513 | 95,225% | 0,017392 | 95,912% | 0,027577 | 94,667% |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 94,157% | 0,032862 | 94,598% | 0,032699 | 93,775% |
| Q3_K_M | 13,142 GB | 0,024496 | 93,088% | 0,035113 | 94,569% | 0,061258 | 92,108% |
| IQ3_M | 12,595 GB | 0,027598 | 92,863% | 0,039330 | 94,078% | 0,066934 | 91,686% |
| IQ3_S | 12,041 GB | 0,034623 | 92,000% | 0,049603 | 93,931% | 0,080145 | 90,618% |
| Q2_K | 9,949 GB | 0,083321 | 87,824% | 0,106677 | 89,608% | 0,182746 | 85,578% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 9,949 GB (Q2_K) hasta 29,047 GB (Q8_0) solo para los pesos; el proyector de vision anade 0,629 GB (Q8_0) o 0,928 GB (F16), y el contexto consume memoria adicional.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB) con Q4_K_M y contexto 32K; RTX 5090 (32 GB) con Q6_K y 32K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 y hasta 256K.
- Cabe en GPU de consumo: si, con Q4_K_M o inferiores en tarjetas de 24 GB; Q6_K en 32 GB; Q8_0 requiere 48 GB o mas.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`; soporte CUDA (`-DGGML_CUDA=ON`), Metal y CPU. Otros runners compatibles con GGUF no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se situa en la categoria de transformers densos multimodales de aproximadamente 27 mil millones de parametros con licencia Apache 2.0 y distribucion en GGUF, pero no se dispone de parametros, contexto, rendimiento ni disponibilidad de modelos alternativos concretos para contrastar.

## Limitaciones y advertencias

- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado y podria ser deficiente.
- La model card no detalla sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar riesgos de sesgo de forma informada.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Las cuantizaciones bajas degradan la precision de forma notable: Q2_K presenta un acuerdo top-1 del 85,578% en held-out y un KL de 0,182746, lo que desaconseja su uso en produccion con requisitos de calidad.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- El repositorio depende de un commit concreto de llama.cpp; versiones anteriores pueden no cargar correctamente los ficheros.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El modelo base es de fecha 2026 y sus detalles de entrenamiento no estan disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
