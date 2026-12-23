# superiilab/Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_0

## Resumen

Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_0 es una "Sii Capsule" firmada (formato `.siic`, version v0.5.1) publicada por el usuario superiilab que permite reconstruir de forma verificable un archivo GGUF cuantizado en Q4_0 del modelo LFM3-1.7B. No es un modelo entrenado desde cero ni un nuevo checkpoint de pesos: es un paquete diferencial de distribucion que, a partir de una base concreta (LFM3-1.7B en Q4_K_M de LiquidAI), regenera byte a byte el GGUF Q4_0 derivado del modelo Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF.

El interes practico reside en la eficiencia de transferencia: el paquete pesa 157,09 MB frente a los 1,05 GB del archivo GGUF reconstruido, lo que supone un 85,03 % menos de descarga cuando la base Q4_K_M ya esta en disco (ratio de 6,68x). La integridad se garantiza mediante firma Ed25519 y verificacion SHA-256 del resultado, con un tiempo de restauracion de referencia de 3,609 s (mediana de tres ejecuciones en un Apple M1 Pro).

El modelo subyacente es LFM3-1.7B de LiquidAI, un modelo de 1,7 mil millones de parametros en formato GGUF, aqui en una variante "Abliterated" (eliminacion de rechazos) y cuantizada a Q4_0. La ficha se centra en la capsula y en las caracteristicas conocidas del modelo base; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-1.7B de LiquidAI; arquitectura concreta no documentada en la informacion proporcionada) |
| Parametros totales | 1,7B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (salida reconstruida); base requerida en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (1 archivo, 1.049.614.880 bytes); paquete de distribucion `.siic` (157.085.343 bytes) |
| Tamano del repo | 0,2 GB |
| Modelo base | LiquidAI/LFM3-1.7B-GGUF (Q4_K_M) y Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF |
| Relacion con la base | quantized |
| Version del paquete | Sii Capsule v0.5.1 |
| Verificacion | Firma Ed25519 y SHA-256 del archivo reconstruido |
| Plataforma de restauracion | Apple Silicon (Sii Unfold v0.5.1) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo LFM3-1.7B (tipo de transformer, atencion, capas, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). Lo unico documentado es que se trata de un modelo de 1,7B de parametros de LiquidAI distribuido en GGUF, y que la variante Vortecks "Heretic-Abliterated" es un derivado de la comunidad orientado a eliminar comportamientos de rechazo.

El componente tecnicamente distintivo de esta publicacion es el mecanismo de capsula: un paquete `.siic` que almacena la diferencia necesaria para transformar el GGUF Q4_K_M base en el GGUF Q4_0 de Vortecks. La reconstruccion se realiza con Sii Unfold, que comprueba la firma, localiza la base en disco (o descarga los archivos que falten) y valida el resultado contra el SHA-256 publicado. El proceso es determinista y byte-exacto, y no implica reentrenamiento ni modificacion de pesos mas alla de la recuantizacion Q4_K_M a Q4_0.

## Capacidades

- Generacion de texto en un modelo de 1,7B de parametros (capacidades concretas del modelo base no documentadas en la informacion disponible).
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidad especial de la publicacion: reconstruccion verificable de un GGUF Q4_0 a partir de una base Q4_K_M con un paquete de 157 MB.
- Variante "Abliterated": segun el nombre del modelo upstream, se ha eliminado o reducido el comportamiento de rechazo; el alcance exacto no esta documentado.
- Ejecucion local en Apple Silicon mediante el flujo de Sii Unfold y runtimes compatibles con GGUF.

## Casos de uso

- Distribucion eficiente de cuantizaciones: un equipo que ya dispone de LFM3-1.7B-Q4_K_M descarga solo 157 MB en lugar de 1,05 GB para obtener la variante Q4_0, util en entornos con ancho de banda limitado o flotas con la base ya cacheada.
- Verificacion de integridad en cadena de suministro: el paquete incluye firma Ed25519, SHA-256 de base, capsula y salida, y un recibo firmado, lo que permite auditar el origen del GGUF antes de desplegarlo en produccion.
- Inferencia local en portatiles Apple Silicon: el GGUF Q4_0 resultante (1,05 GB) cabe en memoria unificada de un Mac con M1 Pro o superior y puede ejecutarse con runtimes GGUF compatibles, con tiempos de restauracion de referencia de 3,609 s.
- Prototipado de asistentes ligeros: un modelo de 1,7B cuantizado a 4 bits es adecuado para tareas de generacion de texto de baja latencia en local, clasificacion, resumen o borradores, siempre que se validen sus capacidades reales.
- Evaluacion comparativa de cuantizaciones: permite obtener Q4_0 desde Q4_K_M de forma reproducible y con hash conocido, util para medir diferencias de calidad y velocidad entre cuantizaciones en un mismo modelo.
- Archivado y replicacion: el formato de capsula y los enlaces BitTorrent/mirror facilitan la replicacion de artefactos verificables en entornos sin acceso directo a Hugging Face.
- Experimentacion con variantes "abliterated": investigadores interesados en el efecto de la eliminacion de rechazos pueden reproducir exactamente el artefacto publicado sin depender de una descarga completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unico dato de rendimiento documentado: tiempo de restauracion de 3,609 s (mediana de tres ejecuciones en Apple M1 Pro con la base disponible), que mide solo la reconstruccion y excluye descargas y estado de cache.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,05 GB de pesos en Q4_0; con overhead de contexto y runtime, el consumo real depende de la longitud de contexto y del backend (no disponible).
- GPU recomendadas: no disponibles para el modelo base; la restauracion de la capsula esta documentada para Apple Silicon (M1 Pro como referencia).
- Cabe en GPU de consumo: si, por tamano (1,7B en Q4_0, ~1 GB), en tarjetas con 4 GB o mas de VRAM, aunque no hay datos oficiales de compatibilidad.
- Opciones de despliegue: Sii Unfold v0.5.1 (restauracion, Apple Silicon); para inferencia, cualquier runtime compatible con GGUF (llama.cpp, Ollama y similares), no documentado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_0 (esta ficha) | 1,7B | no disponible | Capsula `.siic` -> GGUF Q4_0 | LFM Open License v1.0 | Hugging Face y mirrors Super ii |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | no disponible | GGUF (incluye Q4_K_M) | LFM Open License v1.0 | Hugging Face |
| Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF | 1,7B | no disponible | GGUF | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La capsula no es un modelo autonomo: requiere la base LFM3-1.7B-Q4_K_M (SHA-256 `3793e1e6...c93c4`) para reconstruir el GGUF. Sin la base, la descarga total (base + capsula) es de 1,26 GB, superior a descargar el GGUF directamente.
- El flujo documentado de Sii Unfold v0.5.1 esta orientado a Apple Silicon y requiere instalacion mediante script y, segun la model card, inicio de sesion en Super ii para descargas desde sus mirrors.
- El nombre del archivo de salida termina en Q4_0, pero la base requerida es Q4_K_M; confundir la base provoca un fallo de verificacion.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos antes de uso comercial; la model card la etiqueta como `other`.
- La variante "Abliterated" modifica el comportamiento de rechazo del modelo base; no hay evaluacion publicada de sesgos, seguridad ni alucinacion para esta variante.
- No hay informacion sobre idiomas soportados, longitud de contexto ni capacidades de tool calling, por lo que no debe asumirse su disponibilidad en produccion.
- Riesgo de alucinacion y sesgos: propios de un modelo de 1,7B cuantizado a 4 bits; no cuantificados en la informacion disponible.
- El paquete BitTorrent comparte la direccion IP con pares y puede consumir ancho de banda de subida.
- Reservar espacio en disco para base, capsula, salida completa y archivos temporales.

## Enlaces

- Hugging Face: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_0
- Descarga de la capsula: https://huggingface.co/superiilab/Sii-LFM3-1.7B-Vortecks-Abliterated-Q4_0/resolve/main/LFM3-1.7B-Vortecks-Abliterated-Q4_0-from-Q4_K_M.siic?download=true
- Modelo base (LiquidAI/LFM3-1.7B-GGUF): https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Archivo base Q4_K_M: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/resolve/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/LFM3-1.7B-Q4_K_M.gguf
- Modelo upstream (Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF): https://huggingface.co/Vortecks/LFM3-1.7B-Heretic-Abliterated-GGUF/tree/d41a069845366e4770c12c104c1dff19ce7fe853
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/raw/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/LICENSE
- Comprobador de base (Space): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#LFM3-1.7B-Q4_K_M
- Sii Unfold: https://superii.site/unfold
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro de cuenta: https://superii.site/sign-up?redirect_url=%2Faccount
- Recibo firmado: https://superii.site/torrents/LFM3-1.7B/LFM3-1.7B-Vortecks-Abliterated-Q4_0-from-Q4_K_M.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Registros de verificacion: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catalogo Super ii: https://superii.site/torrent#LFM3-1.7B-Vortecks-Abliterated-Q4_0-from-Q4_K_M
- Descarga directa Super ii: https://superii.site/receive?item=LFM3-1.7B-Vortecks-Abliterated-Q4_0-from-Q4_K_M
- Magnet: https://superii.site/receive?item=LFM3-1.7B-Vortecks-Abliterated-Q4_0-from-Q4_K_M&mode=magnet
- Torrent: https://superii.site/receive?item=LFM3-1.7B-Vortecks-Abliterated-Q4_0-from-Q4_K_M&mode=torrent
- Perfil del autor: https://huggingface.co/superiilab
