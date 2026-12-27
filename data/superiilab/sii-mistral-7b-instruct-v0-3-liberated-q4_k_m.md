# superiilab/Sii-Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M

## Resumen

Sii-Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M es una cápsula de distribución (formato `.siic`) publicada por Super ii lab que permite reconstruir de forma verificable el archivo GGUF cuantizado en Q4_K_M de `nurmix/Mistral-7B-Liberated`, una variante "liberada" (sin rechazos o ajustes de seguridad restrictivos, según la nomenclatura del autor) de Mistral 7B Instruct v0.3 de Mistral AI. No se trata de un modelo entrenado desde cero ni de una nueva cuantización: el artefacto descargable pesa 193,26 MB y, aplicado sobre la base GGUF Q4_K_M de DuoNeural (4,37 GB), restaura un GGUF idéntico byte a byte al upstream (SHA-256 verificado).

La relevancia es logística y de integridad: con la base ya presente, se descarga un 95,58 % menos que el GGUF independiente de 4,37 GB, y la reconstrucción se valida mediante firma Ed25519 y hash SHA-256. La herramienta cliente, Sii Unfold v0.5.1, es exclusiva de macOS sobre Apple Silicon, por lo que el flujo está pensado para equipos Mac (M1 Pro en la medición del autor: 43,12 s por restauración).

Al ser una capa de empaquetado sobre Mistral 7B Instruct v0.3, las capacidades reales de inferencia son las del modelo base: transformer denso de 7,25 mil millones de parámetros, contexto de 32 768 tokens y cuantización de 4 bits en formato GGUF. La ficha, por tanto, describe tanto la cápsula como el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral, atención con sliding window y GQA); el repositorio es una cápsula de reconstrucción, no una arquitectura nueva |
| Parametros totales | 7,25 mil millones (modelo base Mistral 7B Instruct v0.3) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF); la cápsula solo reconstruye esta variante |
| Idiomas soportados | No disponible (la model card no los declara; el modelo base está orientado a inglés con soporte multilingüe parcial) |
| Licencia | apache-2.0 |
| Formato de pesos | Cápsula `.siic` de 193 263 744 bytes que restaura un GGUF de 4 372 815 712 bytes |

| Dato de la capsula | Valor |
|---|---|
| SHA-256 de la capsula | `cf803ef13fb2f2eebd583675f692699be94d370c6fd72a85e48d3c383b531655` |
| SHA-256 del GGUF restaurado | `17cb3a8ead73680e065d51618428ec41e0f63a305adec37ab8b05d987c9d05ff` |
| Base requerida | `Mistral-7B-Instruct-v0.3-Q4_K_M.gguf` (DuoNeural), 4 372 815 872 bytes |
| Cliente | Sii Unfold v0.5.1, macOS Apple Silicon |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral 7B Instruct v0.3: un transformer decoder-only denso de 32 capas, con atención de ventana deslizante, grouped-query attention y tokenizador BPE de 32 768 entradas, afinado por instrucciones con una ventana de contexto de 32 768 tokens. No se dispone en la información proporcionada de detalles sobre el corpus de preentrenamiento, el número de tokens, la composición del dataset ni si se empleó RLHF, DPO u otra técnica de alineamiento en la versión v0.3.

La variante `nurmix/Mistral-7B-Liberated` aplica sobre ese modelo un proceso de "liberación" que el autor describe implícitamente en el nombre pero cuyos detalles técnicos (datasets, métodos de reentrenamiento o edición de pesos) no se documentan en la información disponible. Encima, la cápsula `.siic` es una capa de empaquetado con deduplicación y verificación criptográfica: reconstruye el GGUF aplicando un delta sobre la base Q4_K_M del mismo modelo y valida el resultado con SHA-256. No hay decodificación especulativa, atención lineal ni innovaciones de inferencia propias más allá del mecanismo de restauración.

## Capacidades

- Generación de texto y seguimiento de instrucciones multi-turno propias de Mistral 7B Instruct v0.3.
- Razonamiento, código y matemáticas a nivel de modelo de 7,25B de la generación de Mistral 7B (capacidades no cuantificadas en la información disponible).
- Contexto de hasta 32 768 tokens en el modelo base.
- Compatible con el protocolo de chat de Mistral Instruct v0.3 (etiquetas de plantilla de instrucción), aunque el tool calling nativo no se declara en la documentación de la cápsula.
- Uso offline en macOS Apple Silicon mediante Sii Unfold y en cualquier aplicación compatible con GGUF (llama.cpp y derivados) tras la restauración.
- Verificación de integridad criptográfica de los pesos (SHA-256 y firma Ed25519 de la cápsula). No dispone de visión, audio ni modo "thinking" documentados.

## Casos de uso

- Distribución reproducible de GGUF en equipos Apple Silicon: developers con una base DuoNeural Q4_K_M ya descargada pueden obtener seis variantes de Mistral 7B (5,20 GB con base) frente a los 26,24 GB de descargas independientes.
- Auditoría de integridad de modelos: la combinación de firma Ed25519, receipt firmado y SHA-256 del GGUF restaurado permite verificar que los pesos no han sido alterados tras la descarga, útil en entornos con requisitos de cadena de custodia.
- Prototipado local en Mac: una vez restaurado el GGUF de 4,37 GB, el modelo se abre en aplicaciones GGUF o llama.cpp para asistentes de chat y generación de código sin conexión.
- Investigación sobre modelos sin alineamiento restrictivo: el origen `Mistral-7B-Liberated` permite estudiar comportamiento de un 7B Instruct sin los filtros habituales, con la advertencia de licencia y seguridad que conlleva.
- Despliegue en pipelines con ancho de banda limitado: la reducción del 95,58 % en la descarga facilita réplicas en nodos con conectividad reducida cuando la base está cacheada.
- Comparativas de cuantización: restaurar el Q4_K_M exacto permite reproducir mediciones de calidad y latencia frente a otras cuantizaciones sin depender de mirrors de terceros.
- Educación y formación: el procedimiento de verificación con `shasum -a 256 -c` y receipts firmados sirve como ejemplo práctico de supply chain de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un dato operativo: 43,12 segundos para una restauración completa en un M1 Pro con la base ya disponible (sin contar la descarga), con variabilidad según almacenamiento y hardware.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 4,4 GB para el GGUF Q4_K_M de 4,37 GB, más overhead de contexto KV (crece con los 32 768 tokens de ventana).
- GPU recomendadas: no especificadas en la documentación; el flujo de restauración está validado en Apple Silicon (M1 Pro) y el GGUF resultante es ejecutable en cualquier backend GGUF (CUDA, Metal, ROCm, CPU).
- Cabe en GPU de consumo: sí en tarjetas con 6 GB o más de VRAM (por ejemplo RTX 3060 6 GB en adelante) con cuantización Q4_K_M y contexto moderado; en Apple Silicon, equipos con 8 GB unificados o más.
- Opciones de despliegue: Sii Unfold v0.5.1 (macOS Apple Silicon) para restaurar; llama.cpp, aplicaciones GGUF compatibles, Ollama y servidores GGUF para servir el archivo restaurado. vLLM y TGI no figuran en la documentación, aunque pueden cargar el formato GGUF en sus versiones experimentales.
- Latencia y throughput: no disponibles para inferencia; el único dato medido es el tiempo de restauración (43,12 s en M1 Pro).
- Espacio en disco: prever la base (4,37 GB), la cápsula (193 MB) y el GGUF restaurado (4,37 GB) simultáneamente, más temporales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M | 7,25 B (base) | 32 768 | No disponible | apache-2.0 | Cápsula `.siic` de 193 MB + base DuoNeural Q4_K_M |
| nurmix/Mistral-7B-Liberated (Q4_K_M) | 7,25 B | 32 768 | No disponible | No especificada en la información | GGUF directo de 4,37 GB |
| DuoNeural/Mistral-7B-Instruct-v0.3-GGUF (Q4_K_M) | 7,25 B | 32 768 | No disponible | Apache 2.0 (modelo original) | GGUF directo, base utilizada por la cápsula |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32 768 | No disponible en esta información | Apache 2.0 | Pesos safetensors, GGUF de terceros |

## Limitaciones y advertencias

- La cápsula no es un modelo utilizable por sí sola: requiere la base exacta `Mistral-7B-Instruct-v0.3-Q4_K_M.gguf` de DuoNeural; con otra cuantización o versión la restauración falla.
- El cliente Sii Unfold v0.5.1 solo está disponible para macOS en Apple Silicon; en Linux o Windows no hay flujo documentado para procesar el archivo `.siic`.
- La descarga del primer archivo puede requerir inicio de sesión en Super ii; las vías BitTorrent exponen la IP y consumen ancho de banda de subida.
- La variante "Liberated" procede de un tercero (`nurmix`) sin documentación técnica sobre el método de "liberación" ni sobre sesgos resultantes; la ausencia de filtros puede facilitar contenido no deseado o dañino en producción.
- Riesgo de alucinación propio de un modelo de 7,25 B de la generación de Mistral 7B, mayor en tareas de razonamiento largo y contexto extenso.
- La model card no declara idiomas soportados; el modelo base rinde muy por debajo del inglés en castellano y otras lenguas.
- La licencia declarada es apache-2.0, pero al derivar de un checkpoint modificado por terceros conviene revisar los términos del modelo original y del upstream `nurmix` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni pruebas independientes publicadas.
- El disco debe alojar base + cápsula + archivo restaurado; con seis variantes el requisito combinado documentado es de 5,20 GB incluyendo la base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M
- Descarga directa de la cápsula: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M/resolve/main/Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M.siic?download=true
- Página de la release en Super ii: https://superii.site/models/releases/sii/Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M
- Base DuoNeural Q4_K_M: https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF/tree/faffb3a6b9f31636d7e974217824ee7375621aa1
- Modelo upstream Liberated (nurmix): https://huggingface.co/nurmix/Mistral-7B-Liberated/tree/35b47e07611ec33baeae1e341343ad019581ef41
- Explorador de bases de las cápsulas: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Mistral-7B-Instruct-v0.3-DuoNeural-Q4_K_M
- Colección de las seis cápsulas Mistral: https://huggingface.co/collections/superiilab/sii-capsules-mistral-7b-6b30eaa63195a1105be664eb
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/tree/c170c708c41dac9275d15a8fff4eca08d52bab71
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Recibo firmado: https://superii.site/torrents/Mistral-7B-Instruct-v0.3/Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Datasets de recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catálogo de torrents: https://superii.site/torrent#Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M
- Descarga directa en Super ii: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-Liberated-Q4_K_M
- Registro en Super ii: https://superii.site/sign-up?redirect_url=%2Faccount
- Cuenta de Super ii lab: https://huggingface.co/superiilab
