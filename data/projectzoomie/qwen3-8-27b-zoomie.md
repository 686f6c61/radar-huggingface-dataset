# ProjectZoomie/Qwen3.8-27B-Zoomie

## Resumen

`ProjectZoomie/Qwen3.8-27B-Zoomie` es un conjunto de paquetes de pesos (weight packs) de cuantización del modelo base `Qwen/Qwen3.8-27B`, publicados por el usuario ProjectZoomie en formato propio de la herramienta Zoomie, compatible con `compressed-tensors`. No se trata de un modelo entrenado desde cero, sino de una redistribución cuantizada del checkpoint de Qwen, identificado en la model card por el hash de commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`.

El repositorio incluye dos variantes de cuantización del mismo modelo: `nvfp4/` (NVFP4, 17,13 GiB) y `nvfp4-compact/` (NVFP4-Compact, 14,44 GiB), además de un borrador para decodificación especulativa denominado DFlash 2 (`dflash2/`, 1,57 GiB). Cada carpeta contiene un archivo `model.zoomie` o `drafter.zoomie`, el registro del checkpoint de origen sin pesos, la receta de cuantización y una tarjeta con el `build.toml` que permite reconstruir el paquete.

Su relevancia actual reside en que ofrece una ruta de despliegue con cuantización NVFP4 de un modelo de 27.000 millones de parámetros, reduciendo el peso en disco a 17,13 GiB (o 14,44 GiB en la variante compacta) frente al tamaño del repositorio completo, de 35,6 GB, y añadiendo decodificación especulativa para aumentar el throughput de inferencia. La licencia declarada es Apache 2.0 y el repositorio se creó el 21 de diciembre de 2026, con última actualización el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen/Qwen3.8-27B) |
| Parametros totales | 27B segun el nombre del modelo base; numero exacto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 y NVFP4-Compact (formato compressed-tensors); decodificacion especulativa con drafter DFlash 2 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Paquetes Zoomie (`.zoomie`: `model.zoomie`, `drafter.zoomie`); tags del repo: safetensors, compressed-tensors |

Otros datos del repositorio:

| Dato | Valor |
|---|---|
| ID de Hugging Face | ProjectZoomie/Qwen3.8-27B-Zoomie |
| Modelo base | Qwen/Qwen3.8-27B (relacion: quantized) |
| Tamano del repo | 35,6 GB |
| Variante NVFP4 | 17,13 GiB |
| Variante NVFP4-Compact | 14,44 GiB |
| Drafter DFlash 2 | 1,57 GiB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-25 |
| Region | us |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `Qwen/Qwen3.8-27B` (tipo de transformer, atencion, número de capas, cabezas o si emplea mezcla de expertos). Lo que sí documenta la model card es el proceso de empaquetado: cada variante se genera a partir del checkpoint de Qwen registrado sin pesos, junto con su receta de cuantización, y se reconstruye mediante una tabla `build.toml` con la sección `[model] pack` y la ruta (`path`) apuntando a la carpeta del paquete.

El repositorio distribuye dos recetas de cuantización NVFP4: la variante estándar (17,13 GiB) y la compacta (14,44 GiB). Además, incorpora un borrador DFlash 2 de 1,57 GiB para decodificación especulativa: el drafter propone varios tokens simultáneamente y el modelo principal los verifica, lo que acelera la generación. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones de arquitectura del modelo base.

## Capacidades

- No se documentan capacidades especificas del modelo en la informacion proporcionada.
- El modelo base se identifica como Qwen/Qwen3.8-27B, pero la model card disponible solo describe el empaquetado y la cuantizacion, no las tareas que resuelve.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio figura como no disponible).
- Capacidad especial confirmada: decodificacion especulativa mediante el drafter DFlash 2, aplicable a cualquiera de las variantes NVFP4.

## Casos de uso

- Despliegue de inferencia con cuantizacion NVFP4: usar la variante `nvfp4/` (17,13 GiB) o `nvfp4-compact/` (14,44 GiB) en lugar de los pesos completos (repo de 35,6 GB) para reducir el espacio en disco y la memoria necesaria, siempre que el entorno de ejecucion soporte paquetes Zoomie/compressed-tensors.
- Aceleracion de la generacion con decodificacion especulativa: cargar el drafter `dflash2/` (1,57 GiB) junto con cualquiera de las variantes para que proponga varios tokens por paso y el modelo los verifique, reduciendo la latencia por token en tareas de generacion de texto largo.
- Reconstruccion reproducible de paquetes: a partir del `build.toml` y la receta incluidos en cada carpeta, reconstruir el paquete de pesos desde el checkpoint de Qwen registrado (commit `37561816e66b5b9153b1b64c10968c18c1e6f4a0`), lo que facilita auditorias de procedencia en pipelines de MLOps.
- Experimentacion academica con cuantizacion NVFP4: comparar calidad y rendimiento entre NVFP4 y NVFP4-Compact sobre el mismo modelo base para evaluar el impacto de la compresion en tareas concretas.
- Integracion en entornos con presupuesto de memoria limitado: la variante compacta (14,44 GiB) permite cargar un modelo de 27B en GPUs con menos memoria que la necesaria para los pesos en precision original, cuando el runtime lo permita.
- Evaluacion de la herramienta Zoomie: emplear este repositorio como referencia para probar el flujo de trabajo de Zoomie (generacion de paquetes, carga de drafts y reconstruccion via `build.toml`) en un entorno de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia de peso en disco, NVFP4 ocupa 17,13 GiB, NVFP4-Compact 14,44 GiB y el drafter DFlash 2 1,57 GiB, a lo que habria que sumar memoria para el contexto y activaciones (no cuantificada en la informacion disponible).
- GPU recomendadas: no disponible. No se especifican modelos de GPU compatibles con NVFP4 ni con los paquetes Zoomie.
- Encaje en GPU de consumo: no disponible; no se indica si la cuantizacion NVFP4 es soportada en tarjetas consumer.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; la model card indica el uso de la herramienta Zoomie (https://github.com/dillon-blake/Zoomie) y el formato compressed-tensors.
- Latencia y throughput: no disponibles; solo se indica cualitativamente que la decodificacion especulativa con DFlash 2 hace una build mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProjectZoomie/Qwen3.8-27B-Zoomie (NVFP4) | 27B (segun nombre del base) | No disponible | No disponible | apache-2.0 | Hugging Face, paquete de 17,13 GiB |
| ProjectZoomie/Qwen3.8-27B-Zoomie (NVFP4-Compact) | 27B (segun nombre del base) | No disponible | No disponible | apache-2.0 | Hugging Face, paquete de 14,44 GiB |
| Qwen/Qwen3.8-27B (modelo base) | 27B (segun nombre) | No disponible | No disponible | No disponible en la informacion | Hugging Face (referenciado como base_model) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de terceros para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser una cuantizacion del modelo base, hereda el comportamiento del original, pero no hay datos especificos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: el repo declara Apache 2.0, pero la licencia y condiciones del modelo base Qwen/Qwen3.8-27B no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- La cuantizacion NVFP4 y NVFP4-Compact puede degradar la calidad respecto a los pesos originales; no se publican evaluaciones que lo cuantifiquen.
- El formato de pesos es propietario de la herramienta Zoomie (`.zoomie`), por lo que la compatibilidad con runtimes de inferencia convencionales (vLLM, llama.cpp, Ollama, TGI) no esta confirmada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- El pipeline figura como no disponible, lo que impide garantizar compatibilidad directa con las utilidades estandar del ecosistema transformers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProjectZoomie/Qwen3.8-27B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta Zoomie: https://github.com/dillon-blake/Zoomie
- Variante NVFP4: https://huggingface.co/ProjectZoomie/Qwen3.8-27B-Zoomie/tree/main/nvfp4
- Variante NVFP4-Compact: https://huggingface.co/ProjectZoomie/Qwen3.8-27B-Zoomie/tree/main/nvfp4-compact
- Drafter DFlash 2: https://huggingface.co/ProjectZoomie/Qwen3.8-27B-Zoomie/tree/main/dflash2
