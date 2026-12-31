# netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit

## Resumen

Qwen3.8-27B-hermes-adapted-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen3.8-27B con el adaptador LoRA de Hermes fusionado, publicada por el usuario netprojects para ejecucion en Apple Silicon. El modelo base es Qwen/Qwen3.8-27B (revision 3756181) y el adaptador proviene de harness-hub/Qwen3.8-27B-hermes-adapted (revision 09fb741), entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL, LoRA de rango 32 y alpha 64, checkpoint en el paso 160 de 1000 planificados) para actuar como backend de Hermes Agent en tareas de ingenieria de software y terminal.

La cuantizacion se aplica a las capas lineales en 4 bits con cuantizacion afin y tamano de grupo 64, e incluye el codificador de vision y la capa MTP de Qwen. El repositorio ocupa 16,3 GB y esta pensado para Macs de 32 GB o mas, con un pico de memoria medido de 17,1 GB con un prompt de 8K tokens. Es relevante porque permite ejecutar localmente en Apple Silicon un modelo orientado a agentes de programacion con resultados publicados en SWE-bench Pro y Terminal-Bench 2.1, sin depender de infraestructura en la nube.

El autor advierte de que existe una version mejorada (LayerFit-MLX-4bit) con un error KL un 34 % inferior en la misma prueba, aunque esta build se mantiene publicada para configuraciones ya existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capa MTP; pesos cuantizados en MLX |
| Parametros totales | 27B (segun el nombre del modelo; no se detalla el recuento exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se mencionan pruebas con prompts de 8K tokens) |
| Tipos de cuantizacion | 4-bit afin, grupo 64 (esta build); el autor publica ademas 2.5-bit, 3-bit, 6-bit, 8-bit y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx-vlm) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con codificador de vision y una capa MTP (multi-token prediction) que se conserva en la conversion. Sobre el se fusiona el adaptador LoRA de harness-hub, entrenado mediante aprendizaje por refuerzo con AsyncGRPO en TRL (rango 32, alpha 64, checkpoint en el paso 160 de 1000 previstos) para optimizar el comportamiento como agente de software y terminal dentro de Hermes Agent. La conversion a MLX se realizo con mlx-vlm e incluye tanto el codificador de vision como la capa MTP.

La cuantizacion aplicada en esta build es de 4 bits con cuantizacion afin y grupo de 64 sobre las capas lineales. Segun las mediciones del autor, esta build conserva el 96,1 % de coincidencia en el siguiente token respecto a bf16, con un KL de 0,0192 frente a bf16 y 43/50 aciertos en GSM8K (50 preguntas). El adaptador se entreno y evaluo con el modo de razonamiento desactivado (etiquetas think desactivadas), por lo que se recomienda mantenerlo apagado.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text, con codificador de vision incluido).
- Agente de programacion: resolucion de tareas de ingenieria de software y uso de terminal, con resultados publicados en SWE-bench Pro (hard 51) y Terminal-Bench 2.1.
- Uso como backend de Hermes Agent mediante servidor compatible con la API de OpenAI de mlx-lm.
- Capacidad de razonamiento con modo thinking, aunque el adaptador fue entrenado y evaluado con thinking desactivado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible.

## Casos de uso

- Agente de programacion local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a Hermes Agent permite resolver tareas de edicion de codigo y terminal sin salir del equipo, aprovechando el entrenamiento especifico del adaptador para ese flujo.
- Automatizacion de tareas de terminal: el adaptador mejora Terminal-Bench 2.1 de 44,7 % a 58,8 % frente al modelo base, lo que lo hace adecuado para scripts de administracion y diagnostico en entornos controlados.
- Asistente de desarrollo integrado en LM Studio: al ser un formato MLX compatible con LM Studio, se puede usar como chat con vision para revisar capturas de errores o diagramas junto con codigo.
- Revision de codigo con contexto visual: la inclusion del codificador de vision permite adjuntar capturas de interfaces o diagramas de arquitectura y pedir analisis o correcciones.
- Prototipado de agentes con API compatible con OpenAI: el servidor de mlx-lm expone una API que permite integrar el modelo en harness propios sin adaptar el codigo cliente.
- Evaluacion de cuantizaciones en Apple Silicon: esta build sirve como referencia intermedia (4 bits) para comparar fidelidad y memoria frente a las variantes de 3, 6 y 8 bits del mismo autor.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (harness-hub) bajo Hermes Agent con thinking desactivado:

| Benchmark | Modelo base | Qwen3.8-27B-hermes-adapted |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % |

El adaptador usa menos del 40 % de los turnos del modelo base en las tareas que ambos resuelven y aproximadamente la mitad de tokens generados. Con thinking desactivado iguala al modelo base con thinking en esfuerzo maximo (xhigh) usando entre 3,5 y 4,4 veces menos tokens.

Metricas de fidelidad de esta build concreta (4 bits) frente a bf16:

| Metrica | Valor |
|---|---|
| Mismo siguiente token que bf16 | 96,1 % |
| KL frente a bf16 | 0,0192 |
| GSM8K (50 preguntas) | 43/50 |
| Pico de memoria con prompt de 8K tokens | 17,1 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,3 GB de pesos; pico medido de 17,1 GB con prompt de 8K tokens; el autor recomienda un Mac de 32 GB o mas.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 32 GB o superior; no aplica a GPU NVIDIA en este formato.
- Cabe en GPU de consumo: si, en Macs de 32 GB; las variantes de 3 y 2.5 bits caben en Macs de 24 GB (y 2.5 bits como opcion limite en 16 GB).
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI), mlx-vlm, LM Studio (backend MLX); el autor publica tambien builds GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50) | Pico de memoria (8K) | Mac sugerido |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 98,5 % | 0,0015 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,2 % | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-4bit (esta build) | 16,3 GB | 96,1 % | 0,0192 | 43/50 | 17,1 GB | 32 GB+ |
| MLX-3bit | 13,8 GB | 91,7 % | 0,0824 | 45/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit | 11,8 GB | 85,4 % | 0,2461 | 44/50 | 13,8 GB | 24 GB+ |
| MLX-bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |
| MLX-adapter (LoRA) | 638 MB | LoRA solo para mlx-lm | sobre cualquier build MLX de Qwen3.8-27B | - | - | - |

Ademas, el autor referencia Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit como build mejorada, con un error KL un 34 % inferior al 4-bit simple en la misma prueba y tamano similar.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con thinking desactivado; activar el modo thinking puede degradar el comportamiento esperado.
- Es una cuantizacion de 4 bits: pierde un 3,9 % de coincidencia en el siguiente token y presenta un KL de 0,0192 frente a bf16, con un rendimiento inferior a las builds de 6 y 8 bits.
- El autor recomienda como build principal la LayerFit-MLX-4bit, con un error KL un 34 % inferior; esta build se mantiene solo por compatibilidad.
- El checkpoint del adaptador corresponde al paso 160 de 1000, por lo que el entrenamiento no esta completo.
- Existe riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador pueden tener condiciones adicionales no detalladas aqui.
- Restriccion practica de memoria: en Macs de 16 GB la build de 4 bits no es viable; el autor sugiere 2.5 bits o GGUF IQ2_M como alternativa limite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendada (6 bits): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build mejorada LayerFit 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- Perfil del autor: https://huggingface.co/netprojects
