# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B-MP-GGUF es una cuantización de precisión mixta (mixed precision) del modelo Qwen4-35B-A3B desarrollado por Qwen (Alibaba), publicada por el usuario steampunque en Hugging Face. Se trata de un modelo de arquitectura híbrida con mezcla de expertos (MoE) que combina capas de atención con capas de espacio de estados (SSM), orientado a tareas de razonamiento, conversación y procesamiento multimodal (visión y texto). La cuantización emplea niveles distintos por capa (desde Q4_K hasta Q6_K) para reducir el tamaño a unos 34,5 GB y permitir su ejecución completamente descargada en una GPU de 24 GB de VRAM.

El modelo base cuenta con 56.376.690.560 parámetros totales según los pesos en safetensors, aunque el nombre comercial indica 35B con 3B activos por token (MoE). Incluye una torre de visión y un tensor de embeddings por capa de aproximadamente 20B parámetros (~10 GB) que debe residir en RAM para un rendimiento adecuado. Soporta una ventana de contexto máxima de 1.048.576 tokens (1M) sin recurrir a YARN, lo que lo sitúa en la gama alta de contexto largo.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de consumo (por ejemplo, dos RTX 4070) mediante cuantización agresiva y decodificación especulativa con un modelo borrador Qwen3 0.6B, alcanzando velocidades de generación de 30 a 60 tokens por segundo según la configuración. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y capas SSM (modelo base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (MoE, según denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) sin YARN |
| Tipos de cuantizacion | Precisión mixta por capa: Q4_K, Q5_K, Q6_K, Q8_0, F16, F32; embeddings por capa en Q4_0; embedding de tokens Q5_K; salida Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para la torre de visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención con capas de espacio de estados (SSM), organizadas en una pila de 41 capas según la definición de cuantización por capa del autor (índices 0 a 40). La componente MoE activa aproximadamente 3B parámetros por token, lo que reduce el coste computacional en inferencia pese al tamaño total de 56B parámetros. Incluye una torre de visión con su proyector multimodal (mmproj) y una capa MTP (multi-token prediction) de unos 0,5B parámetros. El tensor de embeddings por capa, de unos 20B parámetros (~10 GB), es una innovación destacable que debe cargarse en RAM para un rendimiento óptimo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El autor menciona que el modelo base es un "moe RL model" con capacidad de visión, lo que sugiere un ajuste por refuerzo, pero no se detallan los pormenores. La cuantización de precisión mixta fue optimizada para lograr una tasa de éxito cercana al 100% en un conjunto curado de prompts de razonamiento con muestreo determinista voraz (greedy). Se documenta un problema de SEGV al fusionar qkv en la conversión, parcheado en un PR de llama.cpp.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) que el modelo decide activar o no según el prompt.
- Procesamiento multimodal: entrada de imágenes y texto mediante la torre de visión y el proyector mmproj incluidos en el repositorio.
- Razonamiento matemático y lógico, evaluado favorablemente en un conjunto curado de prompts (falló solo uno según el autor).
- Generación de código y soporte de tool calling / function calling (implícito en la denominación de modelo conversacional y compatible con endpoints, aunque no se detalla explícitamente).
- Capacidades de agente y razonamiento multi-paso, con soporte de decodificación especulativa mediante modelo borrador (Qwen3 0.6B) y rollback de contexto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Modo de pensamiento controlable mediante inyección de tokens de inicio y fin de bloque think.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, recordando interacciones previas y documentación de producto sin truncar el historial, lo que reduce la pérdida de información en diálogos largos.
- Análisis de documentos extensos con imágenes: gracias a la torre de visión y al contexto de 1M tokens, puede procesar informes, contratos o manuales con figuras intercaladas y responder preguntas sobre su contenido en una sola pasada.
- Generación de código en producción: su naturaleza conversacional y compatibilidad con endpoints permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests o explicación de errores, con la ventaja de ejecutarse en hardware de consumo.
- Asistente de razonamiento con modo think: para problemas matemáticos o lógicos complejos, se puede forzar el bloque de pensamiento inyectando la etiqueta de inicio, obteniendo cadenas de razonamiento detalladas antes de la respuesta final.
- Despliegue en estaciones de trabajo con dos GPU de consumo: con dos RTX 4070 (24 GB en total) y offload de expertos a CPU, se alcanzan 45-60 tokens por segundo, lo que lo hace viable para prototipado y desarrollo local sin infraestructura de datacenter.
- Procesamiento por lotes de documentación multimodal: mediante llama.cpp con --lazy-mode off y 48 GB de RAM recomendados, se pueden mmap el modelo y procesar grandes volúmenes de imágenes y texto en servidores con GPU modesta (8-12 GB VRAM).
- Investigación en decodificación especulativa: el modelo soporta rollback de contexto y MTP, lo que permite experimentar con modelos borrador (Qwen3 0.6B) para acelerar la generación, un caso de uso relevante para investigadores en eficiencia de inferencia.

## Benchmarks y rendimiento

El autor proporciona datos de rendimiento en tokens por segundo (tps) para distintas configuraciones de hardware, pero no benchmarks estándar como MMLU, HumanEval o GSM8K. Se incluye la perplejidad (PPL) de la cuantización Q4_E_H (7,5) frente a Q4_K_M (no reportada).

| Configuración | QKV | NKV | ND | Gen tps | Comentario |
|---|---|---|---|---|---|
| 4070 + 9900K, offload CPU expertos | F16 | 360k+ | 0 | 30 | |
| 4070 + 9900K, offload CPU expertos | Q8_0 | 600k+ | 0 | 29 | |
| 2x4070 (RPC) | F16 | 32k+ | 0 | 45 | ~1/2 velocidad de Qwen3.6 35B A3B por lecturas de embeddings por capa en RAM |
| 2x4070 (RPC) + torre de visión | F16 | 32k+ | 0 | 45 | |
| 2x4070 (RPC) | Q8_0 | 64k+ | 0 | 44 | |
| 2x4070 (RPC) + especulación | F16 | 8k | 4 | 60 | Configuración especulativa más rápida |
| 2x4070 (RPC) + especulación | F16 | 8k | 2 | 55 | Ahorra memoria de rollback |
| 2x4070 (RPC) + especulación | Q8_0 | 10k | 2 | 55 | |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GB para ejecución completamente descargada (Q4_E_H) con espacio para torre de visión y contexto; configuraciones con Q8_0 en KV cache requieren más VRAM para contextos largos.
- GPU recomendadas: 2x RTX 4070 (12 GB cada una) mediante RPC para 45-60 tps; una RTX 4090 (24 GB) para ejecución completa; A100 o H100 para mayor throughput y contextos de 1M tokens.
- Cabe en GPU de consumo: sí, en RTX 4070 (12 GB) con offload de expertos a CPU (30 tps) o en 2x RTX 4070 (45-60 tps). También podría funcionar en GPU de 8-12 GB con 32 GB de RAM, aunque no ha sido probado.
- RAM del sistema: 48 GB recomendados para mmap sin estrés; 128 GB en la configuración de pruebas del autor.
- Opciones de despliegue: llama.cpp (con --lazy-mode off para cargar embeddings en RAM), servidor compatible con endpoints, offload de expertos con -ot exps=CPU -ngl 99. No se mencionan vLLM, TGI ni Ollama explícitamente.
- Latencia y throughput: 30 tps en 4070 + 9900K con offload de expertos; 45 tps en 2x4070 sin especulación; 60 tps con especulación (ND=4). La velocidad se ve limitada por las lecturas de embeddings por capa desde RAM (~1/2 de Qwen3.6 35B A3B).

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MP-GGUF (esta ficha) | 56,4B | ~3B | 1M | Apache 2.0 | GGUF en HF |
| Qwen3.6 35B A3B (mencionado por el autor) | ~35B | ~3B | No disponible | No disponible | No disponible |
| Qwen3 0.6B (usado como borrador) | 0,6B | 0,6B | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada. El autor compara cualitativamente la velocidad con Qwen3.6 35B A3B, indicando que esta cuantización es aproximadamente la mitad de rápida debido a las lecturas de embeddings por capa en RAM.

## Limitaciones y advertencias

- El modelo puede caer en sobrepensamiento (overthinking) o quedarse atrapado hablando consigo mismo en prompts donde no está seguro de la respuesta; se recomienda inyectar tokens de inicio y fin de bloque think para controlarlo.
- Errata documentada: el modelo tiene problemas mezclando tokens entre idiomas (la model card se corta en este punto, sin detallar el alcance).
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- La cuantización Q4_E_H es agresiva (mínimo Q4_K por capa) y puede degradar ligeramente la calidad frente al modelo base en F16; la PPL reportada es de 7,5, sin comparación directa con el original.
- Requiere cargar el tensor de embeddings por capa (~10 GB) en RAM para buen rendimiento; sin --lazy-mode off el rendimiento se degrada.
- La decodificación especulativa y la funcionalidad MTP no han sido evaluadas en upstream llama.cpp; el rollback de contexto aumenta los requisitos de VRAM.
- Problema de SEGV al fusionar qkv en la conversión, parcheado en un PR específico de llama.cpp; versiones sin el parche pueden fallar al cargar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener términos adicionales no detallados en esta información.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- El repositorio tiene 0 likes y 4999 descargas, lo que sugiere validación comunitaria limitada.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de llama.cpp con parche SEGV: https://github.com/ggml-org/llama.cpp/pull/33853
