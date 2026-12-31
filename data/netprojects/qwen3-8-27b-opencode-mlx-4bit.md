# netprojects/Qwen3.8-27B-opencode-MLX-4bit

## Resumen

Qwen3.8-27B-opencode-MLX-4bit es una cuantizacion a 4 bits en formato MLX del adaptador LoRA `harness-hub/Qwen3.8-27B-opencode-adapted` fusionado sobre el modelo base `Qwen/Qwen3.8-27B`, preparada por el usuario `netprojects` para ejecucion en Apple Silicon. El adaptador original fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir al modelo en el backend del agente de programacion OpenCode en tareas de ingenieria de software y de terminal.

El paquete incluye el codificador de vision y la capa MTP de Qwen, con las capas lineales cuantizadas a 4 bits (afin de grupo 64), lo que reduce el repo a 16,3 GB. Es relevante porque permite ejecutar un modelo de 27B orientado a agentes en Macs de 32 GB de memoria unificada, con una perdida de fidelidad medida de 0,0203 de divergencia KL respecto a bf16 y un 96,7 % de coincidencia en el siguiente token frente a bf16.

El autor marca esta build como reemplazada por una variante LayerFit de 3 bits (35 % menos error KL en la misma prueba), pero la mantiene publicada para configuraciones ya existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) con capa MTP; cuantizacion MLX affine de grupo 64 |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado en la info disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (afin de grupo 64) en esta build; el repo ofrece 3, 4, 6 y 8 bits, bf16 y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 16,3 GB de repo |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revision `3756181`) sobre el que se fusiona el adaptador `harness-hub/Qwen3.8-27B-opencode-adapted` (revision `b4171c0`), entrenado con RL mediante AsyncGRPO de TRL sobre tareas de ingenieria de software y terminal. La conversion a MLX se realizo con mlx-vlm e incluye el codificador de vision y la capa MTP del modelo original; las capas lineales se cuantizaron a 4 bits con cuantizacion afin de grupo 64.

El adaptador se entreno y evaluo con el modo de razonamiento desactivado (etiquetas think desactivadas), y segun los resultados publicados por harness-hub, con thinking off mejora SWE-bench Pro (hard 51) del 35,3 % al 51,0 % y Terminal-Bench 2.1 del 46,4 % al 52,4 % frente al modelo base, igualando al base con thinking al maximo esfuerzo generando aproximadamente una sexta parte de los tokens. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y entry multimodal imagen-texto (pipeline `image-text-to-text`, con codificador de vision incluido).
- Agente de programacion: resolucion de tareas de software-engineering y terminal (entrenado y evaluado con OpenCode).
- Razonamiento con modo thinking configurable; el adaptador esta optimizado para usarlo desactivado.
- Soporte de tool calling y ejecucion multi-paso como backend de agentes (integracion documentada con OpenCode mediante servidor compatible OpenAI).
- Compatibilidad con mlx-lm (solo texto) y mlx-vlm (imagenes), y con LM Studio en formato MLX.
- Capa MTP incluida en la conversion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion local en macOS: servir el modelo con `mlx_lm.server` y conectarlo a OpenCode via API compatible OpenAI para resolver tareas de reparacion de tests y bugs de forma local; el adaptador fue entrenado especificamente para este flujo y para generar pocos tokens con thinking off.
- Automatizacion de tareas de terminal: Terminal-Bench 2.1 pasa del 46,4 % al 52,4 % frente al base, lo que lo hace util para agentes que ejecutan comandos y diagnostican entornos.
- Revisión y depuracion de codigo en entornos con restricciones de privacidad: la inferencia es 100 % local en Apple Silicon, sin enviar codigo a APIs externas.
- Asistente de desarrollo con entrada de imagenes: gracias al codificador de vision y a mlx-vlm, puede analizar capturas de errores, diagramas o interfaces junto con el codigo.
- Integracion en pipelines de CI/CD locales o pre-commit: el servidor compatible OpenAI permite invocar el modelo desde scripts para generar parches o explicar fallos antes de subir cambios.
- Prototipado de agentes multi-paso en portatiles de 32 GB: el tamano de 16,3 GB deja margen para prompts largos y el resto del sistema, lo que permite iterar sobre flujos de agente sin GPU dedicada.
- Evaluacion de fidelidad de cuantizacion: util como referencia intermedia (KL 0,0203) frente a las builds de 3, 6 y 8 bits del mismo autor para medir el impacto de la cuantizacion en tareas de codigo.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador (OpenCode, thinking off):

| Benchmark | Modelo base | Adaptador | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % | +15,7 puntos |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % | +6,0 puntos |

Fidelidad de la cuantizacion frente a bf16 (mismo test, segun el autor):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| MLX-8bit | 30,0 GB | 99,2 % | 0,0004 |
| MLX-6bit (recomendada) | 23,1 GB | 98,7 % | 0,0014 |
| MLX-4bit (esta build) | 16,3 GB | 96,7 % | 0,0203 |
| MLX-3bit | 13,8 GB | 93,4 % | 0,0812 |
| MLX-bf16 | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks del propio build cuantizado (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 16,3 GB de pesos en 4 bits; el autor recomienda Macs de 32 GB para dejar espacio a macOS y prompts largos (descarga de hasta el 60 % de la memoria).
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); no aplica a A100, H100 ni RTX 4090 en este build. Existe una version GGUF del mismo autor para llama.cpp, Ollama y LM Studio en equipos sin Apple Silicon.
- Cabe en consumer: si, en Macs de 32 GB (esta build); en Macs de 24 GB el autor recomienda 3-bit (13,1 GB LayerFit o 13,8 GB esta linea de builds); en 16 GB solo GGUF IQ2_M (10,2 GB) como opcion "stretch".
- Opciones de despliegue: mlx-lm (`mlx_lm.server`, version >=0.32.2), mlx-vlm (>=0.7.11, para imagenes), LM Studio con backend MLX, y OpenCode como cliente. Alternativa GGUF con llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-opencode-MLX-4bit (esta build) | 27B | MLX 4-bit, 16,3 GB | no disponible | Apache 2.0 | KL 0,0203; recomendada para Mac de 32 GB |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit | 27B | MLX 6-bit, 23,1 GB | no disponible | Apache 2.0 | Recomendada por el autor; KL 0,0014 |
| netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit | 27B | MLX 4-bit LayerFit | no disponible | Apache 2.0 | ~mismo tamano, 35 % menos KL que el 4-bit plano |
| Qwen/Qwen3.8-27B (base) | 27B | bf16 | no disponible | Apache 2.0 | Sin adaptador de agente; peor SWE-bench Pro y Terminal-Bench 2.1 |
| Qwen3.8-27B-opencode-adapted (GGUF del autor) | 27B | GGUF Q3_K_M a Q8_0 | no disponible | Apache 2.0 | Para llama.cpp/Ollama/LM Studio |

## Limitaciones y advertencias

- Build marcada como reemplazada por el propio autor: la LayerFit 4-bit tiene aproximadamente el mismo tamano y un 35 % menos de error KL.
- Perdida de fidelidad frente a bf16: 0,0203 de KL y 96,7 % de coincidencia en el siguiente token; puede afectar a tareas de codigo muy sensibles a tokens exactos.
- El adaptador se entreno y evaluo con thinking desactivado; usarlo con thinking activado no esta validado y puede degradar el comportamiento de agente.
- Solo Apple Silicon/MLX en este repo; no ejecutable en GPU NVIDIA/AMD sin recurrir a la version GGUF.
- Capacidades multilingues y longitud de contexto no documentadas en la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la info disponible; se aplican los del modelo base Qwen3.8-27B.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar las notas de atribucion del modelo base y del adaptador.

## Enlaces

- Modelo: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-MLX-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build sustituta LayerFit 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Version GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
- Esquema de configuracion de OpenCode: https://opencode.ai/config.json
