# netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit

## Resumen

Qwen3.8-27B-think-pi-adapted-MLX-4bit es una cuantización a 4 bits en formato MLX del adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted`, fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. Lo publica el usuario `netprojects`, que se dedica a producir builds optimizados para Apple Silicon a partir de modelos de terceros. El adaptador original lo entrenó harness-hub mediante aprendizaje por refuerzo (AsyncGRPO con TRL) dentro del agente de programación pi, con el modo de razonamiento activado y un límite de salida de 32.768 tokens.

El objetivo del adaptador es mejorar el comportamiento del modelo como agente de código: resolver tareas de ingeniería de software de varios pasos, usar herramientas y terminal, y razonar de forma extensa antes de actuar. Según la model card, el adaptador consigue puntuaciones equivalentes al modelo base y al adaptador sin thinking en SWE-bench Pro y Terminal-Bench 2.1, pero con entre un 35 % y un 42 % menos de tokens de salida, lo que reduce coste y latencia en despliegues agénticos.

Esta build concreta cuantiza las capas lineales a 4 bits (afín, grupo 64) e incluye el codificador de visión y la capa MTP de Qwen, por lo que mantiene el pipeline image-text-to-text. Ocupa 16,3 GB en disco y está pensada para Macs de 32 GB de memoria unificada. El autor la marca como superada por una build posterior (LayerFit) y mantiene la ficha solo por compatibilidad con instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8) con capa MTP y codificador de visión, adaptado mediante LoRA y cuantizado en MLX |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la card menciona prompts de 8K tokens en las pruebas de memoria y un límite de salida de 32.768 tokens) |
| Tipos de cuantizacion | 4 bits afín con grupo de 64 en capas lineales; existen builds del mismo autor en 6 bits, 8 bits, bf16 y solo LoRA |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); también hay una variante GGUF publicada por el mismo autor |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8 con 27,78 mil millones de parámetros, al que se le añade un codificador de visión (pipeline image-text-to-text) y una capa MTP (multi-token prediction) que se conserva en esta conversión. Sobre ese base, harness-hub entrenó un adaptador LoRA con aprendizaje por refuerzo usando AsyncGRPO en TRL, dentro del agente de programación pi, con el modo thinking activado, esfuerzo de razonamiento xhigh y un tope de 32.768 tokens de salida. Se liberó el checkpoint del paso 90, elegido entre los pasos 70, 90, 120 y 150.

La conversión a MLX la realizó netprojects con mlx-vlm, incluyendo el codificador de visión y la capa MTP. En esta build las capas lineales se cuantizan a 4 bits en modo afín con tamaño de grupo 64, lo que reduce el peso a 16,3 GB. La model card reporta métricas de fidelidad frente a bf16: 96,0 % de coincidencia en el siguiente token, KL de 0,0187 y 46/50 aciertos en GSM8K con 50 preguntas, frente a 45/50 del bf16 de referencia. El pico de memoria con un prompt de 8K tokens es de 17,1 GB.

## Capacidades

- Generación de texto y razonamiento extenso con modo thinking activado (etiquetas think), entrenado específicamente para esfuerzo de razonamiento alto.
- Programación y resolución de tareas de ingeniería de software: el adaptador se entrenó dentro de un agente de código y se evalúa en SWE-bench Pro y Terminal-Bench 2.1.
- Uso de herramientas y terminal dentro de un bucle agéntico (harness pi), con soporte de la API Chat Completions de OpenAI.
- Razonamiento multi-paso y planificación de tareas largas, con hasta 32.768 tokens de salida.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión incluido en la conversión.
- Capacidades matemáticas básicas verificadas en GSM8K (46/50 en esta cuantización).
- Multilingüismo: no disponible en la información proporcionada.
- Integración con mlx-lm, mlx-vlm, LM Studio (MLX) y servidor compatible con OpenAI de mlx-lm.

## Casos de uso

- Agente de código autónomo en local: servir el modelo con `mlx_lm.server` y conectarlo a pi mediante la API Chat Completions para que resuelva tareas como localizar y corregir tests fallidos, con razonamiento largo pero un 42 % menos de tokens que el adaptador sin thinking en SWE-bench Pro.
- Reparación de bugs en un repositorio: el modelo puede leer el árbol de ficheros, ejecutar la suite de tests y proponer parches en varios pasos, aprovechando el entrenamiento con feedback de terminal (Terminal-Bench 2.1).
- Asistente de terminal para operaciones de sistema: dado que fue entrenado dentro de un agente que ejecuta comandos, encaja en flujos de diagnóstico y automatización de shell en máquinas de desarrollo.
- Desarrollo en Mac sin GPU dedicada: con 16,3 GB de pesos y 17,1 GB de pico con prompt de 8K, cabe en un Mac de 32 GB de memoria unificada, lo que permite trabajar con un modelo de 27B en portátiles Apple Silicon.
- Revisión de código con contexto visual: al conservar el codificador de visión, puede recibir capturas de pantalla de errores, diagramas o interfaces junto con el código para tareas de depuración.
- Prototipado de pipelines agénticos: útil para probar harness, plantillas de chat y bucles de tool calling en local antes de mover la carga a infraestructura mayor, gracias a su compatibilidad con la API de OpenAI.
- Evaluación de cuantizaciones: sirve como referencia práctica para medir la degradación de un modelo de 27B a 4 bits (96 % de coincidencia con bf16, KL 0,0187) en tareas de código y matemáticas.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador (thinking activado, un intento por tarea):

| Benchmark | Qwen3.8-27B thinking | pi-adapted thinking | think-pi (este adaptador) |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 74,5 % | 74,5 % | 76,5 % |
| Terminal-Bench 2.1 (87 tareas) | 60,9 % | 59,8 % | 57,5 % |

El autor indica que las diferencias no son significativas y que el adaptador llega a esas cifras con aproximadamente un 42 % menos de tokens de salida en SWE-bench Pro (media) y un 35 % menos (mediana) en Terminal-Bench 2.1.

Métricas de fidelidad de la cuantización frente a bf16:

| Build | Tamano | Coincidencia siguiente token vs bf16 | KL vs bf16 | GSM8K (50 preguntas) | Pico de memoria, prompt 8K | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit | 23,1 GB | 98,8 % | 0,0014 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 | 44/50 | 29,7 GB | 48 GB+ |
| MLX-4bit (esta build) | 16,3 GB | 96,0 % | 0,0187 | 46/50 | 17,1 GB | 32 GB+ |
| MLX-bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

## Requisitos de hardware

- VRAM o memoria unificada: 16,3 GB de pesos; pico de 17,1 GB con un prompt de 8K tokens. El autor recomienda un Mac con 32 GB o más.
- GPU: no aplica CUDA; el formato MLX está pensado para Apple Silicon (serie M). No hay datos publicados de despliegue en A100, H100 o RTX 4090 para esta build.
- En GPU de consumidor tipo RTX: no disponible para MLX; el mismo autor publica una variante GGUF (Q4_K_M de 16,8 GB) para llama.cpp, Ollama y LM Studio, que sí podría ejecutarse en GPUs con suficiente VRAM.
- Opciones de despliegue: `mlx_lm.server` (compatible con OpenAI, requiere mlx-lm >= 0.32.2), mlx-lm en Python, mlx-vlm para entrada de imagen, LM Studio con backend MLX y el agente pi como cliente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit | 27,78 B | No disponible | SWE-bench Pro 76,5 %; Terminal-Bench 2.1 57,5 % | Apache 2.0 | Hugging Face, formato MLX |
| netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit | 27,78 B | No disponible | Misma base; 98,8 % coincidencia con bf16, GSM8K 46/50 | Apache 2.0 | Hugging Face, MLX, 23,1 GB |
| harness-hub/Qwen3.8-27B-think-pi-adapted (bf16) | 27,78 B | No disponible | SWE-bench Pro 76,5 %; Terminal-Bench 2.1 57,5 % | Apache 2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.8-27B (base, thinking) | 27,78 B | No disponible | SWE-bench Pro 74,5 %; Terminal-Bench 2.1 60,9 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Build superada: el propio autor indica que existe una build posterior (LayerFit-MLX-4bit) con bits elegidos por capa; esta se mantiene solo por compatibilidad.
- Pérdida de fidelidad por cuantización: 96,0 % de coincidencia con bf16 y KL de 0,0187, superior al de las builds de 6 y 8 bits; puede degradar tareas sensibles a precisión.
- Dependencia del modo thinking: el adaptador se entrenó y evaluó con thinking activado; usarlo con thinking desactivado puede alejarse del comportamiento esperado.
- API concreta: fue entrenado y evaluado a través de Chat Completions, no de la Responses API; usar otra interfaz puede alterar los resultados.
- Contexto máximo no documentado en la información disponible, lo que impide garantizar comportamiento en ventanas muy largas.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe más allá del inglés usado en los benchmarks.
- Riesgo de alucinación inherente a los modelos generativos, agravado en tareas agénticas donde el modelo ejecuta comandos: conviene sandbox y revisión humana de acciones destructivas.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original antes de redistribuir.
- El formato MLX limita el despliegue a Apple Silicon; para CUDA o CPU hay que recurrir a la variante GGUF del mismo autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build posterior recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-bf16
- Adaptador LoRA en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-adapter
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
