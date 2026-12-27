# superiilab/Sii-Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M

## Resumen

Sii-Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M es un paquete de distribución diferencial ("Sii Capsule") publicado por superiilab el 27 de diciembre de 2026. No es un modelo nuevo ni un entrenamiento propio: es un fichero `.siic` de 109,89 MB que, junto con una base concreta (el GGUF Q4_K_M de DuoNeural/Mistral-7B-Instruct-v0.3-GGUF), permite reconstruir bit a bit el GGUF cuantizado Q4_K_M de 4,37 GB de mradermacher/Mistral-7B-Instruct-v0.3-Heretic-GGUF, una variante "Heretic" de Mistral 7B Instruct v0.3.

El interés es logístico más que algorítmico: descargar la cápsula (109,89 MB) en lugar del GGUF completo (4,37 GB) supone un 97,49 % menos de tráfico cuando ya se dispone de la base compatible en local. La reconstrucción se verifica mediante SHA-256 y una firma Ed25519, y está orientada a macOS sobre Apple Silicon (Sii Unfold v0.5.1), con un tiempo de restauración registrado de 46,34 segundos en un M1 Pro.

El modelo subyacente es un transformer denso de 7.000 millones de parámetros derivado de Mistral-7B-Instruct-v0.3, con ventana de contexto de 32.000 tokens y licencia Apache 2.0. Toda la información sobre arquitectura, entrenamiento y evaluación corresponde al modelo base original de Mistral AI, no a este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Mistral-7B-Instruct-v0.3); el repositorio contiene un fichero de restauracion diferencial, no pesos completos |
| Parametros totales | 7.241 millones (configuracion estandar de Mistral 7B; el repositorio no incluye config.json, dato inferido del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | Q4_K_M (GGUF) como formato objetivo restaurado |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cápsula `.siic` (109.892.056 bytes) que restaura un GGUF Q4_K_M de 4.372.816.608 bytes; requiere base DuoNeural Q4_K_M de 4.372.815.872 bytes |

Datos adicionales del artefacto: SHA-256 de la cápsula `9bc77cd84210ba2a37515d325c47676110507e185859b96d66e056c2676c6811`; SHA-256 del GGUF restaurado `be121783c7c43ba2fc2a3d3240cc75e63419ce950114666da7123b912b29d688`; SHA-256 de la base `1234d1ae4fca93ba3c2179c48164b9132f5c309e804696ea427cf1d82ee0ed2a`. Tamaño del repo: 0,1 GB. Fecha de creación: 2026-12-27T11:03:03Z. Descargas y likes: 0.

## Arquitectura y entrenamiento

El repositorio no contiene arquitectura propia: distribuye una cápsula diferencial que se aplica sobre el GGUF Q4_K_M de DuoNeural/Mistral-7B-Instruct-v0.3-GGUF para obtener el GGUF de mradermacher/Mistral-7B-Instruct-v0.3-Heretic-GGUF (commit `2a41351b81be70ca461a05d89712d94d855e6460`). El modelo resultante es un Mistral 7B Instruct v0.3 de 32 capas con dimensión oculta 4.096, atención con ventana deslizante y RoPE, es decir, el transformer denso estándar de Mistral AI.

No se especifican detalles de entrenamiento en la información disponible: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO, ni el procedimiento concreto seguido por la variante "Heretic" (una modificación de pesos publicada por mradermacher cuyo método exacto no se documenta aquí). La cápsula usa compresión diferencial sin pérdida, con verificación de integridad por SHA-256 y firma Ed25519, y requiere Sii Unfold v0.5.1 (SHA-256 del cliente `6be955b30c6e10c175275eff7c7aef1e76d7ceb0735a334ec41dce66357a803f`) para la reconstrucción.

## Capacidades

- Generación de texto conversacional en modo instrucción, con plantilla de chat de Mistral v0.3 (etiquetas think no documentadas en este repositorio).
- Capacidades de razonamiento, resolución de problemas matemáticos y generación de código, heredadas del modelo base Mistral-7B-Instruct-v0.3.
- Integración con herramientas de inferencia GGUF que soporten la plantilla de chat del modelo, incluidas las que permiten function calling a nivel de plantilla.
- Ejecución local en Apple Silicon y en CPU x86 mediante llama.cpp y compatibles.
- Restauración reproducible y verificable del GGUF original (cápsula con hash y firma).
- Idiomas: no disponible (no declarados en el repositorio).

## Casos de uso

- Ahorro de ancho de banda en despliegues repetidos: si un equipo ya dispone del archivo de base DuoNeural Q4_K_M (4,37 GB), la descarga de la cápsula supone 109,89 MB en lugar de 4,37 GB, un 97,49 % menos, útil para distribuir variantes a muchos nodos o a máquinas con conectividad limitada.
- Distribución por BitTorrent o mirrors: la model card ofrece magnet, torrent y descarga directa desde superii.site, con un catálogo que agrupa seis variantes que comparten la misma base (5,20 GB totales frente a 26,24 GB de descargas independientes).
- Inferencia local en Mac con Apple Silicon: un usuario con M1 Pro o superior puede restaurar el GGUF y abrirlo en cualquier aplicación compatible con GGUF o en llama.cpp, cubriendo asistencia de texto y código sin salir del equipo.
- Verificación de integridad de artefactos: los SHA-256 publicados para la base, la cápsula y el GGUF restaurado permiten auditar la cadena de reproducción en entornos con requisitos de trazabilidad (por ejemplo, CI que valida artefactos firmados).
- Asistente de chat en modo instrucción para tareas de redacción, resumen y preguntas técnicas, aprovechando los 32.768 tokens de contexto del modelo base, con la ventaja de que la cápsula permite desplegar la misma variante Heretic en varios puestos sin duplicar descargas.
- Prototipado de agentes locales: el modelo base Mistral-7B-Instruct-v0.3 soporta plantilla de chat y tool calling mediante plantillas; la cuantización Q4_K_M con 4,37 GB de tamaño permite ejecutarlo en memoria unificada de un Mac de gama alta.
- Archivo y reproducción a largo plazo: la combinación de firma Ed25519, recibo `.siit` y lista de hashes permite reconstruir la variante exacta en el futuro siempre que se conserve la base, algo relevante para reproducibilidad de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones del modelo Heretic ni de la cápsula. El único dato de rendimiento publicado es de ingeniería del propio paquete: 46,34 segundos para una restauración en un M1 Pro con la base disponible (tiempo de descarga excluido), con Sii Unfold v0.5.1.

## Requisitos de hardware

- VRAM o memoria unificada: alrededor de 4,37 GB de pesos Q4_K_M, más overhead de contexto KV. Estimación práctica de 5 a 6 GB para contexto moderado y de 7 a 8 GB para contexto largo cerca de 32.000 tokens (no publicado por el autor; cifras orientativas).
- Espacio en disco: la base (4,37 GB), la cápsula (109,89 MB), el GGUF restaurado (4,37 GB) y ficheros temporales; la model card advierte explícitamente de reservar espacio para todos ellos.
- GPU recomendadas: no se publican recomendaciones. El paquete está pensado para macOS sobre Apple Silicon (se cita M1 Pro). En GPUs NVIDIA, la carga del GGUF Q4_K_M requeriría una GPU con 8 GB o más de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) mediante llama.cpp; no hay datos de soporte oficial en este repositorio.
- Cabe en GPU de consumo: sí, al tratarse de una cuantización Q4_K_M de un modelo de 7.000 millones de parámetros, siempre que se disponga de ~6 GB libres de VRAM o memoria unificada.
- Opciones de despliegue: restauración con Sii Unfold v0.5.1 en macOS Apple Silicon (`sii-open`); el GGUF resultante se abre en cualquier aplicación compatible con GGUF o mediante llama.cpp, según las instrucciones locales enlazadas por el autor. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de restauración (46,34 s en M1 Pro), no la velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|
| superiilab/Sii-Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M | 7,24B (base) | 32.768 tokens | Apache 2.0 | Cápsula `.siic` de 109,89 MB + base obligatoria | Variante 0xA50C1A1 de Heretic; requiere Sii Unfold en macOS Apple Silicon |
| mradermacher/Mistral-7B-Instruct-v0.3-Heretic-GGUF | 7,24B | 32.768 tokens | Apache 2.0 | GGUF directo (Q4_K_M de 4,37 GB) | Fuente del GGUF restaurado; descarga única, sin dependencia de base |
| DuoNeural/Mistral-7B-Instruct-v0.3-GGUF | 7,24B | 32.768 tokens | Apache 2.0 | GGUF directo | Base Q4_K_M que exige la cápsula; otras variantes no documentadas |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | 7,24B | 32.768 tokens | Apache 2.0 | safetensors | Formato sin cuantizar; sin Heretic; hay que cuantizar localmente a Q4_K_M |

## Limitaciones y advertencias

- El repositorio no contiene pesos completos: requiere descargar la base exacta de DuoNeural (commit `faffb3a6b9f31636d7e974217824ee7375621aa1`) o dejar que Sii Unfold la descargue. Con una base distinta, incluso del mismo modelo, la reconstrucción no daría el hash esperado.
- La primera descarga completa (base más cápsula) ocupa 4,48 GB, ligeramente más que el GGUF independiente de 4,37 GB; la ventaja de tamaño solo aparece a partir de la segunda variante o en redistribuciones.
- El flujo de restauración depende de Sii Unfold v0.5.1 para macOS Apple Silicon y se instala con un script remoto (`curl ... | sh`) que exige iniciar sesión en superii.site; no hay método de restauración documentado para Linux, Windows ni otras plataformas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de aviso correspondientes; no obstante, conviene revisar también las condiciones de las repositorios base (DuoNeural, mradermacher) y del modelo original de Mistral AI.
- La variante "Heretic" no documenta en este repositorio qué alteración introduce respecto al modelo original; no hay evaluación publicada de su calidad, de posibles degradaciones ni de sesgos introducidos. Existen dos releases Heretic de autores distintos y la cápsula corresponde solo a la versión 0xA50C1A1.
- Riesgo de alucinación y limitaciones de idioma: no se documentan en el repositorio; son las del modelo base Mistral-7B-Instruct-v0.3, que tampoco incluye una evaluación de seguridad publicada aquí.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados ni pipeline.
- Los tiempos y comportamientos citados (46,34 s de restauración) son de un único equipo (M1 Pro) y varían según almacenamiento y hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M
- Descarga directa de la cápsula: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M/resolve/main/Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M.siic?download=true
- Página de la release y chat local: https://superii.site/models/releases/sii/Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M
- Modelo base GGUF (DuoNeural): https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF/tree/faffb3a6b9f31636d7e974217824ee7375621aa1
- Base Q4_K_M concreta: https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF/resolve/faffb3a6b9f31636d7e974217824ee7375621aa1/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf
- GGUF de origen Heretic (mradermacher): https://huggingface.co/mradermacher/Mistral-7B-Instruct-v0.3-Heretic-GGUF/tree/2a41351b81be70ca461a05d89712d94d855e6460
- GGUF independiente equivalente: https://huggingface.co/mradermacher/Mistral-7B-Instruct-v0.3-Heretic-GGUF/resolve/2a41351b81be70ca461a05d89712d94d855e6460/Mistral-7B-Instruct-v0.3-Heretic.Q4_K_M.gguf
- Explorador de cápsulas: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Mistral-7B-Instruct-v0.3-DuoNeural-Q4_K_M
- Colección de las seis cápsulas Mistral 7B: https://huggingface.co/collections/superiilab/sii-capsules-mistral-7b-6b30eaa63195a1105be664eb
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Recibo firmado de esta variante: https://superii.site/torrents/Mistral-7B-Instruct-v0.3/Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Catálogo BitTorrent: https://superii.site/torrent#Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M
- Descarga directa alternativa: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M
- Magnet: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M&mode=magnet
- Torrent: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-0xA50C1A1-Heretic-Q4_K_M&mode=torrent
- Registro en Super ii: https://superii.site/sign-up?redirect_url=%2Faccount
