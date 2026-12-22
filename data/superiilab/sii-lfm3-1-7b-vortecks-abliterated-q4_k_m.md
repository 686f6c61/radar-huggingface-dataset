# superiilab/Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_K_M

## Resumen

Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_K_M es un paquete de distribucion en formato "Sii Capsule" (`.siic`, v0.5.1) publicado por superiilab. No contiene pesos de modelo en sentido estricto: es un contenedor firmado de 54,57 MB que, junto con un modelo base concreto ya presente en disco, reconstruye byte a byte un archivo GGUF cuantizado Q4_K_M de 1,10 GB. El archivo reconstruido corresponde a la variante Q4_K_M del modelo Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF, un fine-tune "abliterated" de LiquidAI/LFM3-1.7B.

El modelo subyacente es LFM3-1.7B de Liquid AI, con 1,7 mil millones de parametros y licencia LFM Open License v1.0. La relevancia de esta publicacion no reside en el modelo en si, sino en el mecanismo de distribucion diferencial: si el usuario ya dispone del base `LFM3-1.7B-Q4_K_M.gguf`, la descarga se reduce un 95,04 % (de 1,10 GB a 54,57 MB) y la reconstruccion se verifica mediante SHA-256 y firma Ed25519. El cliente de restauracion, Sii Unfold, solo esta disponible para macOS sobre Apple Silicon.

El repo ocupa 0,1 GB, no tiene descargas ni likes registrados y fue creado en diciembre de 2026. La informacion disponible sobre el modelo subyacente (arquitectura, contexto, idiomas, benchmarks) es muy limitada en esta ficha, ya que la model card se centra exclusivamente en el empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; arquitectura concreta no documentada en la informacion proporcionada) |
| Parametros totales | 1,7 mil millones (segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (variante de esta release); existe una release hermana en Q4_0 |
| Idiomas soportados | no disponibles |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`, `license: other`) |
| Formato de pesos | GGUF (Q4_K_M); el artefacto descargado es un contenedor `.siic` que reconstruye el GGUF |

Datos adicionales del paquete:

| Propiedad | Valor |
|---|---|
| Paquete | Sii Capsule `.siic` v0.5.1 |
| Nombre de archivo | `LFM3-1.7B-Vortecks-Abliterated-Q4_K_M.siic` |
| Upstream original | Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF (commit d41a069845366e4770c12c104c1dff19ce7fe853) |
| Base requerido | LiquidAI/LFM3-1.7B-GGUF, archivo `LFM3-1.7B-Q4_K_M.gguf` (commit cd0c74c575b5c416f3011b5b4c298077f26ca8c2) |
| Salida restaurada | GGUF Q4_K_M, 1 archivo, 1.099.627.040 bytes |
| Tamano del Capsule | 54.568.896 bytes (54,57 MB) |
| Tamano del base | 1.099.627.808 bytes (1,10 GB) |
| Ratio de compresion diferencial | 20,15x frente a los bytes completos de salida |
| Verificacion | SHA-256 por archivo y firma Ed25519 |
| Tiempo de restauracion | 2,730 s (mediana de tres restauraciones en Apple M1 Pro, con base disponible) |
| Plataforma del cliente | Sii Unfold v0.5.1, macOS sobre Apple Silicon |

Hashes SHA-256 publicados:

| Archivo | Bytes | SHA-256 |
|---|---:|---|
| `LFM3-1.7B-Q4_K_M.gguf` (base) | 1.099.627.808 | `3793e1e6e2266919d6e015287221b41100175a98eddaba92e111aed3b05c93c4` |
| `LFM3-1.7B-Vortecks-Abliterated-Q4_K_M.siic` | 54.568.896 | `eb9d002da4b3390d5b4d64733d12b426a6e5c7eae7e116958c2c877069d01f9b` |
| `LFM3-1.7B-Vortecks-Abliterated-Q4_K_M.gguf` (salida) | 1.099.627.040 | `b145feb7fcc28fd0b4d0c2ef10a0f9ba4cbde17920ef2eb717afc8e8c6209e25` |

## Arquitectura y entrenamiento

La informacion proporcionada no documenta la arquitectura interna del modelo subyacente LiquidAI/LFM3-1.7B (tipo de transformer, atencion, capas, ventana de contexto ni datos de entrenamiento). Lo unico que se puede afirmar con la informacion disponible es que el modelo tiene 1,7 mil millones de parametros y que se distribuye en formato GGUF, lo que implica compatibilidad con runtimes de inferencia basados en llama.cpp.

El elemento diferencial de esta publicacion es de empaquetado y verificacion, no de arquitectura. El Capsule `.siic` se reconstruye contra un base concreto identificado por commit y SHA-256; Sii Unfold comprueba la firma Ed25519 y verifica los bytes reconstruidos contra el hash publicado, garantizando una salida identica bit a bit al GGUF de Vortecks. El proceso de reconstruccion descrito es de 2,730 s de mediana en Apple M1 Pro, excluyendo descargas y dependiente del estado de almacenamiento y cache.

El modelo upstream Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF es una variante "abliterated" del LFM3-1.7B, es decir, un ajuste orientado a reducir los rechazos del modelo. No se dispone en la informacion proporcionada de detalles sobre el dataset, el metodo de abliteracion, ni si hubo RLHF, DPO o entrenamiento adicional.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable en runtimes compatibles con llama.cpp.
- El modelo base LFM3-1.7B esta disenado por Liquid AI como modelo pequeno de lenguaje; las capacidades concretas (razonamiento, codigo, matematicas, multilingue) no estan documentadas en la informacion proporcionada.
- La variante "Abliterated" reduce los rechazos del modelo base, lo que amplia el rango de respuestas que genera sin filtros de seguridad del ajuste original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Restauracion verificable del artefacto GGUF mediante Sii Unfold, con comprobacion de firma y SHA-256.

## Casos de uso

- Distribucion economica de modelos en equipos con el base ya descargado: un usuario que ya tiene `LFM3-1.7B-Q4_K_M.gguf` descarga solo 54,57 MB en lugar de 1,10 GB (95,04 % menos transferencia) y reconstruye la variante abliterated localmente en unos 2,7 s en Apple M1 Pro.
- Verificacion de integridad en pipelines de modelos: los hashes SHA-256 y la firma Ed25519 permiten auditar que el GGUF restaurado coincide exactamente con el publicado por Vortecks, util en entornos donde la procedencia del artefacto es un requisito.
- Inferencia local en Apple Silicon: el GGUF Q4_K_M de 1,7B (1,10 GB) es adecuado para ejecucion en portatiles con memoria unificada, usando runtimes GGUF compatibles tras la restauracion con Sii Unfold.
- Experimentacion con modelos sin filtros de rechazo: la variante abliterated permite investigar el comportamiento del modelo en dominios donde el ajuste original declina responder, siempre dentro de los limites de la licencia LFM 1.0.
- Prototipado de asistentes de texto ligeros: un modelo de 1,7B cuantizado a Q4_K_M ocupa ~1,1 GB, lo que permite desplegarlo en equipos de desarrollo sin GPU dedicada.
- Archivado y replicacion de releases: el Capsule firmado actua como registro reproducible de una version concreta del GGUF (commit d41a069845366e4770c12c104c1dff19ce7fe853), facilitando la reconstruccion exacta en el futuro.
- Espejo via BitTorrent: la infraestructura de Super ii ofrece magnet y torrent del Capsule, util para distribucion descentralizada de artefactos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento medido es el tiempo de restauracion del Capsule: 2,730 s (mediana de tres restauraciones) en Apple M1 Pro con el base disponible en disco. No hay datos de latencia ni throughput de inferencia.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el GGUF Q4_K_M ocupa 1,10 GB en disco; la memoria necesaria en ejecucion es del orden de esa cifra mas el contexto y overhead del runtime (estimacion estandar para un 1,7B en Q4_K_M, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo es lo bastante pequeno para ejecutarse en CPU y en GPUs de consumo, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1,7B en Q4_K_M; no hay confirmacion en la documentacion.
- Restauracion del Capsule: requiere Sii Unfold v0.5.1 en macOS sobre Apple Silicon. No se documentan clientes para Linux ni Windows.
- Opciones de despliegue: tras restaurar el GGUF, cualquier runtime compatible con GGUF (llama.cpp y derivados). El cliente de restauracion es `sii-open` / Sii Unfold.
- Latencia y throughput estimados: no disponibles.
- Espacio en disco: reservar espacio para el base (1,10 GB), la salida completa (1,10 GB) y archivos temporales; en primera descarga con base y Capsule se transfieren 1,15 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_K_M (esta ficha) | 1,7B | no disponible | Capsule `.siic` que restaura GGUF Q4_K_M | LFM Open License v1.0 | Requiere base LiquidAI/LFM3-1.7B-GGUF Q4_K_M y cliente macOS Apple Silicon |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | no disponible | GGUF | LFM Open License v1.0 | Modelo base oficial; descarga completa de 1,10 GB en Q4_K_M |
| Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF | 1,7B | no disponible | GGUF | LFM Open License v1.0 (heredada) | Upstream directo de esta release; descarga completa del GGUF abliterated |
| Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_0 | 1,7B | no disponible | Capsule `.siic` que restaura GGUF Q4_0 | LFM Open License v1.0 | Release hermana con el mismo base y distinto Capsule |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros autores.

## Limitaciones y advertencias

- El repositorio no contiene un modelo listo para usar: contiene un Capsule de 54,57 MB que solo reconstruye el GGUF si se dispone del base exacto `LFM3-1.7B-Q4_K_M.gguf` del commit cd0c74c575b5c416f3011b5b4c298077f26ca8c2. Sin ese base, la restauracion no es posible tal como se describe.
- El cliente Sii Unfold v0.5.1 solo esta disponible para macOS sobre Apple Silicon; no se documentan alternativas para Linux, Windows o x86.
- La instalacion del cliente se realiza mediante un script remoto (`curl ... | sh`) y requiere iniciar sesion o registrarse en Super ii; conviene revisar el instalador antes de ejecutarlo.
- Las descargas de Super ii pueden requerir inicio de sesion, y BitTorrent comparte la direccion IP con pares y puede consumir ancho de banda de subida.
- La variante "Abliterated" reduce los rechazos del modelo base, lo que implica un mayor riesgo de generar contenido inapropiado o no alineado con politicas de seguridad; no es adecuada para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un modelo de 1,7B, por lo que cabe esperar una fiabilidad limitada en tareas de razonamiento complejo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un buen rendimiento en castellano.
- Restricciones de licencia: LFM Open License v1.0. Es una licencia "other" con terminos especificos que deben revisarse antes de cualquier uso comercial; no se detallan en la informacion proporcionada.
- La salida restaurada tiene un hash distinto al del base (1.099.627.040 bytes frente a 1.099.627.808 bytes), lo que confirma que el resultado es un artefacto distinto del base y no una copia de este.
- No hay descargas ni likes registrados, y el modelo se creo en diciembre de 2026; no existe evidencia de uso en produccion.
- El tiempo de restauracion publicado (2,730 s) excluye descargas y depende del almacenamiento y del estado de la cache.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_K_M
- Descarga del Capsule: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_K_M/resolve/main/LFM3-1.7B-Vortecks-Abliterated-Q4_K_M.siic?download=true
- Modelo base (LiquidAI): https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Archivo base Q4_K_M: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/resolve/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/LFM3-1.7B-Q4_K_M.gguf
- Upstream Vortecks: https://huggingface.co/Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF/tree/d41a069845366e4770c12c104c1dff19ce7fe853
- Release hermana Q4_0: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_0
- Licencia LFM 1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/raw/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/LICENSE
- Sii Capsule Explorer (Space): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#LFM3-1.7B-Q4_K_M
- Sii Unfold: https://superii.site/unfold
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro de verificacion: https://superii.site/torrents/LFM3-1.7B/LFM3-1.7B-Vortecks-Abliterated-Q4_K_M.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Registros de verificacion (dataset): https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catalogo Super ii: https://superii.site/torrent#LFM3-1.7B-Vortecks-Abliterated-Q4_K_M
- Descarga directa Super ii: https://superii.site/receive?item=LFM3-1.7B-Vortecks-Abliterated-Q4_K_M
- Magnet: https://superii.site/receive?item=LFM3-1.7B-Vortecks-Abliterated-Q4_K_M&mode=magnet
- Torrent: https://superii.site/receive?item=LFM3-1.7B-Vortecks-Abliterated-Q4_K_M&mode=torrent
- Perfil del autor: https://huggingface.co/superiilab
