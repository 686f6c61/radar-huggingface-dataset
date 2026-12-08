# pifreak/sand3d-khr-qwen4-35b-a3b-v6-GGUF

## Resumen

sand3d-khr-qwen4-35b-a3b-v6 es un ajuste fino supervisado (SFT) del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario pifreak. El modelo está especializado en generar programas Python que utilizan la librería `sand3d` para construir props 3D procedurales válidos según el estándar Khronos (`.glb`) dentro de Blender en modo headless. Resuelve el problema de la generación automática de geometría 3D lista para videojuegos mediante código, un nicho donde los modelos generalistas rinden de forma irregular.

La arquitectura subyacente es la del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que, según el dato de safetensors, tiene 55.518.065.792 parámetros totales. El ajuste se realizó mediante LoRA SFT sobre 256 expertos, posteriormente fusionado, y se distribuye en formato GGUF Q4_K_M de 33,08 GB. El modelo está pensado para ejecutarse en hardware de consumo: el autor reporta funcionamiento en una RTX 4070 Super de 12 GB con unos 4,9 GB de VRAM y 32,6 GB de RAM, a 43-46 tokens por segundo.

Es relevante ahora porque combina un modelo base MoE grande con un dominio muy concreto (generación de código 3D procedural) y demuestra que un SFT bien dirigido supera a un refinamiento posterior con GRPO, además de ofrecer una receta de despliegue viable en GPU de gama media mediante descarga parcial de expertos a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (dato de safetensors) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 35,5 GB; archivo Q4_K_M de 33,08 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revision `e45bb9529f2e`), un transformer con mezcla de expertos. Sobre esa base se aplicó un ajuste fino supervisado con LoRA sobre 256 expertos, que posteriormente se fusionó en los pesos finales. El resultado se cuantizó a Q4_K_M con llama.cpp b13054. El autor indica que también probó un refinamiento con Dr.GRPO hasta el paso 25, pero no aportó una mejora significativa (delta emparejado de -0,0067, p = 0,87), por lo que la versión publicada es solo SFT.

El entrenamiento está orientado a un formato de prompt concreto: system prompt más especificación de la pieza, plantilla de chat de Qwen4 y `enable_thinking=False`. La evaluación se realizó con 50 elementos reservados, decodificación greedy, y una función de recompensa que ejecuta bpy con `sand3d==1.7.0` y `grpo_reward_v6`. No se detallan el número de tokens de entrenamiento ni la composición del dataset más allá de la lista de props de juego mencionada.

## Capacidades

- Generación de código Python para la librería `sand3d`, orientado a construir geometría 3D procedural.
- Producción de archivos `.glb` válidos según Khronos dentro de Blender headless.
- Generación de props 3D listos para videojuegos a partir de una especificación textual.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B.
- Modo conversacional (etiqueta `conversational` en los tags del repo).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y modos de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Generación automatizada de props para videojuegos: el modelo recibe la especificación de un objeto (por ejemplo, una caja de madera o una farola) y devuelve un programa `sand3d` que produce un `.glb` válido, reduciendo el trabajo manual de modelado para elementos secundarios del escenario.
- Poblar escenarios procedurales a gran escala: dado que el autor trabajó sobre una lista de 3.454 props deseados, el modelo encaja en pipelines que necesitan generar cientos de assets coherentes y validables automáticamente mediante la función de recompensa.
- Integración en pipelines de CI/CD de assets 3D: la salida es código Python ejecutable y verificable, lo que permite validar automáticamente que el `.glb` generado cumple el estándar Khronos antes de incorporarlo al proyecto.
- Prototipado rápido en Blender: un artista o diseñador puede describir una pieza y obtener un script que la construye en modo headless, útil para iterar sobre variaciones de forma sin escribir geometría a mano.
- Generación de assets con restricciones de hardware: al ejecutarse en una GPU de 12 GB con descarga de expertos a CPU, permite generar props en estaciones de trabajo modestas sin depender de servicios en la nube.
- Automatización de bibliotecas de props: combinado con la lista de deseados del autor, puede emplearse para generar de forma masiva variantes de objetos (con un 66% de elementos por encima de 0,85 de recompensa según el autor) y filtrar después los resultados válidos.
- Docencia e investigación en generación de código 3D: sirve como caso de estudio de SFT frente a RL para una tarea con recompensa verificable, con métricas publicadas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 50 elementos reservados, decodificación greedy, evaluados con la recompensa de entrenamiento (bpy + `sand3d==1.7.0` + `grpo_reward_v6`):

| Modelo | Recompensa media | Ceros |
|---|---|---|
| Este modelo (solo SFT) | 0,7444 | 2 |
| SFT + Dr.GRPO paso 25 | 0,7377 | 3 |

Sobre los primeros 108 elementos de una lista de 3.454 props de juego: recompensa media de 0,832, 66% con recompensa ≥ 0,85 y 6% de fallos por crash. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 4,9 GB en el despliegue probado con Q4_K_M y descarga de la capa de embeddings a CPU.
- RAM estimada: 32,6 GB en el modo probado; unos 20 GB con `--lazy-mode on` a cambio de bajar a unos 42 tok/s.
- GPU probada: RTX 4070 Super de 12 GB junto con 64 GB de RAM del sistema, a 43-46 tok/s.
- Cabe en GPU de consumo de 12 GB o superior con la configuración indicada (descarga de expertos a CPU mediante `--cpu-moe`).
- Opciones de despliegue: llama.cpp / llama-server (versión b13054 usada por el autor); otras opciones como vLLM, TGI u Ollama no están confirmadas en la información disponible.
- Comando de referencia del autor: `llama-server -m sand3d-v6-qwen4-sft-only-Q4_K_M.gguf --load-mode none --lazy-mode off -ot "per_layer_token_embd=CPU" --cpu-moe -ngl 99 -c 8192 -np 1`.
- Latencia y throughput: 43-46 tok/s en el hardware probado; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sand3d-khr-qwen4-35b-a3b-v6 (este) | 55.518.065.792 totales | no disponible | Recompensa media 0,7444 en 50 elementos reservados | apache-2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B (base) | 35B (según nombre) | no disponible | no disponible para esta tarea | no disponible en la información | Hugging Face |
| SFT + Dr.GRPO paso 25 | mismo que este | no disponible | Recompensa media 0,7377 | no disponible | no disponible |

No se dispone de otros modelos comparables de generación de código 3D procedural en la información proporcionada.

## Limitaciones y advertencias

- Puntos débiles conocidos según el autor: las aberturas de puertas, ventanas y espejos se generan como losas sólidas; los props de detalle pequeño (paletas, dispositivos de mano) suelen quedar demasiado simples.
- Tasa de fallos: un 6% de crashes en la evaluación sobre 108 elementos, lo que exige validación y reintentos en producción.
- El modelo depende del formato de prompt de entrenamiento (system prompt más especificación, plantilla de chat de Qwen4, `enable_thinking=False`); usarlo con otro formato degrada los resultados.
- Requiere `sand3d==1.7.0` y bpy para ejecutar las salidas; la validez Khronos de los `.glb` depende de esa versión concreta.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado, aunque la evaluación con recompensa verificable mitiga parcialmente el problema en el dominio 3D.
- Idiomas soportados: no disponibles; la model card está en inglés y no se documenta cobertura multilingüe.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegarlo en producción.
- El modelo está altamente especializado: su rendimiento en tareas generales de texto o código fuera del dominio `sand3d` no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/pifreak/sand3d-khr-qwen4-35b-a3b-v6-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador SFT LoRA fusionado: https://huggingface.co/pifreak/sand3d-khr-qwen4-35b-a3b-v6-sft-lora
- Repositorio CubicWave (referenciado en la model card): no disponible como URL directa en la información proporcionada
