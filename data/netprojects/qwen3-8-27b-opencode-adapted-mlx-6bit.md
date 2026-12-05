# netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit

## Resumen

Qwen3.8-27B-opencode-adapted-MLX-6bit es una cuantizacion en formato MLX de 6 bits del adaptador LoRA `harness-hub/Qwen3.8-27B-opencode-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `netprojects` y esta pensado especificamente para ejecutarse en Apple Silicon mediante las librerias mlx-lm y mlx-vlm. El resultado es un modelo de 27.781.427.952 parametros (unos 27,8 mil millones) que ocupa 23,1 GB en disco y conserva tanto el encoder de vision como la capa MTP (multi-token prediction) del modelo original.

El adaptador de origen fue entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO sobre TRL) para convertir al modelo en el motor del agente de programacion OpenCode, orientado a tareas de ingenieria de software y de terminal. Segun los datos publicados por el autor, con el modo de razonamiento desactivado el modelo mejora del 35,3% al 51,0% en SWE-bench Pro (hard 51) y del 46,4% al 52,4% en Terminal-Bench 2.1 respecto al modelo base, y con thinking off iguala al base con thinking a maximo esfuerzo generando aproximadamente una sexta parte de los tokens.

La relevancia de esta ficha concreta es la cuantizacion: la build de 6 bits es la recomendada por el autor por su equilibrio entre tamano y fidelidad, con un 98,7% de coincidencia en el siguiente token respecto a bf16 y una divergencia KL de solo 0,0014. Esta pensada para Macs de 48 GB de memoria unificada y se integra con LM Studio, mlx-lm, mlx-vlm y el cliente OpenCode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con encoder de vision y capa MTP; familia Qwen3.5 (`qwen3_5`) |
| Parametros totales | 27.781.427.952 (27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afina, grupo de 64 (esta build); el autor publica tambien 3, 4, 8 bits, bf16 y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); existe variante GGUF publicada aparte por el mismo autor |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revision `3756181`), un transformer multimodal de la familia Qwen3.5 que incluye encoder de vision y una capa de multi-token prediction (MTP). Sobre esa base, harness-hub entreno un adaptador LoRA (revision `b4171c0`) mediante aprendizaje por refuerzo con AsyncGRPO implementado en TRL, con el objetivo de especializarlo como motor del agente de programacion OpenCode en tareas de ingenieria de software y de terminal. En esta build de netprojects, el adaptador se fusiona con el modelo base y el conjunto se convierte a MLX con mlx-vlm, incluyendo el encoder de vision y la capa MTP. Las capas lineales se cuantizan a 6 bits con cuantizacion afina y tamano de grupo 64.

La innovacion tecnica principal del adaptador es el entrenamiento con RL orientado a reducir el uso de tokens de razonamiento: segun la model card, con thinking off el modelo iguala al base con thinking a maximo esfuerzo generando cerca de un sexto de los tokens, lo que abarata mucho la inferencia en tareas de agente. El tokenizador y la plantilla de chat son los de harness-hub sin modificar, por lo que mantiene el mismo vocabulario y el mismo formato de tool calling XML de Qwen3.8-27B. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en modo directo (thinking off), que es el modo con el que se entreno y evaluo el adaptador.
- Programacion y resolucion de tareas de ingenieria de software: depuracion, modificacion de codigo, ejecucion de tests.
- Uso de terminal y tareas de tipo agente (Terminal-Bench), con capacidad de encadenar pasos.
- Tool calling y function calling en el formato XML de Qwen (`<tool_call><function=...>`).
- Entrada de imagenes (pipeline image-text-to-text): puede responder preguntas sobre capturas de pantalla, salidas de terminal o diagramas mediante mlx-vlm.
- Integracion como backend de agente en OpenCode a traves de un servidor compatible con la API de OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad de thinking: el modelo base la soporta, pero el adaptador se entreno y evaluo con thinking off y el autor recomienda mantenerlo desactivado.

## Casos de uso

- Agente de programacion local en OpenCode: el modelo se sirve con `mlx_lm.server` en el puerto 8000 y se registra como proveedor local en `~/.config/opencode/opencode.json`; es el escenario para el que fue entrenado y donde se midieron las mejoras de SWE-bench Pro y Terminal-Bench.
- Depuracion de tests en un repositorio: con una orden como `opencode run "Find out why the tests in tests/test_parser.py fail and fix the bug"`, el modelo inspecciona el codigo, ejecuta la suite y propone el parche, aprovechando su entrenamiento en tareas de terminal.
- Asistente de terminal en local: al poder interpretar salidas de terminal y capturas de pantalla mediante mlx-vlm, sirve para diagnosticar errores de build o de despliegue a partir de una imagen del terminal.
- Automatizacion de tareas de refactorizacion: con tool calling XML puede invocar herramientas de lectura y escritura de ficheros en pipelines internos, manteniendo los datos en la maquina del desarrollador.
- Prototipado de agentes con bajo coste por token: al igualar al base con thinking maximo generando cerca de un sexto de los tokens, reduce el tiempo y el coste de ejecucion en bucles de agente multi-paso.
- Inferencia privada en portatiles Apple: al ocupar 23,1 GB y ejecutarse con MLX sobre memoria unificada, permite trabajar con codigo propietario sin enviar nada a la nube.
- Evaluacion de calidad de cuantizacion: util como referencia para comparar fidelidad entre builds (6 bits al 98,7% de coincidencia con bf16) antes de desplegar una version menor en equipos con menos memoria.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, medidos bajo OpenCode con thinking off, frente al modelo base:

| Benchmark | Modelo base | Adaptador OpenCode | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% | +15,7 puntos |
| Terminal-Bench 2.1 | 46,4% | 52,4% | +6,0 puntos |

Fidelidad de la cuantizacion respecto a bf16 (datos del autor):

| Build | Tamano | Coincidencia con siguiente token de bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX 3-bit | 13,8 GB | 93,4% | 0,0812 |
| MLX 4-bit | 16,3 GB | 96,7% | 0,0203 |
| MLX 6-bit (esta build) | 23,1 GB | 98,7% | 0,0014 |
| MLX 8-bit | 30,0 GB | 99,2% | 0,0004 |
| MLX bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta build.

## Requisitos de hardware

- VRAM/memoria unificada: 23,1 GB de pesos; el autor recomienda un Mac de 48 GB para esta build, dejando margen para macOS y prompts largos.
- Equipos recomendados por el autor segun memoria: 24 GB para la build de 3 bits (13,1 GB), 32 GB para la de 4 bits (16,5 GB), 48 GB para esta de 6 bits (23,1 GB), 64 GB o mas para la de 8 bits (30,0 GB) y 128 GB para bf16 (55,6 GB).
- En 16 GB solo cabe la variante GGUF IQ2_M (10,2 GB) mediante llama.cpp, Ollama o LM Studio.
- GPU: disenado para Apple Silicon; no se documentan requisitos para GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Despliegue: mlx-lm (servidor compatible con OpenAI, version >= 0.32.2), mlx-vlm (>= 0.7.11) para imagenes, LM Studio en modo MLX y OpenCode como cliente. Existe una variante GGUF para llama.cpp y Ollama.
- Ajuste opcional de memoria: `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use mas memoria (se pierde al reiniciar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted MLX 6-bit (esta build) | 27,8 mil millones | no disponible | Agente de codigo, thinking off | Apache 2.0 | MLX safetensors, 23,1 GB |
| Qwen3.8-27B-opencode-adapted MLX 8-bit | 27,8 mil millones | no disponible | Igual, mayor fidelidad | Apache 2.0 | MLX safetensors, 30,0 GB |
| Qwen3.8-27B-opencode-adapted GGUF Q6_K | 27,8 mil millones | no disponible | Igual, para llama.cpp/Ollama | Apache 2.0 | GGUF, 22,4 GB |
| Qwen/Qwen3.8-27B (base) | 27,8 mil millones | no disponible | Modelo general multimodal | Apache 2.0 | safetensors |

La comparacion con modelos de otros fabricantes (por ejemplo, alternativas de codigo de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con thinking off; el autor recomienda mantenerlo desactivado. Usarlo con thinking activado puede degradar el rendimiento esperado.
- Es una cuantizacion de 6 bits: aunque la fidelidad es alta (98,7% de coincidencia con bf16), no es identica al modelo en bf16 y puede acumular pequenas diferencias en tareas largas.
- Especifico para Apple Silicon y la libreria MLX; para GPU NVIDIA o entornos CUDA habria que recurrir a otra build (GGUF o el modelo base en otro formato).
- No se documentan los idiomas soportados; el comportamiento multilingue no esta garantizado por la informacion disponible.
- No se documenta la longitud de contexto, lo que impide planificar tareas de agente con prompts muy largos.
- Riesgo de alucinacion y de sesgos: no se han publicado evaluaciones especificas en la informacion disponible.
- El modelo esta orientado a tareas de agente de codigo; su comportamiento en dominios generales puede ser inferior al del modelo base sin adaptar.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del adaptador de origen.
- El repo tiene 261 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es todavia limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Build LayerFit MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- Build LayerFit MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Perfil del autor: https://huggingface.co/netprojects
- Agente OpenCode: https://opencode.ai
- Configuracion de OpenCode: https://opencode.ai/config.json
