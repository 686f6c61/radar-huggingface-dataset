# richmondsin/grpo-posterior-pool-run-qwen3-vl-8b-thinking

## Resumen

grpo-posterior-pool-run-qwen3-vl-8b-thinking es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-8B-Thinking, publicado por el autor richmondsin (Richmond Sin Jing Xuan) en colaboración con Peilin Feng, Wenbin Wang y Soujanya Poria (Declare Lab). El modelo parte de la arquitectura Qwen3-VL de 8.767 millones de parámetros y aplica un entrenamiento con GRPO (Group Relative Policy Optimization) orientado a un problema concreto: los agentes "perezosos" que responden en contra de sus propias creencias internas y no actúan sobre lo que realmente creen. El resultado se distribuye como un modelo completo con el adaptador LoRA fusionado en los pesos.

La relevancia del modelo es principalmente de investigación: acompaña al artículo arXiv:2611.32884, que introduce RLVB (Reinforcement Learning with Verifiable Beliefs), una variante de RL con recompensas verificables que entrena al agente para actuar conforme a sus creencias. Este checkpoint concreto corresponde a una "pool run" (sin belief score, con phase_set 1200 / set_keep 800) en la actualización 50. No es un modelo de propósito general pensado para producción, sino un artefacto experimental de un laboratorio académico.

Al ser un merge de LoRA sobre el modelo base, hereda las capacidades multimodales (image-text-to-text) y el modo de razonamiento del Qwen3-VL-8B-Thinking original, con la salvedad de que las diferencias respecto al base son sutiles y limitadas a los 252 módulos LoRA fusionados. La licencia no está declarada en la información disponible, lo que supone una advertencia importante para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje con modo thinking; ajuste por LoRA fusionado |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Thinking) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el repo no declara GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Tamano del repo | 17,5 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-8B-Thinking |
| Tipo de ajuste | GRPO (RLVB), LoRA r=16, alpha=32, fusionado |
| Modulos fusionados | 252 |
| Descargas / likes | 50 / 2 |

## Arquitectura y entrenamiento

El modelo es un merge completo del adaptador LoRA sobre Qwen3-VL-8B-Thinking. La regla de fusión aplicada es `W <- W + (lora_alpha / r) * B @ A` con escala 2.0 (alpha 32 / r 16), calculada en fp32 y almacenada en bf16. Se fusionaron 252 módulos LoRA; el resto de tensores son byte-idénticos al modelo base (498 tensores verificados, 17.534.247.392 bytes totales). Los ficheros no-peso (config, tokenizer, chat template, processor configs, generation config) son los del base sin modificar. El entrenamiento usó GRPO con recompensas verificables (RLVB) en una configuración de "pool run" sin belief score, con phase_set 1200 / set_keep 800 y en la actualización 50.

La innovación técnica no está en la arquitectura (que es la del Qwen3-VL base) sino en el procedimiento de RL: RLVB entrena al agente para que sus acciones sean coherentes con sus creencias verificables, corrigiendo el comportamiento de agentes que responden en contra de lo que creen. El checkpoint es un artefacto intermedio de ese proceso, no un modelo final optimizado para tareas generales. El merge en bf16 implica que las salidas pueden diferir ligeramente del base + adaptador en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): acepta imágenes y texto y produce respuestas, heredando el modo de razonamiento del Qwen3-VL-8B-Thinking.
- Modo thinking: el modelo base emplea etiquetas think para razonamiento explícito; el ajuste GRPO se aplica sobre ese comportamiento.
- Razonamiento de agente orientado a creencias: el objetivo del entrenamiento RLVB es que el agente actúe conforme a lo que cree, reduciendo respuestas incoherentes con su estado interno.
- Capacidades de código, matemáticas y visión: no verificadas de forma independiente en este checkpoint; se heredan del base.
- Tool calling / function calling: no disponible en la información proporcionada para este checkpoint concreto.
- Soporte multilingüe: no disponible.
- Capacidades especiales (audio, vídeo): no disponible.

## Casos de uso

- Investigación en RL con recompensas verificables: reproducir o extender los experimentos de RLVB comparando este checkpoint con el base para medir el efecto del entrenamiento GRPO sobre la coherencia creencia-acción.
- Evaluación de agentes multimodales: usar el modelo en entornos donde el agente debe razonar sobre imágenes y actuar de forma consistente con su razonamiento, y medir la tasa de respuestas "perezosas" o contradictorias.
- Análisis de merges LoRA: servir como caso de estudio de fusión de adaptadores (252 módulos, verificación byte a byte de 498 tensores) para validar pipelines de merge en bf16.
- Prototipado de asistentes visuales con razonamiento: aprovechar el modo thinking del base para tareas de descripción, VQA y razonamiento sobre documentos escaneados en entornos de laboratorio.
- Benchmarking de robustez de creencias: comparar las salidas del checkpoint frente al base en tareas de consistencia interna y detección de alucinación auto-contradictoria.
- Docencia y divulgación: ejemplo didáctico de cómo un ajuste GRPO de bajo rango (r=16) modifica un modelo de 8.700 millones de parámetros sin alterar el resto de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de tareas multimodales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 17,5 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB de VRAM para bf16.
- Cuantización: no se distribuyen pesos cuantizados; para reducir VRAM habría que cuantizar manualmente (por ejemplo, a 8 bits o 4 bits) con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado, y RTX 3090 (24 GB) de forma similar.
- Despliegue: transformers (librería declarada); compatible con endpoints (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible, aunque al ser safetensors de transformers es probable que vLLM lo cargue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| grpo-posterior-pool-run-qwen3-vl-8b-thinking | 8.767 M | no disponible | no disponible | Hugging Face (50 descargas) | Ajuste GRPO de investigación |
| Qwen/Qwen3-VL-8B-Thinking | 8.767 M | no disponible | no disponible | Hugging Face (modelo base) | Base sin ajuste; referencia directa |
| Otros checkpoints RLVB del mismo autor | no disponible | no disponible | no disponible | no disponible | Variantes del mismo paper |

La comparación más directa es con el modelo base Qwen3-VL-8B-Thinking, ya que este checkpoint solo difiere en los 252 módulos LoRA fusionados. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; verificar con el autor antes de cualquier despliegue en producción.
- Modelo de investigación: es un checkpoint intermedio (update 50) de un proceso GRPO, no un modelo final pulido para tareas generales.
- Diferencias sutiles respecto al base: solo 252 módulos modificados; el resto de pesos es idéntico, por lo que las mejoras son acotadas al comportamiento de agente.
- Merge en bf16: las salidas pueden diferir ligeramente del base + adaptador en tiempo de ejecución.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni longitud de ventana en este checkpoint.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el ajuste RLVB busca reducir la incoherencia creencia-acción, pero no elimina la alucinación.
- Sesgos: no documentados; al heredar el base, arrastra los sesgos de Qwen3-VL-8B-Thinking.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base en tareas estándar.
- Tool calling y agentes multi-paso: no confirmados para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-pool-run-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Project page RLVB: https://declare-lab.github.io/RLVB/
