# zeekay/zen7-coder-35b-a3b-loop-lora

## Resumen

Zen 7 Coder 35B-A3B · LoRA and recurrence adapters (edición `zeekay-edition`) es un paquete de adaptadores publicado por Zach Kelling (zeekay) a partir del repositorio canónico `zenlm/zen7-coder-35b-a3b-loop-lora`. No contiene pesos base: incluye únicamente dos ficheros safetensors (44.592.110 bytes en total) que actúan como adaptadores LoRA y de recurrencia sobre el modelo Zen 7 35B-A3B.

El modelo base pertenece a la familia Zen 7 de Zen LM (Hanzo AI / Zoo Labs Foundation) y sigue una arquitectura denominada en la model card como "looped-transformer", presentada en formato MLX 3-bit. El identificador `35b-a3b` indica 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, lo que sugiere un diseño Mixture of Experts; sin embargo, la model card no aporta la configuración arquitectónica completa ni los datos de entrenamiento.

La relevancia de esta publicación es limitada y experimental: se trata de un fork personal de investigación, con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks independientes del modelo combinado y con certificación de formato emparejado sin verificar. Es útil como ejemplo de adaptación de bajo rango y recurrencia sobre un modelo MLX, no como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (según la model card); Mixture of Experts inferida del sufijo `a3b` |
| Parametros totales | 35B (modelo base); adaptadores: 44.592.110 bytes en total |
| Parametros activos | 3B (inferidos del sufijo `35b-a3b`; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit (según la model card del modelo base referenciado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (adaptadores); adaptador de recurrencia atribuido a MIT en la model card original |
| Formato de pesos | safetensors: `adapters.safetensors` (20.076.542 B) y `loop_adapter_mlx.safetensors` (24.515.568 B) |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Libreria | mlx |
| Pipeline | text-generation |
| Repo | 0,0 GB (sin pesos base) |
| Modelo base | zenlm/zen7-coder-35b-a3b-loop-lora |
| Relacion con el modelo base | finetune |
| Revision del modelo base MLX 3-bit | `0616102dbedf4746b6f5174344029de1a59f9a6e` |
| Commit del modelo fundacional Zen 7 35B-A3B | `c93e56b88723044caa5fb44d752795e41f7a0cc8` |
| Commit del dataset/runner | `935aaa93a52055ee78cb96961c42dcf95a9a6533` (hanzoai/zen-agentic-dataset) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "looped-transformer" con modo de recurrencia añadido mediante `loop_adapter_mlx.safetensors`, un adaptador MLX de 24.515.568 bytes. El sufijo `loop` en el identificador y la presencia de una configuración separada (`loop_adapter_mlx.json`) confirman que el sistema aplica iteraciones recurrentes sobre el bloque transformer, una técnica orientada a reutilizar capas y aumentar la profundidad efectiva sin incrementar el número de parámetros.

El entrenamiento se enmarca en el proyecto Zen 7 de Zen LM: la interpolación de pesos (LoRA) se aplica sobre una revisión concreta "Zen 7 MLX 3-bit" y se asocia al dataset `hanzoai/zen-agentic-dataset`, lo que apunta a un ajuste orientado a tareas agénticas y de generación de código. La model card no especifica número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Tampoco se documenta decodificación especulativa ni otras innovaciones de inferencia; la única innovación técnica declarada es la recurrencia mediante adaptador.

Advertencia de reproducción: la propia model card indica que el usuario debe resolver el padre exacto y comprobar su configuración antes de aplicar los adaptadores, ya que revisiones posteriores del mismo repositorio pueden contener pesos distintos.

## Capacidades

- Generación de texto condicionada a código, según el etiquetado `coder` y la pipeline `text-generation`.
- Recurrencia configurable mediante adaptador MLX (procesamiento iterado del bloque transformer).
- Ajuste de bajo rango (LoRA) sobre el modelo base Zen 7 Coder 35B-A3B, orientado a tareas agénticas según el dataset declarado.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no verificado de forma independiente).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.
- No se documenta ningún benchmark propio del modelo combinado.

## Casos de uso

- Evaluación experimental de recurrencia en modelos locales: aplicar los adaptadores sobre la revisión Zen 7 MLX 3-bit en un Mac con MLX para comprobar el impacto de las iteraciones recurrentes frente al modelo base sin adaptador, en un entorno controlado de laboratorio.
- Prototipado de flujos agénticos sobre Apple Silicon: el dataset de entrenamiento declarado (`zen-agentic-dataset`) orienta los adaptadores a generación de código con pasos intermedios; su uso razonable es prototipar agentes en un entorno MLX antes de trasladar el sistema a un modelo de producción.
- Fine-tuning incremental de bajo coste: el adaptador LoRA de 20 MB permite reposicionar un Zen 7 Coder ya existente sin reentrenar el modelo completo, útil en equipos con presupuesto de VRAM limitado o de memoria unificada.
- Pruebas de compatibilidad de formatos MLX: el paquete sirve para validar herramientas de carga de adaptadores MLX y el emparejamiento de ficheros de configuración (`adapter_config.json`, `loop_adapter_mlx.json`) frente a los pesos.
- Referencia para adaptadores de recurrencia: el `loop_adapter_mlx.safetensors` es un ejemplo concreto (atribuido a `sliderforthewin/Looped-Zen 7 35B-A3B`) para quienes diseñen variantes recurrentes de transformers.
- Validación de integridad de artefactos: el repositorio publica `SHA256SUMS`, por lo que puede usarse en pipelines de verificación de descargas y trazabilidad de revisiones de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que "este paquete no incluye ningún benchmark independiente para el modelo combinado".

## Requisitos de hardware

- VRAM/memoria unificada: no disponible de forma exacta. El modelo base se distribuye en MLX 3-bit y tiene 35B parámetros totales; con cuantización de 3 bits, una estimación aproximada de los pesos ronda los 13-14 GB, a los que hay que sumar la caché KV, cuya magnitud depende de una longitud de contexto no documentada.
- Memoria unificada recomendada: Macs con Apple Silicon de 24 GB o más, preferiblemente 32-48 GB, para trabajar con margen en el modelo base cuantizado.
- GPUs recomendadas: no aplica en la ruta MLX, que está orientada a Apple Silicon. No se documenta compatibilidad con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090).
- GPU de consumo: no disponible. En la práctica, la vía de ejecución prevista sería un Mac con memoria unificada, no una GPU de consumo x86.
- Opciones de despliegue: la librería declarada es `mlx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete, que además exige cargar el modelo base por separado y aplicar los dos adaptadores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen7-coder-35b-a3b-loop-lora | 35B totales / ~3B activos (inferidos), adaptadores de 44,6 MB | no disponible | no disponible | Apache-2.0 | Paquete de adaptadores MLX; 0 descargas |
| zenlm/zen7-coder-35b-a3b-loop-lora | 35B totales / ~3B activos (inferidos) | no disponible | no disponible | no disponible en la información | Repositorio canónico del que deriva este fork |
| zenlm/zen7-35b-a3b-mlx-3bit | 35B totales / ~3B activos (inferidos) | no disponible | no disponible | no disponible en la información | Pesos base MLX 3-bit referenciados por la model card |
| sliderforthewin/Looped-Zen 7 35B-A3B | no disponible | no disponible | no disponible | MIT (atribuida en la model card) | Origen declarado del adaptador de recurrencia |

No se dispone de datos de benchmarks ni de configuración detallada de modelos comparables de la misma categoría (MoE de ~35B con 3B activos ejecutables en local), por lo que no es posible establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye los pesos base: sin cargar Zen 7 MLX 3-bit (revisión `0616102dbedf4746b6f5174344029de1a59f9a6e`) los adaptadores no son funcionales.
- Repositorio de investigación personal con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación comunitaria.
- Ausencia total de benchmarks del modelo combinado: no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra métrica.
- "Paired-format certification remains unverified": la correspondencia exacta entre ficheros de configuración y pesos no está certificada.
- El propio autor advierte de que una revisión posterior del repositorio base puede contener pesos distintos, lo que rompe la reproducibilidad si no se fija el commit.
- No hay fichero LICENSE independiente en este repositorio; la licencia Apache-2.0 se declara en los metadatos y el adaptador de recurrencia se atribuye a terceros bajo MIT, con NOTICE remitido al repositorio canónico.
- Sesgos conocidos: no disponibles (no documentados).
- Riesgo de alucinación: no cuantificado; se infiere el riesgo habitual de un modelo de 35B orientado a código sin evaluaciones publicadas.
- Idiomas y longitud de contexto: no disponibles, por lo que no pueden planificarse despliegues multilingües ni con ventanas largas.
- Ejecución restringida a la vía MLX (Apple Silicon); no hay soporte declarado para CUDA, GGUF ni otros formatos.
- La etiqueta `zeekay-edition` y el continuador `hanzo` indican un fork, no una versión oficial de Zen LM; para producción conviene referenciar el repositorio canónico.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen7-coder-35b-a3b-loop-lora
- Repositorio canónico del que deriva: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Modelo base MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset, configuración y runner: `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
- Adaptador de recurrencia de origen: `sliderforthewin/Looped-Zen 7 35B-A3B` (licencia MIT)
- Sumas de verificación: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora/raw/main/NOTICE
- Ficheros de configuración: `adapter_config.json` y `loop_adapter_mlx.json` en este repositorio
- Perfil del autor: https://zeekay.io · https://blog.zeekay.io
- Zen LM: https://zenlm.io · Hanzo AI, Inc.: https://hanzo.ai · Zoo Labs Foundation: https://zoo.ngo
