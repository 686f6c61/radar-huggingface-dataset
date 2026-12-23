# qleap/gemma-4-E4B-it-oQ4e

## Resumen

`qleap/gemma-4-E4B-it-oQ4e` es una conversión cuantizada en formato MLX del modelo `google/gemma-4-E4B-it`, publicada por el usuario `qleap`. Se trata de una cuantización mixta de 4 bits generada con calibración mediante imatrix de oMLX, pensada para ejecutar el modelo base de Google en hardware Apple Silicon a través del ecosistema MLX.

El modelo base pertenece a la familia Gemma 4 en su variante E4B instruct, orientada a instrucciones y conversación. Al estar cuantizado a 4 bits con precisión mixta, reduce el peso en disco a 5,08 GB, lo que facilita su despliegue en equipos con memoria unificada limitada sin renunciar a la compatibilidad con las herramientas de inferencia de MLX.

Su relevancia es práctica: permite a desarrolladores en macOS con chips Apple ejecutar localmente un modelo instructivo de la familia Gemma 4 usando `mlx-lm`, `mlx-vlm`, `oMLX` o `mlx-swift-lm`, evitando dependencias de CUDA y facilitando prototipado y despliegue en entornos de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), cuantizada en MLX; detalles de arquitectura del modelo base no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (cuantizacion mixta de 4 bits con calibracion imatrix de oMLX) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); tamano de repo 5,5 GB, 5,08 GB en disco |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del checkpoint `google/gemma-4-E4B-it`. La arquitectura subyacente corresponde a la familia Gemma 4 de Google en su variante E4B instruct, pero la model card de esta conversión no documenta detalles de capas, dimensiones, mecanismos de atención ni datos de entrenamiento del modelo base. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta ficha concreta reside en el método de cuantización: `oQ4e` es una cuantización mixta de 4 bits producida con calibración por imatrix de oMLX, que asigna precisiones distintas a diferentes capas o tensores para mitigar la pérdida de calidad respecto a una cuantización uniforme de 4 bits. El resultado se empaqueta en safetensors compatible con la pila MLX de Apple.

## Capacidades

- Generación de texto y seguimiento de instrucciones, al ser la variante `-it` (instruct) del modelo base.
- Compatibilidad con `mlx-vlm`, lo que sugiere soporte de entrada visual en el modelo base, aunque no se detalla en la model card de esta conversión.
- Ejecución local en Apple Silicon mediante `mlx-lm`, `oMLX` y `mlx-swift-lm`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en macOS: ejecutar el modelo con `mlx-lm` en un Mac con Apple Silicon para probar flujos de generación de texto sin GPU NVIDIA ni servicios en la nube.
- Aplicaciones de escritorio nativas: integrar el modelo mediante `mlx-swift-lm` en apps macOS o iOS que requieran inferencia on-device con pesos de 5,08 GB.
- Evaluación de cuantizaciones: comparar la calidad de `oQ4e` frente a otras cuantizaciones del mismo modelo base para decidir el compromiso entre tamaño y fidelidad.
- Asistentes conversacionales offline: desplegar un modelo instructivo local para tareas de resumen, redacción y问答 en entornos sin conexión.
- Pipelines de investigación con MLX: usar el modelo como base para experimentos de fine-tuning o evaluación dentro del ecosistema MLX de Apple.
- Servicio ligero con oMLX: servir el modelo en un equipo Apple para cargas de baja concurrencia donde el consumo de memoria sea crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos ~6 GB para cargar los pesos de 5,08 GB, más overhead de contexto y activaciones; el requisito exacto no está documentado.
- GPU recomendadas: chips Apple Silicon (series M) con memoria unificada suficiente; no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada, sujeto a verificación empírica.
- Opciones de despliegue: `mlx-lm`, `mlx-vlm`, `oMLX`, `mlx-swift-lm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qleap/gemma-4-E4B-it-oQ4e | no disponible | no disponible | MLX safetensors (4-bit mixto) | gemma | Conversión cuantizada para Apple Silicon |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors (original) | gemma | Modelo base sin cuantizar |
| Otras cuantizaciones de Gemma 4 E4B (GGUF, AWQ, etc.) | no disponible | no disponible | GGUF / otros | gemma | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión frente al modelo base; la magnitud de la degradación no está documentada.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño o VRAM.
- La licencia `gemma` impone los Gemma Terms of Use, con restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de producción.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling o agentes.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en CUDA.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en esta conversión.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/qleap/gemma-4-E4B-it-oQ4e
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
