# netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit

## Resumen

Qwen3.8-27B-pi-adapted-MLX-8bit es una conversión a formato MLX de 8 bits del adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted`, un fine-tuning por refuerzo (AsyncGRPO con TRL) del modelo base `Qwen/Qwen3.8-27B` orientado a tareas de ingeniería de software y uso de terminal. El adaptador se ha fusionado con el modelo base original y se ha convertido con mlx-vlm, incluyendo el codificador de visión y la capa MTP (multi-token prediction) de Qwen. Lo publica el usuario `netprojects` como parte de una familia de builds MLX y GGUF con distintos niveles de cuantización.

El modelo resuelve un problema concreto: convertir un LLM generalista de 27.800 millones de parámetros en un agente de código local que pueda ejecutarse en Apple Silicon con una fidelidad casi idéntica a bf16 (99,1% de coincidencia en el siguiente token y KL de 0,0004 frente a bf16). Con 30,0 GB de pesos en disco, está pensado para Macs de 64 GB o más, y se sirve mediante `mlx_lm.server` con una API compatible con OpenAI Chat Completions.

Es relevante ahora porque demuestra que un adaptador entrenado específicamente para un harness de agentes (pi) puede mejorar sustancialmente el rendimiento en tareas de terminal y SWE sin reentrenar el modelo completo, y porque la cuantización MLX de 8 bits preserva prácticamente toda la calidad del modelo original, algo crítico cuando el modelo se usa como agente autónomo que ejecuta comandos y edita ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) Qwen3.8 con capa MTP, adaptada a MLX |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (esta build); familia completa: 2.5-bit, 3-bit, 4-bit, 6-bit, 8-bit, bf16 y adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx; también disponible en GGUF en otros repos del autor |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal con codificador de visión y una capa MTP (multi-token prediction) que acelera la decodificación. Sobre él se aplicó un LoRA entrenado por harness-hub con aprendizaje por refuerzo (AsyncGRPO en TRL) para convertirlo en el modelo que impulsa el agente de código pi en tareas de ingeniería de software y terminal. El adaptador se fusionó con el modelo base (revisión `e786f84` del adaptador y `3756181` del base) y se convirtió a MLX con mlx-vlm, preservando el codificador de visión y la capa MTP.

La cuantización de esta build es affine de 8 bits con group size 64, aplicada solo a las capas lineales. Según la model card, conserva el 99,1% de coincidencia en el siguiente token respecto a bf16, con una divergencia KL de 0,0004, lo que la sitúa como la build más fiel al modelo original dentro de la familia (solo superada por bf16). El tokenizador y la plantilla de chat son los del adaptador original, sin cambios, manteniendo el mismo vocabulario y formato de tool calls que Qwen3.8.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Comprensión de imágenes (pipeline image-text-to-text): puede analizar capturas de pantalla, errores de terminal y diagramas.
- Agente de código y terminal: entrenado específicamente para resolver tareas de SWE y operar en shell, con reducción del 55-64% en llamadas a herramientas por tarea.
- Tool calling / function calling con el formato de Qwen3.8, compatible con la API Chat Completions de OpenAI.
- Razonamiento multi-paso y uso de agentes (harness pi).
- Modo thinking desactivable mediante `enable_thinking` en la plantilla de chat; el adaptador fue entrenado y evaluado con thinking off.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de código local en Mac: servir el modelo con `mlx_lm.server` y conectarlo al harness pi para que resuelva tareas de reparación de bugs y edición de ficheros en el propio portátil, sin enviar código a la nube. El adaptador fue entrenado exactamente para este flujo.
- Automatización de terminal: el modelo puede interpretar la salida de comandos, diagnosticar fallos y proponer o ejecutar correcciones, gracias al entrenamiento específico en Terminal-Bench y a la reducción de llamadas a herramientas.
- Revisión de código asistida por visión: usar mlx-vlm para pasar capturas de pantalla de errores de CI o de terminal y pedir al modelo que identifique la causa y sugiera un parche.
- Integración en pipelines de CI/CD locales: desplegar el servidor OpenAI-compatible en una máquina Apple Silicon y lanzar el agente sobre repositorios para tareas de mantenimiento repetitivas (actualización de dependencias, corrección de tests).
- Asistente de desarrollo en LM Studio: cargar la build MLX directamente en LM Studio (soporte MLX) para disponer de un agente de código con tool calling en el escritorio.
- Prototipado de agentes con mlx-lm: usar la API de Python (`mlx_lm.load` y `generate`) para experimentar con el modelo en scripts de investigación sobre agentes y razonamiento multi-paso.
- Análisis de documentación técnica con imágenes: extraer información de diagramas de arquitectura o capturas de paneles de error combinando el codificador de visión con el razonamiento del modelo.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador (bajo pi, con thinking off), comparados con el modelo base:

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5% | 55,8% | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4% | 62,7% | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64% menos | reducción |

Fidelidad de la cuantización respecto a bf16:

| Build | Tamano | Coincidencia siguiente token | KL vs bf16 |
|---|---|---|---|
| 8-bit (esta) | 30,0 GB | 99,1% | 0,0004 |
| 6-bit | 23,1 GB | 99,0% | 0,0015 |
| 4-bit | 16,3 GB | 95,6% | 0,0201 |
| 3-bit | 13,8 GB | 91,4% | 0,0884 |
| 2.5-bit | 11,8 GB | 85,5% | 0,2363 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,0 GB de pesos; recomendado un Mac con 64 GB o más para dejar margen a macOS y prompts largos.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 64 GB o superior. No está pensado para GPUs NVIDIA/AMD.
- Cabe en consumer GPU: sí, en Macs de 64 GB o más. Para Macs de 48 GB existe la build de 6-bit (23,1 GB, recomendada); para 32 GB la de 4-bit (16,5 GB); para 24 GB la de 3-bit (13,1 GB); para 16 GB la de 2,5-bit (11,5 GB, con `iogpu.wired_limit_mb`).
- Opciones de despliegue: `mlx_lm.server` (API OpenAI-compatible), mlx-lm en Python, mlx-vlm para visión, LM Studio con soporte MLX. Para llama.cpp/Ollama existe la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-MLX-8bit (esta build) | 27,8 B | no disponible | Agente de código/terminal, multimodal, MLX 8-bit | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.8-27B (base) | 27,8 B | no disponible | LLM multimodal generalista | Apache 2.0 (según base) | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted (adaptador) | 27,8 B + LoRA | no disponible | Adaptador RL para pi | Apache 2.0 | Hugging Face |
| netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit | 27,8 B | no disponible | Misma familia, 6-bit (recomendada) | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking off; activar el modo thinking puede degradar el rendimiento esperado en tareas de agente.
- Requiere usar la API Chat Completions (`"api": "openai-completions"`), no la Responses API, para reproducir el comportamiento entrenado.
- Exclusivo para Apple Silicon con MLX; no es portable a CUDA sin recurrir a la variante GGUF o al modelo base.
- Con 30,0 GB de pesos, necesita un Mac de 64 GB o más; en configuraciones menores hay que bajar a 6-bit, 4-bit o inferiores, con pérdida de fidelidad progresiva.
- Riesgo de alucinación inherente a los LLM, especialmente en tareas de código donde puede proponer parches plausibles pero incorrectos; conviene validar con tests.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el modelo base Qwen3.8 es multilingüe, pero no se detalla en esta ficha.
- Longitud de contexto: no disponible; conviene consultar la model card del modelo base antes de usarlo con prompts muy largos.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador y el modelo base pueden tener condiciones adicionales que deben verificarse en sus repositorios originales.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Build 6-bit (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Perfil del autor: https://huggingface.co/netprojects
