# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la version cuantizada en formato GGUF de RadixArk/DaisyRose-27B, un fine-tune de Qwen3.8-27B con capacidad de entrada de imagen y texto (pipeline image-text-to-text). La publica Xylolabs, que ha convertido los pesos originales a GGUF y ha generado un conjunto de cuantizaciones para su uso con llama.cpp en CUDA, Metal o CPU, incluyendo el proyector de vision (mmproj) necesario para el procesamiento de imagenes.

El modelo cuenta con 27.320.697.856 parametros y un contexto de 32K a 128K tokens segun la cuantizacion y la memoria disponible. La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de 27B en hardware de consumo (GPUs de 24 GB con Q4_K_M) mediante llama.cpp, con cuantizaciones calibradas con imatrix y medidas de fidelidad (KL y top-1) frente a BF16 publicadas por el autor.

La licencia es Apache 2.0 y los idiomas declarados son ingles y coreano. El modelo activa por defecto un modo de razonamiento (etiquetas think) que puede desactivarse mediante parametros del template de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.8-27B); multimodal imagen-texto con proyector de vision |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K a 128K tokens segun cuantizacion y VRAM (32K con Q4_K_M/Q6_K; 128K con Q8_0 en 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; calibradas con imatrix |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar mmproj para vision e imatrix |

## Arquitectura y entrenamiento

El modelo base es RadixArk/DaisyRose-27B, descrito en la model card como un fine-tune de Qwen3.8-27B. La arquitectura es de tipo transformer con capacidad multimodal: el pipeline es image-text-to-text y el despliegue requiere un proyector de vision separado (mmproj-DaisyRose-27B-Q8_0.gguf, 0.629 GB) que se carga junto al modelo principal mediante llama-server o llama-mtmd-cli.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune original. La contribucion tecnica de esta publicacion es la conversion a GGUF y la cuantizacion: Xylolabs ha generado cuantizaciones calibradas con un fichero imatrix (DaisyRose-27B.imatrix.gguf, 0.023 GB) y ha medido la fidelidad de cada una frente a BF16 mediante KL divergence y top-1 en WikiText-2, chat y un conjunto held-out. En el changelog se indica que Q2_K y Q6_K se reconstruyeron con block OBS/GPTQ el 2026-12-06.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Procesamiento de imagenes: entrada de imagen junto con texto mediante el proyector mmproj (image-text-to-text).
- Modo de razonamiento activado por defecto (etiquetas think), desactivable con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Soporte de plantilla Jinja (`--jinja`) para chat templates.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de imagenes en local: usando llama-mtmd-cli o llama-server con el mmproj, el modelo puede describir, clasificar o extraer informacion de fotografias sin enviar datos a la nube, gracias a su naturaleza image-text-to-text.
- Asistente conversacional en estacion de trabajo: con la cuantizacion Q4_K_M (16,6 GB) cabe en una GPU de 24 GB y permite conversaciones multi-turno con 32K tokens de contexto, adecuado para asistencia de escritorio con privacidad de datos.
- Procesamiento de documentos con imagenes y texto: el contexto de hasta 128K tokens con Q8_0 en 48 GB permite tratar documentos largos que combinen texto e imagenes en una sola pasada.
- Razonamiento asistido con modo think: para tareas que requieren cadena de razonamiento (analisis, resolucion de problemas), el modo de pensamiento por defecto mejora la calidad de respuesta; para respuestas rapidas se desactiva con el parametro de template.
- Despliegue en servidores sin GPU: las cuantizaciones Q3 y Q2 (entre 9,9 y 13,3 GB) permiten ejecucion en CPU con llama.cpp, util para entornos con memoria limitada aunque con perdida de fidelidad medible (top-1 de 85,57% en Q2_K).
- Integracion en pipelines de inferencia locales: la compatibilidad con llama.cpp en CUDA, Metal y CPU y el tag endpoints_compatible facilitan su uso como backend en aplicaciones propias sin dependencia de APIs externas.
- Atencion en coreano e ingles: para productos dirigidos a esos dos mercados, el modelo cubre ambos idiomas declarados sin necesidad de modelos separados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL divergence y top-1 frente a BF16) en tres conjuntos: WikiText-2, chat y held-out.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,000878 | 98,64% | 0,001366 | 99,22% | 0,001049 | 98,92% |
| Q6_K | 22,43 GB | 0,002062 | 97,82% | 0,003335 | 98,27% | 0,003036 | 98,04% |
| Q5_K_M | 19,64 GB | 0,004663 | 96,89% | 0,008671 | 97,86% | 0,007632 | 96,83% |
| Q4_K_M | 16,65 GB | 0,010676 | 95,28% | 0,017040 | 97,04% | 0,020638 | 95,44% |
| IQ4_NL | 15,80 GB | 0,019442 | 93,84% | 0,024809 | 95,60% | 0,033561 | 94,07% |
| Q4_K_S | 15,59 GB | 0,019707 | 93,70% | 0,026665 | 95,72% | 0,034555 | 93,73% |
| IQ4_XS | 15,54 GB | 0,017650 | 94,11% | 0,022368 | 95,91% | 0,030512 | 94,15% |
| Q3_K_M | 13,30 GB | 0,060269 | 89,33% | 0,061987 | 92,56% | 0,101615 | 88,75% |
| IQ3_M | 12,97 GB | 0,038040 | 91,00% | 0,049326 | 93,80% | 0,064674 | 91,31% |
| IQ3_S | 12,42 GB | 0,070078 | 88,53% | 0,067120 | 92,45% | 0,116214 | 88,46% |
| Q2_K | 9,92 GB | 0,108982 | 85,57% | 0,140202 | 88,38% | 0,195700 | 84,64% |

Nota del autor: en Q5_K_M, Q4_K_M, IQ4_XS e IQ3_M el texto de calibracion comparte fraseo con el texto de test de chat (aproximadamente el 1% de sus ventanas de 48 caracteres), por lo que su KL de chat resulta artificialmente bajo; deben compararse en WikiText-2 y held-out.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para Q4_K_M (16,6 GB) con contexto de 32K; 32 GB para Q6_K (22,4 GB) con 32K; 48 GB para Q8_0 (29,0 GB) con 128K.
- GPU recomendadas: el autor no lista modelos concretos; por memoria, Q4_K_M cabe en GPUs de 24 GB (p. ej. RTX 4090), Q6_K en 32 GB y Q8_0 en 48 GB. El despliegue es compatible con CUDA, Metal y CPU.
- Cabe en consumer GPU: si, con Q4_K_M en una GPU de 24 GB; cuantizaciones Q3 y Q2 (9,9 a 13,3 GB) permiten GPUs de 12-16 GB o ejecucion en CPU.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli) con release b12531 o posterior; requiere `--mmproj` para vision y `--jinja` para chat template. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.
- Sidecars necesarios: `DaisyRose-27B.imatrix.gguf` (0,023 GB) y `mmproj-DaisyRose-27B-Q8_0.gguf` (0,629 GB).

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos de la misma categoria en la informacion proporcionada. La model card menciona un fichero BENCHMARKS.md con "rivals", pero su contenido no esta incluido en la informacion disponible. Como referencia estructural, el modelo base declarado es Qwen3.8-27B (fine-tune RadixArk/DaisyRose-27B), del que esta publicacion es la version GGUF cuantizada.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- El modo de razonamiento esta activado por defecto, lo que aumenta la latencia y el consumo de tokens si no se desactiva explicitamente.
- Las cuantizaciones por debajo de Q4 muestran perdidas notables de fidelidad: Q3_K_M baja a 89,33% de top-1 en WikiText-2 y Q2_K a 85,57%, con KL de hasta 0,1957 en held-out.
- Las metricas de chat KL de Q5_K_M, Q4_K_M, IQ4_XS e IQ3_M estan sesgadas a la baja por solapamiento entre texto de calibracion y test, segun advierte el propio autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un fine-tune de Qwen3.8-27B; conviene verificar las condiciones del modelo base original antes de produccion.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en integraciones que lo requieran.
- Riesgo de alucinacion: no se publican evaluaciones de fiabilidad ni tasas de alucinacion en la informacion disponible.
- El repo ocupa 278,7 GB en total por incluir todas las cuantizaciones; descargar solo el fichero y sidecars necesarios.
- Requiere llama.cpp release b12531 o posterior; versiones anteriores pueden no soportar el modelo o el proyector de vision.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/daisyrose-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
