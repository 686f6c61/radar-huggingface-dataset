# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la distribución en formato GGUF del modelo RadixArk/DaisyRose-27B, un fine-tune multimodal (image-text-to-text) construido sobre Qwen3.8-27B. El repositorio lo publica Xylolabs, que se encarga de la conversión de los pesos originales a GGUF y de generar las cuantizaciones optimizadas para llama.cpp, incluyendo el proyector de visión necesario para la entrada de imágenes. El modelo resuelve el problema de desplegar un modelo multimodal de 27.000 millones de parámetros en hardware de consumo o en servidores modestos mediante cuantización agresiva con pérdida de precisión controlada y medida.

La relevancia de esta ficha está en que el autor publica una tabla de fidelidad respecto a BF16 (divergencia KL y precisión top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out), lo que permite elegir el fichero de cuantización con datos objetivos en lugar de heurísticas. Además, incluye una tabla de recomendación de fichero por hardware que cubre desde una RTX 4090 de 24 GB hasta aceleradores B300 de 288 GB.

El modelo base es un fine-tune de Qwen3.8-27B, con soporte declarado de inglés y coreano, licencia Apache 2.0 y modo de razonamiento activado por defecto (thinking mode), desactivable mediante `enable_thinking:false` en los kwargs de la plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura del backbone no detallada en la información disponible, derivada de Qwen3.8-27B |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K según la tabla de hardware del autor; 32K en configuraciones de 24 GB; 128K con 48 GB |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, Q2_K; además imatrix y proyectores de visión F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más ficheros mmproj para el proyector de visión |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base más allá de su carácter multimodal: el pipeline es image-text-to-text y se distribuye un proyector de visión separado (`mmproj-DaisyRose-27B-F16.gguf` de 0,928 GB y `mmproj-DaisyRose-27B-Q8_0.gguf` de 0,629 GB), lo que confirma un diseño con torre visual y proyector hacia el espacio de embeddings del modelo de lenguaje. El backbone procede de Qwen3.8-27B, del que no se detallan en esta información ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF/DPO en el fine-tune de RadixArk.

La innovación técnica destacable de esta distribución no está en el modelo sino en el proceso de cuantización: Xylolabs publica un fichero imatrix (`DaisyRose-27B.imatrix.gguf`) usado para la cuantización con importancia, y el fichero Q4_K_M sigue el layout por tensor de Unsloth UD-Q4_K_M para Qwen3.8-27B. El modelo base incorpora modo de razonamiento (thinking) por defecto, que puede desactivarse en tiempo de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con `--jinja` en llama.cpp.
- Comprensión de imágenes (image-text-to-text): descripción, respuesta a preguntas sobre la imagen y conversación sobre contenido visual.
- Modo de razonamiento (thinking) activado por defecto; desactivable con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del modelo.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo thinking es compatible con ese uso.
- Inferencia en CPU, CUDA y Metal mediante llama.cpp (requiere build b12531 o posterior).

## Casos de uso

- Descripción y análisis de imágenes en local: con `llama-mtmd-cli` y el fichero `mmproj` se puede pasar una imagen y obtener una descripción o responder preguntas sobre ella sin enviar datos a la nube, lo que encaja en flujos con requisitos de privacidad.
- Asistente conversacional de contexto largo: con Q8_0 en una H100 o en un Mac Studio de memoria unificada se alcanzan 256K de contexto, adecuado para resumir o consultar documentación extensa en una sola sesión.
- Despliegue en estación de trabajo con GPU de consumo: el fichero Q4_K_M (16,6 GB) con contexto de 32K cabe en una RTX 4090 o RTX 3090 de 24 GB, lo que permite prototipar aplicaciones multimodales sin infraestructura de servidor.
- Servicio de inferencia con `llama-server`: la build de llama.cpp expone una API compatible con endpoints, lo que facilita integrar el modelo en aplicaciones existentes que ya consumen APIs de chat.
- Procesamiento de documentación con imágenes en coreano e inglés: el soporte declarado de ambos idiomas permite tareas de extracción y resumen sobre material bilingüe.
- Evaluación comparativa de cuantizaciones: las tablas de KL y top-1 publicadas permiten seleccionar el compromiso tamaño/precisión para un pipeline concreto, por ejemplo IQ4_XS (15,5 GB) cuando la VRAM es el límite duro.
- Razonamiento con modo thinking en tareas de análisis: activado por defecto, útil para problemas que requieren pasos intermedios; desactivable cuando se prioriza latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a BF16, que se reproducen a continuación:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,000878 | 98,64% | 0,001366 | 99,22% | 0,001049 | 98,92% |
| Q6_K | 22,43 GB | 0,002243 | 97,81% | 0,004688 | 98,50% | 0,003307 | 98,05% |
| Q5_K_M | 19,64 GB | 0,004663 | 96,89% | 0,008671 | 97,86% | 0,007632 | 96,83% |
| Q4_K_M | 16,65 GB | 0,010676 | 95,28% | 0,017040 | 97,04% | 0,020638 | 95,44% |
| IQ4_XS | 15,54 GB | 0,017650 | 94,11% | 0,022368 | 95,91% | 0,030512 | 94,15% |
| IQ3_M | 12,97 GB | 0,038040 | 91,00% | 0,049326 | 93,80% | 0,064674 | 91,31% |
| Q2_K | 11,22 GB | 0,145947 | 83,52% | 0,118504 | 89,14% | 0,215827 | 83,48% |

El autor incluye además comparaciones con las cuantizaciones de RadixArk: su Q8_0 obtiene mejor KL en chat (0,001366 frente a 0,002264) y mejor top-1 en held-out (98,92% frente a 98,70%); su Q4_K_M queda ligeramente por encima en KL de WikiText-2 respecto a RadixArk Q4_K_M (0,010676 frente a 0,010575) pero con mejor top-1 en chat (97,04% frente a 96,79%).

## Requisitos de hardware

- VRAM estimada para inferencia: desde 11,2 GB (Q2_K) hasta 29,0 GB (Q8_0), más 0,6-0,9 GB adicionales para el proyector de visión.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y contexto de 32K; RTX 5090 (32 GB) con Q6_K y contexto de 32K.
- GPU profesional: RTX 6000 Ada o dos GPU de 24 GB (48 GB) con Q8_0 y contexto de 128K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 y contexto de 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) con Q8_0 y contexto de 256K.
- Opciones de despliegue: llama.cpp (build b12531 o posterior) con `llama-server` y `llama-mtmd-cli`, compilado con `-DGGML_CUDA=ON` para NVIDIA; soporte de Metal y CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-GGUF (Xylolabs) | 27,3B | hasta 256K según hardware | Apache 2.0 | GGUF | Multimodal; cuantizaciones con imatrix y tabla de fidelidad KL/top-1 |
| RadixArk/DaisyRose-27B (original) | 27,3B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta conversión; el autor compara sus cuantizaciones con las de este repo |
| Qwen3.8-27B | 27B (según denominación) | no disponible | no disponible | safetensors, GGUF | Backbone del que parte el fine-tune; el layout Q4_K_M de Unsloth UD-Q4_K_M se usa como referencia |

No se dispone de datos de benchmarks comparativos de rendimiento en tareas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo generativo, debe validarse la salida en producción.
- Cuantizaciones agresivas: Q2_K presenta una degradación notable (KL de 0,145947 en WikiText-2 y top-1 del 83,52%), por lo que no es recomendable para tareas sensibles a la precisión.
- Modo thinking por defecto: incrementa la latencia y el consumo de tokens; hay que desactivarlo explícitamente si no se necesita razonamiento.
- Tool calling y comportamiento agéntico: no confirmados en la documentación; conviene validarlos antes de diseñar pipelines que dependan de ellos.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y de los datos de entrenamiento del fine-tune no se detallan en esta información.
- Requiere llama.cpp build b12531 o posterior; versiones anteriores pueden no cargar correctamente el modelo o el proyector de visión.
- El repositorio ocupa 129,1 GB en total; conviene descargar solo los ficheros necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Licencia: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Referencia de layout Q4_K_M (Unsloth Qwen3.8-27B GGUF): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Gráfica de KL por tamaño: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/resolve/main/accuracy-kl-by-size-dark.png
- Gráfica de top-1 por tamaño: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/resolve/main/accuracy-top1-by-size-dark.png
