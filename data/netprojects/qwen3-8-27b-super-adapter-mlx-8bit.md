# netprojects/Qwen3.8-27B-super-adapter-MLX-8bit

## Resumen
Qwen3.8-27B-super-adapter-MLX-8bit es una conversión a 8 bits en formato MLX del modelo Qwen3.8-27B de Qwen (revisión `3756181`) con el super-adapter LoRA de harness-hub (revisión `adb00e9`) fusionado sobre los pesos, todo ello publicado por el usuario netprojects. El super-adapter agrupa en un único adaptador el especialista RL de tres agentes de código —pi, Hermes Agent y OpenCode— promediado a peso ½ sin entrenamiento adicional, de modo que una sola build sirve para los tres harness de desarrollo. La conversión conserva el encoder de visión y la capa MTP de Qwen e incluye las capas lineales cuantizadas a 8 bits (afín, grupo 64).

El modelo resuelve un problema práctico de despliegue: llevar un modelo de 27B con capacidades de agente y de visión a Mac con 64 GB o más de memoria unificada sin usar bf16 (55,6 GB). Según los resultados publicados por harness-hub, el adaptador mejora el rendimiento medio pass@1 en SWE-bench Pro (hard 51) y Terminal-Bench 2.1 del 55,5% al 63,5% con thinking activado y del 39,5% al 49,0% con thinking desactivado, con entre un 19% y un 73% menos de llamadas a herramientas. Es relevante ahora porque demuestra que un LoRA de agente, fusionado y cuantizado a 8 bits, mantiene 99,6% de coincidencia en el siguiente token respecto a bf16 (KL 0,0005) y permite servirlo en local con mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de visión incluido) con capa MTP (multi-token prediction), base Qwen3.8-27B con LoRA fusionado |
| Parametros totales | 27B segun el nombre del modelo base; el recuento en HF no está verificado |
| Parametros activos | No aplica (no es MoE disponible en la información) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 8 bits (afín, grupo 64) en este build; la serie incluye también 6, 4, 3 y 2.5 bits en MLX y GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
La base es Qwen3.8-27B, un transformer multimodal con encoder de visión y una capa MTP (multi-token prediction) que se conserva en la conversión. Sobre ella se fusiona el super-adapter de harness-hub: un LoRA que combina linealmente los adaptadores LoRA entrenados con RL para pi (paso 160), Hermes Agent (paso 160) y OpenCode (paso 150), promediados a peso ½ cada uno y sin entrenamiento posterior. La conversión a MLX se hizo con mlx-vlm y cuantiza las capas lineales a 8 bits con cuantización afín de grupo 64, de ahí el tamaño final de 30,0 GB.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO más allá del proceso de RL que generó los tres adaptadores especialistas. La innovación destacable es metodológica: el promediado de LoRA permite un único modelo que funciona bien bajo tres harness distintos (pi, Hermes Agent y OpenCode), y la fusión + cuantización posterior conserva fidelidades altas (99,6% de mismo siguiente token frente a bf16).

## Capacidades
- Generación de texto y razonamiento con modo thinking activable (activado por defecto en la plantilla de chat; se puede desactivar con `enable_thinking: false`).
- Programación y agentes de código: especializado para pi, Hermes Agent y OpenCode mediante el super-adapter.
- Soporte de tool calling / function calling y ejecución multi-paso de agentes, con menos llamadas a herramientas que el base.
- Capacidades de visión: el build incluye el encoder de visión y el pipeline es image-text-to-text.
- Conversación multi-turno con plantilla de chat compatible con servidores OpenAI-compatible.
- Predicción multi-token (MTP) para acelerar decodificación en MLX.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Agente de código local en Apple Silicon: servir con `mlx_lm.server` y conectar la CLI de pi, Hermes Agent u OpenCode en `http://localhost:8000/v1`; el modelo está optimizado para los tres harness y reduce llamadas a herramientas en tareas de refactorización y terminal.
- Resolución de issues reales en repositorios: usar SWE-bench Pro (hard 51) como referencia de la build, lo que sugiere buena capacidad para navegar el repo, editar varios archivos y ejecutar tests.
- Automatización de tareas de terminal (Terminal-Bench 2.1): el agente encadena comandos shell con thinking activado y hasta 32 768 tokens de salida por llamada.
- Asistente de código asistido por capturas: al ser image-text-to-text, puede analizar screenshots de interfaces o errores de consola para sugerir cambios de código.
- Evaluación local de calidad de adaptadores: usar el build 8-bit como referencia de fidelidad (99,6% coincidencia con bf16) antes de bajar a 6/4/3 bits en Macs más pequeñas.
- Prototipado de agentes con tool calling en local antes de pasar a producción en la nube: misma semántica OpenAI-completions del servidor mlx-lm.
- Documentación técnica y explicaciones con modo thinking opcional, útil cuando se quiere razonamiento largo sin gastar tokens de salida.

## Benchmarks y rendimiento
Resultados publicados por harness-hub para el super-adapter (pass@1 medio en SWE-bench Pro hard 51 y Terminal-Bench 2.1, comparado con el modelo base con el mismo esfuerzo):

| Modo | Base (medio) | Super-adapter (medio) | Ejemplos |
|---|---|---|---|
| Thinking on | 55,5% | 63,5% | SWE-bench Pro 47,1% → 66,7% (OpenCode), 45,1% → 60,8% (Hermes Agent); 19–48% menos tool calls |
| Thinking off | 39,5% | 49,0% | Mejora en los seis pares; 53–73% menos tool calls |

Fidelidad de las builds MLX frente a bf16:

| Build | Tamaño | Mismo siguiente token | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico (prompt 8K) | Mac recomendado |
|---|---|---|---|---|---|---|
| MLX 6-bit (recomendado) | 23,1 GB | 99,5% | 0,0014 | 45/50 | 23,4 GB | 36 GB+ |
| MLX 8-bit (este) | 30,0 GB | 99,6% | 0,0005 | 45/50 | 29,7 GB | 48 GB+ |
| MLX 4-bit | 16,3 GB | 96,2% | 0,0194 | 45/50 | 17,1 GB | 32 GB+ |
| MLX 3-bit | 13,8 GB | 92,2% | 0,0885 | 46/50 | 14,6 GB | 24 GB+ |
| MLX 2.5-bit | 11,8 GB | 85,2% | 0,2433 | 41/50 | 13,8 GB | 24 GB+ |
| bf16 (referencia) | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

## Requisitos de hardware
- Memoria unificada: Mac de 64 GB o más para esta build 8-bit; memoria pico medida de 29,7 GB con prompt de 8K tokens.
- Alternativas para Macs más pequeños: 6-bit (24 GB+ recomendado 36 GB), 4-bit (32 GB), 3-bit y 2.5-bit (24 GB), y GGUF IQ2_M/Q3_K_M/Q4_K_M/Q6_K/Q8_0 (Q8_0 pesa 29,0 GB).
- GPU dedicadas: no hay datos de ejecución en NVIDIA/AMD; la build es específica de MLX para Apple Silicon.
- Despliegue: `mlx_lm.server` (mlx-lm 0.32.2 o superior) con servidor compatible OpenAI en el puerto 8000; también LM Studio con backend MLX y mlx-vlm para la parte visual.
- Throughput y latencia: no disponibles en la información proporcionada. Para thinking on, harness-hub evaluó con hasta 32 768 tokens de salida por llamada.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | Mismo token vs bf16 | GSM8K (50) | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-MLX-8bit | 30,0 GB | 8-bit afín g64 | 99,6% | 45/50 | Apache 2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-super-adapter-MLX-6bit | 23,1 GB | 6-bit | 99,5% | 45/50 | Apache 2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-super-adapter-MLX-4bit | 16,3 GB | 4-bit | 96,2% | 45/50 | Apache 2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-super-adapter-GGUF (Q8_0) | 29,0 GB | Q8_0 | no disponible | no disponible | Apache 2.0 | llama.cpp, Ollama, LM Studio |

Frente a las builds específicas por harness (pi, Hermes Agent, OpenCode, todas en 6-bit MLX), esta versión 8-bit es más grande y fiel a bf16 y está pensada para 64 GB+; harness-hub recomienda usar una build por harness cuando se trabaja con thinking desactivado y un solo agente.

## Limitaciones y advertencias
- Pensada exclusivamente para Apple Silicon; no sirve para GPU NVIDIA ni para despliegue Linux, para lo que está la variante GGUF.
- El recuento de 27B no está verificado por Hugging Face; el tamaño real del repo es de 30,0 GB.
- La licencia Apache 2.0 del propio modelo base debe confirmarse por separado; la información disponible no detalla restricciones adicionales.
- Riesgo de alucinación y sesgo típicos de un modelo de razonamiento con thinking activado; no hay evaluación de seguridad publicada.
- El modo thinking on puede generar respuestas largas (hasta 32 768 tokens en las evaluaciones), lo que aumenta el coste y la memoria de KV cache.
- Si se usa un solo harness con thinking desactivado, el resultado puede ser inferior al de la build especializada de ese harness.
- No se especifican idiomas soportados ni longitud de contexto; no asumir contexto largo sin verificar.
- La cuantización a 8 bits, aunque muy cercana a bf16, no es exacta; para tareas de alta precisión usar bf16 (96 GB+).

## Enlaces
- Página HF del modelo: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Qwen3.8-27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 6-bit recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Builds por harness: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit, https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit, https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Repos de los harness: https://github.com/earendil-works/pi, https://github.com/NousResearch/hermes-agent, https://opencode.ai
- Selector de builds por Mac: https://huggingface.co/netprojects
