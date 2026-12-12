# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit

## Resumen

Qwen3.8-27B-think-pi-adapted-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `netprojects` y esta pensado para ejecutar en Macs con 32 GB de memoria unificada un modelo de 27.781 millones de parametros orientado a tareas de agente de codificacion. El adaptador original fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO en TRL) dentro del agente de codificacion pi, con el modo de razonamiento activado y un limite de salida de 32.768 tokens.

La relevancia de esta build radica en que traslada a hardware de consumo Apple un modelo afinado especificamente para flujos de agente (resolucion de bugs, tareas de terminal, uso de herramientas) manteniendo el codificador de vision y la capa MTP del modelo Qwen original. Frente al adaptador sin cuantizar, la version 4-bit conserva el 96,0% de coincidencia en el siguiente token respecto a bf16, con una divergencia KL de 0,0187 y 46/50 aciertos en GSM8K (50 preguntas), a cambio de reducir el peso a 16,3 GB.

El autor marca esta build como superada por una version posterior (`LayerFit-MLX-4bit`) con bits asignados por capa, aunque la mantiene disponible para configuraciones existentes. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8) con capa MTP y codificador de vision, adaptada a MLX; el adaptador se entrena como LoRA |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card solo fija un limite de salida de 32.768 tokens) |
| Tipos de cuantizacion | 4-bit affine con group size 64 (esta build); existen builds MLX de 6-bit y 8-bit y GGUF Q4_K_M y Q6_K del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); existe tambien un adaptador LoRA MLX de 638 MB y builds GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revision `3756181`), un transformer con codificador de vision y una capa MTP (multi-token prediction) que se conserva en la conversion. Sobre esa base, harness-hub entreno un adaptador LoRA con aprendizaje por refuerzo usando AsyncGRPO de TRL, ejecutando el entrenamiento dentro del agente de codificacion pi con el modo de razonamiento activado, esfuerzo de razonamiento xhigh y un tope de 32.768 tokens de salida. Se publico el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150.

La conversion a MLX la realiza el autor de esta build con mlx-vlm, incluyendo el codificador de vision y la capa MTP, y cuantiza las capas lineales a 4 bits en modo affine con grupo de 64. El objetivo declarado del adaptador es reducir la longitud del razonamiento sin perder precision: segun harness-hub, el modelo obtiene puntuaciones equivalentes al adaptador sin modo thinking pero con aproximadamente un 42% menos de tokens de salida en SWE-bench Pro (media) y un 35% menos (mediana) en Terminal-Bench 2.1.

## Capacidades

- Generacion de texto y razonamiento explicito con etiquetas think, activable mediante `enable_thinking` en la plantilla de chat.
- Codificacion y resolucion de bugs en repositorios reales, incluyendo tareas de SWE-bench Pro.
- Ejecucion de tareas de terminal y linea de comandos (Terminal-Bench 2.1).
- Uso como agente de codificacion dentro de pi mediante API compatible con OpenAI Chat Completions.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con codificador de vision incluido en la conversion.
- Soporte de tool calling a traves del servidor OpenAI-compatible de mlx-lm.
- Razonamiento multi-paso con hasta 32.768 tokens de salida, limite con el que fue entrenado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de tests fallidos: el modelo puede recibir el contenido de un repositorio, localizar la causa de un fallo en un fichero de tests y proponer el parche, como muestra el ejemplo de la model card con `tests/test_parser.py`.
- Agente de terminal en local: integrado en pi mediante `mlx_lm.server`, puede encadenar comandos de shell para diagnostico y correccion en una maquina Apple Silicon sin enviar codigo a la nube.
- Asistente de codificacion en LM Studio: al estar en formato MLX, se carga directamente en LM Studio en Macs de 32 GB o mas, util para equipos que no quieren depender de APIs externas.
- Automatizacion de tareas de refactorizacion con contexto largo: el limite de 32.768 tokens de salida permite generar parches extensos o razonamientos largos sin truncamiento.
- Procesamiento de capturas y diagramas: al conservar el codificador de vision, puede recibir una imagen de una pantalla de error o un diagrama de arquitectura y generar codigo o explicaciones a partir de ella.
- Evaluacion de agentes en local: sirve como banco de pruebas para comparar politicas de agente (por ejemplo, con y sin thinking) sin coste de inferencia por token.
- Prototipado de pipelines de CI en Mac: se puede levantar el servidor OpenAI-compatible en un runner macOS y usarlo para pre-revisar parches antes de enviarlos a un modelo mayor en servidor.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, bajo pi, con thinking activado y un intento por tarea:

| Benchmark | Qwen3.8-27B, thinking | pi-adapted, thinking | think-pi |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5% | 74,5% | 76,5% |
| Terminal-Bench 2.1 (87 tareas) | 60,9% | 59,8% | 57,5% |

El autor indica que las diferencias no son significativas y que el beneficio principal es la reduccion de tokens de salida (42% menos en media en SWE-bench Pro y 35% menos en mediana en Terminal-Bench 2.1 frente a pi-adapted con thinking).

Fidelidad de la cuantizacion respecto a bf16, segun la model card:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico con prompt de 8K | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 98,8% | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,1% | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX-4bit (esta build) | 16,3 GB | 96,0% | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX-adapter | 638 MB | solo LoRA, para mlx-lm | — | — | — | — |

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB o mas para esta build de 4 bits (16,3 GB de pesos, 17,1 GB de pico con un prompt de 8K tokens).
- Macs de 48 GB o 64 GB: el autor recomienda las builds de 6 bits (23,1 GB) y 8 bits (30,0 GB) respectivamente.
- GPU dedicadas: no se documentan requisitos ni soporte para A100, H100 o RTX 4090; el formato MLX esta orientado a Apple Silicon.
- Cabe en Macs consumer con chip de la familia M con 32 GB de memoria unificada; no se especifican modelos concretos de chip.
- Despliegue: `mlx_lm.server` (mlx-lm >= 0.32.2) con API compatible con OpenAI Chat Completions, LM Studio en modo MLX, y mlx-lm o mlx-vlm desde Python. Para llama.cpp u Ollama existe la build GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (MLX-4bit) | 27,78B | no disponible | MLX safetensors, 16,3 GB | Apache 2.0 | 96,0% de coincidencia con bf16, 46/50 en GSM8K |
| Qwen3.8-27B-think-pi-adapted-MLX-6bit | 27,78B | no disponible | MLX safetensors, 23,1 GB | Apache 2.0 | 98,8% de coincidencia con bf16, recomendada por el autor |
| Qwen3.8-27B-think-pi-adapted-MLX-8bit | 27,78B | no disponible | MLX safetensors, 30,0 GB | Apache 2.0 | 99,1% de coincidencia con bf16, requiere 48 GB+ |
| Qwen3.8-27B-think-pi-adapted-GGUF (Q4_K_M) | 27,78B | no disponible | GGUF, 16,8 GB | Apache 2.0 | Alternativa para llama.cpp, Ollama y LM Studio no-MLX |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la informacion proporcionada para establecer una comparativa cruzada.

## Limitaciones y advertencias

- Build marcada como superada por el propio autor: existe una version posterior con cuantizacion por capa (`LayerFit-MLX-4bit`) que puede ofrecer mejor fidelidad al mismo tamano.
- La cuantizacion a 4 bits reduce la fidelidad: 96,0% de coincidencia con bf16 y KL de 0,0187, frente a 98,8% y 0,0014 de la build de 6 bits.
- El adaptador fue entrenado y evaluado con thinking activado; usarlo con thinking desactivado puede degradar el rendimiento respecto a lo publicado.
- El limite de salida de entrenamiento es de 32.768 tokens; configurar `maxTokens` por encima no esta respaldado por el entrenamiento y por debajo puede truncar el razonamiento.
- Debe usarse la API Chat Completions (`"api": "openai-completions"` en pi); el autor advierte de que no se entreno ni evaluo con la Responses API.
- Dependencia de la version de mlx-lm (>= 0.32.2) para el servidor compatible con OpenAI.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es esperable en tareas de codigo y terminal, donde conviene validar los parches con tests.
- Idiomas soportados: no disponibles; la model card esta en ingles y no detalla cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador original deben verificarse por separado; la model card no incluye clausulas adicionales.
- El pipeline declarado es image-text-to-text, pero la seccion de uso con imagenes de la model card aparece truncada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Build posterior LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Otros modelos del autor: https://huggingface.co/netprojects
