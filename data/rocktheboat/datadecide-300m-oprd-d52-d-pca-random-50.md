# RockTheBoat/DataDecide-300M-OPRD-D52-D-pca-random-50

## Resumen

DataDecide-300M-OPRD-D52-D-pca-random-50 es un modelo de lenguaje experimental de aproximadamente 371 millones de parámetros publicado por el usuario RockTheBoat en Hugging Face. Se trata de un fine-tuning del modelo base allenai/DataDecide-dolma1_7-300M mediante una técnica de destilación de conocimiento etiquetada como OPRD (ablation de tipo d52_ablation_pca-random), con pesos convertidos a la arquitectura Llama. El entrenamiento parte del checkpoint step42500-seed-default y emplea como profesor el checkpoint step45787-seed-default, con batch de 64 y learning rate máximo de 2e-05.

El modelo está pensado como experimento de investigación sobre destilación y ablaciones de datos, no como un modelo listo para producción. Su relevancia es metodológica: permite estudiar cómo afectan variantes concretas del proceso de destilación (en este caso, una ablación PCA-random) a la pérdida de validación en el corpus Dolma. El resultado reportado es una NLL held-out de 2.3569799 frente a 2.3606719 del modelo de partida, una mejora modesta pero medible.

Al tratarse de un artefacto experimental con cero descargas y sin model card extensa, muchos datos habituales (licencia, idiomas, cuantizaciones publicadas) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Tamano del repositorio | 0,7 GB |
| Tag de pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint allenai/DataDecide-dolma1_7-300M, un transformer decoder-only de la familia Llama con 371 millones de parámetros. Los pesos se han convertido explícitamente a la arquitectura Llama, lo que facilita su carga con implementaciones estándar de transformers y con herramientas de inferencia compatibles con Llama.

El entrenamiento es una ablación de destilación de conocimiento identificada como d52_ablation_pca-random, ejecutada desde el checkpoint step42500-seed-default y usando como profesor el checkpoint step45787-seed-default del mismo linaje DataDecide. Se empleó un batch de 64 y un learning rate máximo de 2e-05. La pérdida final de validación (NLL) sobre Dolma fue de 2.3569799, comparada con 2.3606719 del modelo inicial, lo que indica una ligera mejora tras la destilación. El código de entrenamiento está disponible en el repositorio OPRD-Link (rama 62fa848, directorio olmicro). No se documentan detalles sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva como modelo base (no instruct), sin ajuste específico para seguir instrucciones.
- Modelado de lenguaje y cálculo de perplejidad/NLL sobre corpus tipo Dolma.
- Capacidad de continuación de texto y few-shot prompting básico, propia de un modelo base de 300M.
- Soporte de tool calling: no disponible (no es un modelo instruct ni se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el entrenamiento se asocia al corpus Dolma, mayoritariamente en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso como modelo alumno o profesor en experimentos de destilación de conocimiento.

## Casos de uso

- Investigación en destilación de conocimiento: el modelo sirve como punto de comparación frente a otras ablaciones del linaje DataDecide para medir el efecto de variantes como pca-random sobre la NLL de validación.
- Estudios de escalado y ablaciones de datos: al compartir base con allenai/DataDecide-dolma1_7-300M, permite aislar el impacto del paso de destilación en experimentos controlados de scaling laws.
- Reproducción de experimentos: el código de entrenamiento publicado en OPRD-Link permite reproducir el run con batch 64 y LR 2e-05 y verificar la NLL reportada (2.3569799).
- Evaluación de conversión de arquitectura: al convertir pesos a arquitectura Llama, puede usarse para validar pipelines de conversión y carga en frameworks estándar.
- Benchmarking de modelos pequeños: como modelo base de 371M, es adecuado para pruebas de perplejidad y evaluaciones ligeras en entornos de investigación con recursos limitados.
- Fine-tuning posterior como base experimental: puede servir de punto de partida para experimentos de ajuste supervisado o destilación adicional en un entorno de laboratorio, siempre que se respete la licencia del modelo base (no disponible en esta ficha).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación (NLL) sobre Dolma:

| Metrica | Valor |
|---|---|
| NLL held-out Dolma (modelo final) | 2.3569799 |
| NLL held-out Dolma (modelo inicial, step42500-seed-default) | 2.3606719 |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB para pesos (371M × 4 bytes) más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB para pesos más overhead.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,4 GB; en 4 bits: aproximadamente 0,2 GB (cuantizaciones no publicadas, requieren conversión manual).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para inferencia lenta.
- Cabe holgadamente en GPU consumer de 8 GB o menos.
- Opciones de despliegue: transformers (carga directa en safetensors), llama.cpp u Ollama tras conversión a GGUF, vLLM y TGI para serving (compatibilidad con arquitectura Llama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DataDecide-300M-OPRD-D52-D-pca-random-50 | 371M | no disponible | no disponible | Hugging Face (0 descargas) |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M | no disponible | no disponible | Hugging Face |
| Modelos Llama de ~300-400M de la familia DataDecide | ~300M | no disponible | no disponible | Hugging Face |

La comparación directa más relevante es con su modelo base allenai/DataDecide-dolma1_7-300M: el modelo destilado mejora la NLL de validación en Dolma de 2.3606719 a 2.3569799. No se dispone de datos de benchmarks que permitan comparar con modelos de propósito general de tamaño similar (por ejemplo, Qwen2.5-0.5B o SmolLM2-360M), por lo que la comparativa de rendimiento queda no disponible.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está ajustado para instrucciones ni para uso en producción.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe verificarse la licencia del modelo base allenai/DataDecide-dolma1_7-300M antes de cualquier uso.
- Idiomas no documentados: probable sesgo hacia inglés por el corpus Dolma; rendimiento en castellano no garantizado.
- Riesgo de alucinación alto por su tamaño reducido (371M) y por ser un modelo base sin alineación.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.
- Sin cuantizaciones publicadas: el despliegue en llama.cpp u Ollama requiere conversión manual a GGUF.
- Cero descargas y cero likes: no hay evidencia comunitaria de uso ni validación externa.
- Fecha de creación futura en los metadatos (2026-12-31): posible artefacto de reloj o de la plataforma; conviene verificar la integridad del repositorio.
- No hay benchmarks estándar publicados: el único indicador de calidad es la NLL en Dolma.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D52-D-pca-random-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link, rama 62fa848, directorio olmicro): https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
