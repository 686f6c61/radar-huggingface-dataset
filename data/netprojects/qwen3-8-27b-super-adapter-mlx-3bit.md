# netprojects/Qwen3.8-27B-super-adapter-MLX-3bit

## Resumen
Qwen3.8-27B-super-adapter-MLX-3bit es una cuantizacion en 3 bits (formato MLX) del modelo Qwen3.8-27B con el super-adapter publicado por harness-hub, que fusiona en un unico LoRA tres especialistas de reinforcement learning orientados a agentes de programacion: pi, Hermes Agent y OpenCode. netprojects es el autor de esta conversion para Apple Silicon, realizada con mlx-vlm e incluyendo el codificador de vision y la capa MTP de Qwen.

El modelo resuelve el problema de ejecutar un agente de codigo multimodal de 27.000 millones de parametros en Macs con 24 GB de memoria unificada, algo imposible con el modelo en bf16 (55,6 GB). Para ello aplica cuantizacion afina de grupo 64: la mayoria de capas lineales en 3 bits y las capas mas sensibles (embeddings, capa de salida y v_proj/down_proj de las primeras y ultimas ocho capas y cada tercera capa intermedia) en 4 bits, con una media de 3,91 bits por peso y un tamano de 13,8 GB.

Es relevante porque el super-adapter reporta mejoras sustanciales frente al modelo base en tareas de agentes de programacion (SWE-bench Pro y Terminal-Bench 2.1), y esta variante permite probarlo localmente en hardware de consumo Apple con una fidelidad del 92,2% en coincidencia de siguiente token respecto a bf16. El autor advierte de que existe una version posterior (LayerFit-MLX-3bit) mas pequena y fiel, aunque esta se mantiene publicada para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8-27B (base) con LoRA fusionado (super-adapter) y capa MTP; codificador de vision incluido |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit (mayoria de capas lineales, afina, grupo 64) y 4-bit (embeddings, capa de salida y v_proj/down_proj sensibles); media de 3,91 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx / mlx-vlm); existen builds GGUF del mismo modelo en el mismo autor |

## Arquitectura y entrenamiento
La base es Qwen3.8-27B, un transformer de 27.000 millones de parametros con soporte multimodal (pipeline image-text-to-text), al que harness-hub anade un super-adapter: un unico LoRA que fusiona tres especialistas entrenados con reinforcement learning sobre distintos harness de agentes de programacion (pi y Hermes Agent en el paso 160, OpenCode en el paso 150), combinados con peso 1/2 cada uno y sin entrenamiento adicional. Sobre esa fusion, netprojects aplica la conversion a MLX con mlx-vlm, preservando el codificador de vision y la capa MTP (multi-token prediction) de Qwen.

La innovacion de esta build concreta es la cuantizacion mixta: se asignan 4 bits a las capas mas sensibles a la perdida de precision (token embedding, capa de salida y las proyecciones v_proj y down_proj de las primeras y ultimas ocho capas y de cada tercera capa intermedia) y 3 bits al resto de capas lineales, con cuantizacion afina de grupo 64. El resultado pesa 13,8 GB y mantiene un 92,2% de coincidencia de siguiente token con la referencia bf16, con una divergencia KL de 0,0885. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO empleado en el modelo base.

## Capacidades
- Generacion de texto y razonamiento, con modo de pensamiento activable mediante etiquetas think (el template de chat lo activa por defecto; harness-hub recomienda thinking on).
- Capacidades multimodales de imagen a texto: el codificador de vision esta incluido en la conversion.
- Agentes de programacion: el super-adapter fusiona especialistas RL para pi, Hermes Agent y OpenCode, con soporte de tool calling y razonamiento multi-paso.
- Reduccion de llamadas a herramientas: segun los resultados publicados, entre un 19% y un 48% menos de llamadas por tarea con thinking on, y entre un 53% y un 73% menos con thinking off.
- Prediccion multi-token (capa MTP de Qwen) incluida en la build.
- Capacidades multilingues: no disponible.

## Casos de uso
- Agente de programacion local en Mac: servir el modelo con el servidor compatible con OpenAI de mlx-lm y conectarlo a pi, Hermes Agent u OpenCode; la cuantizacion 3-bit permite ejecutar el agente completo en 24 GB de memoria unificada.
- Revision y refactorizacion de codigo asistida por agente: el super-adapter mejora SWE-bench Pro de 47,1% a 66,7% bajo OpenCode respecto al base, por lo que es adecuado para tareas de arreglo de bugs y cambios multi-archivo en repositorios reales.
- Automatizacion de terminal: con resultados superiores en Terminal-Bench 2.1 y menos llamadas a herramientas, encaja en flujos de ejecucion de comandos y scripts supervisados por agente.
- Analisis de capturas y diagramas: al incluir el codificador de vision, puede recibir imagenes (capturas de pantalla, diagramas de arquitectura) junto con texto para tareas de depuracion o documentacion.
- Prototipado offline en portatil: para desarrolladores que necesitan un agente de codigo sin conexion ni coste de API en un Mac de 24 GB, con la advertencia de calidad inferior a las builds de 4 y 6 bits.
- Evaluacion comparativa de harness: el mismo checkpoint fusionado permite medir pi, Hermes Agent y OpenCode sobre la misma base cuantizada para decidir que harness adoptar.
- Generacion de codigo en pipelines locales de CI: el servidor OpenAI-compatible de mlx-lm permite integrarlo como endpoint local en scripts de revision automatica, siempre que el entorno sea Apple Silicon.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el super-adapter frente al modelo base (SWE-bench Pro hard 51 y Terminal-Bench 2.1):

| Modo | Metrica | Base | Super-adapter |
|---|---|---|---|
| Thinking on | pass@1 medio | 55,5% | 63,5% |
| Thinking on | SWE-bench Pro (OpenCode) | 47,1% | 66,7% |
| Thinking on | SWE-bench Pro (Hermes Agent) | 45,1% | 60,8% |
| Thinking off | pass@1 medio | 39,5% | 49,0% |

Metricas de fidelidad de las builds MLX de netprojects (referencia bf16 local, no publicada):

| Build | Tamano | Coincidencia siguiente token vs bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt 8K | Memoria Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 99,5% | 0,0014 | 45/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,6% | 0,0005 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,2% | 0,0194 | 45/50 | 17,1 GB | 32 GB+ |
| MLX-3bit (esta build) | 13,8 GB | 92,2% | 0,0885 | 46/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit | 11,8 GB | 85,2% | 0,2433 | 41/50 | 13,8 GB | 24 GB+ |
| bf16 referencia | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

## Requisitos de hardware
- VRAM/memoria unificada estimada: 14,6 GB de pico con un prompt de 8K tokens; 13,8 GB de descarga.
- Hardware objetivo: Apple Silicon con 24 GB o mas de memoria unificada (recomendado por el autor para esta build). No esta pensada para GPU NVIDIA.
- Equivalente en 16 GB: el autor sugiere la build LayerFit-MLX-2.5bit (11,5 GB) o GGUF IQ2_M (10,2 GB) como configuracion "stretch", cerrando aplicaciones y ajustando `sudo sysctl iogpu.wired_limit_mb=12800`.
- Despliegue: mlx-lm (servidor compatible con OpenAI), mlx-vlm (multimodal), LM Studio en modo MLX. Para llama.cpp/Ollama/LM Studio GGUF existe una build GGUF del mismo modelo en el mismo autor (Q3_K_M de 13,5 GB para 24 GB).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-MLX-3bit (esta build) | 27B (base) | no disponible | 92,2% coincidencia vs bf16; GSM8K 46/50 | Apache 2.0 | MLX, 13,8 GB |
| Qwen3.8-27B-super-adapter-MLX-4bit | 27B (base) | no disponible | 96,2% coincidencia vs bf16; GSM8K 45/50 | Apache 2.0 | MLX, 16,3 GB |
| Qwen3.8-27B-super-adapter-MLX-6bit | 27B (base) | no disponible | 99,5% coincidencia vs bf16; GSM8K 45/50 | Apache 2.0 | MLX, 23,1 GB |
| Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit | 27B (base) | no disponible | mas cercano al original segun el autor | Apache 2.0 | MLX, 13,1 GB |
| Qwen3.8-27B-super-adapter-GGUF (Q3_K_M) | 27B (base) | no disponible | no disponible | Apache 2.0 | GGUF, 13,5 GB |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 3 bits degrada la fidelidad: 92,2% de coincidencia de siguiente token y KL de 0,0885 frente a bf16, muy por debajo de las builds de 4 y 6 bits. El propio autor recomienda la 6-bit como equilibrio y reserva la 3-bit para Macs de 24 GB.
- Build superada: existe Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit, mas pequena (13,1 GB) y mas fiel; esta se mantiene solo por compatibilidad.
- Riesgo de alucinacion y sesgos: no hay datos publicados en la informacion disponible; al ser una cuantizacion agresiva de un modelo de agentes, los errores pueden amplificarse en tareas de codigo.
- Idiomas soportados no disponibles; no se puede garantizar calidad en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adapter deben cumplir sus propias condiciones.
- Solo Apple Silicon (MLX); no hay soporte CUDA en esta build.
- En 16 GB es una configuracion "stretch" que requiere cerrar aplicaciones y limitar la longitud del prompt.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- Los resultados de benchmarks del super-adapter son los publicados por harness-hub para el adapter original; no se han medido especificamente sobre esta cuantizacion 3-bit.

## Enlaces
- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit
- Modelo base (adapter): https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendada 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit
- Build posterior LayerFit 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Especialistas MLX 6-bit: pi (https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit), Hermes Agent (https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit), OpenCode (https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit)
- Repositorios de harness: pi (https://github.com/earendil-works/pi), Hermes Agent (https://github.com/NousResearch/hermes-agent), OpenCode (https://opencode.ai)
- Perfil del autor: https://huggingface.co/netprojects
