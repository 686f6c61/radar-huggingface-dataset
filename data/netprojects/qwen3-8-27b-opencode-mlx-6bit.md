# netprojects/Qwen3.8-27B-opencode-MLX-6bit

## Resumen

Qwen3.8-27B-opencode-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del adaptador LoRA `harness-hub/Qwen3.8-27B-opencode-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. El resultado es un modelo de 27.781.427.952 parametros (aproximadamente 27,8 mil millones) orientado a tareas de agente de codigo, en concreto a operar como motor del agente OpenCode sobre tareas de ingenieria de software y de terminal. Lo publica el usuario netprojects como build de referencia para Macs de 48 GB de memoria unificada.

El modelo resuelve un problema muy concreto: disponer de un agente de codificacion local, sin depender de APIs externas, con fidelidad cercana al bf16 pero ocupando 23,1 GB. La cuantizacion es afina de 6 bits con grupo de 64, aplicada sobre las capas lineales, e incluye el codificador de vision y la capa MTP (multi-token prediction) de Qwen, por lo que mantiene la modalidad image-text-to-text del original.

La relevancia actual es doble: por un lado, el adaptador subyacente se entreno con aprendizaje por refuerzo (AsyncGRPO en TRL) especificamente para el bucle de agente de OpenCode, con mejoras reportadas de 35,3 % a 51,0 % en SWE-bench Pro (hard 51) y de 46,4 % a 52,4 % en Terminal-Bench 2.1 frente al modelo base, con el modo thinking desactivado. Por otro, esta build demuestra que ese comportamiento se preserva tras cuantizar: conserva el 98,7 % de los siguientes tokens del bf16 con una KL de 0,0014.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3.8 con capa MTP y codificador de vision (familia qwen3_5) |
| Parametros totales | 27.781.427.952 (aprox. 27,8 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6 bits afina (group 64) en capas lineales; existen builds 3, 4, 6, 8 bits y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); existe variante GGUF del mismo autor |
| Tamano del repo | 23,1 GB |
| Modalidad | image-text-to-text (texto e imagen) |
| Modelo base | harness-hub/Qwen3.8-27B-opencode-adapted (relacion: quantized) sobre Qwen/Qwen3.8-27B |
| Libreria | mlx (compatible con mlx-lm y mlx-vlm) |
| Fecha de creacion | 2026-11-18 |
| Descargas | 261 |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.8-27B original: un transformer denso de unos 27,8 mil millones de parametros con atencion estandar, mas una capa de multi-token prediction (MTP) que el autor conserva en la conversion y un codificador de vision que habilita la entrada de imagenes. Sobre ese modelo se fusiono el adaptador LoRA de harness-hub, entrenado con aprendizaje por refuerzo mediante AsyncGRPO en TRL. El objetivo del entrenamiento fue convertir el modelo en el motor del agente OpenCode para tareas de ingenieria de software y de terminal, es decir, razonamiento multi-paso con llamadas a herramientas y edicion de ficheros.

La innovacion practica de esta build no esta en el entrenamiento sino en la cuantizacion: las capas lineales se cuantizan a 6 bits con escala afina y grupo de 64, y el autor publica metricas de fidelidad frente al bf16 (98,7 % de coincidencia en el siguiente token y KL de 0,0014). El adaptador se entreno y evaluo con el modo thinking desactivado, y segun la model card en ese regimen iguala al modelo base con thinking a maximo esfuerzo generando aproximadamente una sexta parte de los tokens. El tokenizador y la plantilla de chat son los de harness-hub sin modificar, con el mismo vocabulario y el mismo formato XML de llamadas a herramientas que Qwen3.8-27B.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de ingenieria de software.
- Generacion y edicion de codigo, con enfasis en localizar y corregir fallos en bases de codigo existentes.
- Ejecucion razonada de comandos de terminal y diagnostico de errores de shell y de pipelines.
- Llamadas a herramientas en el formato XML de Qwen (tool calling / function calling), compatible con el agente OpenCode.
- Uso como agente autonomo dentro de bucles de herramienta-observacion-accion.
- Comprension de imagenes: capturas de terminal, pantallas y diagramas, mediante mlx-vlm.
- Modo thinking configurable; el adaptador esta entrenado y evaluado con thinking desactivado.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Reparacion de tests fallidos en local: el modelo recibe el contenido de los tests, ejecuta comandos via tool calling y aplica el parche. Es el escenario exacto para el que se entreno el adaptador (SWE-bench Pro y Terminal-Bench).
- Agente de codigo en el terminal con OpenCode: se sirve con `mlx_lm.server` en el puerto 8000 y se registra como proveedor local en `opencode.json`, de modo que el desarrollador trabaja sin enviar codigo a terceros.
- Diagnostico de errores a partir de capturas: con mlx-vlm se le pasa una imagen de la terminal y se le pregunta que error muestra, util para soporte interno y para depurar entornos remotos.
- Automatizacion de tareas de mantenimiento de repositorios: actualizacion de dependencias, migraciones de API y refactorizaciones acotadas, aprovechando el bucle de herramientas y la ventana de contexto del modelo base.
- Asistente de codigo integrado en LM Studio: la build es compatible con LM Studio en su modo MLX, lo que permite usarla desde una interfaz grafica en un Mac de 48 GB sin infraestructura adicional.
- Evaluacion de agentes en investigacion: al conservar el 98,7 % de fidelidad respecto al bf16, sirve para reproducir resultados de SWE-bench y Terminal-Bench en hardware de consumo con un coste de memoria de 23,1 GB.
- Prototipado de pipelines de CI que requieran un modelo local: se puede invocar el servidor compatible con OpenAI desde scripts y runners autoalojados en Mac.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, medidos bajo OpenCode con thinking desactivado:

| Benchmark | Modelo base | Adaptador opencode |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % |

Fidelidad de la cuantizacion de esta build frente al bf16:

| Build | Tamano | Coincidencia siguiente token vs bf16 | KL vs bf16 |
|---|---|---|---|
| MLX 6 bits (esta build) | 23,1 GB | 98,7 % | 0,0014 |
| MLX 8 bits | 30,0 GB | 99,2 % | 0,0004 |
| MLX 4 bits | 16,3 GB | 96,7 % | 0,0203 |
| MLX 3 bits | 13,8 GB | 93,4 % | 0,0812 |
| MLX bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB para esta build de 6 bits (23,1 GB de pesos), dejando margen para macOS y prompts largos.
- Macs de 24 GB: usar la build de 3 bits (13,1 GB en LayerFit o 13,8 GB estandar) o el GGUF Q3_K_M (13,5 GB).
- Macs de 32 GB: build de 4 bits (16,5 GB) o GGUF Q4_K_M (16,8 GB).
- Macs de 64 GB o mas: build de 8 bits (30,0 GB) o GGUF Q8_0 (29,0 GB).
- Macs de 128 GB: bf16 como referencia (55,6 GB).
- Macs de 16 GB: solo el GGUF IQ2_M (10,2 GB), marcado como configuracion al limite.
- Despliegue: mlx-lm (servidor compatible con OpenAI), mlx-vlm para vision, LM Studio en modo MLX; llama.cpp, Ollama y LM Studio via los GGUF equivalentes del mismo autor.
- Ajuste opcional en Macs justos: `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria cableada de la GPU (se pierde al reiniciar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-MLX-6bit (esta ficha) | 27,8 B | no disponible | Agente de codigo local en Apple Silicon | Apache 2.0 | MLX 3/4/6/8 bits, bf16 y GGUF del mismo autor |
| Qwen/Qwen3.8-27B (base) | 27,8 B | no disponible | Modelo generalista multimodal | no disponible | Hugging Face |
| harness-hub/Qwen3.8-27B-opencode-adapted | 27,8 B | no disponible | Adaptador LoRA para OpenCode | Apache 2.0 (segun esta ficha) | LoRA y pesos fusionados en MLX y GGUF |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- El adaptador se entreno con thinking desactivado; activar el modo thinking puede degradar el comportamiento esperado. En el servidor conviene pasar `--chat-template-args '{"enable_thinking": false}'`.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar tareas con repositorios grandes sin verificacion previa.
- Los idiomas soportados no estan documentados; no hay garantia de calidad fuera de los idiomas mayoritarios del modelo base.
- Riesgo de alucinacion inherente a un modelo de 27,8 B: en tareas de codigo puede proponer APIs o ficheros inexistentes, por lo que el bucle de agente debe validar con ejecucion real.
- La cuantizacion a 6 bits introduce una desviacion medible (98,7 % de coincidencia, KL 0,0014); para evaluaciones sensibles a la fidelidad exacta conviene la build de 8 bits o el bf16.
- Solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA sin recurrir a los GGUF del mismo autor.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no detalla restricciones adicionales sobre los datos de entrenamiento del adaptador.
- El modelo tiene 261 descargas y 0 likes en el momento de la consulta: es una build reciente y poco validada por la comunidad.
- La calidad de la herramienta depende del formato XML de llamadas de Qwen; clientes que esperen JSON nativo requeriran adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-MLX-6bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Build LayerFit de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build LayerFit de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
