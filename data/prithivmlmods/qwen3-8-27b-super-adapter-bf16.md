# prithivMLmods/Qwen3.8-27B-super-adapter-bf16

## Resumen

Qwen3.8-27B-super-adapter-bf16 es un checkpoint autónomo en BF16 publicado por prithivMLmods que fusiona el adaptador LoRA harness-hub/Qwen3.8-27B-super-adapter dentro del modelo base Qwen/Qwen3.8-27B. El objetivo es ofrecer un modelo servible en cualquier motor de inferencia que no soporte LoRA, sin necesidad de cargar el adaptador por separado. No se ha realizado entrenamiento adicional: el merge concatena tres adaptadores especialistas entrenados con AsyncGRPO para los agentes pi, Hermes Agent y OpenCode en entornos Harbor/OpenEnv sobre tareas de ingeniería de software y terminal.

El modelo conserva la arquitectura del base Qwen3.8-27B (familia qwen3_5, transformer denso con soporte de multi-token prediction) y sus 27.781.427.952 parámetros. La relevancia actual reside en que empaqueta en un único checkpoint de pesos densos una especialización orientada a agentes de código, con mejoras reportadas en SWE-bench Pro y Terminal-Bench 2.1, y con reducción del número de llamadas a herramientas por tarea.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card del autor; los datos no confirmados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5), con tensores MTP (multi-token prediction) preservados |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, repo de 55.6 GB) |

## Arquitectura y entrenamiento

El checkpoint es el resultado de un merge de tipo concatenación (`combination_type="cat"`, rango 96 = 3 × 32, peso ½ por adaptador) de tres adaptadores especialistas entrenados con AsyncGRPO en entornos Harbor/OpenEnv: pi, Hermes Agent y OpenCode. La fusión se aplica tensor a tensor sobre las proyecciones q, k, v, o, gate, up y down con la fórmula estándar `W + (alpha/r)·B@A` en fp32, con posterior conversión a BF16. Se preservan el layout de shards, los nombres de tensores y todos los tensores MTP del modelo base.

No se ha realizado entrenamiento adicional sobre el checkpoint fusionado. Los datos de entrenamiento provienen de los datasets harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments, orientados a tareas de ingeniería de software y terminal. El autor recomienda su uso con el modo de razonamiento activado en nivel `xhigh`. La innovación técnica principal es la concatenación de adaptadores especialistas en un único modelo denso servible sin soporte de LoRA, manteniendo la capacidad de decodificación especulativa mediante los tensores MTP.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable (etiquetas think), recomendado en nivel `xhigh`.
- Especialización en tareas de ingeniería de software: resolución de issues, parcheo de repositorios y trabajo en terminal.
- Soporte de agentes multi-paso en entornos Harbor/OpenEnv, con integración para pi, Hermes Agent y OpenCode.
- Uso de herramientas (tool calling) orientado a flujos de agente, con reducción reportada del número de llamadas por tarea.
- Decodificación especulativa mediante tensores MTP conservados en el merge.
- Compatibilidad con text-generation-inference y transformers.
- Capacidades multilingües limitadas al inglés según la model card.
- El pipeline declarado es image-text-to-text, aunque la model card no detalla capacidades de visión; no disponible confirmación adicional.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir el contexto del repositorio y generar parches candidatos, aprovechando su especialización en SWE-bench Pro y su entrenamiento en entornos de ingeniería de software.
- Agente de terminal para tareas de DevOps: ejecución de comandos, diagnóstico de errores y corrección iterativa dentro de entornos Harbor/OpenEnv, con menos llamadas a herramientas por tarea según el autor.
- Integración en OpenCode como motor de asistencia de código: al estar fusionado el adaptador de OpenCode, el checkpoint funciona directamente como backend sin gestión de LoRA.
- Despliegue con Hermes Agent: el adaptador de Hermes Agent está incluido en el merge, por lo que el modelo puede usarse como cerebro de un agente conversacional con herramientas.
- Automatización de pipelines de CI/CD: generación y revisión de parches en un paso de validación, con salida en formato de parche aplicable.
- Servicio de inferencia sin soporte de LoRA: al ser un checkpoint BF16 autónomo, puede desplegarse en motores que solo aceptan pesos densos, simplificando la infraestructura.
- Evaluación comparativa de agentes: sirve como referencia para medir pass@1 en SWE-bench Pro y Terminal-Bench 2.1 con y sin modo de pensamiento.

## Benchmarks y rendimiento

Los datos publicados corresponden al adaptador sobre el modelo base BF16, no al checkpoint fusionado, y no han sido reevaluados según el autor.

| Benchmark | Sin pensamiento (base) | Sin pensamiento (adaptador) | Con pensamiento (base) | Con pensamiento (adaptador) |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) + Terminal-Bench 2.1, pass@1 medio | no disponible | 49,0 % | 55,5 % | 63,5 % |
| Llamadas a herramientas por tarea | no disponible | 53–73 % menos | no disponible | 19–48 % menos |

No se han publicado resultados desagregados por benchmark ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPU con tensor parallelism.
- No cabe en GPU de consumo individual en BF16; sería necesario cuantizar a 8 o 4 bits, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers, text-generation-inference (declarado en tags); vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-bf16 | 27,78 B | no disponible | apache-2.0 | Hugging Face, BF16 |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | no disponible | Hugging Face |
| harness-hub/Qwen3.8-27B-super-adapter (LoRA) | adaptador sobre 27,78 B | no disponible | no disponible | Hugging Face, requiere soporte LoRA |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados se midieron sobre el adaptador con el modelo base, no sobre este checkpoint fusionado; el rendimiento real puede diferir.
- Idioma limitado al inglés según la model card.
- Longitud de contexto no especificada; no se debe asumir una ventana concreta sin verificar config.json.
- El merge por concatenación con peso ½ por adaptador puede introducir interferencias entre las especializaciones de pi, Hermes Agent y OpenCode.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en generación de parches y comandos de terminal.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- El pipeline declarado image-text-to-text no está respaldado por documentación sobre capacidades de visión; tratar con cautela.
- El modo de pensamiento en `xhigh` aumenta el coste computacional y la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-super-adapter-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Configuración: https://huggingface.co/prithivMLmods/Qwen3.8-27B-super-adapter-bf16/blob/main/config.json
- Plantilla de chat: https://huggingface.co/prithivMLmods/Qwen3.8-27B-super-adapter-bf16/blob/main/chat_template.jinja
- Dataset scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset harness-adapters: https://huggingface.co/datasets/harness-hub/harness-adapters
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
