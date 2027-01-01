# zeekay/zen7-35b-a3b-ternary-loop-lora

## Resumen

Zen 7 Ternary 35B-A3B · LoRA and recurrence adapters (edición de investigación de Zach Kelling, usuario `zeekay`) es un paquete de adaptadores derivado del modelo maestro `zenlm/zen7-35b-a3b-ternary-loop-lora`. No contiene pesos base: únicamente distribuye dos ficheros de adaptadores que deben aplicarse sobre un checkpoint padre concreto (una conversión ternaria de Zen 7 MLX 3-bit, revisión `0616102dbedf4746b6f5174344029de1a59f9a6e`). El total empaquetado son 44.592.110 bytes.

El modelo subyacente pertenece a la familia Zen 7 35B-A3B de Zen LM / Hanzo AI, que por su nomenclatura corresponde a una arquitectura Mixture-of-Experts de unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con conversión ternaria de pesos y un esquema de transformador con bucles (*looped transformer*) más adaptadores de recurrencia. El propósito de este fork es permitir experimentos de ajuste fino y recurrencia sobre el checkpoint ternario sin redistribuir los pesos completos.

Su relevancia práctica es limitada pero concreta: sirve como referencia reproducible de un pipeline de adaptación LoRA sobre modelos ternarios en Apple MLX, con huellas de procedencia declaradas (commits de modelo base y dataset) y ficheros de verificación. No obstante, la propia model card advierte de que no existe ningún benchmark independiente del modelo combinado y de que la certificación de formato emparejado queda sin verificar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y adaptadores de recurrencia; MoE segun la nomenclatura A3B del modelo base (no confirmado en la informacion disponible) |
| Parametros totales | 35B segun el nombre del modelo base (no confirmado en la informacion disponible) |
| Parametros activos | 3B segun el sufijo A3B del nombre (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (conversion ternaria del checkpoint Zen 7 MLX 3-bit); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador LoRA); el adaptador de recurrencia se atribuye a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo licencia MIT |
| Formato de pesos | safetensors para MLX (`adapters.safetensors` de 20.076.542 bytes y `loop_adapter_mlx.safetensors` de 24.515.568 bytes); el repositorio no incluye pesos base |

## Arquitectura y entrenamiento

El paquete combina dos componentes: un adaptador LoRA (`adapters.safetensors`, 20.076.542 bytes) y un adaptador de recurrencia (`loop_adapter_mlx.safetensors`, 24.515.568 bytes). Este último se atribuye a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo licencia MIT, lo que apunta a una modificación del cómputo por capas mediante iteración repetida de bloques, una técnica que aumenta la profundidad efectiva sin incrementar el número de parámetros. La configuración declarada está en `adapter_config.json` y `loop_adapter_mlx.json`, aunque sus valores no se han incluido en la información disponible.

La procedencia declarada sitúa el modelo fundacional en Zen 7 35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`) y el dataset y runner de entrenamiento en `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`). El nombre del dataset sugiere datos orientados a uso agéntico, pero no se especifican número de tokens, composición del corpus, ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación adicional como decodificación especulativa o atención lineal. La model card indica explícitamente que no se ha publicado ningún benchmark independiente para el modelo combinado.

## Capacidades

- Generación de texto como tarea declarada (`pipeline_tag: text-generation`), sobre el modelo base Zen 7 35B-A3B.
- Ajuste mediante LoRA sobre un checkpoint ternario convertido, orientado a entrenamiento e investigación más que a despliegue directo.
- Modificación del comportamiento mediante adaptador de recurrencia (iteración de bloques), experimental dentro de este fork.
- Ejecución en Apple Silicon a través de la librería MLX.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni multilingüismo en la información disponible; el nombre del dataset de entrenamiento (`zen-agentic-dataset`) apunta a un uso agéntico, pero no hay confirmación técnica en la model card.

## Casos de uso

- Investigación de adaptación LoRA sobre modelos ternarios: el repositorio permite reproducir la aplicación de adaptadores sobre el checkpoint Zen 7 MLX 3-bit indicado y comparar el efecto de la cuantización ternaria en la calidad del ajuste.
- Experimentos con transformadores con bucles: el adaptador de recurrencia hace posible estudiar cómo varía el rendimiento al repetir bloques en un modelo MoE de 35B-A3B sin reentrenar los pesos base.
- Evaluación de pipelines de inferencia en Apple Silicon: al usar MLX, sirve para medir latencia y consumo de memoria de un modelo ternario de gran tamaño en hardware de Apple.
- Reproducibilidad de procedencia en publicaciones: los commits declarados y el fichero `SHA256SUMS` permiten auditar exactamente qué pesos y qué dataset produjeron cada adaptador.
- Base para ajustes posteriores con datos propios: los adaptadores pueden servir como punto de partida para fine-tuning adicional con LoRA sobre el mismo checkpoint padre.
- Validación de formato y emparejamiento de ficheros: útil en equipos que verifican la integridad de artefactos de modelos antes de incorporarlos a un registro interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio no incluye pesos base; los adaptadores suman unos 44,6 MB y requieren cargar el checkpoint Zen 7 MLX 3-bit completo para ejecutarse.
- VRAM o memoria unificada estimada para el modelo base: no disponible (no se detallan pesos ni cuantizaciones del checkpoint padre).
- GPU recomendadas: no disponible; la librería declarada es MLX, orientada a Apple Silicon.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: MLX como única opción declarada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay en la información disponible datos suficientes para comparar parámetros, contexto, rendimiento ni licencias de este paquete frente a alternativas de la misma categoría (adaptadores LoRA sobre modelos MoE ternarios). Se indica "no disponible".

## Limitaciones y advertencias

- Este repositorio no contiene los pesos base: es obligatorio resolver el modelo padre exacto (`zenlm/zen7-35b-a3b-mlx-3bit`, revisión `0616102dbedf4746b6f5174344029de1a59f9a6e`) y revisar su configuración antes de aplicar los adaptadores.
- La model card advierte de que una revisión posterior del mismo repositorio puede contener pesos distintos, lo que afecta a la reproducibilidad a largo plazo.
- La certificación de formato emparejado está declarada como no verificada.
- No existe benchmark independiente del modelo combinado; cualquier afirmación de rendimiento sería especulativa.
- El fichero de recurrencia procede de un proyecto de terceros bajo licencia MIT y el repositorio no incluye un fichero LICENSE propio, solo un NOTICE.
- No se documentan sesgos conocidos, riesgos de alucinación, idiomas soportados ni longitud de contexto; deben evaluarse empíricamente antes de cualquier uso en producción.
- No hay información sobre uso comercial más allá de la licencia Apache-2.0 declarada para el adaptador LoRA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen7-35b-a3b-ternary-loop-lora
- Modelo maestro: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora
- Checkpoint base Zen 7 MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Ficheros de verificación: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora/raw/main/NOTICE
- Blog del autor: https://blog.zeekay.io
- Web del autor: https://zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
