# Xylolabs/Cosmos3-Nano-tt-model

## Resumen

Cosmos3-Nano-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo NVIDIA Cosmos3-Nano sobre aceleradores Tenstorrent Blackhole, en concreto en una unica chip P150 o en configuraciones multi-chip P300/P300x2. No es un modelo entrenado desde cero: es un fine-tune/port del modelo base nvidia/Cosmos3-Nano, empaquetado con un servidor HTTP compatible con la API de OpenAI y gestionado mediante la herramienta tt-model de Tenstorrent.

El bundle incluye scripts, manifiesto y pesos cuantizados en formato bfp8 (block floating point de 8 bits) empaquetado, con un tamano de 9,88 GB, disenado para cargarse en el hardware Blackhole a traves de ttnn 0.83.0. La relevancia actual radica en que demuestra inferencia de un modelo de lenguaje de NVIDIA sobre silicio no-GPU (ASIC Tenstorrent), con metricas publicadas de latencia, throughput y consumo energetico, lo que interesa a quienes evaluan alternativas a GPU para servir LLMs en produccion.

El modelo se distribuye con licencia openmdw-1.1 (heredada del modelo base) y el pipeline declarado es text-generation. La informacion disponible sobre arquitectura interna, parametros y datos de entrenamiento del modelo base es escasa en esta ficha, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base nvidia/Cosmos3-Nano; bundle de despliegue sobre Tenstorrent Blackhole) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp8 (block floating point 8-bit, empaquetado: text-bfp8-packed) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (pesos); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8 empaquetado (text-bfp8-packed), 9,88 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base nvidia/Cosmos3-Nano en la documentacion proporcionada (tipo de transformer, numero de capas, dimensiones, atencion, etc.). Lo que si se detalla es la capa de despliegue: el bundle ejecuta el modelo sobre Tenstorrent Blackhole usando tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos cuantizados a bfp8 empaquetado y cargados desde el repositorio Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix (commit 71c04192441a).

El servidor expuesto es compatible con la API HTTP de OpenAI y opera en modo de peticion unica (max_num_seqs = 1). En el primer arranque se compilan kernels TT-NN por longitud de prompt en el directorio .tt-cache. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de entrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto en modo servidor HTTP compatible con OpenAI.
- Soporte de tool calling / function calling (verificado con tt-model check --tools).
- Ejecucion en hardware Tenstorrent Blackhole (P150 de una chip, P300 de dos chips, P300x2 de cuatro chips).
- Gestion del ciclo de vida del modelo mediante tt-model (pull, serve, check, stop).
- Capacidad multilingue: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en infraestructura Tenstorrent: desplegar el modelo con tt-model serve en un Blackhole P150 para exponer un endpoint OpenAI-compatible en entornos donde no se quiere depender de GPU NVIDIA; el bundle ya incluye los kernels y el manifiesto necesarios.
- Evaluacion de alternativas a GPU en produccion: medir TTFT, throughput (pp/tg) y consumo (W, J/tok) en QuietBox 2 para comparar coste energetico frente a soluciones basadas en GPU en tareas de inferencia de texto.
- Integracion en pipelines con tool calling: usar el soporte verificado de function calling para conectar el modelo a herramientas externas en flujos de automatizacion, validando primero con tt-model check --tools.
- Prototipado de asistentes conversacionales de contexto corto: con max_model_len = 4224, el modelo es adecuado para consultas y respuestas de longitud moderada en un unico usuario concurrente.
- Despliegue en entornos de borde o laboratorio con Blackhole: al ejecutarse sobre ASIC Tenstorrent con 180 W TDP en QuietBox 2, encaja en escenarios con restricciones termicas o de espacio donde una GPU dedicada no es viable.
- Benchmarking de cuantizacion bfp8: utilizar el bundle para estudiar el impacto de la cuantizacion bfp8 en calidad (KL divergence y answer-check accuracy, publicados en el repo de pesos) frente a precision completa.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0, ISL 512, OSL 128, 1 usuario):

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | d4096 tg (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 146,6 | 3.492,8 | 51,16 | 80,1 | 1,483 | 44,94 |
| p300 | 2 | 104,1 | 4.918,8 | 83,99 | 154,5 | 1,727 | 74,93 |
| p300x2 | 4 | 72,9 | 7.020,4 | 97,80 | 249,6 | 2,435 | 87,86 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card remite al repositorio Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix para KL divergence y answer-check accuracy.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole. Una chip P150 como minimo; configuraciones P300 (2 chips) y P300x2 (4 chips) para mayor throughput.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0 y tt-model (tt-model-manager). El instalador provisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Memoria: los pesos bfp8 empaquetados ocupan 9,88 GB; no se especifica VRAM porque el modelo corre sobre memoria del ASIC Blackhole, no sobre GPU.
- GPU: no aplica; este bundle no esta disenado para GPU NVIDIA o AMD.
- Opciones de despliegue: tt-model (pull, serve, check, stop) con servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000).
- Latencia y throughput: TTFT de 72,9 a 146,6 ms y generacion de 51,16 a 97,80 tok/s segun el numero de chips (ver tabla de benchmarks). Consumo de 80,1 a 249,6 W y 1,483 a 2,435 J/tok.
- Limitacion de concurrencia: max_num_seqs = 1, es decir, una peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-tt-model (este) | no disponible | 4224 | Tenstorrent Blackhole (P150/P300/P300x2) | openmdw-1.1 (pesos), Apache-2.0 (scripts) | Hugging Face, 0 descargas |
| nvidia/Cosmos3-Nano (modelo base) | no disponible | no disponible | GPU (formato original) | openmdw-1.1 | Hugging Face |
| Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix (pesos) | no disponible | no disponible | Tenstorrent Blackhole | openmdw-1.1 | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de la misma categoria en parametros o tarea; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Servidor de peticion unica: max_num_seqs = 1, lo que impide atender varios usuarios concurrentes en produccion.
- Ventana de contexto reducida: max_model_len = 4224 tokens, insuficiente para tareas que requieran contexto largo.
- Primer arranque lento: se compilan kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial en cada nueva longitud de prompt.
- Hardware muy especifico: requiere Blackhole P150 o superior, TT-KMD >= 2.11 y Linux x86_64; no es portable a GPU convencional sin reempaquetar.
- Datos del modelo base incompletos: no se publican parametros, arquitectura, idiomas ni datos de entrenamiento en esta ficha, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe medirse antes de uso en produccion.
- Licencia openmdw-1.1: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar tipo Apache-2.0 o MIT.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face (este bundle): https://huggingface.co/Xylolabs/Cosmos3-Nano-tt-model
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
