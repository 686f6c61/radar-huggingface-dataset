# obito97/cheap-sft-a3-qwen35-9b-lora-r64

## Resumen

`obito97/cheap-sft-a3-qwen35-9b-lora-r64` es un adaptador LoRA (PEFT) de rango 64 entrenado sobre el modelo base `Qwen/Qwen3.5-9B` mediante el framework `TRL v1.20.0` y el pipeline de SFT de bajo coste `pmahdavi/cheap-sft`. El adaptador se ha entrenado con SFT agéntico en configuración FSDP2 sobre 8 GPUs, acumulando 243,8 millones de tokens en 315 pasos y 3 épocas. El objetivo es ajustar un modelo de 9B para tareas de razonamiento y uso de herramientas (tool calling, agentes) sin reentrenar el modelo completo.

El artefacto pertenece a una familia de experimentos ("Anchor #3 SmolSwarm-9B") que comparan adaptadores LoRA de rango 64 frente al modelo base y a una referencia oficial en benchmarks de razonamiento y agentes. El adaptador incluye una auditoría de integridad de pesos y una advertencia explícita sobre cómo servirlo en vLLM 0.32.0 sin fusionar los pesos.

Es relevante porque documenta un flujo reproducible de SFT agéntico de bajo coste con métricas de entrenamiento completas (MFU, tokens/s, VRAM) y porque expone un problema real de compatibilidad entre LoRA sin fusionar y la arquitectura `Qwen3_5ForConditionalGeneration` en vLLM, que ignora silenciosamente los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B) + adaptador LoRA PEFT |
| Parametros totales | 6.919.565.824 parametros no-embedding en el modelo base; adaptador LoRA con 496 tensores (248 tensores `lora_b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el checkpoint fusionado se genera en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA; 0,7 GB en el repo) |

Configuración del adaptador: `r=64`, `alpha=128`, módulos objetivo `out_proj`, `in_proj_qkv`, `q_proj`, `in_proj_z`, `k_proj`, `in_proj_b`, `gate_proj`, `up_proj`, `down_proj`, `o_proj`, `in_proj_a`, `v_proj`.

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B`, un transformer denso de aproximadamente 6,92 mil millones de parámetros no-embedding. El LoRA de rango 64 con alpha 128 se inserta en 12 tipos de módulos lineales, incluyendo las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las proyecciones del bloque MLP (`gate_proj`, `up_proj`, `down_proj`) y las proyecciones internas específicas de Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que indica que el modelo base incorpora bloques con proyecciones internas adicionales (probablemente de atención lineal o híbrida).

El entrenamiento se realizó con `TRL v1.20.0` en el pipeline `pmahdavi/cheap-sft`, en modo LoRA con FSDP2 sobre 8 GPUs (`world_size: 8`), 315 pasos globales, 3 épocas y 243.788.709 tokens acumulados. El run se ejecutó en 10.321,76 segundos (unas 2,87 horas) con 2.019 tokens/s por GPU y 16.151,9 tokens/s totales, 26,87% de MFU y 18,36 GiB de VRAM asignada por GPU (22,31 GiB reservada). El dataset de SFT se describe como "Solo AoPS-400 (500K S1+S2)" en la comparativa de benchmarks, es decir, un subconjunto de 400 problemas de AoPS con 500K tokens de fases S1 y S2. La auditoría de integridad reporta 496 tensores totales, 248 tensores `lora_b`, norma L2 de `lora_b` de 11,154 y norma L2 total de 74,886.

## Capacidades

- Generación de texto y razonamiento ajustado mediante SFT agéntico.
- Resolución de problemas matemáticos y de competición (evaluado en AoPS-400 y GSM8K).
- Razonamiento científico de nivel avanzado (evaluado en GPQA Diamond).
- Seguimiento de instrucciones (evaluado en IFEval).
- Tool calling y function calling (evaluado en BFCL, con 86,0%).
- Comportamiento agéntico y razonamiento multi-paso, objetivo declarado del entrenamiento (`agentic-sft`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Agentes con tool calling en producción: el adaptador está entrenado específicamente para SFT agéntico y obtiene 86,0% en BFCL, por lo que es adecuado para asistentes que deben invocar funciones, APIs o herramientas de forma fiable en flujos multi-paso.
- Razonamiento matemático asistido: con 92,0% en GSM8K y 50,00% en AoPS-400, puede emplearse en tutores o sistemas de resolución de problemas de matemáticas de competición donde se requiera justificación paso a paso.
- Evaluación de modelos base frente a adaptadores: sirve como referencia reproducible (run `a3_qwen35_9b_lora_r64_fsdp2`) para comparar el efecto de un LoRA r=64 sobre Qwen3.5-9B en tareas de razonamiento y agentes.
- Investigación en SFT de bajo coste: el pipeline `pmahdavi/cheap-sft` y las métricas de entrenamiento (MFU, tokens/s, VRAM) permiten reproducir y auditar el coste de un ajuste agéntico sobre un modelo de 9B.
- Filtrado de respuestas en pipelines de datos: el adaptador puede usarse para generar o puntuar soluciones candidatas en tareas de matemáticas y ciencia antes de pasarlas a un modelo mayor.
- Asistente científico interno: con 79,7% en GPQA Diamond, es utilizable en entornos de investigación para preguntas de física, química y biología de nivel de posgrado, siempre con verificación humana.
- Base para fine-tuning posterior: al ser un adaptador LoRA sobre Qwen3.5-9B, puede fusionarse en BF16 y servir como punto de partida para ajustes específicos de dominio sin partir del modelo base.

## Benchmarks y rendimiento

| Benchmark | Adaptador (Anchor #3) | Base Qwen3.5-9B | Referencia oficial |
|---|---|---|---|
| AoPS-400 (500K S1+S2) | 50,00% | 47,50% | 52,75% |
| IFEval (Layer-0) | 83,0% / 86,1% | no disponible | no disponible |
| GPQA Diamond | 79,7% ± 2,5% | no disponible | no disponible |
| BFCL | 86,0% | no disponible | no disponible |
| GSM8K | 92,0% | no disponible | no disponible |

Nota del autor: la diferencia en AoPS-400 frente a la referencia oficial (50,00% vs 52,75%) queda dentro del intervalo de confianza para k=1.

## Requisitos de hardware

- VRAM para inferencia del modelo base Qwen3.5-9B fusionado en BF16: aproximadamente 18-20 GB, más overhead de contexto KV.
- VRAM para el adaptador LoRA sin fusionar: el repo ocupa 0,7 GB en disco; en inferencia se suma a la del modelo base.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 24 GB para el modelo fusionado en BF16 o cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB con cuantización (GGUF 4-8 bits) o en BF16 con contexto reducido.
- Opciones de despliegue: vLLM 0.32.0 solo tras fusionar el adaptador en un checkpoint BF16 independiente con `scripts/training/merge_lora.py`; llama.cpp/Ollama requieren también un GGUF derivado del checkpoint fusionado. El autor advierte que vLLM 0.32.0 ignora silenciosamente los pesos LoRA sin fusionar en `Qwen3_5ForConditionalGeneration`.
- Latencia y throughput de entrenamiento: 2.019 tokens/s por GPU, 16.151,9 tokens/s totales en 8 GPUs, 46,42 s por paso, 26,87% de MFU. No se han publicado cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obito97/cheap-sft-a3-qwen35-9b-lora-r64 | LoRA r=64 sobre 9B (6,92B no-embedding) | no disponible | AoPS-400 50,00%, GSM8K 92,0%, BFCL 86,0% | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | AoPS-400 47,50% | no disponible | Hugging Face |
| Referencia oficial Qwen3.5-9B | 9B | no disponible | AoPS-400 52,75% | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (adaptadores LoRA agénticos sobre modelos de 9B).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base sin consultar la licencia de Qwen3.5-9B.
- Riesgo de alucinación inherente a modelos de 9B en tareas de razonamiento y ciencia; los benchmarks reportados tienen intervalos de confianza (GPQA Diamond ± 2,5%) y no garantizan fiabilidad en producción.
- El adaptador no supera a la referencia oficial en AoPS-400 (50,00% frente a 52,75%), aunque la diferencia está dentro del intervalo de confianza para k=1.
- Advertencia crítica de despliegue: no servir el LoRA sin fusionar en vLLM 0.32.0 con `Qwen3_5ForConditionalGeneration`; los pesos se ignoran sin aviso. Es obligatorio fusionar con `scripts/training/merge_lora.py` antes de servir.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe más allá del modelo base.
- Longitud de contexto no documentada; el entrenamiento usó secuencias de 49K según la nota del run, pero no se especifica la ventana de inferencia.
- Sin descargas ni likes en el momento de la consulta: el artefacto no tiene validación comunitaria.
- El dataset de entrenamiento es un subconjunto pequeño (AoPS-400, 500K tokens), lo que limita la generalización fuera de dominios matemáticos y agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-a3-qwen35-9b-lora-r64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del pipeline de entrenamiento: https://github.com/pmahdavi/cheap-sft
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
