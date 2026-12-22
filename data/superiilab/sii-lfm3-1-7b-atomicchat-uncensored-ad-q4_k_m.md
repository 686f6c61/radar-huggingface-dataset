# superiilab/Sii-LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M

## Resumen

Sii-LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M es una "Sii Capsule" firmada (formato `.siic`, version v0.5.1) publicada por superiilab. No es un modelo nuevo en sentido estricto: es un paquete de distribucion diferencial que reconstruye, byte a byte, el archivo GGUF `LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M.gguf` (1.132.208.000 bytes) a partir de una base local ya descargada, en concreto `LFM3-1.7B-Q4_K_M.gguf` de LiquidAI/LFM3-1.7B-GGUF.

El modelo subyacente es LFM3 1.7B de LiquidAI en su variante "Uncensored" de AtomicChat, cuantizada en AD-Q4_K_M. La capsula pesa 194,70 MB frente a los 1,13 GB del GGUF completo, lo que supone un 82,80 % menos de transferencia cuando la base ya esta en disco, con verificacion SHA-256 y firma Ed25519 del resultado reconstruido.

Su relevancia es de infraestructura de distribucion, no de capacidades del modelo: propone un mecanismo de parcheo binario verificado criptograficamente para reducir el coste de mover pesos GGUF de ~1 GB entre maquinas, orientado a macOS sobre Apple Silicon mediante la herramienta Sii Unfold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 1.7B de LiquidAI; no se detalla en la informacion proporcionada) |
| Parametros totales | 1,7 B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-Q4_K_M (salida restaurada); base requerida en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (salida restaurada) y `.siic` (capsula diferencial firmada) |
| Tamano de la capsula | 194.701.954 bytes (194,70 MB) |
| Tamano del GGUF restaurado | 1.132.208.000 bytes (1,13 GB) |
| Base requerida | `LFM3-1.7B-Q4_K_M.gguf` de LiquidAI/LFM3-1.7B-GGUF (1.099.627.808 bytes) |
| Verificacion | SHA-256 por archivo y firma Ed25519 |
| Plataforma de reconstruccion | macOS sobre Apple Silicon (Sii Unfold v0.5.1) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LFM3 1.7B ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla el metodo de cuantizacion AD-Q4_K_M mas alla de su nombre.

Lo que si se documenta es el mecanismo de la capsula: un paquete diferencial firmado que, dado el archivo base `LFM3-1.7B-Q4_K_M.gguf` de LiquidAI, reconstruye el GGUF de AtomicChat mediante una transformacion verificada contra SHA-256. La reconstruccion de referencia tarda 3,993 s (mediana de tres ejecuciones en un Apple M1 Pro con la base ya disponible), excluyendo descargas. El autor declara una ratio de 5,82x entre los bytes del archivo completo y los bytes de la capsula.

## Capacidades

- Distribucion diferencial de pesos GGUF: reconstruye un archivo de 1,13 GB a partir de una capsula de 194,70 MB y una base local.
- Verificacion de integridad: comprobacion SHA-256 del resultado y firma Ed25519 de la capsula.
- Reutilizacion de base: emplea el Q4_K_M estandar de LiquidAI como base y produce el AD-Q4_K_M de AtomicChat.
- Inferencia: la capsula no ejecuta el modelo; una vez restaurado el GGUF, las capacidades son las del modelo LFM3 1.7B Uncensored, no detalladas en la informacion disponible.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Distribucion de pesos en equipos con la base ya instalada: un equipo que ya tenga `LFM3-1.7B-Q4_K_M.gguf` descarga 194,70 MB en lugar de 1,13 GB, reduciendo el ancho de banda en un 82,80 %.
- Replicacion de entornos de investigacion: varios nodos macOS con Apple Silicon comparten la misma base y solo transfieren la capsula diferencial para obtener la variante Uncensored AD-Q4_K_M identica byte a byte.
- Auditoria de procedencia de modelos: la capsula incluye firma Ed25519, SHA-256 de entrada y salida y un recibo firmado, lo que permite trazar el origen del GGUF restaurado en un pipeline de cumplimiento.
- Archivado con ahorro de espacio: conservar la base Q4_K_M y las capsulas diferenciales en lugar de multiples GGUF completos reduce el almacenamiento por variante a ~195 MB.
- Despliegue en local con llama.cpp u Ollama: tras restaurar el GGUF, el archivo resultante es un GGUF estandar AD-Q4_K_M de 1,13 GB apto para runtimes compatibles con GGUF en Apple Silicon.
- Sincronizacion por BitTorrent o espejos: el autor publica magnet, torrent y descarga directa, util para distribuir la capsula en redes con ancho de banda limitado.
- Integracion en CI/CD de artefactos de modelos: verificar SHA-256 del `.siic` y del GGUF reconstruido como paso de validacion antes de publicar un artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento medido es de reconstruccion, no de inferencia:

| Metrica | Valor |
|---|---|
| Tiempo de restauracion (mediana de 3) | 3,993 s |
| Hardware de medida | Apple M1 Pro, con base disponible |
| Exclusiones | descargas, cache y estado del almacenamiento |
| Ratio de compresion declarado | 5,82x (bytes de salida frente a bytes de capsula) |
| Ahorro de transferencia con base en disco | 82,80 % |

## Requisitos de hardware

- VRAM/RAM para inferencia: no disponible en la informacion proporcionada. Como referencia de tamano, el GGUF AD-Q4_K_M restaurado ocupa 1,13 GB en disco, por lo que la inferencia requiere al menos ese espacio de pesos mas el contexto y el overhead del runtime.
- GPU recomendadas: no disponible. El unico hardware mencionado es Apple M1 Pro para la restauracion de la capsula.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el formato GGUF es compatible con runtimes de CPU/GPU, pero el autor no publica requisitos.
- Despliegue: la restauracion requiere Sii Unfold v0.5.1 en macOS sobre Apple Silicon. La inferencia posterior, al ser un GGUF, es apta para runtimes compatibles con GGUF (llama.cpp, Ollama y similares), aunque no se detallan en la ficha.
- Almacenamiento: reservar espacio para la base (1,10 GB), la salida completa (1,13 GB) y archivos temporales; primera descarga base + capsula: 1,29 GB.
- Latencia y throughput de inferencia: no disponible.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo base en la informacion disponible, por lo que la comparativa se limita a formato de distribucion y tamano.

| Aspecto | Sii Capsule (este repo) | GGUF completo de AtomicChat | GGUF Q4_K_M de LiquidAI |
|---|---|---|---|
| Contenido | Capsula diferencial `.siic` | GGUF AD-Q4_K_M | GGUF Q4_K_M |
| Tamano de descarga | 194,70 MB (con base) | 1,13 GB | 1,10 GB |
| Requiere base previa | Si (`LFM3-1.7B-Q4_K_M.gguf`) | No | No |
| Verificacion | SHA-256 + firma Ed25519 | no disponible | SHA-256 publicado |
| Plataforma de uso | macOS Apple Silicon (Sii Unfold) | Runtime GGUF generico | Runtime GGUF generico |
| Licencia | LFM Open License v1.0 | LFM Open License v1.0 | LFM Open License v1.0 |

## Limitaciones y advertencias

- La capsula no es un modelo utilizable por si sola: sin la base `LFM3-1.7B-Q4_K_M.gguf` de LiquidAI no se puede reconstruir el GGUF.
- La reconstruccion esta restringida a macOS sobre Apple Silicon con Sii Unfold v0.5.1; no se documentan clientes para Linux o Windows.
- El instalador se distribuye mediante `curl ... | sh` y requiere iniciar sesion o registrarse en superii.site; conviene revisar el script antes de ejecutarlo.
- Las descargas desde los espejos de Super ii pueden requerir inicio de sesion; BitTorrent expone la IP y consume ancho de banda de subida.
- El modelo subyacente es una variante "Uncensored", lo que implica que se han relajado filtros de seguridad del modelo original; no se detalla el alcance de esa modificacion ni sus riesgos.
- No hay informacion sobre sesgos, tasa de alucinacion, idiomas soportados ni longitud de contexto del modelo base.
- La licencia LFM Open License v1.0 es "other": deben revisarse sus terminos antes de cualquier uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-22; se trata de una publicacion sin validacion comunitaria.
- El SHA-256 del cliente Sii Unfold aparece truncado en la model card, por lo que no se puede verificar completamente desde la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superiilab/Sii-LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M
- Modelo upstream (AtomicChat): https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
- Modelo base (LiquidAI): https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia: https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF/raw/3ad712542eb9de349dbd28f2739b69c925cdec7d/LICENSE
- Descarga de la capsula: https://huggingface.co/superiilab/Sii-LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M/resolve/main/LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M.siic?download=true
- Comprobador de base: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#LFM3-1.7B-Q4_K_M
- Sii Unfold: https://superii.site/unfold
- Perfil del autor: https://huggingface.co/superiilab
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Recibo firmado: https://superii.site/torrents/LFM3-1.7B/LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Registros de verificacion: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catalogo y espejos: https://superii.site/torrent#LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M
- Descarga directa: https://superii.site/receive?item=LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M
- Magnet: https://superii.site/receive?item=LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M&mode=magnet
- Torrent: https://superii.site/receive?item=LFM3-1.7B-AtomicChat-Uncensored-AD-Q4_K_M&mode=torrent
