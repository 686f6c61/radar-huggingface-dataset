# obito97/cheap-sft-a3-qwen35-9b-full-bf16

## Resumen

`obito97/cheap-sft-a3-qwen35-9b-full-bf16` es un checkpoint de ajuste fino completo (full fine-tuning) en precisión BF16 del modelo base `Qwen/Qwen3.5-9B`, desarrollado por el usuario obito97 dentro del proyecto `cheap-sft` de pmahdavi. El modelo se entrenó con TRL v1.20.0 sobre un esquema de datos y receta orientados a "agentic SFT" (ajuste supervisado para uso agéntico), con el objetivo de mejorar el comportamiento del modelo base en tareas de seguimiento de instrucciones, llamada a funciones y razonamiento matemático.

El checkpoint se presenta como un artefacto reproducible y auditable: incluye hashes de integridad, auditoría de la conversión a BF16 y un resumen completo de la ejecución de entrenamiento (456 pasos, 231,4 millones de tokens, 3 épocas, 8 GPU en FSDP2). La arquitectura es la del Qwen3.5-9B original, con capas de atención lineal (`linear_attn`) que conservan ciertos parámetros en FP32 durante la conversión.

Su relevancia radica en ser un ejemplo bien documentado de cómo un ajuste fino completo sobre un modelo de 9B puede mejorar métricas concretas (IFEval, BFCL, GSM8K) con una inversión de cómputo relativamente baja (41 minutos de pared en 8 GPU), y en servir como referencia reproducible para quien quiera replicar o adaptar la receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer con capas de atencion lineal) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (usado durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (solo BF16 full precision en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (5 shards, 427 tensores, 16,678 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen3_5ForCausalLM` del base Qwen3.5-9B. Destaca la presencia de capas de atención lineal (`linear_attn`) en varios bloques (capas 0, 1, 2, 10, 12, 13, 14, 16, 17, 18), cuyos parámetros `A_log` y `dt_bias` se mantuvieron en FP32 durante la conversión a BF16 (48 tensores en total; 379 tensores convertidos de FP32 a BF16). El checkpoint final ocupa 16,678 GiB en 5 shards, frente a los 33,356 GiB del origen FP32.

El entrenamiento fue un full fine-tuning (no LoRA/QLoRA) con TRL v1.20.0, usando FSDP2 con `FSDP_OFFLOAD_PARAMS=true` sobre 8 GPU (world size 8), a 32K de contexto. Se ejecutaron 456 pasos globales, 3 épocas, 231.425.106 tokens acumulados, con un throughput de 12.226,8 tokens/s totales (1.528,3 tokens/s por GPU) y una duración de pared de 2.470,68 segundos (~41 minutos). La eficiencia MFU fue del 27,12% y la VRAM reservada por GPU de 35,24 GiB. Los parámetros no de embedding ascienden a 6.919.565.824. La receta de datos se denomina "Solo AoPS-400 (500K S1+S2)" y está orientada a SFT agéntico.

## Capacidades

- Generación de texto conversacional en formato instructivo.
- Seguimiento de instrucciones (IFEval 91,0%/92,5% según la model card).
- Llamada a funciones / tool calling (BFCL 84,8%).
- Razonamiento matemático (GSM8K 94,7%).
- Comportamiento agéntico y razonamiento multi-paso (entrenado explícitamente con "agentic-sft").
- Capacidades multilingües: no disponibles en la información.
- Modo "thinking" / etiquetas think: no disponible en la información.
- Visión y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Agentes conversacionales con tool calling: el modelo está ajustado con SFT agéntico y alcanza 84,8% en BFCL, por lo que puede integrarse en flujos donde el LLM decide qué función invocar y con qué argumentos, por ejemplo en asistentes de automatización de tareas.
- Atención al cliente multi-turno: con 32K de contexto puede mantener conversaciones largas con historial extenso y documentos de referencia, respondiendo de forma instructiva.
- Resolución de problemas matemáticos en pipelines educativos: el 94,7% en GSM8K lo hace adecuado para tutores automáticos de aritmética de primaria/secundaria.
- Generación de código asistida con verificación: aunque no se reporta HumanEval, el ajuste agéntico y el soporte de tool calling permiten usarlo en pipelines donde el modelo propone código y llama a un ejecutor o linter.
- Evaluación de instrucciones en producción: su rendimiento en IFEval (91%/92,5%) lo hace útil como modelo de referencia para validar prompts y comparar regresiones en sistemas de instrucciones complejas.
- Base para experimentos de ajuste fino reproducible: al incluir auditoría de integridad, configuración FSDP2 y métricas de entrenamiento, sirve como punto de partida documentado para quien quiera replicar la receta en otros modelos de ~9B.
- Prototipado de asistentes con razonamiento multi-paso: el entrenamiento SFT agéntico favorece cadenas de decisión con varias llamadas a herramientas, útil en prototipos de agentes de automatización de oficina.

## Benchmarks y rendimiento

| Benchmark | Modelo ajustado | Base Qwen3.5-9B | Official |
|---|---|---|---|
| Solo AoPS-400 (500K S1+S2) | 50,25% | 47,50% | 52,75% |
| IFEval (Layer-0) | 91,0% / 92,5% | no disponible | no disponible |
| BFCL | 84,8% | no disponible | no disponible |
| GSM8K | 94,7% | no disponible | no disponible |

La model card indica que la diferencia respecto al oficial (52,75%) está dentro del intervalo de confianza para k=1. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 18 GB de pesos más overhead de activaciones y KV cache; con 32K de contexto se recomienda al menos 24 GB.
- VRAM en cuantización: no se distribuyen versiones cuantizadas en el repo; sería necesario generar GGUF/AWQ/GPTQ a partir de los safetensors BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contexto moderado; para 32K completo en BF16 se recomienda A100/H100.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con contexto reducido o cuantizando a 8 bits (no incluido en el repo).
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para safetensors BF16; llama.cpp/Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registraron 1.528,3 tokens/s por GPU y 12.226,8 tokens/s totales con 8 GPU en FSDP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obito97/cheap-sft-a3-qwen35-9b-full-bf16 | 8,95B | 32K | GSM8K 94,7%, IFEval 91%, BFCL 84,8%, AoPS-400 50,25% | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 8,95B | 32K | AoPS-400 47,50% | no disponible | Hugging Face |
| Qwen3.5-9B "Official" (referencia de la card) | 8,95B | no disponible | AoPS-400 52,75% | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si permite uso comercial; debe verificarse en el repo del modelo base Qwen3.5-9B antes de desplegar.
- Idiomas soportados no disponibles: no hay garantía documentada de rendimiento multilingüe más allá de lo que herede del base.
- Riesgo de alucinación: es un modelo de 9B ajustado con SFT; no se reportan mecanismos de mitigación como RLHF/DPO posteriores.
- El ajuste se hizo sobre un dataset específico ("Solo AoPS-400, 500K S1+S2") y 3 épocas; puede haber sobreajuste a ese dominio y degradación en tareas fuera de distribución.
- La mejora en AoPS-400 (50,25% frente a 47,50% del base) está dentro del intervalo de confianza para k=1, por lo que la ganancia no es concluyente.
- No se distribuyen cuantizaciones ni versiones GGUF; el despliegue en hardware de consumo requiere conversión manual.
- El checkpoint conserva 48 tensores en FP32 (parámetros de atención lineal) mezclados con BF16; algunas herramientas de inferencia pueden requerir configuración específica para manejar el dtype mixto.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-a3-qwen35-9b-full-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del proyecto cheap-sft: https://github.com/pmahdavi/cheap-sft
- TRL (biblioteca de entrenamiento): https://github.com/huggingface/trl
