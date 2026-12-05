# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit

## Resumen

Qwen3.8-27B-think-pi-adapted-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `netprojects` con el objetivo de ofrecer una build lista para ejecutar en Macs con memoria unificada de 48 GB o superior, manteniendo el codificador de vision y la capa MTP (multi-token prediction) de Qwen originales. El modelo resuelve el problema de desplegar un modelo de 27.781 millones de parametros con capacidades de agente de codigo en hardware de consumo Apple, sin necesidad de GPUs dedicadas.

El adaptador original fue entrenado por `harness-hub` mediante aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de codigo `pi`, con el modo de razonamiento activado y un limite de salida de 32.768 tokens. El checkpoint publicado corresponde al paso 90, elegido entre los pasos 70, 90, 120 y 150. La gracia de esta variante "think-pi" es que alcanza puntuaciones equivalentes a las del modelo base y a las del adaptador sin thinking, pero con un 42% menos de tokens de salida en SWE-bench Pro y un 35% menos en Terminal-Bench 2.1, lo que reduce coste y latencia en produccion.

Esta build concreta cuantiza las capas lineales a 6 bits (afin afin, grupo 64), ocupa 23,1 GB en disco y conserva el 98,8% de coincidencia en el siguiente token respecto a bf16, con una divergencia KL de solo 0,0014. Es la opcion recomendada por el autor para Macs de 48 GB y se integra con `mlx-lm`, `mlx-vlm`, LM Studio y el agente `pi`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con capa MTP y codificador de vision |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card solo cita un limite de salida de 32.768 tokens) |
| Tipos de cuantizacion | 6 bits afin, grupo 64 (esta build); el autor publica tambien 4-bit, 8-bit, bf16, LayerFit-MLX-4bit, GGUF (Q4_K_M, Q6_K) y adaptador LoRA |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el repo GGUF del mismo autor ofrece pesos GGUF |
| Tamano del repo | 23,1 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen3.8-27B-think-pi-adapted (revision c85fad6) sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Metodo de adaptacion | LoRA fusionado, entrenado con AsyncGRPO (TRL) en el agente pi |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer denso de 27,78 mil millones de parametros con codificador de vision para entrada image-text-to-text y una capa MTP (multi-token prediction) que acelera la decodificacion. La build MLX conserva tanto el codificador de vision como la capa MTP, y solo cuantiza las capas lineales a 6 bits con cuantizacion afin y tamano de grupo 64, lo que explica el 98,8% de coincidencia de siguiente token y una KL de 0,0014 frente a bf16.

El adaptador original se entreno con aprendizaje por refuerzo usando AsyncGRPO dentro del agente de codigo `pi` de earendil-works, con el modo de razonamiento activado, esfuerzo de razonamiento "xhigh" y un tope de salida de 32.768 tokens. Se libero el checkpoint del paso 90 tras comparar los pasos 70, 90, 120 y 150. El objetivo del entrenamiento fue reducir la longitud del razonamiento sin perder precision en tareas de ingenieria de software y uso de terminal, algo que se refleja en la reduccion de tokens de salida frente al adaptador sin thinking. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado (etiquetas think), con salida de razonamiento cerrada antes de la respuesta final.
- Codificacion de agentes: resolucion de bugs, lectura de tests y edicion de ficheros en el agente `pi`.
- Uso de terminal y herramientas de linea de comandos (evaluado en Terminal-Bench 2.1).
- Entrada de imagen y texto (pipeline image-text-to-text), con soporte de `mlx-vlm` para inferencia multimodal.
- Capacidades matematicas basicas verificadas (GSM8K: 46/50 en esta build de 6 bits).
- Integracion con API compatible OpenAI Chat Completions mediante `mlx_lm.server`, lo que permite usarlo con clientes existentes.
- Soporte de tool calling y function calling a traves del servidor compatible OpenAI (no se detalla el esquema exacto en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local para Mac: servir el modelo con `mlx_lm.server` y conectarlo al agente `pi` para tareas como "encuentra por que fallan los tests en tests/test_parser.py y corrige el bug". El modelo esta entrenado especificamente en ese harness con thinking activado y limite de 32.768 tokens de salida.
- Reparacion de bugs en repositorios reales: su rendimiento en SWE-bench Pro (76,5% en la variante hard de 51 tareas) lo hace adecuado para pipelines de resolucion automatica de issues con validacion por tests.
- Automatizacion de tareas de terminal: con un 57,5% en Terminal-Bench 2.1, sirve para scripts de administracion, manipulacion de ficheros y ejecucion de comandos encadenados con verificacion.
- Asistente de programacion integrado en IDE o CLI: al exponer una API compatible con OpenAI Chat Completions, se puede conectar a editores y herramientas que ya hablan ese protocolo sin adaptadores adicionales.
- Analisis de capturas y diagramas tecnicos: al conservar el codificador de vision, puede procesar imagenes junto a texto (por ejemplo, leer un diagrama de arquitectura y generar el codigo correspondiente) mediante `mlx-vlm`.
- Prototipado y evaluacion de adaptadores LoRA: el autor publica tambien la build `MLX-adapter` de 638 MB para aplicar el LoRA sobre cualquier build MLX de Qwen3.8-27B, util para comparar variantes sin descargar el modelo completo.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: con 23,4 GB de pico de memoria en prompts de 8K tokens, cabe en Macs de 48 GB y permite inferencia privada sin enviar codigo a la nube.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador original, con thinking activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | 60,9% | 59,8% | 57,5% |

El autor indica que las diferencias no son estadisticamente significativas y que las tres variantes estan a la par, pero think-pi llega con aproximadamente un 42% menos de tokens de salida en SWE-bench Pro (media) y un 35% menos (mediana) en Terminal-Bench 2.1 que pi-adapted con thinking.

Fidelidad de la cuantizacion de esta build frente a bf16:

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token con bf16 | 98,8% |
| Divergencia KL frente a bf16 | 0,0014 |
| GSM8K (50 preguntas) | 46/50 |
| Memoria pico con prompt de 8K tokens | 23,4 GB |
| Memoria de Mac sugerida | 36 GB+ (recomendado 48 GB) |

Comparativa de builds del mismo autor:

| Build | Tamano | Coincidencia siguiente token | KL vs bf16 | GSM8K (50) | Memoria pico 8K | Mac sugerido |
|---|---|---|---|---|---|---|
| MLX-6bit (esta) | 23,1 GB | 98,8% | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,1% | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,0% | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX-bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |
| MLX-adapter | 638 MB | LoRA solo, para mlx-lm | sobre cualquier build | - | - | - |

## Requisitos de hardware

- Memoria: 23,4 GB de pico con prompt de 8K tokens; el autor recomienda 36 GB+ de memoria unificada, con 48 GB como configuracion comoda.
- Macs compatibles: la tabla del autor asigna 4-bit a 32 GB, 6-bit (esta build) a 48 GB, 8-bit a 64 GB o mas, y bf16 a 128 GB.
- GPU dedicadas: no aplica, es una build MLX para Apple Silicon; no se ha validado en A100, H100 ni RTX 4090 segun la informacion disponible.
- Consumer GPU: no es el objetivo de esta build; para GPUs NVIDIA el autor publica una variante GGUF (Q4_K_M de 16,8 GB y Q6_K de 22,4 GB) usable con llama.cpp, Ollama y LM Studio.
- Despliegue: `mlx-lm` (version 0.32.2 o superior) para texto, `mlx-vlm` para imagen y texto, `mlx_lm.server` como servidor compatible OpenAI, y LM Studio con soporte MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-MLX-6bit (esta build) | 27,78 B | No disponible | Apache 2.0 | MLX safetensors, Apple Silicon | 76,5% SWE-bench Pro, 57,5% Terminal-Bench 2.1 |
| Qwen3.8-27B-pi-adapted (harness-hub) | 27,78 B | No disponible | Apache 2.0 | safetensors | Mismo entrenamiento sin thinking; 74,5% SWE-bench Pro, 59,8% Terminal-Bench 2.1 |
| Qwen3.8-27B base con thinking | 27,78 B | No disponible | Apache 2.0 | safetensors | 74,5% SWE-bench Pro, 60,9% Terminal-Bench 2.1 |
| netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit | 27,78 B | No disponible | Apache 2.0 | MLX safetensors | 16,3 GB, 96,0% coincidencia, para Macs de 32 GB |

No se dispone de datos de benchmarks de otras familias de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta pensado para ejecutarse con thinking activado; desactivarlo puede degradar el rendimiento porque el adaptador se entreno y evaluo en ese modo.
- La API recomendada es Chat Completions, no Responses; usar la API equivocada puede romper el formato esperado por el adaptador.
- El limite de salida de 32.768 tokens coincide con el usado en entrenamiento; recortarlo puede truncar razonamientos largos.
- La cuantizacion a 6 bits introduce una divergencia pequena pero real frente a bf16 (KL 0,0014); para maxima fidelidad el autor sugiere la build de 8 bits.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue; no debe asumirse cobertura completa de idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede inventar APIs o rutas de ficheros inexistentes.
- Solo se ha validado en Apple Silicon con MLX; el rendimiento en otras plataformas no esta documentado en esta build.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original antes de un uso comercial.
- El checkpoint publicado es el paso 90 de un entrenamiento RL; no se documentan curvas de entrenamiento ni evaluaciones de robustez fuera de los benchmarks citados.
- El repo tiene 128 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es todavia limitada.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-bf16
- Build MLX adapter (LoRA): https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Build LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Adaptador sin thinking: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
