# ProprietaryLegal/dsv41-kv-page-packing-1m

## Resumen

DeepSeek-V4.1-Flash KV page packing on DGX Spark / GB10 with x86 RTX 3090 offload es un overlay experimental publicado por ProprietaryLegal (a través de su brazo de investigación PLI Labs) sobre la imagen de servicio HeNryous `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5`. No es un modelo de pesos nuevos: es un conjunto de parches al código Python del motor de inferencia (vLLM) que implementa *KV page packing*, ajustes de memoria en el nodo cabeza y un límite de contexto extendido, orientado a servir DeepSeek-V4.1-Flash en dos nodos DGX Spark (GB10) con un host x86 provisto de RTX 3090 como offload.

El problema que aborda es la memoria: el asignador base deja hueco sin usar dentro de algunos grupos de KV comprimido, y el límite de contexto más largo consume memoria del nodo cabeza para cachés de posición y workspaces. El *page packing* coloca más páginas KV comprimidas dentro del mismo *stride* del asignador, preservando el formato de registro FP8 y el tamaño del pool asignado. El límite de contexto desplegado fue de 327.680 tokens.

El proyecto está marcado como **retirado**: se conserva como registro del método, y el autor remite a la build vigente DGX 2X AmPLIfy. Es relevante para desarrolladores que trabajan en optimización de KV cache, contexto largo en hardware tipo Grace-Blackwell y despliegues multi-nodo con offload por PCIe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: overlay de parches sobre el motor de inferencia de DeepSeek-V4.1-Flash; arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens desplegados (se probó 524.288; el test de 1.048.576 tokens se descartó antes de ejecutarse en GB10) |
| Tipos de cuantizacion | KV cache en FP8 (formato de registro preservado); NVFP4 KV debe permanecer desactivado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el artefacto publicado es un overlay de código Python, no pesos) |

## Arquitectura y entrenamiento

El artefacto no entrena ningún modelo: aplica la cadena de parches de HeNryous a los fuentes Python de la imagen `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5`. Los parches seleccionados son 0051, 0053, 0057, 0059 (solo como dependencia de código), 0060 y 0076; el manifiesto `code/kvpack/MANIFEST.json` fija la revisión donante, los hashes de los parches, la imagen y los hashes de ficheros base y overlay.

Técnicamente, el *page packing* rellena el espacio libre de algunos grupos de KV comprimido dentro del *stride* ya existente del asignador, sin aumentar la reserva del pool ni alterar el formato FP8 de los registros. Los conmutadores de memoria, por separado, eliminan un búfer residual sin uso y modifican los tiempos de vida y el *aliasing* del *prompt-scratch*. El cambio de límite de contexto es una tercera decisión independiente. Montado sin conmutadores, el overlay ejecuta los caminos de código de la imagen base; los presets experimentales activan sus características de forma explícita y deben tratarse como opt-in. Se menciona *speculative decoding* con un drafter remoto, sin datos de entrenamiento ni de RLHF/DPO disponibles.

## Capacidades

- Sirve el modelo base DeepSeek-V4.1-Flash (capacidades del modelo base no disponibles en la información proporcionada).
- Ampliación de contexto útil hasta 327.680 tokens mediante empaquetado de páginas KV comprimidas.
- Reducción de memoria por token en la KV cache sin incrementar el tamaño del pool asignado.
- Decodificación especulativa con drafter remoto (el drafter debe aceptar posiciones en todo el rango de contexto solicitado).
- Compatibilidad con caché de prefijos, aunque el autor exige validar la identidad de prefijos tras el packing.
- Presets de experimentación explícitos y conmutadores de memoria independientes para aislar efectos.
- Soporte de despliegue distribuido TP2 en dos nodos GB10 con offload a host x86 con RTX 3090.
- No incluye módulo de visualización de KV: el conmutador opcional de KV-display debe permanecer desactivado porque el módulo no se distribuye.

## Casos de uso

- Auditoría de documentos legales de gran volumen: el límite de 327.680 tokens permite cargar contratos, expedientes y correspondencia extensa en un único contexto, lo que encaja con el enfoque legal de PLI Labs y evita trocear documentos con pérdida de referencias cruzadas.
- Análisis de repositorios de código completos: los tags incluyen `source-code`, y el contexto largo permite razonar sobre ficheros relacionados sin recuperación intermedia.
- Pruebas reproducidas de memoria en hardware Grace-Blackwell: el manifest con hashes permite reconstruir exactamente la imagen base y el overlay para repetir las mediciones de 2026-10-23 en dos nodos GB10 con TP2.
- Validación de caché de prefijos: el caso de uso explícito consiste en comprobar si los aciertos de prefix-cache siguen siendo correctos tras aplicar el packing, antes de combinarlo con almacenamiento de prefijos.
- Investigación sobre asignadores de KV cache: el hallazgo de espacio libre en grupos de KV comprimido dentro del *stride* es reutilizable como referencia para implementar packing en otros motores.
- Despliegues con offload PCIe a GPU de consumo: el stack permite usar RTX 3090 en un host x86 como nivel adicional de memoria junto a nodos GB10.
- Test de estrés bajo presión de memoria forzada: el proyecto define comprobaciones de presión forzada y el criterio de parada de mantener MemAvailable ≥ 1,5 GiB por nodo, útil como protocolo en pruebas de capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos son de estado y operación: el packing entró en servicio el 23 de octubre de 2026 con 327.680 tokens; a 524.288 tokens pasaron las comprobaciones de corrección pero algunas ejecuciones mostraron un *cold prefill* más lento, y las pruebas en ese límite terminaron el 26 de octubre sin despliegue ni causa confirmada. El autor advierte explícitamente de que estos resultados **no** establecen una mejora de velocidad de decodificación y que la aritmética del asignador no demuestra concurrencia utilizable.

## Requisitos de hardware

- Dos nodos DGX Spark (GB10) en TP2 más un host x86 con RTX 3090 para el offload del drafter y la pila de inferencia.
- Imagen base exacta y hashes de ficheros fijados en `code/kvpack/MANIFEST.json`, con el árbol de fuentes Python descomprimido de esa imagen.
- Checkout limpio del repositorio donante en la revisión fijada por el manifiesto.
- Docker con soporte de `--pull never`, Bash, Python, Git, GNU patch y coreutils; las comprobaciones aritméticas y de scorer en CPU solo requieren la librería estándar de Python.
- Un launcher que monte el mismo overlay revisado y pase las mismas variables de entorno en runtime a ambos contenedores, incluyendo engine y worker.
- Durante las pruebas supervisadas de contexto largo: mantener MemAvailable ≥ 1,5 GiB en cada nodo como condición de parada, no como reserva general.
- VRAM estimada para inferencia y throughput/latencia: no disponibles en la información proporcionada. No cabe en GPU de consumo individual para el modelo completo; las RTX 3090 actúan únicamente como host de offload.
- Opciones de despliegue: vLLM (image de HeNryous parcheada con esta cadena de parches), sin referencias a llama.cpp, Ollama ni TGI en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Este overlay (dsv41-kv-page-packing) | DGX 2X AmPLIfy | DGX sPLIce |
|---|---|---|---|
| Función | Packing de KV + switches de memoria + límite de contexto | Build vigente indicada por el autor | Variante con drafter y offload x86 |
| Hardware | 2x DGX Spark + host x86 con RTX 3090 | 2x DGX Spark, TP2 | 2x DGX Spark + 2x RTX 3090 (drafter) |
| Contexto | 327.680 tokens | no disponible | no disponible |
| Formato/cuantización | KV FP8, packing | incluye EXL3 según el nombre del artefacto | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Estado | Retirado, conservado como registro | Actual | Activo según referencia del autor |

No se han identificado en la información proporcionada modelos o builds comparables de terceros con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Proyecto retirado: no es una build mantenida; el autor redirige a DGX 2X AmPLIfy para dos DGX Spark.
- No demuestra mejora de velocidad de decodificación ni concurrencia de peticiones utilizable; la aritmética del asignador no equivale a rendimiento.
- El test de 1.048.576 tokens no se ejecutó en GB10 y a 524.288 se observó un *cold prefill* más lento sin causa confirmada: no hay evidencia de estabilidad por encima de 327.680 tokens.
- NVFP4 KV debe permanecer desactivado; está presente solo porque la cadena de parches upstream depende de su código.
- El conmutador de KV-display debe permanecer desactivado: el módulo de visualización no se distribuye.
- Riesgos de integración: revisión de imagen sin revisar, conmutadores inconsistentes entre rango y rango, o un límite de contexto que el drafter remoto no puede servir invalidan el despliegue.
- Debilidad en la validación: el autor exige completar las pruebas de inertness, packing, corrupción, identidad de prefijos, memoria y presión forzada antes de combinar el overlay con almacenamiento de prefijos o cambios de planificación, y validar las combinaciones por separado aunque los ficheros montados no se solapen.
- No se dispone de información sobre idiomas, sesgos o tasas de alucinación; dependen del modelo base DeepSeek-V4.1-Flash.
- Licencia Apache-2.0 en el artefacto de overlay, pero la imagen base, el modelo y el worker remoto son requisitos externos con sus propias condiciones, no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-kv-page-packing-1m
- Variante relevante (señalada por el autor): https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Colección: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- GitHub del proyecto: https://github.com/ProprietaryLegal/dsv41-kv-page-packing-1m
- Archivo de fuentes del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Harness de medición: https://github.com/ProprietaryLegal/dsv41-window-harness
- Drafting muestreado: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe de estado del 27 de octubre: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- DGX sPLIce (GitHub): https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- DGX 2X AmPLIfy (GitHub): https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
