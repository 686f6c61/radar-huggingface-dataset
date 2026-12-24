# ZoomieProject/Qwen3.8-27B-Zoomie

## Resumen

Qwen3.8-27B-Zoomie es una distribucion cuantizada del modelo Qwen/Qwen3.8-27B publicado por ZoomieProject. El repositorio no contiene pesos en formato convencional, sino paquetes de pesos propietarios de Zoomie (archivos `model.zoomie`), generados a partir del checkpoint original de Qwen mediante la herramienta de compresion `compressed-tensors`. El modelo base tiene 27.000 millones de parametros, aunque la model card no detalla arquitectura ni contexto.

La ficha resulta relevante para desarrolladores que ya utilicen el runtime Zoomie y necesiten reducir la huella de memoria del modelo base: se ofrecen dos variantes cuantizadas en NVFP4 (17,13 GiB y 14,44 GiB) y un drafter de decodificacion especulativa DFlash 2 (1,57 GiB). El repositorio ocupa 35,6 GB e incluye, por cada variante, una receta de construccion (`build.toml`) y una tarjeta con la verificacion del checkpoint de origen.

La licencia declarada es Apache 2.0 y el proyecto se ha publicado el 21 de diciembre de 2026, con una actualizacion el 24 de diciembre de 2026. No constan descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; el paquete es una cuantizacion) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4; NVFP4-Compact |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zoomie` (paquetes propietarios de Zoomie); el repo tambien usa `compressed-tensors` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen/Qwen3.8-27B (tipo de transformer, atencion, atencion lineal, etc.). Lo que si documenta es el proceso de empaquetado: cada variante contiene un archivo `model.zoomie` con los pesos cuantizados, el checkpoint de origen registrado sin pesos (commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`), la receta de cuantizacion y un `build.toml` que permite reconstruir la variante.

Las dos variantes disponibles son NVFP4 (17,13 GiB) y NVFP4-Compact (14,44 GiB), ambas en precision de 4 bits de punto flotante con formato NVFP4. Ademas se incluye un drafter DFlash 2 (1,57 GiB) para decodificacion especulativa, que propone varios tokens por paso para que el modelo principal los verifique, reduciendo la latencia de generacion. No se dispone de informacion sobre datos de entrenamiento, tokens procesados, RLHF/DPO ni innovaciones de atencion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen/Qwen3.8-27B, aunque no se detallan en la model card.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del repo aparece vacio.
- Decodificacion especulativa: si, mediante el drafter DFlash 2 incluido en el repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue en entornos con VRAM limitada: la variante NVFP4-Compact (14,44 GiB) permite ejecutar un modelo de 27B en GPUs con 24 GB de VRAM, algo inviable con pesos en fp16 (aproximadamente 54 GB).
- Inferencia de baja latencia con decodificacion especulativa: el drafter DFlash 2 acelera la generacion al proponer varios tokens por paso, util en servicios interactivos donde el tiempo hasta el primer token y el throughput importan.
- Integracion en pipelines existentes de Zoomie: si la organizacion ya usa el runtime Zoomie, estos paquetes se integran directamente mediante `build.toml` sin necesidad de conversion adicional.
- Evaluacion comparativa de cuantizaciones: disponer de NVFP4 y NVFP4-Compact permite medir el compromiso entre calidad y memoria en el mismo modelo base.
- Prototipado de asistentes conversacionales: el modelo base Qwen3.8-27B esta orientado a generacion de texto, por lo que sirve para prototipos de chat y generacion, siempre que la ventana de contexto del modelo base sea suficiente (no confirmada aqui).
- Reproducibilidad de builds: cada variante incluye la receta y el checkpoint de origen, lo que facilita auditorias y reconstrucciones deterministas en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,13 GiB para NVFP4 y 14,44 GiB para NVFP4-Compact, sin contar el overhead del runtime ni la cache KV; con el drafter DFlash 2 se anaden 1,57 GiB.
- GPU recomendadas: no especificadas en la model card. Por tamano, encajan en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, L40S, A10G) para la variante Compact; NVFP4 requiere algo mas de margen.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como la RTX 4090, especialmente la variante NVFP4-Compact; conviene reservar memoria para la cache KV y el runtime.
- Opciones de despliegue: el formato `.zoomie` es propietario de Zoomie, por lo que el despliegue requiere el runtime Zoomie (https://github.com/dillon-blake/Zoomie). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Zoomie (NVFP4) | 27B | no disponible | NVFP4 | Apache 2.0 | `.zoomie` |
| Qwen3.8-27B-Zoomie (NVFP4-Compact) | 27B | no disponible | NVFP4-Compact | Apache 2.0 | `.zoomie` |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | sin cuantizar | no disponible en esta ficha | safetensors (presumible) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma del modelo base.
- El formato `.zoomie` es propietario: no es portable a ecosistemas estandar como llama.cpp, vLLM u Ollama sin herramientas de Zoomie.
- La cuantizacion a 4 bits (NVFP4) puede degradar la calidad respecto al modelo base en tareas sensibles; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B, cuya licencia no se detalla en esta ficha.
- El repositorio no declara idiomas soportados ni pipeline, lo que dificulta evaluar su idoneidad multilingue.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- El drafter DFlash 2 tiene su propia licencia y autores, documentados en su carpeta `dflash2/`; deben revisarse antes de su uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.8-27B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Zoomie: https://github.com/dillon-blake/Zoomie
- Variante NVFP4: https://huggingface.co/ZoomieProject/Qwen3.8-27B-Zoomie/tree/main/nvfp4
- Variante NVFP4-Compact: https://huggingface.co/ZoomieProject/Qwen3.8-27B-Zoomie/tree/main/nvfp4-compact
- Drafter DFlash 2: https://huggingface.co/ZoomieProject/Qwen3.8-27B-Zoomie/tree/main/dflash2
