# richard-berry/Matilda-Quokka-1-40B-GGUF

## Resumen

Matilda-Quokka-1-40B-GGUF es una distribucion cuantizada en formato GGUF de Maincode/Matilda-Quokka-1-40B, un modelo de lenguaje de 39,1B parametros publicado bajo licencia Apache 2.0. La cuantizacion la mantiene richard-berry y esta orientada a ejecutar el modelo completo en una unica GPU de 24 GB con una ventana de contexto de 32.768 tokens.

El artefacto recomendado, IQ4_XS-Quokka, se genero con una matriz de importancia especifica para codigo, tool calling y prosa, y usa la arquitectura personalizada "quokka" (con proyecciones de estado recurrente tipo SSM). Incluye solo la torre de texto; la torre de vision de 0,46B del modelo original no esta incluida.

Su relevancia practica esta en que permite correr en hardware de consumo (por ejemplo una RX 7900 XTX) un modelo de 39B con capacidad de agente, tool calling y contexto de 32.768 tokens, con un rendimiento medido del 60,9% en los 87 tareas ejecutables de Terminal-Bench 2.1 a 1 intento por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | quokka (transformer con proyecciones de estado recurrente tipo SSM), texto unicamente |
| Parametros totales | 39.098.816.256 (39,1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en IQ4_XS-Quokka (24 GB VRAM, KV q4_0); 65.536 tokens en IQ3_XS (KV q8_0) |
| Tipos de cuantizacion | IQ4_XS (4,62 BPW, recomendada), IQ3_XS; tensores de salida y embeddings en Q6_K, `ssm_beta_alpha` en Q8_0, capa Relay en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Archivos del repositorio:

| Archivo | Notas | Tamano |
|---|---|---|
| `Matilda-Quokka-1-40B-IQ4_XS-Quokka.gguf` | Recomendado, 4,62 BPW, 32k contexto en 24 GB | 21,05 GiB |
| `Matilda-Quokka-1-40B-IQ3_XS.gguf` | Base IQ3_XS, 64k contexto en 24 GB | 16,35 GiB |
| `imatrix-code.gguf` | Matriz de importancia (120 chunks, 601 matrices) | 33,42 MiB |
| `imatrix.dat` | Matriz general (`calibration_datav3.txt`, 100 chunks) | 16,61 MiB |

Tamano total del repo: 40,2 GB.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura "quokka", identificada por el autor como arquitectura personalizada compatible con llama.cpp mediante un parche propio (`0001-quokka-architecture.patch`). Los tensores incluyen `ssm_beta_alpha`, lo que indica proyecciones de estado recurrente del tipo SSM, ademas de capas FFN estandar (`ffn_down`, `ffn_gate`) y una capa Relay. El modelo original de Maincode incluye una torre de imagen de 0,46B que no forma parte de estos GGUF.

No consta informacion sobre los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO). Si se documenta el proceso de cuantizacion: conversion desde BF16 safetensors (78,3 GB, 1.133 tensores de texto) con llama.cpp en el commit `aa16847d7c49c1094d076dc8e1cdd2413b485a98` y el parche de quokka; calculo de una matriz de importancia sobre un corpus de 320 KB intercalando C++, Python, diffs, ejemplos de tool call en XML, etiquetas think, logs de CLI y prosa (perplejidad de referencia BF16 de 4,2196 +/- 0,06383); y cuantizacion final en 7 minutos 10 segundos con `llama-quantize`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`) y prosa.
- Generacion y comprension de codigo (C++, Python) y aplicaciones de parcheo (diffs).
- Tool calling / function calling, con ejemplos de entrenamiento de la imatrix en XML.
- Razonamiento en modo "thinking" mediante etiquetas think.
- Uso como agente multi-paso: el benchmark Terminal-Bench 2.1 se ejecuto con un runner de agente que elimina bloques think antiguos y compacta el contexto.
- Ventana de contexto de 32.768 tokens con KV cache cuantizada q4_0 en un unico GPU de 24 GB.
- No incluye vision: la torre de imagen del modelo base no esta en estos archivos.
- Idiomas: no disponible.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo ha sido evaluado especificamente en Terminal-Bench 2.1 con un runner de agente, por lo que es adecuado para flujos de comandos, edicion de ficheros y depuracion en entornos Linux.
- Asistencia de programacion en local: soporta tool calling y contexto de 32k tokens, suficiente para ficheros completos y diffs; puede integrarse con el servidor `llama-server` usando plantillas Jinja.
- Pipelines de CI/CD con agentes de codigo: el modelo puede ejecutar tareas de revision y correccion de diffs en un runner con GPU de 24 GB, manteniendo el codigo dentro de la infraestructura propia.
- Experimentacion e investigacion en arquitecturas SSM/hibridas: la cuantizacion IQ4_XS con capa Relay en F32 y `ssm_beta_alpha` en Q8_0 permite estudiar el comportamiento de estos mecanismos a 4 bits sin GPU de centro de datos.
- Despliegue privado de un asistente conversacional de 39B: una unica GPU de consumo (p. ej. RX 7900 XTX con 24 GB) sirve un endpoint compatible con OpenAI sin depender de la nube.
- Generacion de documentacion y prosa tecnica: la imatrix incluye prosa y logs de CLI, lo que ayuda a mantener calidad en texto no codigo.
- Evaluacion comparativa de cuantizaciones: los archivos IQ4_XS e IQ3_XS, junto con las matrices de importancia, permiten reproducir y auditar el proceso de cuantizacion en local.

## Benchmarks y rendimiento

Terminal-Bench 2.1 (87 tareas ejecutables, 1 intento por tarea, RX 7900 XTX de 24 GB, Vulkan, llama-server, seed 42):

| Modelo | Ejecutables (87) | Total (89) | Intentos/tarea | Contexto | Hardware |
|---|---|---|---|---|---|
| Maincode BF16 (referencia) | no reportado | 71,2% | 3 | 262.144 | GPU de centro de datos |
| IQ4_XS-Quokka (este repo) | 53/87 (60,9%) | 53/89 (59,6%) | 1 | 32.768 | 1x RX 7900 XTX (24 GB) |

Rendimiento de servicio medido en 86,1 horas (8,21M tokens de salida):

| Metrica | Valor |
|---|---|
| Decode medio | 29,68 tokens/s |
| Decode minimo | 28,10 tokens/s |
| Prefill sin cache | 514,87 tokens/s |
| Tasa de acierto de KV cache | 83,94% |
| Turnos completados | 3.258 |
| Overflows de contexto | 1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- IQ4_XS-Quokka: 21,05 GiB de pesos; en una RX 7900 XTX (23.739 MiB libres) con contexto de 32.768 y KV q4_0 consume 21,34 GiB de VRAM, con 1.887 MiB de margen y 1.098 MiB de embeddings mapeados en host, sin spills de VRAM.
- IQ3_XS: 16,35 GiB de pesos; cabe en 24 GB con contexto de 64.000 y KV q8_0.
- GPU recomendadas: cualquier GPU con 24 GB o mas (RX 7900 XTX, RTX 4090, RTX 3090); GPU de centro de datos (A100, H100) para contexto mayor o BF16.
- No cabe en GPU de consumo de 8, 12 o 16 GB en la cuantizacion recomendada; IQ3_XS tampoco esta pensada para menos de 24 GB segun los datos del autor.
- Despliegue: unicamente `llama.cpp` compilado con el parche `0001-quokka-architecture.patch` de Maincode (backend Vulkan probado). `llama.cpp` estandar, Ollama y LM Studio rechazan el modelo con el error `unknown model architecture: 'quokka'`.
- Comando de referencia: `llama-server -m Matilda-Quokka-1-40B-IQ4_XS-Quokka.gguf -ngl 99 -c 32768 -ctk q4_0 -ctv q4_0 --jinja --flash-attn on --parallel 1 --temp 0.75 --top-p 0.95 --top-k 20 --min-p 0.05`, con `--device Vulkan0` en sistemas con GPU integrada.
- Throughput medido: 29,68 tokens/s de decode en promedio y 514,87 tokens/s de prefill sin cache en una RX 7900 XTX con `--parallel 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia | Compatibilidad con llama.cpp | Rendimiento Terminal-Bench 2.1 |
|---|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-IQ4_XS-Quokka | 39,1B | 32.768 (24 GB) | IQ4_XS 4,62 BPW | Apache 2.0 | Requiere parche quokka | 60,9% (87 tareas, 1 intento) |
| Matilda-Quokka-1-40B BF16 (Maincode) | 39,1B + 0,46B vision | 262.144 | no | Apache 2.0 | Requiere parche quokka | 71,2% (89 tareas, 3 intentos) |
| IQ3_XS (mismo repo) | 39,1B | 65.536 (24 GB) | IQ3_XS | Apache 2.0 | Requiere parche quokka | no reportado |

Otros modelos comparables de la misma categoria o tamano: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No funciona con llama.cpp upstream, Ollama ni LM Studio; sin el parche de Maincode el modelo no carga.
- No incluye capacidades de vision, aunque el modelo base tenga torre de imagen.
- La cuantizacion a 4 bits y el recorte de contexto (de 262.144 a 32.768 tokens) reducen el rendimiento frente a la referencia BF16: 60,9% frente a 71,2% en Terminal-Bench 2.1, aunque con un intento por tarea en lugar de tres.
- Los parametros de muestreo recomendados difieren del BF16: Maincode sugiere temperature 1.0, top_p 0.95, top_k 20; en ejecuciones agenticas a 4 bits se recomienda temp 0.75 y min_p 0.05 para evitar bucles de repeticion.
- Riesgo de alucinacion: no hay datos especificos publicados; como en cualquier modelo de esta escala, se recomienda validar salidas en produccion.
- Sesgos e idiomas: no disponible; el repositorio no declara idiomas soportados.
- La matriz de importancia esta calibrada con un corpus pequeno (320 KB) orientado a codigo, tool calling y prosa; otros dominios pueden degradarse mas.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base no esta detallada mas alla de apache-2.0 en la model card.
- En el benchmark, dos tareas QEMU no ejecutables en Docker Desktop se contaron como fallos; de los 34 fallos totales, 16 se atribuyen a topes de tiempo o fallos del runner y ninguno principalmente a la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/richard-berry/Matilda-Quokka-1-40B-GGUF
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- GGUF oficial con el parche de quokka: https://huggingface.co/Maincode/Matilda-Quokka-1-40B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp (commit de construccion: `aa16847d7c49c1094d076dc8e1cdd2413b485a98`)
