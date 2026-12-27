# Xylolabs/Ornith-1.5-35B-A3B-tt-model

## Resumen

Ornith-1.5-35B-A3B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo ornith-ai/Ornith-1.5-35B-A3B, un transformer de tipo MoE de 35.000 millones de parámetros totales con 3.000 millones activos, sobre una única chip Tenstorrent Blackhole P150. No es un modelo entrenado desde cero, sino una adaptación de inferencia: los pesos se cargan en formato bfp4 empaquetado (21,24 GB) desde el repositorio Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix y se sirven mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0 con un servidor HTTP compatible con la API de OpenAI.

Su relevancia radica en que demuestra inferencia de un MoE de 35B en hardware no-GPU (accelerador Tenstorrent Blackhole, 32 GB de GDDR6) con cuantización de 4 bits y decodificación a 73,79 tokens por segundo en una chip, escalando hasta 95,27 tokens por segundo con cuatro chips. El bundle incluye scripts de instalación y servicio gestionados con tt-model-manager, además de soporte de tool calling y un modo de razonamiento (thinking) desactivable por petición.

La ficha se publica con 0 descargas y 0 likes en el momento de la consulta (creado el 20 de diciembre de 2026, actualizado el 27 de diciembre de 2026) y la información disponible sobre el modelo base es limitada: la model card del bundle documenta el despliegue y el rendimiento, pero no especifica detalles de entrenamiento ni benchmarks de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun el nombre del modelo base; detalles de capas no disponibles |
| Parametros totales | 35B (segun nomenclatura 35B-A3B) |
| Parametros activos | 3B (segun nomenclatura 35B-A3B) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (max_num_seqs: 1) |
| Tipos de cuantizacion | bfp4 (block floating point 4 bits) empaquetado, formato text-bfp4-packed; no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, LICENSE-MODEL); scripts y servidor del bundle: Apache-2.0 |
| Formato de pesos | text-bfp4-packed (21,24 GB); commit b33fe83be30b |

Requisitos de plataforma adicionales: Linux x86_64, una chip Tenstorrent Blackhole (32 GB GDDR6), TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0 (instalado por install.sh si es necesario).

## Arquitectura y entrenamiento

El modelo base ornith-ai/Ornith-1.5-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. La información disponible no detalla el número de capas, la dimensión del modelo (aunque las mediciones de rendimiento mencionan d4096, lo que sugiere una dimensión oculta de 4.096), el número de expertos, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se documenta la ventana de contexto nativa del modelo base.

La contribución específica de este repositorio es la conversión de los pesos a bfp4 empaquetado para que encajen en la memoria de una chip Blackhole (32 GB) y la integración con el stack de inferencia de Tenstorrent: tensix-runner y tensix-kernels (con commits fijados en install.sh) sobre ttnn 0.83.0. El bundle expone un servidor HTTP compatible con OpenAI, cachea los pesos en disco (tt-model-cache) y compila kernels TT-NN por longitud de prompt en el primer arranque. También empaqueta cachés locales de MoE. El modo de razonamiento está desactivado por defecto y se habilita mediante el parámetro chat_template_kwargs con enable_thinking a true. La decodificación especulativa (MTP) no está activa en las mediciones publicadas.

## Capacidades

- Generación de texto en el pipeline text-generation con servidor compatible con OpenAI.
- Modo de razonamiento opcional (thinking): desactivado por defecto, se activa con chat_template_kwargs.enable_thinking igual a true; la model card menciona etiquetas think como parte del formato de salida.
- Soporte de tool calling y function calling, verificable con tt-model check --tools; la actualización del 27 de diciembre de 2026 corrige el formato de resultados de herramientas y conserva las etiquetas de herramientas en las respuestas.
- Uso en agentes de código y flujos automatizados, segun el prompt de inicio rápido dirigido a agentes.
- Capacidad multilingue: no disponible (idiomas del modelo base no documentados).
- Vision y audio: no soportados segun la documentacion disponible (pipeline solo de texto).

## Casos de uso

- Asistente de código en un entorno de desarrollo local sin GPU NVIDIA: el modelo se sirve en una chip Blackhole P150 a 73,79 tokens/s con 4.224 tokens de contexto, suficiente para autocompletado y refactorizacion de fragmentos de código, conectado a un IDE o agente mediante la API compatible con OpenAI.
- Automatizacion de agentes con tool calling: el bundle verifica herramientas con tt-model check --tools y conserva las etiquetas de herramientas en las respuestas, por lo que puede integrarse en bucles de agente que invocan funciones externas (busqueda, ejecucion de comandos, consultas a APIs) en escenarios de un solo usuario.
- Chat de razonamiento por lotes o estacion de trabajo: activando enable_thinking se obtiene gcdeneratorgasto extra de tokens; util para analisis de problemas y tareas de resumen donde la latencia no es critica y se prioriza la precision.
- Evaluacion y prototipado de hardware Tenstorrent: el bundle sirve como referencia reproducible (commits fijados, ttnn 0.83.0) para medir el rendimiento de un MoE 35B-A3B en Blackhole y comparar perfiles p150, p300 y p300x2 con 1, 2 y 4 chips.
- Demostraciones en ferias o laboratorios con consumo contenido: 63,7 W en una chip p150 para 73,79 tokens/s, lo que permite desplegar un asistente de texto en un equipo de bajo consumo sin depender de aceleradores de NVIDIA.
- Generacion de documentacion tecnica y resumenes dentro de un servidor local: al no requerir GPU y usar un servidor HTTP OpenAI-compatible, se integra en herramientas existentes (clientes que apuntan a la URL del endpoint) para tareas de reescritura, conversion de notas y clasificacion de texto con un solo usuario concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos públicos son mediciones de rendimiento de inferencia del bundle en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 265,7 | 1.926,8 | 73,79 | 63,7 | 0,796 | 1 chip, text-bfp4-packed (d4096: 71,62) |
| p300 | 512 | 128 | 1 | 207,7 | 2.465,2 | 86,86 | 106,4 | 1,106 | 2 chips, text-bfp4-packed (d4096: 85,50) |
| p300x2 | 512 | 128 | 1 | 180,4 | 2.837,6 | 95,27 | 185,7 | 1,722 | 4 chips, text-bfp4-packed (d4096: 93,54) |

## Requisitos de hardware

- VRAM/VRAM equivalente: 32 GB de GDDR6 en una chip Tenstorrent Blackhole (P150). El bundle ocupa 21,24 GB de pesos en bfp4 empaquetado (text-bfp4-packed), mas cachés locales de MoE que se empaquetan en el primer arranque.
- Hardware recomendado: Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o P300x2 (4 chips), con TT-KMD >= 2.11. La p300c usada en las mediciones es un TT-QuietBox 2 con 180 W TDP.
- GPU consumer: no aplica; el despliegue esta diseñado exclusivamente para chips Tenstorrent Blackhole, no para GPUs NVIDIA, AMD ni Apple. No se documenta version GGUF ni ejecucion en llama.cpp u Ollama.
- Opciones de despliegue: tt-model-manager (tt-model pull, tt-model serve, tt-model check, tt-model stop) con servidor HTTP compatible con OpenAI en el puerto 20000; el stack interno usa tensix-runner, tensix-kernels y ttnn 0.83.0. El tag vllm aparece en los metadatos, pero la model card no detalla un camino de despliegue con vLLM en GPU.
- Latencia y throughput: TTFT de 265,7 ms en p150 y 180,4 ms en p300x2 para ISL 512 y OSL 128; generacion de 73,79, 86,86 y 95,27 tokens/s segun el numero de chips; consumo de 63,7, 106,4 y 185,7 W y 0,796, 1,106 y 1,722 J/tok respectivamente.
- Limitaciones de concurrencia: max_num_seqs igual a 1 y contexto por defecto de 4.224 tokens; el primer arranque es lento por la compilacion de kernels TT-NN por longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-tt-model (Xylolabs) | 35B totales / 3B activos (MoE) | 4.224 tokens (bundle) | 73,79 tokens/s en 1 chip Blackhole p150; 95,27 tokens/s en 4 chips | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face, 0 descargas, 0 likes |
| ornith-ai/Ornith-1.5-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face (base_model) |
| Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix | pesos bfp4 (21,24 GB) | no aplica (pesos) | no aplica | MIT (LICENSE-MODEL) | Hugging Face (commit b33fe83be30b) |
| Equivalente MoE 35B-A3B en GPU (p. ej. familia Qwen3-30B-A3B) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se han documentado en la informacion proporcionada otros modelos comparables de 35B-A3B desplegados en Tenstorrent Blackhole ni resultados de benchmarks de capacidad que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Servicio de un solo usuario (max_num_seqs: 1) y 4.224 tokens de contexto por defecto: no adecuado para cargas concurrentes ni documentos largos.
- Primer arranque lento: empaqueta cachés de MoE locales y compila kernels TT-NN por cada longitud de prompt; los cambios de longitud de prompt pueden provocar recopilaciones.
- Dependencias estrictas: Linux x86_64, chip Blackhole de 32 GB, TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0. No es ejecutable en GPU NVIDIA/AMD, macOS ni arm64.
- Sin datos de entrenamiento, idiomas ni benchmarks de capacidad: no se puede evaluar la calidad del modelo base con la informacion publicada; el usuario debe fiarse de la model card del modelo base ornith-ai/Ornith-1.5-35B-A3B, que no se ha podido consultar.
- Concurrencia limitada y decodificacion especulativa (MTP) ausente en las mediciones: el throughput mas alto requiere 4 chips (185,7 W, 1,722 J/tok).
- Riesgo de alucinacion y sesgos: no documentado; al no haber datos de evaluacion ni de composicion del dataset, debe asumirse el riesgo habitual en modelos generativos y validar las salidas en produccion.
- Licencia MIT para pesos y Apache-2.0 para scripts y servidor: permiten uso comercial, pero debe conservarse LICENSE-MODEL y las atribuciones; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc. y el proyecto es independiente, no afiliado ni patrocinado.
- Cambio reciente en el formato de salida de herramientas (27 de diciembre de 2026): los consumidores deben volver a descargar el bundle si dependen del formato previo.
- El nombre y los tags incluyen vllm, pero no se documenta un camino de despliegue con vLLM en GPU; el despliegue soportado es el del bundle tt-model.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-tt-model
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
