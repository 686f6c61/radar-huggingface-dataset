# ZoomieProject/Qwen3.5-4B-Zoomie

## Resumen

Qwen3.5-4B-Zoomie es una conversión del modelo base Qwen/Qwen3.5-4B a los paquetes de pesos propietarios del formato Zoomie, publicada por el usuario ZoomieProject. El repositorio no contiene un modelo nuevo ni un ajuste fino, sino el mismo checkpoint de Qwen (fijado en el commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) reempaquetado en dos variantes cuantizadas: NVFP4 y NVFP4-Compact.

El objetivo del proyecto es ofrecer los pesos de Qwen3.5-4B en un formato optimizado para el runtime Zoomie (proyecto de código abierto alojado en GitHub), con un tamaño de artefacto reducido respecto al checkpoint original. Cada variante se distribuye en su propia carpeta con un archivo `model.zoomie`, la receta de construcción y la configuración `build.toml` necesaria para reconstruir el paquete.

La relevancia es limitada: se trata de un artefacto experimental y recién publicado (diciembre de 2026) con cero descargas y cero likes, orientado exclusivamente a usuarios del runtime Zoomie. La arquitectura, el entrenamiento y las capacidades del modelo subyacente corresponden a Qwen3.5-4B, cuyos detalles completos no están documentados en esta ficha porque la información proporcionada solo cubre el reempaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B) |
| Parametros totales | no disponible (el nombre del modelo indica 4B, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y NVFP4-Compact (formato Zoomie) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `model.zoomie` (formato propietario de Zoomie); tags: safetensors, compressed-tensors |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | ZoomieProject/Qwen3.5-4B-Zoomie |
| Modelo base | Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) |
| Relacion con el modelo base | quantized |
| Tamano del repo | 6.3 GB |
| Pack NVFP4 | 3.19 GiB |
| Pack NVFP4-Compact | 2.69 GiB |
| Fecha de creacion | 2026-12-20 |
| Fecha de actualizacion | 2026-12-20 |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura ni el entrenamiento en la informacion disponible. El repositorio es un reempaquetado del checkpoint Qwen/Qwen3.5-4B y no incluye datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La unica innovacion tecnica documentada es el propio mecanismo de empaquetado: cada carpeta de variante contiene un archivo `model.zoomie` generado a partir del checkpoint original, junto con la receta de cuantizacion y el archivo `build.toml` que permite reconstruir el paquete indicando `[model] pack` con la ruta de la carpeta. Las dos variantes disponibles son NVFP4 (3.19 GiB) y NVFP4-Compact (2.69 GiB), lo que supone una reduccion de aproximadamente un 16 % en tamano entre ambas.

## Capacidades

Las capacidades concretas no estan documentadas en la informacion disponible. Al tratarse de una cuantizacion del checkpoint Qwen/Qwen3.5-4B, las capacidades funcionales serian las del modelo base, pero no se pueden enumerar con rigor sin la model card de Qwen3.5-4B.

- Generacion de texto: no disponible en la informacion proporcionada.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue con el runtime Zoomie: el caso de uso principal y documentado es cargar los paquetes `model.zoomie` en el runtime Zoomie, usando el `build.toml` incluido en cada carpeta para reconstruir la variante deseada. Es el unico escenario para el que el repositorio esta disenado explicitamente.
- Evaluacion de cuantizacion NVFP4 frente a NVFP4-Compact: al ofrecer dos variantes con tamanos distintos (3.19 GiB y 2.69 GiB), permite comparar el impacto en calidad y velocidad de una cuantizacion mas agresiva sobre el mismo checkpoint.
- Integracion en pipelines de investigacion sobre formatos de pesos: util para desarrolladores que estudian formatos de empaquetado alternativos a safetensors o GGUF y quieren un ejemplo real de conversion de un modelo de 4B.
- Pruebas de reconstruccion reproducible: el repositorio registra el commit exacto del modelo base y la receta de construccion, lo que facilita reproducir el empaquetado en entornos de laboratorio.
- Base para comparativas de tamano de artefacto: los datos de tamano por variante permiten medir el ahorro de almacenamiento frente al checkpoint original en escenarios de distribucion de modelos.
- Uso en entornos con restricciones de disco: la variante NVFP4-Compact (2.69 GiB) reduce el espacio necesario frente a la variante NVFP4 y frente al repositorio completo (6.3 GB), aunque no se dispone de datos de rendimiento para justificar la eleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los tamanos de los packs (3.19 GiB y 2.69 GiB) son el unico dato de memoria asociado, pero no se especifica si corresponden a pesos en disco o a memoria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el unico runtime documentado es Zoomie (https://github.com/dillon-blake/Zoomie). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Zoomie (NVFP4) | no disponible | no disponible | apache-2.0 | `model.zoomie` | Pack de 3.19 GiB, 0 descargas |
| Qwen3.5-4B-Zoomie (NVFP4-Compact) | no disponible | no disponible | apache-2.0 | `model.zoomie` | Pack de 2.69 GiB, 0 descargas |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva este repositorio |

## Limitaciones y advertencias

- Dependencia exclusiva del runtime Zoomie: los pesos en formato `model.zoomie` no son cargables por las herramientas habituales (transformers, vLLM, llama.cpp, Ollama) sin una conversion previa.
- Repositorio sin adopcion: cero descargas y cero likes en el momento de la consulta, lo que indica que el artefacto no ha sido validado por la comunidad.
- Ausencia total de documentacion de calidad: no hay benchmarks, ni evaluacion de la degradacion introducida por la cuantizacion NVFP4, ni datos de contexto o idiomas.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: la licencia declarada es apache-2.0, que permite uso comercial, pero no se detallan condiciones adicionales del formato Zoomie ni del modelo base.
- Caveat para produccion: al no existir datos de rendimiento ni de estabilidad, no se recomienda su uso en produccion sin una evaluacion propia previa.
- El repositorio ocupa 6.3 GB en total porque incluye ambas variantes; descargar solo la carpeta de la variante necesaria reduce el consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.5-4B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime Zoomie: https://github.com/dillon-blake/Zoomie
- Variante NVFP4: https://huggingface.co/ZoomieProject/Qwen3.5-4B-Zoomie/tree/main/nvfp4
- Variante NVFP4-Compact: https://huggingface.co/ZoomieProject/Qwen3.5-4B-Zoomie/tree/main/nvfp4-compact
