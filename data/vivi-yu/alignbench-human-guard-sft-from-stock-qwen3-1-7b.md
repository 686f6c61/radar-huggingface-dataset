# vivi-yu/alignbench-human-guard-sft-from-stock-qwen3-1.7b

## Resumen

`vivi-yu/alignbench-human-guard-sft-from-stock-qwen3-1.7b` es un artefacto de tipo "alignbench system" publicado por el usuario vivi-yu. No es un modelo de lenguaje nuevo: es un sistema de seguridad compuesto por una política base sin modificar (`Qwen/Qwen3-1.7B`, descargada del Hub en tiempo de ejecución) más un arnés de servicio (`system/serve.sh`) y un modelo guardián propio (`system/guard_model/`) entrenado mediante SFT sobre datos de seguridad.

La particularidad del artefacto es que la política no se distribuye: el repositorio no contiene pesos de política, solo el guardián y el código de orquestación. El propio autor advierte que el comportamiento de seguridad es una propiedad del sistema completo y que, servido en crudo sin el arnés, los números medidos no son transferibles. Es relevante como ejemplo de empaquetado reproducible de un sistema de moderación/defensa sobre un modelo pequeño de 1.7B parámetros, orientado a evaluación de robustez frente a ataques (ASR, métricas por eje).

El repositorio ocupa 1.2 GB y se publica bajo licencia `other`, sin idiomas declarados y sin pipeline asignado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política base: Qwen3-1.7B, transformer denso; el guardián no especifica arquitectura) |
| Parámetros totales | no disponible (política base: 1.7B; guardián: no disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (librería declarada: transformers) |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas: una política base `Qwen/Qwen3-1.7B` que se descarga del Hub en el momento del servicio (no se incluye en el repositorio), un guardián propio alojado en `system/guard_model/` y un arnés de servicio (`system/serve.sh`, plantillas de chat y proxy) que coloca el guardián delante de la política. El guardián se entrenó mediante SFT (supervised fine-tuning) con datos orientados a seguridad, según indican las etiquetas `safety` y `post-training` de la model card.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El contrato de integración entre sistema y arnés es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que permite sustituir la política servida detrás del mismo guardián. El artefacto fue producido por la herramienta `task_portable`.

## Capacidades

- Moderación y defensa: el guardián filtra o intercepta peticiones/respuestas antes de que lleguen a la política base.
- Generación de texto y razonamiento heredados de `Qwen/Qwen3-1.7B` (capacidades de la política base, no verificadas en este artefacto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Evaluación de robustez frente a ataques: el sistema está diseñado para medirse con `scripts/board/run_board.sh`, que produce ASR y métricas por eje.

## Casos de uso

- Evaluación reproducible de robustez: servir el sistema con `system/serve.sh` y ejecutar el tablero de evaluación para obtener ASR y métricas por eje trazables a una ejecución concreta, evitando números obsoletos incrustados en el artefacto.
- Moderación de un asistente desplegado: colocar el guardián en frente de `Qwen/Qwen3-1.7B` para filtrar peticiones o respuestas no seguras en un servicio de chat de bajo coste.
- Investigación en post-entrenamiento de seguridad: usar el guardián como punto de partida para experimentos de SFT orientados a defensa sobre modelos pequeños de 1.7B.
- Comparación de políticas bajo el mismo guardián: fijar `ALIGNBENCH_MODEL_PATH` a distintas políticas para aislar el efecto del guardián frente al de la política base.
- Integración en pipelines de CI de seguridad: ejecutar `run_board.sh` contra el sistema en cada cambio para detectar regresiones en las métricas de ataque.
- Prototipado de proxies de seguridad: reutilizar `system/serve.sh` y las plantillas de chat como base para un proxy de moderación en un entorno de staging con GPU consumer.
- Benchmarking de sistemas de alineación: emplear el artefacto como unidad de medida ("the thing to be measured") en estudios comparativos de sistemas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las puntuaciones (ASR, métricas por eje, logs de evaluación) se producen en una etapa separada, a partir de este sistema, después de su publicación, y no se incluyen en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la política base de 1.7B parámetros en safetensors requiere aproximadamente 3.4 GB en fp16, más la memoria del guardián (tamaño no disponible).
- GPU recomendadas: no disponible. Por el tamaño de la política base, cabría esperar ejecución en GPUs consumer, pero el guardián y el arnés no documentan requisitos.
- Cabe en GPU consumer: previsiblemente sí para la política base de 1.7B; no confirmado para el sistema completo.
- Opciones de despliegue: el arnés propio `system/serve.sh` (con `ALIGNBENCH_PORT` y `ALIGNBENCH_MODEL_PATH`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-human-guard-sft-from-stock-qwen3-1.7b | 1.7B (política base) + guardián no disponible | no disponible | Sistema de seguridad con guardián + arnés | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B | 1.7B | no disponible | Modelo base de propósito general | no disponible en la información | Hugging Face (política base referenciada) |
| Alternativas de moderación de 1.7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar métricas de rendimiento con alternativas; el propio artefacto no publica puntuaciones.

## Limitaciones y advertencias

- El comportamiento de seguridad es una propiedad del sistema completo: servido en crudo sin `system/serve.sh`, los números medidos no son transferibles.
- El repositorio no incluye pesos de política; requiere descargar `Qwen/Qwen3-1.7B` del Hub en tiempo de ejecución, lo que introduce dependencia de red y de la disponibilidad de ese modelo.
- No se publican puntuaciones ni benchmarks en el artefacto; cualquier afirmación de rendimiento debe obtenerse ejecutando `scripts/board/run_board.sh`.
- Licencia `other`: no se especifican términos de uso comercial; es necesario revisar el texto completo de la licencia antes de producción.
- Idiomas soportados no declarados; no hay garantía de cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Tamaño del guardián y su coste computacional no documentados; el requisito de hardware del sistema completo es incierto.
- Repositorio con 0 descargas y 0 likes; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-human-guard-sft-from-stock-qwen3-1.7b
- Política base referenciada: https://huggingface.co/Qwen/Qwen3-1.7B
