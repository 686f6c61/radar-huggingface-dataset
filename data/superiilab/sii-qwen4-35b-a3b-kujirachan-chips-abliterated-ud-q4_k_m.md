# superiilab/Sii-Qwen4-35B-A3B-Kujirachan-CHiPS-Abliterated-UD-Q4_K_M

## Resumen

Sii-Qwen4-35B-A3B-Kujirachan-CHiPS-Abliterated-UD-Q4_K_M es una "Sii Capsule" firmada (formato `.siic`, version 0.5.1) publicada por superiilab que no contiene pesos de un modelo en sentido estricto, sino un paquete diferencial de 40,55 MB que permite reconstruir, byte a byte, los dos shards GGUF de la cuantizacion UD-Q4_K_M del modelo Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF a partir de una copia local del modelo base unsloth/Qwen4-35B-A3B-GGUF.

El modelo subyacente es una variante de Qwen4 de 35.000 millones de parametros totales con arquitectura Mixture-of-Experts (35B-A3B, es decir, aproximadamente 3.000 millones de parametros activos por token), en cuantizacion Unsloth Dynamic Q4_K_M, distribuida en dos ficheros que suman 35,18 GB. La aportacion de esta ficha es la capa de empaquetado y verificacion: reduce la descarga a un 0,12 % del tamano original (factor 867,64x) cuando el usuario ya dispone del modelo base, y garantiza integridad mediante firma y comprobacion SHA-256.

Es relevante ahora porque aborda un problema practico creciente en el ecosistema de modelos abiertos: la distribucion eficiente de variantes cuantizadas y ajustadas (abliterated, fine-tunes) de modelos grandes, evitando duplicar decenas de gigabytes en cada publicacion y ofreciendo trazabilidad criptografica del origen de los bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun denominacion del modelo base; no disponible el desglose exacto) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (Unsloth Dynamic Q4_K_M), dos shards GGUF |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards); la publicacion es un paquete `.siic` (Sii Capsule v0.5.1) que reconstruye los GGUF |
| Tamano del paquete | 40.551.932 bytes (40,55 MB) |
| Tamano restaurado | 35.184.587.040 bytes (35,18 GB) en 2 ficheros |
| Modelo base requerido | unsloth/Qwen4-35B-A3B-GGUF, revision 93903a4, UD-Q4_K_M |
| Modelo upstream reconstruido | Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF, revision f178db47 |
| Verificacion | Firma del paquete y SHA-256 de cada fichero restaurado |
| Plataforma de restauracion | Apple Silicon (macOS), herramienta Sii Unfold |
| Tiempo de restauracion de referencia | 36,71 s en Apple M1 Pro (solo restauracion y verificacion, sin descargas) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B, un transformer con capas de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. La variante concreta es un fine-tune "CHiPS-Abliterated" de Kujirachan, que aplica una modificacion de tipo abliteration (eliminacion de direcciones de rechazo en los pesos) sobre el modelo base. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se emplearon tecnicas de RLHF o DPO en el modelo base o en el fine-tune.

La innovacion tecnica de esta publicacion no esta en la arquitectura del modelo, sino en el formato de distribucion: la Sii Capsule es un paquete diferencial firmado que, dado el modelo base correcto en disco, reconstruye los dos shards GGUF del modelo objetivo mediante un algoritmo de parcheo y verifica el resultado con SHA-256. El segundo shard restaurado es byte-identico al shard companion del modelo base (mismo hash `419b9385...`), por lo que la capsula solo necesita codificar el primero. La herramienta Sii Unfold comprueba la firma, localiza el base local, restaura y valida los bytes.

## Capacidades

Las capacidades heredadas del modelo base Qwen4-35B-A3B (no verificadas en esta publicacion, que solo distribuye pesos):

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Generacion de codigo y matematicas, segun las capacidades tipicas de la familia Qwen4.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- La variante "Abliterated" modifica el comportamiento de rechazo del modelo base, lo que afecta a las respuestas ante peticiones sensibles.
- Restauracion y verificacion criptografica del paquete `.siic` mediante Sii Unfold en Apple Silicon.

## Casos de uso

- Distribucion de fine-tunes sobre modelos grandes: un equipo que ya tiene el modelo base UD-Q4_K_M en disco puede obtener una variante abliterated descargando 40,55 MB en lugar de 35,18 GB, lo que facilita publicar y probar multiples fine-tunes sin duplicar almacenamiento ni ancho de banda.
- Despliegue local en Apple Silicon: el flujo de restauracion esta disenado para macOS con Sii Unfold; tras restaurar los dos GGUF, el modelo se puede abrir con un runtime compatible con GGUF (llama.cpp, Ollama, LM Studio) en un Mac con memoria unificada suficiente.
- Verificacion de integridad en pipelines de modelos: los hashes SHA-256 publicados por fichero permiten integrar la comprobacion en un pipeline de CI/CD o en un script de aprovisionamiento antes de cargar el modelo en produccion.
- Auditoria de procedencia de pesos: la firma del paquete y la referencia a revisiones concretas del base y del upstream permiten reconstruir la cadena de custodia (unsloth -> Kujirachan -> superiilab) y detectar manipulaciones.
- Evaluacion comparativa de variantes abliterated: al reducir el coste de descarga a decenas de megabytes, resulta practico mantener varias variantes (abliterated, CHiPS, etc.) sobre el mismo base para comparar comportamiento en tareas de generacion y rechazo.
- Archivado a largo plazo con ahorro de espacio: conservar la capsula y el base permite reproducir exactamente el modelo objetivo en el futuro con una huella de almacenamiento minima adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es operativo: la restauracion completa con verificacion tarda 36,71 s en un Apple M1 Pro, excluyendo descargas. No hay datos de latencia ni throughput de inferencia.

## Requisitos de hardware

- VRAM/memoria para inferencia: el modelo restaurado ocupa 35,18 GB en disco en cuantizacion UD-Q4_K_M; se requiere memoria unificada o VRAM del orden de 36-40 GB para cargarlo completo, mas margen para el contexto KV.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en GPUs con 48 GB o mas (A6000, A100 80GB, H100) o en configuraciones multi-GPU consumer.
- GPU consumer: no cabe en una RTX 4090 de 24 GB a Q4_K_M completa; requeriria cuantizaciones menores u offload a CPU/RAM.
- Apple Silicon: la restauracion esta soportada en Mac con Apple Silicon (referencia M1 Pro); la inferencia depende de la memoria unificada disponible (los modelos de 32 GB o mas serian el minimo practico para 35 GB de pesos).
- Opciones de despliegue: Sii Unfold (restauracion, solo macOS Apple Silicon) y, tras restaurar, cualquier runtime GGUF (llama.cpp, Ollama, LM Studio, entre otros).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sii-Qwen4-35B-A3B-Kujirachan-CHiPS-Abliterated-UD-Q4_K_M (esta ficha) | 35B MoE (~3B activos) | no disponible | Capsula `.siic` (40,55 MB) que reconstruye GGUF UD-Q4_K_M | Apache-2.0 | Requiere base unsloth/Qwen4-35B-A3B-GGUF; verificacion SHA-256 y firma |
| Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF | 35B MoE (~3B activos) | no disponible | GGUF (2 shards, 35,18 GB) | Apache-2.0 | Upstream directo; descarga completa |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE (~3B activos) | no disponible | GGUF (varias cuantizaciones) | Apache-2.0 | Modelo base sin fine-tune; necesario para restaurar la capsula |

## Limitaciones y advertencias

- La publicacion no contiene pesos utilizables por si sola: sin el modelo base unsloth/Qwen4-35B-A3B-GGUF en la revision indicada, la capsula no se puede restaurar.
- La herramienta de restauracion Sii Unfold solo esta disponible para macOS en Apple Silicon; no hay soporte documentado para Linux o Windows.
- El flujo de instalacion requiere crear una cuenta en superii.site y ejecutar un script remoto (`install-unfold.sh`) mediante `curl | sh`, lo que implica confiar en un servicio de terceros.
- El segundo shard restaurado es byte-identico al companion del base; si se mueve el par de ficheros hay que copiar el companion completo o mantener su origen, ya que la firma solo cubre el primer fichero.
- La variante "Abliterated" elimina mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido inapropiado o danoso y debe tratarse con cautela en produccion.
- Riesgo de alucinacion y sesgos: no disponibles para esta variante concreta; heredados del modelo base y del fine-tune.
- Idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el fine-tune upstream pueden tener condiciones adicionales que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/superiilab/Sii-Qwen4-35B-A3B-Kujirachan-CHiPS-Abliterated-UD-Q4_K_M
- Modelo upstream: https://huggingface.co/Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Descarga de la capsula: https://huggingface.co/superiilab/Sii-Qwen4-35B-A3B-Kujirachan-CHiPS-Abliterated-UD-Q4_K_M/resolve/main/Qwen4-35B-A3B-Kujirachan-CHiPS-Abliterated-UD-Q4_K_M.siic?download=true
- Sii Capsule Explorer: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer
- Sii Unfold: https://superii.site/unfold
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Perfil del autor: https://huggingface.co/superiilab
