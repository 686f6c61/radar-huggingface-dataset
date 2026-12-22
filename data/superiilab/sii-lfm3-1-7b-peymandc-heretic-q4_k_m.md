# superiilab/Sii-LFM3-1.7B-Peymandc-Heretic-Q4_K_M

## Resumen

Sii-LFM3-1.7B-Peymandc-Heretic-Q4_K_M es un paquete de distribucion en formato "Sii Capsule" (`.siic`, v0.5.1) publicado por superiilab. No es un modelo de lenguaje en si, sino un contenedor firmado de 27,32 MB que reconstruye byte a byte un archivo GGUF Q4_K_M de 1,10 GB a partir de una base local ya descargada. El GGUF restaurado corresponde a la variante "Heretic Uncensored" de LFM3 1.7B publicada por Peymandc, derivada a su vez del modelo base LiquidAI/LFM3-1.7B-GGUF.

El problema que resuelve es el de la distribucion eficiente de variantes derivadas de un modelo grande: si el usuario ya dispone del archivo base LFM3-1.7B-Q4_K_M.gguf, solo descarga 27,32 MB (un 97,52 % menos) y reconstruye el GGUF completo verificando la firma y el hash SHA-256. La reconstruccion se realiza con la herramienta Sii Unfold, disponible unicamente para macOS sobre Apple Silicon.

Su relevancia es de nicho: interesa a usuarios de Mac con chip Apple que quieran probar la variante sin censura de LFM3 1.7B sin volver a descargar 1,1 GB. Para el resto de plataformas o para uso directo en produccion, la ruta practica es descargar el GGUF original del repositorio de Peymandc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (heredada del modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1,7B (segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other` en el repo) |
| Formato de pesos | GGUF Q4_K_M (archivo restaurado); `.siic` como paquete de distribucion firmado |

Datos adicionales del paquete:

| Propiedad | Valor |
|---|---|
| Version del paquete | Sii Capsule `.siic` v0.5.1 |
| Tamano de la capsula | 27.324.795 bytes (27,32 MB) |
| Tamano del GGUF restaurado | 1.099.627.296 bytes (1,10 GB) |
| Base requerida | `LFM3-1.7B-Q4_K_M.gguf` (1.099.627.808 bytes) de LiquidAI/LFM3-1.7B-GGUF |
| SHA-256 de la capsula | `7e029b891db63b3f8d32cf0561f4212b36ff5ff1c3fa0bff963f7b1b8e0381bb` |
| SHA-256 del GGUF restaurado | `0c788e4d62f0b5d8ee630176de7f61085c3d800f4bea0f090c601aa7a3922653` |
| SHA-256 de la base | `3793e1e6e2266919d6e015287221b41100175a98eddaba92e111aed3b05c93c4` |
| Tiempo de restauracion | 2,495 s (mediana de tres restauraciones en Apple M1 Pro con la base disponible) |
| Ratio de compresion | 40,24x frente a los bytes del archivo completo |
| Requisito de cliente | Sii Unfold v0.5.1, macOS sobre Apple Silicon (SHA-256 del cliente: `6be955b30c6e10c175275eff7c7aef1e76d7ceb0735a334ec41dce66357a803f`) |

## Arquitectura y entrenamiento

La capsula no contiene pesos de red neuronal: contiene los deltas necesarios para reconstruir el GGUF de Peymandc/LFM3-1.7B-Heretic-Uncensored-GGUF a partir del GGUF base de LiquidAI/LFM3-1.7B-GGUF en cuantizacion Q4_K_M. La reconstruccion es determinista y verificable: Sii Unfold comprueba la firma Ed25519 del paquete y valida el SHA-256 de los bytes reconstruidos antes de exponer el archivo al runtime.

La arquitectura subyacente es la de LFM3 1.7B de Liquid AI, un modelo de 1,7B de parametros. La informacion proporcionada no detalla la arquitectura interna (transformer, MoE, SSM o hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta el procedimiento de "abliteracion" o eliminacion de rechazos aplicado por Peymandc en la variante Heretic Uncensored. La unica innovacion tecnica documentada es la propia capsula: deduplicacion a nivel de bytes contra una base conocida, con firma criptografica y verificacion SHA-256, lo que permite distribuir variantes de un modelo grande con un 97,52 % menos de transferencia.

## Capacidades

- El paquete en si no genera texto: su unica funcion es reconstruir y verificar el GGUF.
- Las capacidades de generacion dependen integramente del GGUF restaurado (LFM3 1.7B en la variante Heretic Uncensored de Peymandc).
- La model card del paquete no documenta capacidades especificas del modelo subyacente (razonamiento, codigo, matematicas, tool calling, agentes, multilingue, vision, modo thinking).
- Verificacion criptografica: firma Ed25519 y comprobacion SHA-256 de entrada y salida.
- Reutilizacion de base: la misma base LFM3 1.7B Q4_K_M desbloquea tambien las variantes Vortecks y la capsula de AtomicChat, segun la model card.
- Distribucion alternativa: espejos propios de Super ii y BitTorrent (magnet y archivo `.torrent`).

## Casos de uso

- Pruebas de variantes derivadas en Mac Apple Silicon: un desarrollador que ya tiene `LFM3-1.7B-Q4_K_M.gguf` descarga 27,32 MB en lugar de 1,10 GB y obtiene la variante Heretic Uncensored en unos 2,5 s de restauracion.
- Evaluacion comparativa de cuantizaciones y variantes: permite mantener una unica base en disco y reconstruir distintas variantes bajo demanda, ahorrando espacio y ancho de banda en equipos con almacenamiento limitado.
- Distribucion en entornos con ancho de banda restringido: el ratio de 40,24x reduce el coste de transferencia cuando la base ya esta presente en la maquina destino.
- Integridad de cadena de suministro de modelos: el par firma Ed25519 + SHA-256 permite auditar que el GGUF restaurado coincide exactamente con el publicado por el autor original, util en pipelines que exigen trazabilidad de artefactos.
- Archivo y replicacion: el paquete `.siic` actua como delta reproducible; junto con la base, permite reconstruir el modelo en cualquier momento sin depender de que el repositorio upstream siga disponible.
- Experimentacion con modelos sin censura en local: tras restaurar el GGUF, el archivo se carga en cualquier runtime compatible con GGUF (llama.cpp, Ollama, LM Studio) para pruebas de generacion en local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento documentado es el tiempo de restauracion: 2,495 s (mediana de tres ejecuciones) en un Apple M1 Pro con la base ya presente en disco. Este dato mide solo la reconstruccion y excluye descargas, cache y estado del almacenamiento.

## Requisitos de hardware

- VRAM para inferencia del GGUF restaurado: no disponible en la informacion proporcionada. Como referencia orientativa, un GGUF Q4_K_M de 1,7B ocupa 1,10 GB en disco y suele caber en GPUs consumer con 4-6 GB de VRAM, pero este dato no aparece en la documentacion del paquete.
- GPU recomendadas: no disponible.
- Compatibilidad consumer: el paquete se restaura unicamente en macOS sobre Apple Silicon (probado en Apple M1 Pro). El GGUF resultante es estandar y puede cargarse en cualquier runtime GGUF, aunque la model card no detalla requisitos del runtime.
- Espacio en disco: hay que reservar espacio para la base (1,10 GB), la capsula (27,32 MB), la salida completa (1,10 GB) y archivos temporales.
- Opciones de despliegue del paquete: Sii Unfold v0.5.1 (macOS Apple Silicon), descarga via `hf` CLI, espejos de Super ii y BitTorrent.
- Opciones de despliegue del GGUF restaurado: no documentadas en la model card; al ser GGUF Q4_K_M, es compatible con runtimes GGUF habituales.
- Latencia y throughput de inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sii-LFM3-1.7B-Peymandc-Heretic-Q4_K_M (este paquete) | 1,7B (heredados) | No disponible | Capsula `.siic` que reconstruye GGUF Q4_K_M | LFM Open License v1.0 | 27,32 MB; requiere base LFM3 1.7B Q4_K_M y Sii Unfold en macOS Apple Silicon |
| Peymandc/LFM3-1.7B-Heretic-Uncensored-GGUF | 1,7B | No disponible | GGUF | LFM Open License v1.0 | Fuente original del GGUF; descarga completa de 1,10 GB |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | No disponible | GGUF (incluye Q4_K_M) | LFM Open License v1.0 | Modelo base oficial; sirve como base requerida por la capsula |

La comparativa se limita a estos tres artefactos porque la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- El paquete no es un modelo ejecutable por si mismo: sin la base `LFM3-1.7B-Q4_K_M.gguf` y sin Sii Unfold no se puede restaurar el GGUF.
- Sii Unfold v0.5.1 solo esta disponible para macOS sobre Apple Silicon; en Linux o Windows no hay ruta documentada de restauracion.
- El instalador se ejecuta con `curl ... | sh` y requiere iniciar sesion o registrarse en Super ii; conviene revisar el script antes de ejecutarlo.
- Los espejos de Super ii pueden requerir inicio de sesion, y BitTorrent expone la IP y consume ancho de banda de subida.
- La variante "Heretic Uncensored" ha sido modificada para eliminar rechazos; no hay documentacion en la informacion proporcionada sobre sesgos, riesgo de alucinacion ni calidad tras la modificacion.
- No se documentan idiomas soportados, longitud de contexto ni evaluaciones de seguridad del modelo subyacente.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion; la model card enlaza el texto de la licencia en el repositorio de Peymandc.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere un paquete recien publicado y sin validacion comunitaria.
- La fecha de creacion indicada (diciembre de 2026) y la version v0.5.1 deben tratarse con cautela hasta confirmar la disponibilidad real de los enlaces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Peymandc-Heretic-Q4_K_M
- Descarga directa de la capsula: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Peymandc-Heretic-Q4_K_M/resolve/main/LFM3-1.7B-Peymandc-Heretic-Q4_K_M.siic?download=true
- Modelo upstream (Peymandc): https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored-GGUF/tree/492a6ce317cdc225aef9613fa248028238e31286
- Modelo base (LiquidAI): https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Archivo base Q4_K_M: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/resolve/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/LFM3-1.7B-Q4_K_M.gguf
- Licencia LFM Open License v1.0: https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored-GGUF/raw/492a6ce317cdc225aef9613fa248028238e31286/LICENSE
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Sii Capsule Explorer: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#LFM3-1.7B-Q4_K_M
- Sii Unfold: https://superii.site/unfold
- Perfil de Super ii: https://huggingface.co/superiilab
- Catalogo y torrent: https://superii.site/torrent#LFM3-1.7B-Peymandc-Heretic-Q4_K_M
- Descarga directa en Super ii: https://superii.site/receive?item=LFM3-1.7B-Peymandc-Heretic-Q4_K_M
- Magnet: https://superii.site/receive?item=LFM3-1.7B-Peymandc-Heretic-Q4_K_M&mode=magnet
- Archivo torrent: https://superii.site/receive?item=LFM3-1.7B-Peymandc-Heretic-Q4_K_M&mode=torrent
- Recibo firmado: https://superii.site/torrents/LFM3-1.7B/LFM3-1.7B-Peymandc-Heretic-Q4_K_M.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Registros de verificacion: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
