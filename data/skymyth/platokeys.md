# SKYMYTH/PlatoKeys

## Resumen

PlatoKeys es un repositorio de pesos de alineacion calibrados en forma cerrada (closed-form) para su uso con la extension ComfyUI-PlatoKeys. No se trata de un modelo de lenguaje generativo, sino de un conjunto de matrices de proyeccion lineal (Ridge regression) que mapean estados ocultos entre dos codificadores de texto (encoders) distintos: desde Qwen3-VL-32B (usado en el ecosistema MiniMax H3) hacia Qwen3.5-9B (usado en MOSS-Image). El objetivo es permitir que prompts codificados con un encoder se reutilicen con otro sin reentrenar ningun modelo.

El repositorio lo publica el usuario SKYMYTH bajo licencia Apache 2.0 y esta inspirado en la tecnica "Plato's Key" de Stanford Hazy Research. La calibracion se realiza sin descenso de gradiente, resolviendo una regresion Ridge en `float64` sobre estados ocultos nativos de ComfyUI. El unico key publicado hasta la fecha es `moss_image/`, de 167,87 MB, con un R² de validacion de 0,7840.

Es relevante para desarrolladores que trabajan con pipelines de difusion en ComfyUI y quieren sustituir o reutilizar encoders de texto de gran tamano (Qwen3-VL-32B, 20.480 dimensiones concatenadas) por otros mas ligeros (Qwen3.5-9B, 4.096 dimensiones) manteniendo la fidelidad semantica del condicionamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal calibrada (Ridge regression en forma cerrada), no es un modelo neuronal generativo |
| Parametros totales | No disponible (el artefacto pesa 167,87 MB en `.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del encoder de origen y destino) |
| Tipos de cuantizacion | Pesos en `fp16`; calibracion realizada sobre checkpoints `int8_convrot` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` |

## Arquitectura y entrenamiento

El artefacto no contiene una red neuronal entrenada con descenso de gradiente, sino una matriz de proyeccion lineal obtenida mediante regresion Ridge en forma cerrada (`float64`, `best_alpha = 3.00e-04`). La fuente es la concatenacion de 4 capas del encoder Qwen3-VL-32B (`[25, 33, 41, 50]`, `source_layer_norm=False`, 20.480 dimensiones) y el destino es la ultima capa del encoder Qwen3.5-9B (`last`, `target_layer_norm=True`, 4.096 dimensiones). El checkpoint de origen es `qwen3vl_32b_minimax_h3_int8_convrot` (CLIPType.MINIMAX) y el de destino `qwen3.5_9b_int8_convrot` (CLIPType.MOSS_IMAGE).

La calibracion se hizo sobre un corpus de 2.000 prompts (1.850 de entrenamiento, 74.557 tokens; 150 de validacion retenidos, 5.974 tokens) con una alineacion de spans UTF-8 del 99,1 %. La plantilla de prompt es `im_start user {prompt} im_end im_start assistant` seguida de etiquetas think, con `strip_prompt=True`. Metricas adicionales de validacion: `content_r2 = 0.7599`, `RelL2 = 0.3951`, `NormR = 0.9167`, `ChStdR = 0.9985`. No se empleo RLHF, DPO ni fine-tuning convencional.

## Capacidades

- Traduccion de condicionamiento entre encoders: proyecta estados ocultos de Qwen3-VL-32B (4 capas concatenadas) al espacio de Qwen3.5-9B.
- Integracion nativa con ComfyUI mediante los nodos `Load Plato Key`, `Plato Key Encode (+)` y `Patch CLIP (Plato Key)`.
- Reutilizacion de prompts codificados con un encoder grande en un pipeline que usa un encoder mas pequeno (MOSS-Image).
- Calibracion determinista y reproducible (sin gradientes), lo que facilita auditoria y regeneracion.
- Soporte de validacion cuantitativa incorporada (R², RelL2, NormR) para evaluar la fidelidad de la proyeccion.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente por si mismo: es un artefacto de alineacion entre encoders.

## Casos de uso

- Optimizacion de VRAM en pipelines ComfyUI: sustituir el encoder Qwen3-VL-32B por Qwen3.5-9B en el condicionamiento de MOSS-Image, reduciendo el coste de memoria del encoder sin reescribir los prompts.
- Migracion de flujos existentes: reutilizar prompts ya codificados con MiniMax H3 en un pipeline basado en MOSS-Image aplicando el key antes de `CLIPTextEncode`.
- Prototipado rapido de variantes de encoder: comparar la salida del encoder grande y la proyectada sobre el pequeno para decidir que configuracion usar en produccion.
- Evaluacion de tecnicas de alineacion sin entrenamiento: usar el key como referencia para medir R² y RelL2 en nuevos pares de encoders antes de invertir en calibracion propia.
- Investigacion en interpretabilidad de encoders: analizar como se relacionan las representaciones de Qwen3-VL-32B y Qwen3.5-9B a traves de la proyeccion lineal calibrada.
- Automatizacion de pipelines de imagen en ComfyUI: integrar el key en flujos con `Patch CLIP (Plato Key)` para mantener coherencia semantica entre etapas de codificacion y muestreo.
- Docencia y reproduccion: replicar el procedimiento de calibracion Ridge en `float64` sobre estados ocultos nativos para formar a otros equipos en tecnicas closed-form.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RouteCos | 0,9134 |
| CtrCos | 0,8691 |
| CntCos | 0,8600 |
| R² | 0,7840 |
| ChStdR | 0,9985 |
| content_r2 | 0,7599 |
| RelL2 | 0,3951 |
| NormR | 0,9167 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el key ocupa 167,87 MB en disco y se carga en memoria junto al encoder de destino.
- GPU recomendadas: no disponible; depende del encoder Qwen3.5-9B y del sampler MOSS-Image que se usen en ComfyUI.
- Cabe en GPU de consumo: si, el key en si es ligero (167,87 MB); el requisito real lo marca el encoder y el modelo de difusion.
- Opciones de despliegue: ComfyUI con la extension ComfyUI-PlatoKeys (nodos `Load Plato Key`, `Plato Key Encode (+)`, `Patch CLIP (Plato Key)`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Encoder destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoKeys (`moss_image/`) | Key de alineacion Ridge | 167,87 MB | Qwen3.5-9B (4.096-d) | Apache 2.0 | Hugging Face |
| Otros keys de PlatoKeys | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas de alineacion entre encoders | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros keys o artefactos comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- Solo se publica un key (`moss_image/`); no hay cobertura para otros pares de encoders.
- El R² de validacion es 0,7840 y el `RelL2` es 0,3951, lo que implica una fidelidad imperfecta en la proyeccion; puede degradar el condicionamiento en prompts fuera de distribucion.
- Calibrado sobre 2.000 prompts; el rendimiento puede caer en dominios o idiomas no representados en ese corpus.
- Depende de checkpoints concretos (`qwen3vl_32b_minimax_h3_int8_convrot` y `qwen3.5_9b_int8_convrot`); cambios de version o de capas invalidan el key.
- No es un modelo generativo: no produce texto, codigo ni imagenes por si mismo.
- Riesgo de alucinacion no aplica directamente al key, pero si al pipeline que lo usa; la proyeccion puede amplificar errores del encoder de origen.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los encoders y del sampler con los que se combine.
- El repositorio tiene muy pocas descargas (34) y ningun like; no hay evidencia de validacion independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SKYMYTH/PlatoKeys
- Repositorio ComfyUI-PlatoKeys: https://github.com/Nynxz/ComfyUI-PlatoKeys
- Blog de referencia Plato's Key (Stanford Hazy Research): https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key
