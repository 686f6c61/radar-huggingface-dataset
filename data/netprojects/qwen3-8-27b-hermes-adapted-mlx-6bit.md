# netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit

## Resumen

Qwen3.8-27B-hermes-adapted-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon del adaptador LoRA de tipo Hermes publicado por harness-hub, fusionado sobre el modelo base Qwen/Qwen3.8-27B. Lo desarrolla el usuario netprojects, que se limita a convertir y cuantizar el modelo fusionado a formato MLX mediante mlx-vlm, incluyendo el codificador de vision y la capa MTP (multi-token prediction) de Qwen. El resultado ocupa 23,1 GB y esta pensado para ejecutarse en Macs con 36 GB de memoria unificada o mas.

El modelo base Qwen3.8-27B es un transformer multimodal de 27.781.427.952 parametros (unos 27,8 mil millones) con capacidad image-text-to-text. Sobre el se aplico un LoRA de rango 32 y alpha 64, entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) durante 160 de los 1000 pasos previstos, para convertir el modelo en el motor detras de Hermes Agent en tareas de ingenieria de software y uso de terminal. El adaptador mejora SWE-bench Pro (hard 51) del 29,4% al 43,1% y Terminal-Bench 2.1 del 44,7% al 58,8% respecto al modelo base, con menos del 40% de los turnos y aproximadamente la mitad de tokens generados.

La relevancia de esta ficha concreta es practica: es la compilacion recomendada por el autor para Macs de 48 GB, con un 98,5% de coincidencia en el siguiente token respecto a bf16 y una divergencia KL de solo 0,0015, lo que permite ejecutar localmente un agente de codigo de 27B con contexto largo sin GPU dedicada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP, base Qwen3.8-27B; adaptador LoRA fusionado |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no especificada en la informacion; Hermes Agent exige al menos 64.000 tokens |
| Tipos de cuantizacion | 6-bit affine, group size 64 (existen builds 8-bit, 4-bit, 3-bit, 2.5-bit, bf16 y LoRA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revision 3756181), un transformer de unos 27,8 mil millones de parametros con codificador de vision y una capa MTP para prediccion multi-token. Sobre el se fusiono el adaptador harness-hub/Qwen3.8-27B-hermes-adapted (revision 09fb741), un LoRA de rango 32 y alpha 64 entrenado con AsyncGRPO dentro de TRL, es decir, aprendizaje por refuerzo, con un checkpoint tomado en el paso 160 de 1000 planificados. El entrenamiento se oriento a tareas de ingenieria de software y operacion de terminal, y se evaluo con el modo de razonamiento desactivado.

La conversion a MLX la realiza netprojects con mlx-vlm, preservando el codificador de vision y la capa MTP. En esta compilacion de 6 bits las capas lineales se cuantizan de forma afin con grupo de 64, lo que reduce el peso a 23,1 GB. El autor documenta la fidelidad de la cuantizacion: 98,5% de coincidencia con el siguiente token de bf16, KL de 0,0015 frente a bf16 y 46/50 en GSM8K con 50 preguntas. El adaptador original se entreno con thinking off, y el autor recomienda mantener ese modo al servir el modelo.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Comprension de imagenes y texto (pipeline image-text-to-text), con codificador de vision incluido en el build MLX.
- Ejecucion de tareas de ingenieria de software: localizacion y correccion de bugs, modificacion de repositorios y ejecucion de tests.
- Uso de terminal y herramientas de linea de comandos, optimizado para el bucle de agente de Hermes Agent.
- Soporte de agentes multi-paso con uso eficiente de turnos: segun el autor, menos del 40% de los turnos del modelo base en las tareas que ambos resuelven.
- Generacion de tokens mas contenida: aproximadamente 2 veces menos tokens generados que el base, y entre 3,5 y 4,4 veces menos que el base con esfuerzo xhigh.
- Modo de razonamiento configurable mediante plantilla de chat, aunque el adaptador se entreno y evaluo con thinking off.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no se detalla de forma explicita, pero el uso como backend de Hermes Agent implica integracion con herramientas.

## Casos de uso

- Agente de correccion de bugs en local: sirviendo el modelo con `mlx_lm.server` y conectandolo a Hermes Agent, se le puede pedir que localice por que fallan los tests de un fichero concreto y aplique el parche, como en el ejemplo de la model card. El ajuste por RL sobre tareas de SWE lo hace adecuado para este bucle.
- Automatizacion de tareas de terminal: el incremento en Terminal-Bench 2.1 (44,7% a 58,8%) lo hace util para scripts de administracion, gestion de ficheros, ejecucion de comandos y verificacion de resultados en macOS.
- Asistente de codigo integrado en el IDE o en LM Studio: al estar disponible en formato MLX y ser compatible con LM Studio, puede usarse como autocompletado y chat de codigo en un Mac de 48 GB sin enviar codigo a la nube.
- Revision de pull requests con contexto largo: con al menos 64.000 tokens de contexto requeridos por Hermes Agent, puede analizar repositorios completos, diffs extensos y trazas de error en una sola sesion.
- Analisis de capturas y diagramas: gracias al pipeline image-text-to-text, puede interpretar capturas de pantalla de errores, diagramas de arquitectura o imagenes de documentacion tecnica junto al codigo.
- Prototipado de agentes de investigacion: su eficiencia en tokens (menos turnos y menos generacion) reduce el coste y la latencia en bucles de razonamiento largos ejecutados en local.
- Entornos con requisitos de privacidad: al ejecutarse integramente en Apple Silicon con licencia Apache 2.0, encaja en equipos que no pueden enviar codigo propiedad de la empresa a APIs externas.

## Benchmarks y rendimiento

Datos publicados por el autor del adaptador y por el cuantizador. No se dispone de otros benchmarks en la informacion proporcionada.

| Benchmark / metrica | Modelo base | Hermes-adapted (thinking off) |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4% | 43,1% |
| Terminal-Bench 2.1 | 44,7% | 58,8% |
| Turnos usados (tareas resueltas por ambos) | referencia | menos del 40% del base |
| Tokens generados | referencia | aprox. 2 veces menos que el base; 3,5-4,4 veces menos que el base en xhigh |

Fidelidad de la cuantizacion de este build (6-bit):

| Metrica | Valor |
|---|---|
| Tamano | 23,1 GB |
| Coincidencia con siguiente token de bf16 | 98,5% |
| KL frente a bf16 | 0,0015 |
| GSM8K (50 preguntas) | 46/50 |
| Memoria pico con prompt de 8K tokens | 23,4 GB |
| Memoria de Mac sugerida | 36 GB o mas |

## Requisitos de hardware

- Memoria: 23,1 GB de pesos; memoria pico de 23,4 GB con un prompt de 8.000 tokens; el autor recomienda un Mac con 36 GB o mas (la tabla de seleccion lo situa en el tramo de 48 GB).
- Plataforma: exclusivamente Apple Silicon; requiere la libreria MLX (mlx-lm, mlx-vlm o LM Studio en modo MLX). No esta pensado para GPU NVIDIA.
- Cabe en Macs de 48 GB con holgura; en 36 GB funciona segun el autor; para 32 GB existe el build de 4 bits (16,3 GB) y para 24 GB los de 3 bits (13,8 GB) y 2,5 bits (11,8 GB).
- Despliegue: `mlx_lm.server` con endpoint compatible con OpenAI, LM Studio con backend MLX, y uso desde Python con `mlx_lm.load` y `generate`. Existe una variante GGUF del mismo autor para llama.cpp, Ollama y LM Studio en formato GGUF.
- Contexto operativo: Hermes Agent necesita al menos 64.000 tokens de contexto; el modelo debe servirse con `--chat-template-args '{"enable_thinking": false}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit | 27,8B | no disponible (Hermes exige 64K) | MLX safetensors, 6-bit, 23,1 GB | Apache 2.0 | Build recomendado para Mac de 48 GB; 98,5% de coincidencia con bf16 |
| netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit | 27,8B | no disponible | MLX, 8-bit, 30,0 GB | Apache 2.0 | Mas fiel a bf16 (99,2%, KL 0,0004); requiere 48 GB o mas |
| netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit | 27,8B | no disponible | MLX, 4-bit, 16,3 GB | Apache 2.0 | Para Macs de 32 GB; 96,1% de coincidencia, KL 0,0192 |
| harness-hub/Qwen3.8-27B-hermes-adapted | 27,8B | no disponible | safetensors (adaptador LoRA) | Apache 2.0 | Adaptador original sin cuantizar; requiere fusion con el base |
| Qwen/Qwen3.8-27B | 27,8B | no disponible | safetensors bf16 | no disponible en la informacion | Modelo base sin el ajuste por RL para agentes |

## Limitaciones y advertencias

- El adaptador se entreno con thinking off; activar el modo de razonamiento puede degradar el comportamiento esperado y aumentar el consumo de tokens.
- El checkpoint del LoRA corresponde al paso 160 de 1000 planificados, por lo que el ajuste por RL esta incompleto segun la propia model card.
- La cuantizacion a 6 bits introduce una divergencia pequena pero real: 1,5% de tokens distintos respecto a bf16 y KL de 0,0015; en tareas de codigo largas el efecto puede acumularse.
- La informacion no detalla sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad; deben asumirse los riesgos habituales de un modelo ajustado con RL sobre tareas de terminal, incluida la ejecucion de comandos potencialmente destructivos si el agente no esta supervisado.
- Riesgo de alucinacion en APIs, rutas de ficheros y comandos no vistos durante el entrenamiento; conviene validar la salida antes de ejecutarla en produccion.
- Idiomas soportados no documentados; no hay garantia de calidad fuera del ingles tecnico empleado en el entrenamiento.
- Dependencia de hardware Apple Silicon: no es desplegable en GPU NVIDIA con este formato; para esos entornos hay que recurrir al build GGUF o al adaptador original.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen y el adaptador deben verificarse por separado; la informacion no aclara las condiciones del base.
- El contexto maximo no se especifica; solo se indica el minimo de 64.000 tokens que exige Hermes Agent.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Adaptador LoRA para MLX: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Script de instalacion de Hermes Agent: https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh
