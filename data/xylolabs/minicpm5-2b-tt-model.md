# Xylolabs/MiniCPM5-2B-tt-model

## Resumen

MiniCPM5-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje openbmb/MiniCPM5-2B (2.000 millones de parametros, licencia Apache 2.0) sobre un acelerador Tenstorrent Blackhole P150. No es un modelo nuevo entrenado desde cero: es un bundle de scripts, manifiesto y pesos adaptados a la pila de software de Tenstorrent (`ttnn==0.83.0`) que expone un servidor HTTP compatible con la API de OpenAI.

El interes practico esta en que ofrece una via reproducible para correr un LLM de 2B en hardware no-GPU con cuantizacion bfp8 (3,19 GB de pesos), usando el gestor `tt-model` de Tenstorrent y los repositorios tensix-runner y tensix-kernels de Xylolabs. Para desarrolladores que trabajan con aceleradores Tenstorrent o que quieren evaluar alternativas a CUDA para inferencia de pequeno tamano, este bundle documenta el procedimiento completo, el rendimiento medido y las herramientas de integracion (tool calling, chequeo de salud).

Dado que el repositorio del modelo base es escaso en detalles tecnicos y el bundle aporta solo datos de despliegue, buena parte de las especificaciones (contexto del modelo base, composicion del entrenamiento, idiomas) figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base openbmb/MiniCPM5-2B; inferencia mediante kernels Tenstorrent Tensix en Blackhole P150 (detalles internos no disponibles) |
| Parametros totales | 2.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (formato bloque flotante de Tenstorrent, bloque de 32 elementos); pesos en `bfp8/` de 3,19 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts del bundle y manifiesto); pesos heredan la licencia de openbmb/MiniCPM5-2B (Apache-2.0) |
| Formato de pesos | Checkpoint bfp8 Tenstorrent cargado desde Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix (commit `15053d9d55d1`); no se publica GGUF ni safetensors en este repositorio |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM5-2B, un transformer de 2B de parametros. La model card no describe su arquitectura interna, datos de entrenamiento ni proceso de alineacion (RLHF/DPO), por lo que estos extremos se consideran no disponibles. El trabajo de Xylolabs se centra en la adaptacion al hardware Tenstorrent: compilar kernels Tensix, generar pesos en bfp8 y envolverlos en un bundle que `tt-model` instala y sirve.

El bundle declara dependencias concretas: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI `7.96.0` y los repos tensix-runner y tensix-kernels de Xylolabs. Incluye un servidor HTTP compatible con OpenAI con `max_num_seqs = 1` (una sola peticion concurrente) y `max_model_len = 4224`. En el primer arranque se compilan kernels TT-NN por longitud de prompt en la cache `.tt-cache`, lo que implica latencia inicial mayor. El desarrollo se apoya de forma explicita en vLLM (mencionado en tags) como capa de servido compatible.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo: capacidades presumibles del modelo base MiniCPM5-2B, aunque no documentadas en esta ficha.
- Tool calling: el bundle incluye un comando `tt-model check --tools` y un changelog que menciona que las llamadas a herramientas conservan los tipos de argumento.
- Soporte de agentes mediante la interfaz OpenAI-compatible, con prompt `Slowstart for humans` pensado para agentes de codificacion.
- Streaming: el changelog indica que las respuestas en streaming preservan listas y ocultan cadenas de parada.
- Multilingue: no disponible.
- Contexto de hasta 4.224 tokens, segun configuracion del servidor.
- No se documentan capacidades de vision, audio ni modo de pensamiento ("thinking mode") en esta ficha.

## Casos de uso

- Evaluacion de hardware Tenstorrent: usar el bundle como demo de referencia para medir rendimiento real (TTFT, throughput) de un LLM 2B en una placa Blackhole P150 antes de comprometer infraestructura.
- Despliegue en edge/on-prem sin GPU: instalar el modelo con `tt-model pull` y servir en el puerto 20000 para aplicaciones internas con baja concurrencia (un usuario activo) donde no hay acceso a CUDA.
- Prototipado de agentes de codificacion: el prompt de arranque y el soporte de tool calling permiten conectar el servidor OpenAI-compatible a frameworks de agentes para tareas de generacion asistida de codigo, aunque limitadas al contexto de 4.224 tokens.
- Verificacion de integracion OpenAI: el servidor implementa la API de OpenAI (`chat/completions`, herramientas), lo que permite sustituir el endpoint de un servicio existente por uno local sin reescribir el cliente.
- Chat interno de bajo trafico: con una sola secuencia concurrente, es adecuado para asistentes personales o escribanias tecnicas con un usuario activo.
- Pruebas de calidad y alineacion del modelo base: consultar `Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix` para verificaciones de KL divergence y accuracy de respuestas antes de adoptar el modelo base en produccion.

## Benchmarks y rendimiento

Solo se publican metricas de inferencia en Hardware Tenstorrent (no de calidad tipo MMLU/HumanEval):

| Profile | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 70,70 | 7.245,70 | 124,49 | 66,8 | 0,504 | 1 chip, bfp8 (d4096: 104,76) |

Medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). El propio autor remite al repositorio `Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix` para datos de KL divergence y precision de respuestas.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 (o placa compatible QuietBox 2 con p300c). No funciona en GPU CUDA, Apple Silicon ni CPU segun la documentacion disponible.
- Memoria: pesos bfp8 de 3,19 GB; no se especifican requisitos exactos de memoria del host, aunque el proceso corre en Linux x86_64 con TT-KMD >= 2.11.
- Sistema operativo: Linux x86_64 exclusivamente.
- Software: `ttnn==0.83.0`, SFPI 7.96.0, `tt-model` de Tenstorrent, TT-KMD 2.11+.
- Opciones de despliegue: `tt-model serve` (servidor HTTP OpenAI-compatible), con vLLM mencionado en tags y el stack tensix-runner/tensix-kernels compilado.
- Concurrencia y latencia: `max_num_seqs = 1`, `max_model_len = 4224`; benchmark a 1 usuario: TTFT 70,7 ms, prefill 7245,7 tok/s, generacion 124,49 tok/s; 0,504 J por token.
- Primera ejecucion: compila kernels TT-NN por longitud de prompt, lo que anade tiempo inicial y espacio en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/MiniCPM5-2B-tt-model | 2B | 4.224 | Tenstorrent Blackhole P150 | Apache-2.0 | Bundle bfp8 para TT-NN; benchmark publico de inferencia |
| openbmb/MiniCPM5-2B | 2B | no disponible | GPU/CPU estandar | Apache-2.0 | Modelo base original; sin adaptacion Tenstorrent |
| Otros LLM de 2B (Llama, Qwen, Gemma 2B) | 2-3B | no disponible en esta ficha | GPU CUDA/Apple | licencias variables | Ecosistema CUDA/GGUF mucho mas maduro; no documentados aqui |

Los comparables en hardware Tenstorrent no estan disponibles en la informacion buscada.

## Limitaciones y advertencias

- Sesgos: no disponibles; provienen del modelo base y no se documentan en la ficha.
- Alucinacion: riesgo habitual de un LLM de 2B, no cuantificado; no hay evidencia en la ficha de evaluaciones de factualidad.
- Contexto limitado: 4.224 tokens, insuficiente para documentos largos o conversaciones extensas.
- Concurrencia nula en la practica: `max_num_seqs = 1` limita el servidor a una peticion a la vez.
- Hardware altamente especifico: no sirve en GPU o CPU; requiere Tenstorrent Blackhole y stack de software propietario, con riesgo de rotura entre versiones (`ttnn==0.83.0` fijado).
- Primera ejecucion lenta por compilacion JIT de kernels; requiere espacio y permisos en `.tt-cache`.
- Licencia: Apache-2.0 permite uso comercial, pero el aviso de marcas indica que no es un proyecto oficial de Tenstorrent; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y creado el 20-12-2026: madurez y mantenimiento a largo plazo sin garantia.
- El changelog del 30-12-2026 indica correcciones recientes de tool calling y streaming: posibles cambios incompatibles entre versiones del bundle.
- Idiomas soportados no disponibles; no recomendado para entornos multilingues sin validacion previa.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/MiniCPM5-2B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Pesos compilados Tenstorrent: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/minicpm5-2b-tt-model/
- Gestor de modelos de Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runners Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repo BFP-GPTQ (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
