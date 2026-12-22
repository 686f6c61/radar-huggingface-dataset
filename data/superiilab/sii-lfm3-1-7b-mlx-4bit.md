# superiilab/Sii-LFM3-1.7B-MLX-4bit

## Resumen

Sii-LFM3-1.7B-MLX-4bit es una "Sii Capsule" firmada, publicada por superiilab, que no contiene un modelo en si mismo sino un paquete de reconstruccion diferencial de 133,06 MB (formato `.siic`, v0.5.1) capaz de regenerar byte a byte los pesos `model.safetensors` en cuantizacion MLX 4-bit del modelo LiquidAI/LFM3-1.7B-MLX-4bit a partir de un fichero base GGUF QAD-Q4_0 ya presente en disco.

El problema que resuelve es de distribucion: si el usuario ya dispone de `LFM3-1.7B-QAD-Q4_0.gguf` (1.049.615.680 bytes), la capsula reduce la descarga un 86,33 % (7,31x respecto al fichero de salida de 973.083.386 bytes) y permite cruzar de formato GGUF a MLX 4-bit sin volver a bajar el modelo completo. La reconstruccion se verifica con firma Ed25519 y SHA-256 mediante la herramienta Sii Unfold, disponible solo para macOS sobre Apple Silicon.

Es relevante para desarrolladores que trabajan en el ecosistema MLX de Apple y quieren optimizar el almacenamiento y la transferencia de pesos cuantizados, aunque no aporta ninguna mejora de capacidad ni de calidad respecto al modelo original de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el paquete es una capsula de reconstruccion, no un modelo) |
| Parametros totales | 1,7B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (salida restaurada); base requerida en GGUF QAD-Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | Capsula `.siic` v0.5.1; salida en safetensors (MLX) |
| Tamano del paquete | 133.060.970 bytes (133,06 MB) |
| Tamano restaurado | 973.083.386 bytes (973,08 MB) |
| Base requerida | LFM3-1.7B-QAD-Q4_0.gguf (1.049.615.680 bytes) |
| Verificacion | SHA-256 + firma Ed25519 |
| Plataforma | macOS sobre Apple Silicon (Sii Unfold v0.5.1) |
| Libreria | mlx |
| Repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo subyacente (LiquidAI/LFM3-1.7B): no se detallan tipo de transformer, atencion, composicion del dataset, numero de tokens de entrenamiento ni metodos de alineacion como RLHF o DPO. Todo ello corresponde al modelo original de LiquidAI y no se reproduce en esta ficha.

Lo que si documenta la model card es el mecanismo de la capsula: un paquete diferencial que toma como entrada el GGUF QAD-Q4_0 del modelo base y reconstruye el fichero `model.safetensors` de MLX 4-bit. La restauracion tarda 4,061 s de mediana en un Apple M1 Pro (tres ejecuciones con la base disponible, excluyendo descargas). El proceso valida la firma y comprueba los bytes reconstruidos contra SHA-256. Para obtener una carpeta MLX ejecutable hay que anadir manualmente tokenizer, configuracion y ficheros de soporte desde el repositorio original de LiquidAI, renombrando los pesos restaurados como `model.safetensors`.

## Capacidades

- El paquete no implementa capacidades de inferencia por si mismo: es un contenedor de reconstruccion de pesos.
- Las capacidades efectivas son las del modelo base LiquidAI/LFM3-1.7B-MLX-4bit, no detalladas en la informacion proporcionada.
- Reconstruccion byte-exacta de pesos MLX 4-bit a partir de GGUF QAD-Q4_0.
- Conversion de formato entre ecosistemas (GGUF a MLX) reutilizando el fichero base.
- Verificacion criptografica de integridad: SHA-256 de base, capsula y salida, mas firma Ed25519.
- Distribucion alternativa via mirror propio y BitTorrent.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Ahorro de ancho de banda en equipos Apple Silicon: un desarrollador que ya tiene el GGUF QAD-Q4_0 descarga 133,06 MB en lugar de 973,08 MB y reconstruye los pesos MLX 4-bit en unos 4 segundos en un M1 Pro.
- Gestion de almacenamiento en flotas de Mac: mantener solo el GGUF base y las capsulas reduce el espacio ocupado frente a conservar copias completas de cada variante de cuantizacion.
- Distribucion en entornos con conectividad limitada: la capsula de 133 MB es viable por enlace movil o redes lentas donde un fichero de casi 1 GB no lo seria.
- Verificacion de integridad en pipelines de datos: los SHA-256 publicados y la firma Ed25519 permiten automatizar comprobaciones de procedencia antes de cargar pesos en un runtime MLX.
- Replicacion de entornos de investigacion: fijar la version exacta del base (commit `cd0c74c5...`) y de la capsula garantiza que dos equipos reconstruyan pesos identicos bit a bit.
- Comparticion entre pares via BitTorrent: el catalogo de Super ii ofrece magnet y fichero torrent para distribuir la capsula sin depender de un unico servidor.
- Archivado a largo plazo: almacenar la capsula y el base por separado permite regenerar el safetensors cuando se necesite, con verificacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son de reconstruccion: 4,061 s de mediana en Apple M1 Pro con la base ya en disco, excluyendo descargas y dependiente del estado de cache y almacenamiento.

## Requisitos de hardware

- Plataforma obligatoria: macOS sobre Apple Silicon (Sii Unfold v0.5.1).
- Espacio en disco: reservar el base (1,05 GB), la capsula (133 MB), la salida restaurada (973 MB) y ficheros temporales; la model card cifra el uso en primera vez con base y capsula en 1,18 GB de transferencia y 973,08 MB restaurados.
- VRAM para inferencia del modelo restaurado: no disponible en la informacion proporcionada; depende del runtime MLX y de la cuantizacion 4-bit.
- GPU recomendadas: no disponible. El unico hardware mencionado es Apple M1 Pro para la restauracion.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: Sii Unfold para restaurar; la inferencia posterior requiere un runtime compatible con MLX (no detallado en la model card).
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Aspecto | Sii-LFM3-1.7B-MLX-4bit | LiquidAI/LFM3-1.7B-MLX-4bit | LiquidAI/LFM3-1.7B-GGUF |
|---|---|---|---|
| Tipo | Capsula de reconstruccion `.siic` | Modelo MLX 4-bit completo | Modelo GGUF (incluye QAD-Q4_0) |
| Tamano de descarga | 133,06 MB (con base en disco) | 973,08 MB | 1.049.615.680 bytes (QAD-Q4_0) |
| Requiere base previa | Si (GGUF QAD-Q4_0) | No | No |
| Salida | `model.safetensors` MLX 4-bit | Pesos MLX listos para usar | Pesos GGUF |
| Verificacion | SHA-256 + Ed25519 | no disponible | no disponible |
| Licencia | lfm1.0 | lfm1.0 | lfm1.0 |
| Plataforma | macOS Apple Silicon (Sii Unfold) | MLX | Runtimes GGUF (llama.cpp y similares) |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el GGUF base QAD-Q4_0 no se puede reconstruir nada.
- Requiere la herramienta Sii Unfold v0.5.1 y, segun la model card, iniciar sesion o registrarse en Super ii para instalar; el instalador se ejecuta via `curl | sh`.
- Dependencia de plataforma: solo macOS sobre Apple Silicon; no hay soporte documentado para Linux, Windows ni GPU NVIDIA.
- La salida restaurada es solo el fichero de pesos; hay que obtener tokenizer, configuracion y demas ficheros del repositorio de LiquidAI y colocarlos manualmente.
- El proceso de reconstruccion puede consumir espacio temporal adicional; la model card advierte de reservar sitio para base, salida y temporales.
- La descarga desde el mirror de Super ii puede exigir inicio de sesion; BitTorrent expone la IP y consume ancho de banda de subida.
- Licencia LFM Open License v1.0: revisar las condiciones de uso comercial antes de desplegar, ya que la model card la etiqueta como "other" con nombre `lfm1.0`.
- Riesgo de alucinacion, sesgos y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada; dependen del modelo base de LiquidAI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superiilab/Sii-LFM3-1.7B-MLX-4bit
- Descarga de la capsula: https://huggingface.co/superiilab/Sii-LFM3-1.7B-MLX-4bit/resolve/main/LFM3-1.7B-MLX-4bit-from-QAD-Q4_0.siic?download=true
- Modelo base MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit/tree/91f34088d6946482cbcae11b85d4657093618c34
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Fichero base QAD-Q4_0: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/resolve/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/LFM3-1.7B-QAD-Q4_0.gguf
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit/raw/91f34088d6946482cbcae11b85d4657093618c34/LICENSE
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Sii Unfold: https://superii.site/unfold
- Explorador de capsulas: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#LFM3-1.7B-QAD-Q4_0
- Catalogo de torrents: https://superii.site/torrent#LFM3-1.7B-MLX-4bit-from-QAD-Q4_0
- Recibo firmado: https://superii.site/torrents/LFM3-1.7B/LFM3-1.7B-MLX-4bit-from-QAD-Q4_0.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Registros de verificacion: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Perfil del autor: https://huggingface.co/superiilab
