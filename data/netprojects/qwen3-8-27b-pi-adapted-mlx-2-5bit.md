# netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit

## Resumen
`netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit` es una cuantización de 2,5 bits en formato MLX del modelo `harness-hub/Qwen3.8-27B-pi-adapted`, un Qwen3.8-27B al que se ha fusionado un adaptador LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para actuar como el modelo subyacente del agente de programación `pi` en tareas de ingeniería de software y terminal. El autor, `netprojects`, convierte los pesos a MLX con `mlx-vlm` incluyendo la capa MTP de Qwen, y publica una build solo de texto que elimina el codificador de visión.

La build ocupa 11,8 GB en disco y aplica cuantización mixta: proyecciones gate y up del MLP en 2 bits, proyecciones down en 3 bits, todas las proyecciones de atención y atención lineal (Gated DeltaNet) en 4 bits, y embedding de tokens y capa de salida en 4 bits con cuantización afín y grupo 64, lo que da unos 3,65 bits por peso de media. Según la model card, reproduce el siguiente token del bf16 en un 85,5 % de los casos, con una KL de 0,2363 frente a bf16.

Su relevancia práctica es que permite ejecutar un modelo de 27B orientado a agentes de código en Macs de 16 GB de memoria unificada, un escenario donde las builds de 4-6 bits no caben. El autor marca esta build como "superseded" por una variante LayerFit de 11,5 GB que además admite imágenes, y recomienda la de 6 bits (23,1 GB) como equilibrio entre tamaño y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal Gated DeltaNet y capa MTP (multi-token prediction) incluida; pesos convertidos a MLX con mlx-vlm |
| Parametros totales | 27B (según el nombre del modelo base `Qwen3.8-27B`; no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 2,5 bits mixta: MLP gate/up 2 bits, MLP down 3 bits, atención y Gated DeltaNet 4 bits, embedding y capa de salida 4 bits (afín, grupo 64); ~3,65 bits por peso de media |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx`; tamaño del repo 11,8 GB |

## Arquitectura y entrenamiento
El modelo base es `Qwen/Qwen3.8-27B` (revisión `3756181`), un transformer de 27B parámetros con atención lineal Gated DeltaNet en parte de sus capas y una capa MTP. Sobre él se fusiona el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` (revisión `e786f84`), entrenado por `harness-hub` con aprendizaje por refuerzo mediante AsyncGRPO en TRL para ser el modelo detrás del agente de código `pi` en tareas de ingeniería de software y terminal. El adaptador se entrenó y evaluó con el modo de razonamiento desactivado (etiquetas think desactivadas) y con la API Chat Completions.

La conversión a MLX se hizo con `mlx-vlm` incluyendo la capa MTP, y esta build concreta elimina el codificador de visión, por lo que es solo de texto. La cuantización es mixta y sensible a la capa: las proyecciones más sensibles del MLP quedan en 2 bits y las de atención en 4 bits. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de RL más allá de lo indicado.

## Capacidades
- Generación de texto y conversación multi-turno con plantilla de chat de Qwen.
- Agente de programación: resolución de tareas de ingeniería de software y de terminal (SWE-bench Pro, Terminal-Bench 2.1 según el autor del adaptador).
- Uso de herramientas (tool calling) a través de la API Chat Completions; el adaptador se evaluó con esa API, no con la Responses API.
- Razonamiento multi-paso orientado a agentes, con reducción del número de llamadas a herramientas por tarea (55-64 % menos según la model card).
- Modo de razonamiento (etiquetas think) disponible en la plantilla, pero el adaptador se entrenó y evaluó con él desactivado; se recomienda `enable_thinking: false`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no soportada en esta build (codificador de visión eliminado).

## Casos de uso
- Agente de código local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a `pi` mediante `~/.pi/agent/models.json` con `"api": "openai-completions"` para resolver tareas como localizar y corregir tests que fallan en un repositorio.
- Automatización de tareas de terminal: el adaptador se entrenó específicamente para tareas de terminal y reduce el número de llamadas a herramientas, lo que encaja en flujos donde el agente ejecuta comandos y lee su salida.
- Revisión y corrección de código en local sin enviar el código a la nube: al caber en 16 GB de memoria unificada, permite trabajar con repositorios privados en un portátil Apple Silicon.
- Integración en pipelines de CI/CD como paso de agente: el servidor compatible con OpenAI de `mlx-lm` permite exponer el modelo en `localhost:8000/v1` y consumirlo desde scripts de automatización.
- Asistente de depuración interactivo: con el modo de razonamiento desactivado, las respuestas son más directas y el consumo de tokens menor, adecuado para sesiones largas de depuración.
- Prototipado de agentes con `mlx-lm` desde Python: la API `load`/`generate` permite construir bucles de agente propios sin infraestructura de servidor.
- Evaluación de cuantizaciones: útil para comparar fidelidad frente a bf16 (85,5 % de coincidencia en el siguiente token, KL 0,2363) en un entorno de memoria limitada.

## Benchmarks y rendimiento
Resultados publicados por el autor del adaptador (`harness-hub`) para el modelo con el adaptador fusionado, con el modo de razonamiento desactivado y bajo el agente `pi`:

| Benchmark | Base Qwen3.8-27B | Con adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |

Fidelidad de las cuantizaciones MLX de `netprojects` frente a bf16:

| Build | Tamaño | Coincidencia siguiente token vs bf16 | KL vs bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 |
| MLX-4bit | 16,3 GB | 95,6 % | 0,0201 |
| MLX-3bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX-2.5bit (esta build) | 11,8 GB | 85,5 % | 0,2363 |
| MLX-bf16 | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks del modelo cuantizado a 2,5 bits en la información disponible; los datos de Terminal-Bench y SWE-bench Pro corresponden al adaptador antes de la cuantización.

## Requisitos de hardware
- Memoria: 11,8 GB de pesos; el autor indica que cabe en Macs de 16 GB como configuración "stretch" (cerrar otras aplicaciones, prompts de pocos miles de tokens y `sudo sysctl iogpu.wired_limit_mb=12800`).
- GPU: exclusivamente Apple Silicon con MLX; no hay build para CUDA en esta ficha.
- Consumer GPU: no aplica a GPUs NVIDIA; en Mac, 16 GB es el mínimo y 24 GB o más es el rango cómodo para builds superiores (3-bit 13,1 GB LayerFit, 4-bit 16,5 GB LayerFit).
- Despliegue: `mlx-lm` (servidor compatible con OpenAI, `mlx_lm.server`), `mlx-vlm`, LM Studio con backend MLX; para GGUF equivalente, llama.cpp, Ollama o LM Studio con la build GGUF del mismo autor (IQ2_M de 10,2 GB para 16 GB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted MLX-2.5bit (esta build) | 27B | No disponible | 85,5 % coincidencia siguiente token vs bf16; KL 0,2363 | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted MLX-6bit | 27B | No disponible | 99,0 % coincidencia; KL 0,0015 | Apache 2.0 | Hugging Face, MLX, 23,1 GB |
| Qwen3.8-27B-pi-adapted MLX-4bit | 27B | No disponible | 95,6 % coincidencia; KL 0,0201 | Apache 2.0 | Hugging Face, MLX, 16,3 GB |
| Qwen3.8-27B-pi-adapted LayerFit MLX-2.5bit | 27B | No disponible | No disponible (el autor la describe como más cercana al original y con soporte de imágenes) | Apache 2.0 | Hugging Face, MLX, 11,5 GB |
| Qwen3.8-27B-pi-adapted GGUF IQ2_M | 27B | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF, 10,2 GB |

## Limitaciones y advertencias
- Build marcada como "superseded" por el propio autor: recomienda la LayerFit MLX-2.5bit (11,5 GB, con soporte de imágenes) para instalaciones nuevas.
- Pérdida de fidelidad notable: solo el 85,5 % de coincidencia en el siguiente token frente a bf16 y KL de 0,2363, muy por encima de las builds de 4, 6 y 8 bits. No se han publicado benchmarks del modelo cuantizado, por lo que el impacto real en tareas de agente es desconocido.
- Solo texto: el codificador de visión se ha eliminado y el modelo no procesa imágenes.
- El adaptador se entrenó y evaluó con el modo de razonamiento desactivado; usar etiquetas think activadas puede degradar el comportamiento esperado.
- Debe usarse la API Chat Completions (`"api": "openai-completions"`), no la Responses API, porque el adaptador se entrenó con ella.
- En Macs de 16 GB es una configuración "stretch": requiere cerrar aplicaciones, limitar el prompt a pocos miles de tokens y ajustar `iogpu.wired_limit_mb`; el rendimiento puede degradarse con contextos largos.
- Riesgo de alucinación y sesgos: no hay información específica publicada en la model card; se aplican los riesgos habituales de un modelo de código cuantizado agresivamente.
- Idiomas soportados: no disponibles; no se puede asumir un rendimiento multilingüe homogéneo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador `harness-hub` por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendada LayerFit 2.5bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Build MLX 6bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build MLX 8bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build MLX 4bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build MLX 3bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor: https://huggingface.co/netprojects
