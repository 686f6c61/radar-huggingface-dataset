# superiilab/Sii-Dory2.0-4B-CHiPS-Abliterated-Q4_K_M

## Resumen

Sii-Dory2.0-4B-CHiPS-Abliterated-Q4_K_M es una "cápsula" de distribución publicada por superiilab sobre el modelo Dory2.0 4B de NVIDIA Nemotron Labs en su variante CHiPS Abliterated, una cuantización GGUF en formato Q4_K_M de 2,69 GB preparada por Kujirachan. No se trata de un modelo entrenado de nuevo, sino de un mecanismo de parcheo diferencial: el repositorio distribuye un archivo `.siic` de 22,89 MB que, aplicado sobre una base Q4_K_M concreta de niruai, reconstruye bit a bit el GGUF original verificado por SHA-256.

La propuesta es relevante para desarrolladores que gestionan varias cuantizaciones o variantes del mismo modelo en Apple Silicon: en lugar de descargar 16,16 GB correspondientes a seis variantes independientes, basta con una base de 2,69 GB y los parches diferenciales, lo que reduce la descarga en un 99,15 % por variante. La integridad se garantiza mediante firma Ed25519 del recibo y comprobación SHA-256 del archivo restaurado.

El modelo subyacente tiene 4.000 millones de parámetros (4B) y se distribuye como GGUF Q4_K_M, pensado para ejecución local en equipos con memoria limitada mediante runtimes compatibles con llama.cpp. La información disponible no detalla arquitectura interna, datos de entrenamiento ni benchmarks del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (familia NVIDIA Nemotron Labs Dory2.0) |
| Parámetros totales | 4B (según denominación del modelo base) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (formato GGUF); el ecosistema Dory2.0 incluye también Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW-1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (restaurado); distribución como cápsula `.siic` + recibo `.siit` |
| Tamaño del repo | 0,0 GB (metadatos; el archivo principal es la cápsula de 22,89 MB) |
| Tamaño del GGUF restaurado | 2.693.942.304 bytes (2,69 GB) |
| Base requerida | niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (Q4_K_M), SHA-256 `33983d7e...f014ddd99` |
| Verificación | Firma Ed25519 del recibo; SHA-256 de cápsula `a63dbf01...c77bec539a5b1f` y restaurado `426bb9d6...c844f505e65cef` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo Dory2.0 4B (tipo de transformer, atención lineal, capas híbridas, datos de entrenamiento, número de tokens, uso de RLHF o DPO). El nombre del modelo base remite a NVIDIA Nemotron Labs Dory2.0, pero la model card de esta cápsula no incluye detalles técnicos del preentrenamiento ni del ajuste.

El componente diferencial propio de este repositorio es el mecanismo de cápsula: un archivo `.siic` que codifica las diferencias entre el GGUF Q4_K_M de niruai y el GGUF "CHiPS Abliterated" de Kujirachan. La restauración se realiza con Sii Unfold v0.5.1 para macOS en Apple Silicon (cliente con SHA-256 `6be955b3...a803f`), que valida la firma, aplica el parche y comprueba el hash del archivo resultante. Según el autor, una restauración completa tardó 3,50 segundos en un M1 Pro con la base ya disponible, sin contar la descarga.

## Capacidades

La model card no detalla las capacidades funcionales del modelo subyacente (razonamiento, código, matemáticas, tool calling, agentes, visión, audio). A partir de la información disponible solo pueden afirmarse las siguientes:

- Ejecución local como GGUF en runtimes compatibles con Dory2 (se enlaza una revisión concreta de llama.cpp de shan18).
- Capacidad de ejecución con "loop count" ajustable como parámetro de runtime.
- Distribución verificable mediante firma Ed25519 y hashes SHA-256 encadenados.
- Compatibilidad declarada con Apple Silicon (macOS).
- Etiqueta "abliterated", que en la práctica indica una edición orientada a reducir los mecanismos de rechazo del modelo base; no se documentan detalles del procedimiento.

Las capacidades de generación de texto, código, matemáticas, multilingüismo y tool calling del modelo siguen sin documentación explícita en la información disponible.

## Casos de uso

- Distribución eficiente de múltiples variantes en máquinas con poco ancho de banda: un equipo con la base Q4_K_M de niruai puede aplicar todas las cápsulas Dory2.0 (Q4_K_M, Q8_0, Abliterated, CHiPS) descargando solo 22,89 MB por variante, frente a 2,69 GB por descarga completa.
- Despliegue local en Apple Silicon para desarrollo e investigación: la cápsula está orientada a Macs con chip Apple Silicon, donde el usuario ejecuta la restauración con Sii Unfold y luego carga el GGUF con un runtime Dory2-compatible.
- Verificación de integridad en cadena de suministro: equipos que necesitan garantizar que el peso del modelo procede exactamente del publicador original pueden comprobar la firma Ed25519 y los SHA-256 registrados en el recibo `.siit` frente a los publicados por Kujirachan.
- Gestión de artefactos en entornos con almacenamiento limitado: mantener una única base de 2,69 GB y aplicar parches bajo demanda reduce el espacio total dedicado a variantes respecto a la suma de GGUF completos (16,16 GB en seis variantes).
- Evaluación de modelos "abliterated" en investigación de seguridad: la variante CHiPS Abliterated permite estudiar el comportamiento del modelo base tras la modificación de rechazo, comparando contra la versión no abliterated distribuida en el mismo ecosistema.
- Distribución por BitTorrent en entornos aislados: el repositorio enlaza catálogo, magnet y descarga directa, lo que facilita compartir el artefacto en redes sin acceso habitual a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento que aparece es el tiempo de restauración medido por el autor: 3,50 segundos en un M1 Pro con la base ya presente, excluyendo la descarga. No se proporcionan cifras de latencia, throughput ni calidad de generación del modelo.

## Requisitos de hardware

- El GGUF restaurado pesa 2,69 GB (Q4_K_M); el modelo debe cargarse completo en memoria durante la inferencia ("the app needs enough memory to run the full model").
- El proceso de restauración requiere la base niruai Q4_K_M (2,69 GB), espacio para el archivo restaurado (2,69 GB) y temporales, en torno a 5-6 GB de disco libres en total.
- La cápsula está distribuida para macOS en Apple Silicon; la medición de referencia es un M1 Pro. No hay información sobre requisitos en Linux, Windows, GPU NVIDIA ni CUDA.
- No se indica VRAM estimada para GPU discreta ni qué tarjetas (A100, H100, RTX 4090) son compatibles. Por el tamaño de la cuantización Q4_K_M, cabría esperar ejecución en GPUs de consumo con 6 GB o más, pero el autor no documenta esta compatibilidad.
- RunTime recomendado: revisión concreta de llama.cpp (shan18/llama.cpp, commit c7a2009584dce855eb7dece379010e89f1ceb521). No se mencionan soporte en vLLM, Ollama, TGI ni otros.
- No se documentan cifras de latencia por token ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Dory2.0-4B-CHiPS-Abliterated-Q4_K_M | 4B | No disponible | No disponible | OpenMDW-1.1 | Cápsula de 22,89 MB; requiere base niruai Q4_K_M |
| Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF (standalone) | 4B | No disponible | No disponible | No disponible | GGUF completo de 2,69 GB |
| niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (base Q4_K_M) | 4B | No disponible | No disponible | No disponible | GGUF completo de 2,69 GB |

La diferencia práctica entre las tres opciones es el modo de distribución: la misma cuantización, empaquetada como cápsula diferencial o como archivo completo. Para una primera descarga, el standalone de Kujirachan (2,69 GB) es más sencillo que la ruta cápsula + base (2,72 GB totales). Para usuarios que ya tengan la base niruai, la cápsula ahorra el 99,15 % del ancho de banda.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos, riesgos de alucinación ni limitaciones de idioma del modelo subyacente.
- Al tratarse de una variante "abliterated", es esperable que se reduzcan los mecanismos de rechazo del modelo base; no hay evaluación pública sobre el efecto en calidad, seguridad o estabilidad.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card indica `license: other` con `license_name: openmdw-1.1` y enlaza a un archivo LICENSE en el repo. No se detallan restricciones concretas en la información disponible.
- La cápsula no es autónoma: sin la base Q4_K_M correcta de niruai no puede restaurarse el GGUF. La restauración aplica sobre un hash concreto de la base; disponer de otra revisión o de una cuantización distinta impedirá la reconstrucción exacta.
- La herramienta Sii Unfold v0.5.1 está limitada a macOS en Apple Silicon; los usuarios de Linux, Windows o GPUs NVIDIA no tienen una ruta documentada para aplicar la cápsula.
- El mecanismo exige instalar e ejecutar software propietario del proveedor (`install-unfold.sh` desde superii.site) y requiere iniciar sesión o crear cuenta en Super ii. Solo el cliente indicado garantiza la firma y la restauración correcta; terceros no ofrecen esa garantía.
- La restauración y descarga consumen disco adicional por la base, el archivo restaurado y los temporales.
- El contador de descargas y de "likes" es 0 en el momento de redactar la ficha, por lo que no hay evidencia pública de uso extendido ni de comunidad que valide la cápsula.
- No se han publicado benchmarks propios de esta variante ni comparativas frente a cuantizaciones equivalentes; cualquier afirmación de calidad sería especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superiilab/Sii-Dory2.0-4B-CHiPS-Abliterated-Q4_K_M
- Descarga directa de la cápsula: https://huggingface.co/superiilab/Sii-Dory2.0-4B-CHiPS-Abliterated-Q4_K_M/resolve/main/Dory2.0-4B-CHiPS-Abliterated-Q4_K_M.siic?download=true
- Comprobador de base (Sii-Capsule-Explorer): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q4_K_M
- Colección completa de cápsulas Dory2.0: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Página del modelo en superii.site (chat local en Mac): https://superii.site/models/releases/sii/Dory2.0-4B-CHiPS-Abliterated-Q4_K_M
- GGUF base niruai Q4_K_M: https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/resolve/6f16393cbbf5ad26a29b52dbc61e57852aaeac87/Dory2.0-4B-Q4_K_M.gguf
- GGUF standalone de Kujirachan: https://huggingface.co/Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF/resolve/3bbd93108bd40bc25564eabb6a4d31744f62aeae/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-Q4_K_M.gguf
- Revísión de llama.cpp probada: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro de recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Recibo original firmado: https://superii.site/torrents/Dory2.0-4B-Q4_K_M/Dory2.0-4B-CHiPS-Abliterated-Q4_K_M.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Catálogo BitTorrent: https://superii.site/torrent#Dory2.0-4B-CHiPS-Abliterated-Q4_K_M
- Descarga directa vía superii.site: https://superii.site/receive?item=Dory2.0-4B-CHiPS-Abliterated-Q4_K_M
- Magnet (incompleto en la fuente): https://superii.site/receive?item=Dory2.0-4B
