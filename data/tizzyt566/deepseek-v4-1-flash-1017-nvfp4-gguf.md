# TizzyT566/DeepSeek-V4.1-Flash-1017-NVFP4-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017 NVFP4 GGUF es una conversión al formato GGUF del checkpoint cuantizado en NVFP4 publicado por NVIDIA (`nvidia/DeepSeek-V4.1-Flash-1017-NVFP4`), que a su vez deriva del modelo original `deepseek-ai/DeepSeek-V4.1-Flash-1017`. La conversión la firma el usuario TizzyT566 y está pensada para su uso con llama.cpp. El modelo base es un transformer multimodal de tipo image-text-to-text con 551.880.886.384 parámetros totales (unos 552 mil millones), lo que lo sitúa en la gama de modelos frontera de gran escala.

El interés de esta publicación no está en el modelo en sí, sino en el empaquetado: mantiene los expertos enrutados en NVFP4 nativo y las tablas Engram/n-gram en MXFP4 nativo, ambos como repack bit-exacto sin recalibración ni re-cuantización, y de-cuantiza los pesos densos de FP8-E4M3 a BF16. Esto permite ejecutar un modelo de 552 mil millones de parámetros en llama.cpp conservando la fidelidad numérica del checkpoint original de NVIDIA.

La relevancia es práctica: ofrece una ruta de despliegue en ecosistema GGUF (llama.cpp, y por extensión herramientas compatibles) para un modelo que de otro modo requeriría stacks propietarios de NVIDIA. El repo ocupa 428 GB y se distribuye en tres ficheros (texto, Engram y proyector de visión). La licencia es MIT, heredada del checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados (MoE) y tablas Engram/n-gram; detalles finos no disponibles |
| Parametros totales | 551.880.886.384 (unos 552 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, E2M1 + escalas de bloque E4M3), MXFP4 (tablas Engram, E2M1 + escalas E8M0), BF16 (pesos densos de atencion/FFN/expertos compartidos), F32/BF16 (normas, routers, puerta Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del checkpoint fuente) |
| Formato de pesos | GGUF (tres ficheros: texto, Engram y mmproj de vision) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base más allá de lo deducible del empaquetado: se trata de un transformer con expertos enrutados distribuidos en 40 capas con 384 expertos por capa, además de expertos compartidos, atención y FFN densos, y un componente Engram consistente en tablas de n-gram por capa. Incorpora además un codificador de visión y proyector (identificador `deepseek41v`) para entrada de imagen. Los detalles de dimensiones ocultas, número de cabezas, ratio de activación de expertos y contexto máximo no están disponibles en la información proporcionada.

En cuanto al entrenamiento, esta ficha corresponde a una conversión de pesos, no a un modelo entrenado por el autor: no hay información sobre número de tokens, composición del dataset, RLHF/DPO ni innovaciones de entrenamiento. La innovación técnica documentada es la del propio repack: los códigos FP4 y los bytes de escala originales (E8M0/E4M3) se preservan exactamente, reordenando solo las posiciones de bit para ajustarse al layout de bloque de GGML, con verificación bit-exacta contra el checkpoint fuente. La conversión se realizó con el commit `bbad387cf9a58ed19722e3a14ea7bdf35331f067` de llama.cpp (2026-12-12).

## Capacidades

- Generación de texto y razonamiento de propósito general, a partir de un modelo de 552 mil millones de parámetros.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con codificador de visión incluido en el fichero mmproj.
- Soporte de tablas Engram/n-gram por capa, un mecanismo de memoria asociativa a nivel de modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local de un modelo frontera en llama.cpp: cargando conjuntamente el GGUF de texto y el de Engram, un equipo con suficiente memoria puede servir un modelo de 552 mil millones de parámetros sin depender del stack propietario de NVIDIA, gracias a que los expertos se mantienen en NVFP4 nativo.
- Análisis de documentos con imágenes: el fichero mmproj permite pasar capturas, diagramas o páginas escaneadas junto con texto para tareas de extracción y resumen multimodal.
- Investigación sobre cuantización FP4: el repo sirve como referencia reproducible de repack bit-exacto NVFP4/MXFP4 a GGUF, útil para validar implementaciones de tipos de bloque en GGML.
- Evaluación comparativa de fidelidad numérica: al conservar los bytes de escala originales, permite medir en llama.cpp si el comportamiento del modelo coincide con el del checkpoint NVFP4 de NVIDIA en tareas de referencia.
- Procesamiento por lotes offline de gran volumen: con llama.cpp en servidor y suficiente VRAM/RAM, se pueden encolar tareas de generación y clasificación sin coste por token de API.
- Prototipado de asistentes con contexto multimodal: integrable en aplicaciones que necesiten alternar turnos de texto e imagen, siempre que el hardware soporte el tamaño del modelo.
- Verificación de licencia para uso comercial: al ser MIT, encaja en productos propietarios sin las restricciones habituales de otros modelos frontera, sujeto a revisar los términos del modelo base de DeepSeek.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo completo ocupa 428 GB; los ficheros suman aproximadamente 300,5 GiB (texto) + 97,3 GiB (Engram) + 0,9 GiB (mmproj), es decir, unos 398,7 GiB en disco.
- Para inferencia hay que cargar simultáneamente el GGUF de texto y el de Engram: se necesita del orden de 400 GB de memoria combinada (VRAM más RAM) en el mejor de los casos, sin margen para caché KV.
- No cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB, ni siquiera varias en paralelo sin offload masivo a RAM). Requiere configuraciones de varios aceleradores de datacenter (A100 80 GB, H100 80 GB) o un servidor con gran cantidad de RAM y offload parcial.
- El offload a CPU es posible en llama.cpp, pero con un modelo de este tamaño la latencia será muy alta y el throughput bajo; no se dispone de cifras medidas.
- Despliegue: llama.cpp (llama-cli, llama-server) con los flags `-m`, `--ple` y `--mmproj`. Otros runners GGUF (Ollama, vLLM, TGI) no están documentados para este modelo en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 NVFP4 GGUF (este) | 552 mil millones | no disponible | GGUF (NVFP4/MXFP4/BF16) | MIT | Conversion comunitaria para llama.cpp |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | 552 mil millones | no disponible | Checkpoint NVFP4 nativo | MIT (segun modelo base) | Requiere stack NVIDIA |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 552 mil millones | no disponible | safetensors (original) | MIT | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Conversión comunitaria: no está desarrollada ni respaldada por NVIDIA ni por DeepSeek; la model card lo indica explícitamente.
- Requisito de memoria extremo (unos 400 GB combinados), lo que excluye su uso en hardware de consumo y encarece cualquier despliegue.
- Sin datos publicados de benchmarks, contexto máximo, idiomas ni parámetros activos: no se puede evaluar su calidad frente a alternativas.
- Riesgo de alucinación y sesgos: propios del modelo base, no documentados en esta ficha.
- La licencia MIT se hereda del checkpoint fuente; conviene verificar los términos del modelo original de DeepSeek antes de un uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- Dependencia de una versión concreta de llama.cpp (commit de 2026-12-12) para los tipos NVFP4/MXFP4; versiones anteriores pueden no cargar los ficheros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TizzyT566/DeepSeek-V4.1-Flash-1017-NVFP4-GGUF
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Modelo base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- llama.cpp: https://github.com/ggml-org/llama.cpp
