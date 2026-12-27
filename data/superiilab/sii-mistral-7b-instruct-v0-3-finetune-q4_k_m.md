# superiilab/Sii-Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M

## Resumen

Sii-Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M es una capsula de distribucion (Sii Capsule) publicada por superiilab que no contiene pesos completos, sino un fichero `.siic` de 88,65 MB que permite reconstruir de forma verificada el GGUF cuantizado Q4_K_M de `Mistral-7B-Instruct-v0.3-finetune` (4,37 GB) del autor mradermacher. La reconstruccion se realiza mediante la herramienta Sii Unfold sobre macOS en Apple Silicon, exigiendo como base el GGUF Q4_K_M de `DuoNeural/Mistral-7B-Instruct-v0.3-GGUF`.

El modelo subyacente es un Mistral 7B Instruct v0.3 con un ajuste fino adicional ("Norah2030 Finetune"), derivado de la arquitectura transformer densa de 7.000 millones de parametros de Mistral AI. Su relevancia es de infraestructura, no de modelado: propone un esquema de distribucion diferencial con firma Ed25519 y verificacion SHA-256 que reduce en un 97,97 % la descarga cuando el usuario ya dispone del GGUF base, algo orientado a redistribucion de variantes cuantizadas en conexiones limitadas o entornos de banda ancha restringida.

La ficha cubre tanto el artefacto de distribucion como el modelo reconstruido; conviene tener presente que los datos de arquitectura y entrenamiento corresponden al modelo base Mistral 7B Instruct v0.3 y al finetune referenciado, ya que la model card de esta capsula no documenta el proceso de ajuste ni sus datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 7B Instruct v0.3, modelo base) |
| Parametros totales | 7,24 mil millones (modelo base Mistral 7B; no detallado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (modelo base Mistral 7B Instruct v0.3; no confirmado en la model card de la capsula) |
| Tipos de cuantizacion | Q4_K_M (GGUF), restaurado desde la capsula; el repositorio base ofrece la variante Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | by-permission (`license: other`, con enlace a fichero LICENSE propio) |
| Formato de pesos | GGUF (restaurado, 4 372 816 096 bytes); la capsula es un `.siic` de 88 654 785 bytes |

## Arquitectura y entrenamiento

El objeto de este repositorio no es un modelo entrenado por superiilab, sino una capsula diferencial que reconstruye un GGUF cuantizado en Q4_K_M a partir de un GGUF base concreto (`Mistral-7B-Instruct-v0.3-Q4_K_M.gguf` de DuoNeural, SHA-256 `1234d1ae…ee0ed2a`). La capsula `.siic` guarda la diferencia necesaria para regenerar el fichero de `mradermacher/Mistral-7B-Instruct-v0.3-finetune-GGUF`, con verificacion de firma Ed25519 y comprobacion SHA-256 del resultado (`ef280ef4…e8332a9`).

El modelo subyacente es Mistral 7B Instruct v0.3, un transformer denso de Mistral AI con atencion de ventana deslizante y RoPE, al que se le ha aplicado el finetune denominado "Norah2030". La model card de la capsula no documenta el dataset, el numero de tokens, el metodo de ajuste (SFT, DPO, RLHF) ni los hiperparametros del finetune, y tampoco describe cambios de arquitectura sobre el modelo original. La unica innovacion tecnica documentada es la del sistema de distribucion: compresion diferencial respecto a una base verificada, firma criptografica y verificacion de integridad extremo a extremo.

## Capacidades

- Generacion de texto en modo instructivo y chat multi-turno, heredadas de Mistral 7B Instruct v0.3.
- Razonamiento y generacion de codigo basicos propios de un modelo de 7B, segun las capacidades del modelo base.
- Seguimiento de instrucciones con formato de chat Mistral (`[INST] … [/INST]`).
- Longitud de contexto extendida respecto a versiones previas del modelo base (32 768 tokens segun Mistral 7B Instruct v0.3; no verificado en la model card).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento dedicado.
- El artefacto incorpora verificacion de integridad (SHA-256) y firma digital en el proceso de restauracion.

## Casos de uso

- Distribucion de variantes cuantizadas en entornos con ancho de banda limitado: un usuario que ya dispone del GGUF base Q4_K_M de DuoNeural descarga 88,65 MB en lugar de 4,37 GB para obtener el finetune, lo que resulta util en redes lentas o despliegues en campo.
- Gestion de varias variantes de un mismo modelo: la model card indica que seis capsulas comparten la misma base y suman 5,20 GB frente a 26,24 GB de descargas independientes, adecuado para catalogos locales de modelos en una estacion de trabajo.
- Auditoria de la cadena de suministro de modelos: el par SHA-256 y firma Ed25519 permite verificar que el GGUF restaurado coincide con el publicado por el autor original, un caso habitual en entornos con requisitos de trazabilidad.
- Inferencia local en Mac con Apple Silicon: el GGUF restaurado se abre en aplicaciones compatibles con llama.cpp, y la propia model card documenta un tiempo de restauracion de 42,89 segundos en un M1 Pro con la base disponible.
- Prototipado de asistentes conversacionales ligeros: el modelo subyacente, Mistral 7B Instruct, se emplea para tareas de generacion de texto y soporte conversacional en local sin dependencias de API.
- Educacion y experimentacion con cuantizacion GGUF: la capsula sirve como ejemplo practico de formato de distribucion diferencial y de verificacion criptografica de artefactos de modelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye un dato de rendimiento operativo del sistema de restauracion: 42,89 segundos para reconstruir el GGUF en un M1 Pro con la base ya descargada, excluyendo el tiempo de descarga. No se ofrecen cifras de latencia, throughput de inferencia ni evaluaciones de calidad del finetune.

## Requisitos de hardware

- VRAM/RAM para inferencia del modelo reconstruido: al tratarse de un GGUF Q4_K_M de 4,37 GB, se necesita memoria suficiente para cargar el fichero completo y la ventana de contexto activa; la model card advierte explicitamente que la aplicacion debe disponer de memoria suficiente para ejecutar el modelo completo.
- GPU recomendadas: no disponible. No se documentan requisitos de GPU en la model card.
- Cabida en GPU de consumo: el tamano del GGUF Q4_K_M (4,37 GB) es compatible en terminos de memoria con GPUs de consumo de 8 GB o superiores ejecutando llama.cpp, si bien la model card no lo confirma ni especifica modelos concretos.
- Opciones de despliegue: llama.cpp (se mencionan instrucciones para chatear en local con llama.cpp) y aplicaciones compatibles con GGUF. El proceso de restauracion requiere Sii Unfold v0.5.1 para macOS en Apple Silicon.
- Restauracion: Sii Unfold comprueba firma, localiza la base de DuoNeural (puede descargarla si falta) y verifica SHA-256 del fichero reconstruido.
- Latencia y throughput de inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superiilab/Sii-Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M | 7B (modelo base) | 32K (modelo base, no confirmado) | Capsula `.siic` (restaura GGUF Q4_K_M) | by-permission (`other`) | macOS Apple Silicon con Sii Unfold |
| mradermacher/Mistral-7B-Instruct-v0.3-finetune-GGUF | 7B (modelo base) | 32K (modelo base, no confirmado) | GGUF directo (4,37 GB) | No disponible en la informacion | Descarga directa |
| DuoNeural/Mistral-7B-Instruct-v0.3-GGUF | 7B (modelo base) | 32K (modelo base, no confirmado) | GGUF Q4_K_M | No disponible en la informacion | Descarga directa (actua como base de la capsula) |
| Mistral-7B-Instruct-v0.3 original (Mistral AI) | 7B | 32K | Safetensors/GGUF en terceros | Apache 2.0 para el modelo base (no confirmado en la model card disponible) | Amplia disponibilidad |

## Limitaciones y advertencias

- La capsula no contiene pesos utilizables por si sola: requiere el GGUF base Q4_K_M de DuoNeural y la herramienta Sii Unfold para reconstruir el modelo.
- El proceso de restauracion esta documentado para macOS en Apple Silicon (Sii Unfold v0.5.1); no se describe soporte para Linux, Windows ni otras arquitecturas.
- El flujo incluye registro e inicio de sesion en Super ii y la ejecucion de un instalador via `curl` canalizado a una shell, con aprobacion de una solicitud de dispositivo. Conviene revisar el script antes de ejecutarlo.
- Las descargas alojadas en Super ii pueden requerir inicio de sesion; el uso de BitTorrent comparte la direccion IP y consume ancho de banda de subida.
- Espacio en disco: es necessario reservar espacio para la base, el fichero restaurado completo y ficheros temporales.
- Licencia `by-permission`: el uso comercial o la redistribucion pueden requerir permiso explicito del titular; no se detallan los terminos en la informacion disponible.
- No se documentan sesgos, riesgos de alucinacion, idiomas soportados ni evaluaciones de calidad del finetune "Norah2030".
- El finetune no cuenta con model card propia en este repositorio; sus datos de entrenamiento y comportamiento diferencial respecto al modelo original son desconocidos.
- El repositorio arroja un total de 0 descargas y 0 likes en la fecha de creacion (2026-12-27), sin evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M
- Fichero de licencia: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M/blob/main/LICENSE
- Descarga de la capsula: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M/resolve/main/Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M.siic?download=true
- Modelo base DuoNeural: https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF
- GGUF base Q4_K_M: https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF/resolve/faffb3a6b9f31636d7e974217824ee7375621aa1/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf
- GGUF standalone de referencia: https://huggingface.co/mradermacher/Mistral-7B-Instruct-v0.3-finetune-GGUF
- Pagina de la release: https://superii.site/models/releases/sii/Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M
- Sii-Capsule-Explorer (Space): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer
- Coleccion de capsulas Mistral: https://huggingface.co/collections/superiilab/sii-capsules-mistral-7b-6b30eaa63195a1105be664eb
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Recibo firmado: https://superii.site/torrents/Mistral-7B-Instruct-v0.3/Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Catalogo BitTorrent: https://superii.site/torrent#Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M
- Descarga directa Super ii: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-Finetune-Q4_K_M
