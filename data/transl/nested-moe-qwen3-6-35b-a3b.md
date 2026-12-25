# Transl/Nested-MoE-Qwen3.6-35B-A3B

## Resumen

Nested-MoE Qwen3.6-35B-A3B es un ajuste fino por destilación del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicado por el usuario Transl y asociado al artículo arXiv:2612.37744. Su propuesta central es exportar una familia de modelos con distinto número de expertos por capa (de 16 a 256) sin reentrenar, manteniendo siempre 8 expertos activos por token. El checkpoint publicado corresponde a la variante de 128 expertos por capa, que ocupa 35,37 GiB en pesos frente a los 65,39 GiB del modelo de 256 expertos.

El modelo se entrenó destilando el profesor congelado sobre 16 000 pares imagen-pregunta durante aproximadamente una época (125 pasos). Según la model card, la variante de 128 expertos obtiene una media de 70,29 en nueve benchmarks, el 97,9 % de la media del profesor congelado (71,78). Es relevante porque ofrece un mecanismo práctico para ajustar el coste de memoria de un MoE multimodal sin volver a entrenar, con presupuestos de exportación intermedios documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (clases Qwen3.5 MoE en Transformers), con ranking de expertos y destilación anidada |
| Parametros totales | 35B (según el identificador del modelo base; el recuento no está verificado) |
| Parametros activos | 3B (según el identificador A3B; 8 expertos activos por token) |
| Expertos por capa enrutada | 16 a 256 exportables sin reentrenar; checkpoint publicado con 128 |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible (la model card incluye documentación en chino e inglés, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 70,2 GB; exportación seleccionable por número de expertos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un MoE multimodal con 8 expertos activos por token. El método Nested-MoE ordena los expertos de cada capa y destila conjuntamente dos tamaños muestreados en cada paso durante 125 pasos. Las exportaciones más pequeñas conservan los primeros expertos del ranking de cada capa, lo que permite generar variantes de 16, 32, 48, 64, 96, 128, 192 y 256 expertos por capa a partir de un único checkpoint.

El entrenamiento de destilación usó 16 000 pares imagen-pregunta durante aproximadamente una época (125 pasos). No se detalla en la información disponible la composición del dataset, ni si hubo RLHF o DPO. La innovación destacable es la exportación anidada: el mismo checkpoint permite reducir el tamaño de pesos de 65,39 GiB a 9,11 GiB según el presupuesto de expertos, a cambio de una caída de precisión medible en los benchmarks evaluados. El runner utiliza las clases Qwen3.5 MoE de Transformers y admite un modo de razonamiento (etiquetas think) mediante la opción `--reasoning`.

## Capacidades

- Generación de texto y conversación multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento opcional (etiquetas think) activable con `--reasoning`.
- Comprensión de imágenes y preguntas visuales, como se muestra en el ejemplo de la model card con un gráfico de barras.
- Exportación seleccionable por presupuesto de memoria sin reentrenar (16 a 256 expertos por capa).
- Uso con las clases Qwen3.5 MoE de Transformers y despliegue mediante la herramienta `nmoe` del repositorio.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni lista explícita de idiomas.

## Casos de uso

- Preguntas y respuestas sobre gráficos e informes: el ejemplo oficial pide identificar la barra más alta de una imagen; el modelo responde con la opción correcta y puede usarse para automatizar la lectura de paneles y figuras.
- Atención al cliente con adjuntos: al ser multimodal, puede interpretar capturas de pantalla o fotos enviadas por el usuario junto con texto en conversaciones multi-turno, siempre que se valide el contexto real disponible (no documentado).
- Análisis documental con imágenes: extracción de información de facturas, formularios o diagramas integrando lectura visual y respuesta textual.
- Despliegue en entornos con VRAM limitada: exportar 64 expertos (20,36 GiB) o 32 expertos (12,86 GiB) permite ejecutar el modelo en GPUs con menos memoria, aceptando una caída de precisión conocida (59,42 y 48,99 de media respectivamente).
- Investigación sobre compresión de MoE: el checkpoint sirve para reproducir el método Nested-MoE, comparar presupuestos de expertos y reentrenar sobre datos propios con la documentación de TRAINING.md.
- Evaluación en pipeline de CI: la herramienta `nmoe verify` permite comprobar la integridad de una exportación antes de desplegarla.
- Pruebas en CPU: la model card documenta una ejecución de verificación en CPU con `--device cpu`, apta para validaciones funcionales sin GPU.

## Benchmarks y rendimiento

La model card publica la media no ponderada de nueve benchmarks, en escala 0-100, para cada presupuesto de expertos. No se detallan los nombres individuales de los nueve benchmarks en la información disponible.

| Expertos por capa | Pesos (GiB) | Puntuación media |
|---:|---:|---:|
| 16 | 9,11 | 38,16 |
| 32 | 12,86 | 48,99 |
| 48 | 16,61 | 53,99 |
| 64 | 20,36 | 59,42 |
| 96 | 27,87 | 66,72 |
| 128 | 35,37 | 70,29 |
| 192 | 50,38 | 72,94 |
| 256 | 65,39 | 74,71 |
| Profesor congelado | no disponible | 71,78 |

La variante de 128 expertos retiene el 97,9 % de la media del profesor congelado. No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) en la información disponible más allá del enlace a `results/budgets.csv`.

## Requisitos de hardware

- Pesos en disco: el repo ocupa 70,2 GB; la primera exportación descarga 65,41 GiB en shards. Para 96 expertos se reservan 27,87 GiB de pesos más hasta 1,78 GiB de shard temporal.
- VRAM estimada para inferencia: no disponible en la model card; depende del presupuesto de expertos elegido y de la cuantización, que no se documenta. La documentación del repositorio incluye una página de memoria (docs/MEMORY.md) para comprobar el consumo en GPU.
- Opciones de despliegue: herramienta `nmoe` del repositorio (flujo plan, download, verify, run, export), con clases Qwen3.5 MoE de Transformers; también ejecución en CPU con un build compatible de PyTorch y RAM adicional para KV cache y runtime.
- GPU recomendadas: no disponibles de forma explícita; la model card remite a la comprobación de memoria en GPU antes de desplegar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE Qwen3.6-35B-A3B (128 expertos) | 35B totales, 3B activos | No disponible | 70,29 (9 benchmarks) | Apache 2.0 | Hugging Face, repo 70,2 GB |
| Qwen/Qwen3.6-35B-A3B (profesor congelado) | 35B totales, 3B activos | No disponible | 71,78 (9 benchmarks) | No disponible en la información | Hugging Face |
| Nested-MoE con 64 expertos | 35B totales, 3B activos | No disponible | 59,42 | Apache 2.0 | Exportación desde el mismo checkpoint |
| Nested-MoE con 256 expertos | 35B totales, 3B activos | No disponible | 74,71 | Apache 2.0 | Checkpoint destilado de 65,39 GiB |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría y tamaño.

## Limitaciones y advertencias

- La precisión cae de forma notable al reducir expertos: de 74,71 con 256 expertos a 38,16 con 16. La model card recomienda probar cada exportación en las tareas propias antes de desplegarla.
- La destilación se hizo sobre 16 000 pares imagen-pregunta y 125 pasos; el ajuste respecto al modelo base puede ser limitado y no se documenta el dominio de esos datos.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación más allá de los habituales en modelos generativos.
- No hay lista declarada de idiomas soportados ni longitud de contexto; no asumir cobertura multilingüe ni ventanas largas sin verificación.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el archivo NOTICE del repositorio para modificaciones.
- El recuento de parámetros del identificador (35B-A3B) no está verificado según la información de Hugging Face; no inferir VRAM a partir de él.
- El modelo lleva pocas descargas (39) y no tiene likes; el soporte y la validación comunitaria son escasos.
- La inferencia en CPU requiere RAM adicional para KV cache y runtime, y un build de PyTorch compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3.6-35B-A3B
- Paper: https://arxiv.org/abs/2612.37744
- Repositorio de código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria en GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md#run-a-real-prompt
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
