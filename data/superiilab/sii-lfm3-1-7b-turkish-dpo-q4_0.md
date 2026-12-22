# superiilab/Sii-LFM3-1.7B-Turkish-DPO-Q4_0

## Resumen

Sii-LFM3-1.7B-Turkish-DPO-Q4_0 es una cápsula de distribución firmada (formato `.siic`, versión v0.5.1) publicada por superiilab que permite reconstruir byte a byte la conversión GGUF Q4_0 del checkpoint DPO en turco `cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following`, derivado a su vez del modelo base LFM3 de 1.7B parámetros. No se trata de un modelo nuevo: es un mecanismo de almacenamiento diferencial que descarga 3,60 MB en lugar de 1,05 GB cuando el usuario ya dispone del Q4_0 del checkpoint SFT turco de LFM3 1.7B ("sponge" base de 930,48 MB).

El problema que resuelve es el coste de transferencia y almacenamiento de múltiples cuantizaciones derivadas de un mismo modelo base. La cápsula contiene únicamente el delta necesario para transformar el Q4_0 del SFT en el Q4_0 del DPO, con verificación de firma Ed25519 y comprobación SHA-256 del resultado reconstruido. La restauración de referencia tarda 2,365 s en un Apple M1 Pro (mediana de tres ejecuciones con la base ya en disco).

Es relevante para desarrolladores que trabajan con modelos LFM3 ajustados al turco y necesitan distribuir variantes DPO cuantizadas con integridad verificable, especialmente en entornos Apple Silicon. La licencia aplicable es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3, familia Liquid Foundation Models) |
| Parametros totales | 1,7B (según el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | turco (según el nombre del checkpoint; no se detalla lista oficial) |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | GGUF Q4_0 reconstruido desde cápsula `.siic`; base en formato `.siis` (sponge) |

Datos adicionales de la cápsula:

| Propiedad | Valor |
|---|---|
| Paquete | Sii Capsule `.siic` v0.5.1 |
| Fichero | `LFM3-1.7B-Turkish-DPO-Q4_0.siic` |
| Upstream original | `cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following` |
| Base requerida | LFM3 1.7B Turkish SFT Q4_0 (sponge de 930,48 MB) |
| Salida restaurada | GGUF Q4_0, 1 fichero de 1.049.614.880 bytes |
| Tamaño de la cápsula | 3.596.655 bytes |
| Tamaño del modelo completo | 1,05 GB |
| Restauración de referencia | 2,365 s en Apple M1 Pro |
| Compresión efectiva | 291,83× (bytes de salida frente a bytes de cápsula) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo LFM3 subyacente ni detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO más allá de lo que indica el nombre del checkpoint "DPO-Constraint-Following"). El checkpoint upstream indica que se aplicó un ajuste DPO orientado al seguimiento de restricciones sobre un SFT previo en turco.

La innovación técnica destacable de esta publicación no está en el modelo sino en el formato de distribución: una cápsula firmada que reconstruye el GGUF Q4_0 a partir de un sponge base mediante un delta, con verificación criptográfica (firma Ed25519 y SHA-256 del resultado). El proceso de restauración se realiza con la herramienta Sii Unfold en macOS Apple Silicon.

## Capacidades

- Generación de texto en turco (según el nombre del checkpoint).
- Seguimiento de restricciones (constraint following), reforzado mediante DPO según el nombre del checkpoint upstream.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el checkpoint está orientado al turco.
- Distribución verificable: reconstrucción byte a byte con firma y hash SHA-256.

## Casos de uso

- Distribución de variantes cuantizadas en equipos con Apple Silicon: un desarrollador que ya tiene el Q4_0 del SFT turco descarga 3,60 MB en lugar de 1,05 GB para obtener el Q4_0 del DPO, con verificación de integridad automática.
- Pipelines de CI/CD con artefactos verificables: la cápsula incluye firma Ed25519 y SHA-256 del fichero reconstruido, lo que permite integrar la restauración en un pipeline con comprobación criptográfica antes de desplegar el modelo.
- Réplica de entornos de inferencia en local: al reconstruir exactamente el mismo GGUF Q4_0 (hash `2b744de7...`), se garantiza que dos máquinas ejecutan pesos idénticos, útil para reproducibilidad de evaluaciones.
- Evaluación de ajuste DPO en turco: el checkpoint está orientado a constraint following en turco; se puede usar para comparar el comportamiento del SFT frente al DPO en tareas de seguimiento de instrucciones restrictivas.
- Despliegue en local con llama.cpp u Ollama: el GGUF Q4_0 resultante es compatible con runtimes GGUF estándar, adecuado para prototipos en portátiles con memoria unificada.
- Archivado y espejo de modelos: el formato sponge + cápsula reduce el coste de mantener múltiples versiones (SFT, DPO, futuras variantes) sobre una misma base cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento publicado es el tiempo de restauración: 2,365 s (mediana de tres ejecuciones) en Apple M1 Pro con la base ya presente en disco, excluyendo descargas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del tamaño del fichero, el GGUF Q4_0 ocupa 1,05 GB, por lo que el modelo cabe en GPUs de consumo con al menos ~2 GB de memoria libre, aunque no se confirma en la documentación.
- GPU recomendadas: no disponibles.
- Compatibilidad con consumer GPU: no confirmada explícitamente; el tamaño del fichero (1,05 GB) sugiere que es viable en GPUs de consumo, pero no hay datos oficiales.
- Plataforma de restauración: Apple Silicon Mac (requisito de Sii Unfold según la model card). Se menciona Apple M1 Pro como referencia.
- Opciones de despliegue: el GGUF Q4_0 restaurado es compatible con runtimes GGUF estándar (llama.cpp, Ollama, etc.), aunque la model card no lista explícitamente los runtimes soportados.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-LFM3-1.7B-Turkish-DPO-Q4_0 (esta cápsula) | 1,7B | no disponible | Q4_0 (GGUF) | LFM Open License v1.0 | Cápsula `.siic` + base sponge |
| cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following | 1,7B | no disponible | BF16 (upstream) | LFM Open License v1.0 | Hugging Face (repo upstream) |
| cbarkinozer/LFM3-1.7B-Turkish-SFT | 1,7B | no disponible | BF16 (upstream) | no disponible | Hugging Face (repo upstream) |

La diferencia principal entre esta cápsula y el checkpoint upstream es el formato de distribución y la cuantización: la cápsula entrega un Q4_0 verificable de 1,05 GB a partir de un delta de 3,60 MB, mientras que el upstream publica pesos BF16 completos. No se dispone de comparativas de rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La cápsula no es un modelo ejecutable por sí sola: requiere la base LFM3 1.7B Turkish SFT Q4_0 (sponge de 930,48 MB) para reconstruir el GGUF.
- La restauración con Sii Unfold está documentada para Apple Silicon Mac; no se indica soporte para Linux o Windows.
- El proceso requiere registro/inicio de sesión en Super ii para instalar Sii Unfold y puede requerir aprobación de descarga del sponge.
- La licencia LFM Open License v1.0 impone condiciones que deben revisarse antes de uso comercial; el enlace a la licencia está en la model card.
- El checkpoint está orientado al turco; no se documenta el comportamiento en otros idiomas.
- No hay datos de benchmarks, sesgos, riesgo de alucinación ni evaluaciones de calidad publicados en la información disponible.
- Repo con 0 descargas y 0 likes en el momento de la consulta; el ecosistema de verificación depende de infraestructura de terceros (Super ii, BitTorrent opcional).
- El uso de BitTorrent comparte la dirección IP con pares y puede consumir ancho de banda de subida.

## Enlaces

- Hugging Face: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Turkish-DPO-Q4_0
- Upstream DPO: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following
- Upstream SFT: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-SFT
- Licencia: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-DPO-Constraint-Following/raw/73015587c7cfcd575cf637bf494dbb42ee436bef/LICENSE
- Descarga de la cápsula: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Turkish-DPO-Q4_0/resolve/main/LFM3-1.7B-Turkish-DPO-Q4_0.siic?download=true
- Sii Capsule Explorer: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#LFM3-1.7B-Turkish-SFT-Q4_0
- Sii Unfold: https://superii.site/unfold
- Perfil del autor: https://huggingface.co/superiilab
- Catálogo de la cápsula: https://superii.site/torrent#LFM3-1.7B-Turkish-DPO-Q4_0
- Base sponge (SFT Q4_0): https://superii.site/torrent#LFM3-1.7B-Turkish-SFT-Q4_0
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro firmado: https://superii.site/torrents/LFM3-1.7B/LFM3-1.7B-Turkish-DPO-Q4_0.siic.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Registros de verificación: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
