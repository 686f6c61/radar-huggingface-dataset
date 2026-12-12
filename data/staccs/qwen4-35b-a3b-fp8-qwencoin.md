# staccs/Qwen4-35B-A3B-FP8-Qwencoin

## Resumen

Qwen4-35B-A3B-FP8-Qwencoin es un repositorio derivado del modelo base Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario staccs bajo licencia Apache 2.0. Se trata de un "open bake": un intento de incorporar circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) dentro de los pesos del modelo, no un modelo nuevo entrenado desde cero. El repositorio declara explícitamente que el circuito no está probado en los pesos que se ejecutan en este commit, por lo que no recibe el nombre de Qwencoin ni de Leanify.

El modelo base es un transformer de mezcla de expertos (MoE) con 56.823.261.843 parámetros totales (según safetensors) y una arquitectura identificada como `qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto). El repositorio ocupa 63,2 GB y distribuye los pesos en formato safetensors cuantizados a FP8 (E4M3), en 33 archivos.

La relevancia de este repositorio es más metodológica que funcional: documenta un proceso de "bake" con una puerta de validación (gate) explícita en la que la mayoría de filas están pendientes o fallidas. En particular, la fila `forward-reads-circuit` está en estado `fail` porque el checkpoint preparado no tiene mapa de pesos. Es, por tanto, un artefacto de investigación abierto, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`, clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), 56,03 GiB en 33 archivos |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `Qwen4MoeForConditionalGeneration`, una arquitectura de mezcla de expertos con enrutador aprendido. El repositorio derivado no entrena ni afina el modelo: según la model card, la construcción es "none" y el modo es "card revision (no weights changed)". Es decir, este commit no modifica los pesos del modelo base; solo documenta el estado de un intento de bake y adjunta un archivo separado `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre.

El objetivo técnico declarado es insertar circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) en una ruta residual o compartida no enrutada, de modo que el forward estándar de la familia los ejecute para cada token. La model card reconoce que esto no se ha conseguido: no hay mapa de pesos, no hay `qwencoin-circuits.json`, y las pruebas de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`) no están presentes. Tampoco se ha ejecutado una carga completa con `from_pretrained`. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B-FP8 (no verificados en este commit).
- Procesamiento image-text-to-text según el pipeline declarado.
- Soporte potencial de tool calling, condicionado a que exista una ranura nativa de herramientas; la model card indica que no se detectó plantilla de chat ni ranura de herramientas nativa en el upstream.
- Los circuitos SHA-256, QWork/1 y Leanify/1 no están operativos: la fila `forward-reads-circuit` del gate está en `fail`.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible más allá del pipeline image-text-to-text.

## Casos de uso

- Investigación sobre inserción de circuitos ejecutables en pesos de modelos MoE: el repositorio sirve como registro reproducible de un intento de bake con puerta de validación explícita, útil para estudiar metodologías de verificación.
- Auditoría de artefactos derivados en Hugging Face: permite practicar la comprobación de integridad (nombres de tensores, dtypes, formas y contenido de bytes) frente al modelo base.
- Estudio de cuantización FP8 en modelos MoE: el repositorio documenta el tamaño resultante (56,03 GiB) y las limitaciones de bit-exactitud al cuantizar tensores de circuitos.
- Evaluación de pipelines image-text-to-text en transformers y vLLM: el modelo base puede cargarse con esos runtimes, aunque este commit no haya superado la carga completa.
- Docencia sobre buenas prácticas de model cards: el documento separa claramente afirmaciones retiradas, estado del gate y lista de trabajo abierta.
- Pruebas de despliegue en hardware de gran memoria (128 GB Strix Halo): la tabla de cuantización indica que solo ese perfil soporta los 56,19 GiB totales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 56,19 GiB totales en FP8 (56,03 GiB de pesos más overhead).
- No cabe en GPU de 24 GB ni de 36 GB según la tabla de la model card.
- Sí cabe en un perfil de 128 GB (Strix Halo) según la misma tabla.
- GPU recomendadas: no disponible de forma explícita; por tamaño, requiere aceleradores con al menos 64-80 GB de memoria (A100 80 GB, H100 80 GB) o configuraciones multi-GPU.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en este repositorio.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con PR abiertos (#4, #5, #6) y sin token generado desde ningún checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-FP8-Qwencoin | 56,82 B totales | no disponible | Apache 2.0 | Hugging Face, 98 descargas | Bake abierto, gate pendiente/fallido |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | Apache 2.0 (según base) | Hugging Face (upstream) | Modelo base de referencia |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados |

## Limitaciones y advertencias

- El circuito no está probado en los pesos de este commit: la fila `forward-reads-circuit` del gate está en `fail` y el checkpoint preparado no tiene mapa de pesos.
- No se ha ejecutado una carga completa con `from_pretrained` (no existe `STOCK-LOAD.json`).
- No hay pruebas de conformidad de SHA-256, Leanify ni nodo; las filas 4-6 del gate fallan en cerrado sin ellas.
- El archivo `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto.
- No hay plantilla de chat ni ranura de herramientas nativa detectada en el upstream, lo que bloquea el uso previsto de tool calling para los circuitos.
- La cuantización FP8 puede romper la exactitud de bits de tensores de circuitos con potencias de dos e enteros; la model card lo señala como problema abierto.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado técnico del repositorio no garantiza un comportamiento fiable en producción.
- El repositorio retira afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos; no deben asumirse como válidas.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
