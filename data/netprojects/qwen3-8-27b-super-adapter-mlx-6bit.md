# netprojects/Qwen3.8-27B-super-adapter-MLX-6bit

## Resumen

Qwen3.8-27B-super-adapter-MLX-6bit es una conversión a formato MLX y cuantización de 6 bits del modelo harness-hub/Qwen3.8-27B-super-adapter, publicado por el usuario netprojects. Se trata de un merge de un super-adapter LoRA sobre el modelo base Qwen/Qwen3.8-27B, un transformer multimodal de 27.781 millones de parámetros (27,8B) con encoder de visión y capa MTP (multi-token prediction) incluidos. El super-adapter combina tres especialistas de reinforcement learning orientados a agentes de programación: pi, Hermes Agent y OpenCode.

El objetivo del modelo es convertir un LLM generalista de 27B en un agente de codificación competente para entornos de terminal y resolución de issues en repositorios reales, ejecutable localmente en Apple Silicon. La conversión preserva el encoder de visión y la capa MTP, por lo que el pipeline resultante es image-text-to-text. El build de 6 bits ocupa 23,1 GB y está pensado para Macs con 48 GB de memoria unificada o más.

La relevancia de esta ficha radica en que ofrece una alternativa local y con licencia Apache 2.0 a los agentes de código en la nube, con métricas publicadas de mejora sobre el modelo base en SWE-bench Pro y Terminal-Bench 2.1, y con un compromiso explícito entre tamaño y fidelidad de cuantización documentado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con encoder de visión y capa MTP; LoRA fusionado sobre Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor menciona prompts de 8K tokens en sus pruebas de memoria) |
| Tipos de cuantizacion | 6 bits afín, group size 64 (existen builds de 2.5, 3, 4 y 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 23,1 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de 27,8B parámetros con encoder de visión y una capa MTP (multi-token prediction) que acelera la decodificación especulativa. Sobre él, harness-hub entrenó tres especialistas mediante reinforcement learning, uno por cada harness de agente (pi, Hermes Agent y OpenCode), y los fusionó en un único super-adapter LoRA con peso ½ cada uno y sin entrenamiento adicional. Esta conversión de netprojects integra el LoRA en los pesos base, convierte el resultado a MLX con mlx-vlm y cuantiza las capas lineales a 6 bits afín con group size 64.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO más allá del reinforcement learning de los especialistas. La innovación técnica destacable es doble: por un lado, la fusión de tres especialistas de RL en un solo adaptador que generaliza entre harnesses; por otro, la preservación del encoder de visión y de la capa MTP tras la cuantización, algo que muchas conversiones descartan.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable por plantilla de chat (etiquetas think).
- Codificación agéntica: resolución de issues, edición multi-archivo y ejecución de comandos en terminal.
- Tool calling y function calling en formato compatible con la API de OpenAI.
- Razonamiento multi-paso y uso de agentes con harnesses como pi, Hermes Agent y OpenCode.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de visión incluido.
- Decodificación especulativa mediante la capa MTP del modelo base.
- Capacidades multilingües: no disponible el detalle de idiomas.
- Modo thinking on/off configurable; harness-hub recomienda thinking on.

## Casos de uso

- Agente de codificación en local: servir el modelo con `mlx_lm.server` y conectarlo a pi, Hermes Agent u OpenCode para resolver issues de repositorios sin enviar código a la nube, aprovechando la licencia Apache 2.0 y los 23,1 GB del build de 6 bits.
- Automatización de tareas de terminal: el modelo está evaluado en Terminal-Bench 2.1 y reduce entre un 19% y un 48% las llamadas a herramientas por tarea con thinking on, lo que abarata bucles agénticos largos.
- Revisión de código asistida con capturas: al conservar el encoder de visión, puede recibir una imagen de un error o de una interfaz y proponer un parche en texto.
- Desarrollo en Macs de 48 GB: un equipo de una sola máquina puede ejecutar el agente con 23,4 GB de pico para prompts de 8K tokens, sin GPU dedicada.
- Prototipado de pipelines CI/CD: integración vía API compatible con OpenAI para tareas de generación de parches y verificación en entornos de integración continua.
- Investigación en fusión de adaptadores: el modelo sirve como referencia reproducible para estudiar cómo se comportan merges de especialistas de RL bajo distintos harnesses.
- Evaluación comparativa de cuantizaciones: los builds de 2.5 a 8 bits del mismo autor permiten medir el impacto de la cuantización en tareas de código y matemáticas.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el super-adapter frente al modelo base, en SWE-bench Pro (hard 51) y Terminal-Bench 2.1, con pass@1 medio:

| Configuracion | pass@1 medio | SWE-bench Pro (OpenCode) | SWE-bench Pro (Hermes Agent) | Llamadas a herramientas |
|---|---|---|---|---|
| Base, thinking on | 55,5% | 47,1% | 45,1% | referencia |
| Super-adapter, thinking on | 63,5% | 66,7% | 60,8% | 19-48% menos |
| Base, thinking off | 39,5% | no disponible | no disponible | referencia |
| Super-adapter, thinking off | 49,0% | no disponible | no disponible | 53-73% menos |

Métricas de fidelidad de la cuantización de este build (6 bits) frente a bf16:

| Metrica | Valor |
|---|---|
| Mismo siguiente token que bf16 | 99,5% |
| Divergencia KL frente a bf16 | 0,0014 |
| GSM8K (50 preguntas) | 45/50 |
| Memoria pico con prompt de 8K tokens | 23,4 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,4 GB de pico para prompts de 8K tokens; el autor recomienda Macs con 36 GB o más, y 48 GB o más para uso cómodo.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior (M-series Pro, Max o Ultra). No está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de 48 GB; los builds de 3 y 2,5 bits caben en Macs de 24 GB y el de 2,5 bits en 16 GB como configuración límite.
- Opciones de despliegue: mlx-lm (servidor compatible con OpenAI), mlx-vlm, LM Studio con backend MLX. Existe una variante GGUF del mismo autor para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada; la capa MTP del modelo base está orientada a decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-MLX-6bit | 27,8B | no disponible | Agente de código fusionado, MLX 6 bits | Apache 2.0 | Hugging Face, 204 descargas |
| Qwen3.8-27B-super-adapter-MLX-8bit | 27,8B | no disponible | Misma fusión, mayor fidelidad (99,6% mismo token) | Apache 2.0 | Hugging Face, 30,0 GB |
| Qwen3.8-27B-super-adapter-MLX-4bit | 27,8B | no disponible | Misma fusión, menor huella (16,3 GB) | Apache 2.0 | Hugging Face, 96,2% mismo token |
| Especialistas individuales (pi, Hermes, OpenCode) | 27,8B | no disponible | Un solo harness, recomendados con thinking off | Apache 2.0 | Hugging Face, builds MLX de netprojects |

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon mediante MLX; para otras plataformas hay que usar la variante GGUF del mismo autor.
- Los benchmarks publicados son del super-adapter original; no se han verificado de forma independiente en este build cuantizado.
- La cuantización a 6 bits introduce una divergencia KL de 0,0014 frente a bf16; el 0,5% de los tokens siguientes difieren, lo que puede acumularse en cadenas agénticas largas.
- El autor recomienda thinking on y hasta 32.768 tokens de salida por llamada, lo que incrementa el coste y la latencia en producción.
- No se detallan sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de código; se desconoce su rendimiento en tareas generales.
- Riesgo de alucinación en parches y comandos de terminal: conviene validar toda salida antes de ejecutarla en sistemas reales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen y los datos de entrenamiento pueden tener condiciones adicionales no detalladas aquí.
- El modelo tiene 204 descargas y 0 likes en el momento de la consulta; la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Especialista pi: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Especialista Hermes Agent: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Especialista OpenCode: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Repositorio pi: https://github.com/earendil-works/pi
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- Perfil del autor: https://huggingface.co/netprojects
