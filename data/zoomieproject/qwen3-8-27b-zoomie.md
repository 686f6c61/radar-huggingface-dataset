# ZoomieProject/Qwen3.8-27B-Zoomie

## Resumen

Qwen3.8-27B-Zoomie es un paquete de pesos cuantizados del modelo Qwen/Qwen3.8-27B, publicado por ZoomieProject el 21 de diciembre de 2026. No se trata de un entrenamiento nuevo ni de un ajuste fino, sino de una conversión del checkpoint base de Qwen a un formato propietario denominado `model.zoomie`, orientado a la herramienta Zoomie (repositorio de GitHub de Dillon Blake) y generado mediante la librería `compressed-tensors`.

El repositorio ocupa 18,4 GB e incluye una única variante documentada en la model card: NVFP4, con un pack de 17,13 GiB. Cada carpeta de variante contiene el archivo `model.zoomie`, el checkpoint de origen registrado sin pesos, la receta de cuantización, una tarjeta con la verificación del modelo y el archivo `build.toml` necesario para reconstruirlo. La relevancia actual es limitada: el modelo no tiene descargas ni likes, no declara pipeline y depende de una herramienta externa concreta para su uso, por lo que su interés es principalmente como ejemplo de empaquetado de pesos cuantizados en formato NVFP4.

La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni resultados de evaluación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3.8-27B, no detallada) |
| Parametros totales | 27B segun la denominacion del modelo base; no disponible en la ficha |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (variante documentada); el repositorio usa `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `model.zoomie` (formato propietario de Zoomie); no se distribuyen safetensors ni GGUF en la informacion disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. El checkpoint deriva de Qwen/Qwen3.8-27B en el commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`, pero la model card no describe capas, atencion, tipo de transformer ni innovaciones tecnicas. Tampoco se indican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

Lo unico documentado es el proceso de empaquetado: cada variante se genera a partir del checkpoint base, se registra la receta de cuantizacion y se incluye un `build.toml` con la seccion `[model] pack` apuntando a la carpeta de la variante. La unica variante listada es NVFP4, con un tamano de pack de 17,13 GiB frente a los 18,4 GB del repositorio completo. No hay informacion sobre calibracion, metodo de cuantizacion por capas ni precision de las activaciones.

## Capacidades

- Generacion de texto: no disponible de forma explicita; se asume la del modelo base Qwen3.8-27B, sin detalle.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no disponible. Si el modelo base emplea etiquetas think, no se menciona en la informacion proporcionada.
- Empaquetado en formato Zoomie: capacidad propia del repositorio, no del modelo; permite reconstruir el checkpoint mediante `build.toml`.

## Casos de uso

- Inferencia con la herramienta Zoomie: el caso de uso directo es cargar el pack NVFP4 mediante el repositorio de Dillon Blake, usando el `build.toml` incluido para reconstruir el modelo desde la carpeta de variante. Es adecuado porque el formato `model.zoomie` esta disenado para ese flujo.
- Evaluacion de cuantizacion NVFP4: investigadores que quieran medir la perdida de calidad de Qwen3.8-27B al pasar a NVFP4 pueden usar este pack como referencia, comparando contra el checkpoint original en el commit indicado.
- Despliegue en GPU con soporte FP4: el formato NVFP4 esta pensado para hardware que acelera operaciones de 4 bits; el pack de 17,13 GiB reduce el espacio frente a los pesos en precision completa, lo que facilita la carga en memorias de GPU de gama alta.
- Reproduccion de builds: el repositorio guarda el checkpoint sin pesos y la receta, de modo que un equipo puede auditar exactamente que transformacion se aplico y regenerar el pack con la misma configuracion.
- Integracion en pipelines internos de empaquetado: sirve como plantilla para crear packs Zoomie de otros modelos Qwen, replicando la estructura de carpetas, tarjeta y `build.toml`.
- Pruebas de compatibilidad de formatos: desarrolladores de herramientas de inferencia pueden usar este repositorio para validar el soporte de `compressed-tensors` y del formato `model.zoomie` en sus cargadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack NVFP4 ocupa 17,13 GiB en disco; no se indica la VRAM necesaria en ejecucion ni el overhead de activaciones y KV cache.
- GPU recomendadas: no disponible. El formato NVFP4 sugiere hardware con soporte de precision FP4, pero la informacion proporcionada no especifica modelos.
- Compatibilidad con GPU de consumo: no disponible; 17,13 GiB de pesos superan la VRAM de la mayoria de GPU de consumo actuales, aunque no hay datos oficiales.
- Opciones de despliegue: la unica documentada es la herramienta Zoomie (https://github.com/dillon-blake/Zoomie). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Zoomie (este) | 27B (segun base) | no disponible | `model.zoomie` (NVFP4) | apache-2.0 | Repo Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors (base) | no disponible en la ficha | Modelo base referenciado |
| Otras cuantizaciones de Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto ni calidad frente a alternativas. La unica comparacion posible es de formato y licencia: este repositorio es una cuantizacion NVFP4 del modelo base Qwen, con la misma licencia Apache 2.0 declarada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluacion de sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; no se han publicado metricas de fidelidad ni evaluaciones.
- Limitaciones de contexto o idioma: no disponible; el campo de idiomas figura como no disponible y no se indica longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen/Qwen3.8-27B, que no se detalla en la ficha.
- Dependencia de herramienta externa: el formato `model.zoomie` solo es utilizable con Zoomie; no hay pesos en safetensors ni GGUF, lo que impide cargarlo en vLLM, llama.cpp u otros motores sin conversion previa.
- Perdida de precision: al ser una cuantizacion NVFP4, cabe esperar degradacion respecto al checkpoint original, aunque no se cuantifica en la informacion disponible.
- Madurez del repositorio: 0 descargas, 0 likes, creado y actualizado el mismo dia, sin pipeline declarado; es un artefacto reciente y sin validacion comunitaria.
- Trazabilidad: se indica el commit del modelo base (`37561816e66b5b9153b1b64c10968c18c1e6f4a0`), pero no se documenta el metodo de calibracion ni los parametros exactos de cuantizacion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.8-27B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta Zoomie: https://github.com/dillon-blake/Zoomie
- Variante NVFP4 (referencia en la model card): `nvfp4/README.md` dentro del repositorio
