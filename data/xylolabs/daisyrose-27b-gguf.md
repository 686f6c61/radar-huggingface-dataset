# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal RadixArk/DaisyRose-27B, un fine-tune de Qwen3.8-27B con pipeline image-text-to-text. La publica Xylolabs, que ha convertido los pesos originales a GGUF y ha generado un conjunto de cuantizaciones de 2 a 8 bits, junto con el proyector de vision (mmproj) necesario para la entrada de imagen. El repositorio acumula 17.693 descargas y ocupa 184,9 GB en total.

El modelo resuelve el problema de ejecutar un modelo multimodal de 27.320.697.856 parametros en hardware de consumo o en servidores sin GPU de gran memoria, mediante llama.cpp sobre CUDA, Metal o CPU. Es relevante porque ofrece cuantizaciones con metricas de fidelidad publicadas frente al BF16 original (divergencia KL y top-1 sobre WikiText-2, chat y conjunto held-out), lo que permite elegir el compromiso tamano/precision con datos en lugar de a ciegas.

La ficha cubre la variante GGUF; los detalles de arquitectura y entrenamiento del modelo base no estan documentados en la informacion disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base descrito como fine-tune de Qwen3.8-27B; multimodal image-text-to-text) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128K segun la tabla de hardware del autor (32K en configuraciones de 24 GB y 32 GB; 128K con Q8_0 en 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, Q2_K; proyector mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar imatrix y mmproj |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base RadixArk/DaisyRose-27B mas alla de que es un fine-tune de Qwen3.8-27B y de que el pipeline es image-text-to-text, lo que implica un codificador de vision acoplado a un modelo de lenguaje. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: Xylolabs convirtio los pesos a GGUF y genero las cuantizaciones, incluyendo un fichero imatrix (`DaisyRose-27B.imatrix.gguf`, 0,023 GB) empleado para las cuantizaciones de tipo IQ. El proyector de vision se distribuye por separado en dos variantes: `mmproj-DaisyRose-27B-F16.gguf` y `mmproj-DaisyRose-27B-Q8_0.gguf` (0,629 GB). El modelo tiene modo de razonamiento activado por defecto y puede desactivarse mediante `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con `--jinja`.
- Entrada de imagen: el proyector mmproj habilita el pipeline image-text-to-text (descripcion de imagenes, preguntas sobre imagenes).
- Modo de razonamiento (etiquetas think) activado por defecto, desactivable por parametro.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del modelo.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU, con soporte de offload de capas (`-ngl`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No hay informacion disponible sobre tool calling, function calling, uso como agente o capacidades de audio.

## Casos de uso

- Descripcion y analisis de imagenes en local: usando `llama-mtmd-cli` o `llama-server` con el mmproj, se puede pasar una imagen y obtener una descripcion o responder preguntas sobre ella sin salir del equipo, lo que encaja en flujos de trabajo con datos sensibles.
- Asistente conversacional en coreano e ingles: el modelo esta etiquetado para en y ko, por lo que sirve para atencion al cliente o soporte bilingue en esos dos idiomas, con contexto de hasta 32K o 128K segun la cuantizacion.
- Despliegue en estacion de trabajo con GPU de 24 GB: la variante Q4_K_M (16,6 GB) cabe en una GPU consumer de gama alta y permite servir un modelo multimodal de 27B con 32K de contexto, util para prototipado y evaluacion interna.
- Procesamiento por lotes en CPU: al ser GGUF con llama.cpp, se puede ejecutar en servidores sin GPU para tareas de clasificacion o resumen de imagenes y texto donde la latencia no es critica.
- Razonamiento con modo think para tareas de analisis: el modo de razonamiento activado por defecto permite obtener cadenas de razonamiento en problemas complejos, y desactivarlo reduce latencia cuando solo se necesita una respuesta directa.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas por el autor permiten seleccionar la cuantizacion adecuada para un presupuesto de memoria concreto antes de desplegar en produccion.
- Servidor compatible con API de chat: `llama-server` expone una API HTTP con plantilla jinja, integrable en aplicaciones existentes que consuman endpoints de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de las cuantizaciones frente al BF16 original:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,000878 | 98,64% | 0,001366 | 99,22% | 0,001049 | 98,92% |
| Q6_K | 22,43 GB | 0,002062 | 97,82% | 0,003335 | 98,27% | 0,003036 | 98,04% |
| Q5_K_M | 19,64 GB | 0,004663 | 96,89% | 0,008671 | 97,86% | 0,007632 | 96,83% |
| Q4_K_M | 16,65 GB | 0,010676 | 95,28% | 0,017040 | 97,04% | 0,020638 | 95,44% |
| IQ4_XS | 15,54 GB | 0,017650 | 94,11% | 0,022368 | 95,91% | 0,030512 | 94,15% |
| IQ3_M | 12,97 GB | 0,038040 | 91,00% | 0,049326 | 93,80% | 0,064674 | 91,31% |
| Q2_K | 9,92 GB | 0,108982 | 85,57% | 0,140202 | 88,38% | 0,195700 | 84,64% |

El autor advierte que, en Q5_K_M, Q4_K_M e IQ3_M, el texto de calibracion comparte formulaciones con el texto de prueba de chat (aproximadamente el 1% de sus ventanas de 48 caracteres), por lo que su KL de chat resulta artificialmente baja; para esas variantes recomienda comparar sobre WikiText-2 y held-out.

## Requisitos de hardware

- VRAM estimada: 9,92 GB (Q2_K) hasta 29,05 GB (Q8_0) solo para los pesos, mas el proyector mmproj (0,629 GB en Q8_0) y la cache KV para el contexto.
- Configuraciones recomendadas por el autor: 24 GB con Q4_K_M (16,6 GB) y 32K de contexto; 32 GB con Q6_K (22,4 GB) y 32K; 48 GB con Q8_0 (29,0 GB) y 128K.
- GPU: cabe en GPU consumer de 24 GB con Q4_K_M; para Q6_K y Q8_0 se necesitan 32 GB o 48 GB, lo que apunta a GPUs de clase profesional (A6000, A100 40/80 GB, H100) o configuraciones multi-GPU.
- Despliegue: llama.cpp release b12531 o posterior, con `llama-server` (API HTTP) o `llama-mtmd-cli` (CLI multimodal), sobre CUDA, Metal o CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones frente a otros modelos, por lo que no es posible una comparativa de calidad. A nivel de ficha tecnica, la alternativa natural es el propio modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/DaisyRose-27B-GGUF | 27.320.697.856 | hasta 128K (segun cuantizacion) | GGUF | apache-2.0 | Hugging Face |
| RadixArk/DaisyRose-27B (base) | 27.320.697.856 | no disponible | no disponible | no disponible | Hugging Face |

Otras alternativas de la misma categoria (modelos multimodales de ~27B en GGUF) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo ingles y coreano estan declarados; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual; al ser un modelo con modo de razonamiento por defecto, las respuestas pueden incluir cadenas de razonamiento extensas.
- Cuantizaciones agresivas: Q2_K pierde mas de 13 puntos de top-1 frente a Q8_0 en WikiText-2 (85,57% frente a 98,64%), por lo que no es recomendable para tareas sensibles a la precision.
- Sesgo de calibracion: las metricas de chat de Q5_K_M, Q4_K_M e IQ3_M estan sesgadas por solapamiento entre calibracion y prueba, segun el propio autor.
- Licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base RadixArk/DaisyRose-27B no se detalla en la informacion disponible y conviene verificarla antes de produccion.
- Dependencia de version: requiere llama.cpp b12531 o posterior; versiones anteriores pueden no soportar el modelo o el proyector.
- Contexto: el contexto maximo de 128K solo se indica para Q8_0 en 48 GB; en configuraciones de 24 GB y 32 GB el autor indica 32K.
- No hay informacion sobre tool calling ni capacidades de agente, lo que limita su uso en pipelines automatizados que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
