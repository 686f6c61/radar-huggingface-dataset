# superiilab/Sii-Dory2.0-4B-OBLITERATED-INT4-Q4_K_M

## Resumen

Sii-Dory2.0-4B-OBLITERATED-INT4-Q4_K_M es una "cápsula" de distribución firmada (formato `.siic`) publicada por superiilab que permite reconstruir un GGUF Q4_K_M concreto de 2,69 GB a partir de una base compatible. El modelo subyacente es una variante de 4.000 millones de parámetros de la familia Dory2.0 de NVIDIA Nemotron Labs, pasada por el proceso de modificación de pesos denominado OBLITERATED-INT4 (variante de balllvin) y cuantizada en formato Q4_K_M.

El artefacto que se descarga pesa 143,01 MB (2.693.927.648 bytes de GGUF restaurado) y contiene únicamente las diferencias respecto al GGUF base `Dory2.0-4B-Q4_K_M.gguf` de niruai, con verificación SHA-256 y firma Ed25519 del cliente de restauración Sii Unfold. El objetivo no es, por tanto, un modelo nuevo en sentido estricto, sino un mecanismo de distribución tanto diluido: seis cápsulas Q4_K_M comparten una sola base de 2,69 GB y suman 3,81 GB frente a 16,16 GB de descargas independientes.

Es relevante para desarrolladores porque documenta una alternativa de distribución de variantes cuantizadas en Apple Silicon (restauración medida en 8,83 segundos en un M1 Pro), con cadena de custodia criptográfica verificable. No se dispone de información sobre idiomas soportados, ventana de contexto ni capacidad del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: familia Dory2.0 de NVIDIA Nemotron Labs, 4B) |
| Parametros totales | 4.000 millones (según el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (este artefacto); la colección referenciada incluye también Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (restaurado desde una cápsula `.siic` de 143.008.217 bytes) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el entrenamiento del modelo subyacente: solo documenta el mecanismo de distribución. Los datos disponibles indican que el GGUF restaurado (`Dory2.0-4B-OBLITERATED-Q4_K_M.gguf`, 2.693.927.968 bytes, SHA-256 `eee9e05aa4b8e5add5a4ee05f8e5e2ec187a44b960c6d1cafacdde5b8d67178f`) deriva del base `Dory2.0-4B-Q4_K_M.gguf` de niruai, a su vez relacionado con NVIDIA Nemotron Labs Dory2.0-4B, y de la variante OBLITERATED-INT4 de balllvin. Los tipos de capa, el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles.

La innovación destacable que sí documenta el repositorio es la del propio formato de cápsula: un fichero `.siic` que codifica las diferencias respecto a la base Q4_K_M exacta, acompañado de un recibo firmado (`.siit`), verificación SHA-256 de tres artefactos (base, cápsula y GGUF restaurado) y una clave pública Ed25519. La restauración la realiza Sii Unfold v0.5.1 (cliente macOS para Apple Silicon, SHA-256 `6be955b30c6e10c175275eff7c7aef1e76d7ceb0735a334ec41dce66357a803f`). El conteo de bucles ("loop count") es un ajuste de tiempo de ejecución, lo que sugiere un modelo con capas recurrentes o iterativas, aunque la model card no lo confirma.

## Capacidades

- Generación de texto con runtime GGUF compatible con Dory2 (se cita una revisión probada de llama.cpp de shan18, commit `c7a2009584dce855eb7dece379010e89f1ceb521`).
- Ejecución local en Apple Silicon mediante Sii Unfold y chat local descrito en el sitio del autor.
- Restauración y verificación criptográfica del GGUF exacto publicado por balllvin (commit `a130672d86c42f3084dfedb9e52eeb71e8fa37e6`).
- Ajuste del número de iteraciones en tiempo de ejecución ("loop count"), parámetro dependiente del modelo.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Distribución de variantes cuantizadas en equipos con varias versiones: un usuario con la base Q4_K_M de niruai descarga 143 MB en lugar de 2,69 GB por variante; con seis variantes Q4_K_M el ahorro agregado pasa de 16,16 GB a 3,81 GB incluyendo la base.
- Reproducibilidad y cadena de custodia en investigación: el recibo firmado y los SHA-256 de base, cápsula y salida permiten auditar que el GGUF restaurado es bit a bit el publicado por el autor original.
- Inferencia local de un modelo de 4B en un Mac con Apple Silicon: el GGUF Q4_K_M ocupa 2,69 GB en disco y el runtime solo necesita memoria suficiente para el modelo completo, con el conteo de bucles ajustable a la capacidad del equipo.
- Evaluación rápida de variantes "OBLITERATED-INT4" frente a la base: al reutilizar la base ya descargada, el coste de probar cada variante se reduce a la descarga de la cápsula (143 MB) y 8,83 segundos de restauración en un M1 Pro.
- Integración en pipelines de artefactos internos: el formato `.siic` + `.siit` es utilizable para distribuir pesos entre nodos ya provistos de la base, dejando la verificación SHA-256 como paso obligatorio de post-descarga.
- Entornos con ancho de banda restringido: la colección incluye espejos directos, magnet y torrent del catálogo de superii.site, lo que permite transferir cápsulas pequeñas por BitTorrent con autenticidad verificable mediante la firma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Único dato de rendimiento del repositorio: 8,83 segundos para una restauración completa en un M1 Pro con la base ya presente (sin contar la descarga), según la medición registrada por Super ii.

## Requisitos de hardware

- Disco: 2,69 GB para el GGUF restaurado (2.693.927.968 bytes), más 2,69 GB si no se tiene la base niruai y hay que descargarla, más la cápsula de 143,01 MB y espacio temporal para la restauración.
- Memoria: el cliente "necesita memoria suficiente para ejecutar el modelo completo"; no se especifica un valor concreto de VRAM o RAM.
- GPU: el flujo documentado está orientado a macOS sobre Apple Silicon (prueba realizada en M1 Pro). No se documentan requisitos ni rendimiento en CUDA, ROCm ni otras plataformas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Sii Unfold v0.5.1 (macOS Apple Silicon) para restaurar; para inferir, un runtime GGUF compatible con Dory2, con la revisión de llama.cpp `c7a2009584dce855eb7dece379010e89f1ceb521` citada como probada. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Aspecto | Sii-Dory2.0-4B-OBLITERATED-INT4-Q4_K_M (cápsula) | balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF (standalone) | niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (base Q4_K_M) |
|---|---|---|---|
| Parámetros | 4B (según nombre) | 4B (según nombre) | 4B (según nombre) |
| Contexto | No disponible | No disponible | No disponible |
| Cuantización | Q4_K_M (restaurado) | Q4_K_M | Q4_K_M |
| Tamaño de descarga | 143,01 MB con base; 2,84 GB con base y cápsula | 2,69 GB | 2,69 GB |
| Licencia | openmdw-1.1 | No disponible en esta ficha | No disponible en esta ficha |
| Rendimiento | Sin benchmarks | Sin benchmarks | Sin benchmarks |
| Restricción de plataforma | Restauración documentada solo en Apple Silicon | No documentada | No documentada |

## Limitaciones y advertencias

- Sin datos de contexto, idiomas, arquitectura detallada ni benchmarks: no es posible valorar calidad, sesgos ni cobertura lingüística a partir de esta ficha.
- El proceso OBLITERATED-INT4 implica una modificación de peso específica (en el nombre, un recorte/ablation de compresión INT4); no se documenta en qué afecta a la calidad ni qué capacidades del original elimina.
- La licencia es `openmdw-1.1`, pero el repositorio etiqueta `license: other`; conviene leer el fichero LICENSE enlazado antes de uso comercial.
- La restauración depende de tener exactamente la base `Dory2.0-4B-Q4_K_M.gguf` de niruai con el SHA-256 `33983d7eaee7fb9617af05f98b6cad81e636153d6cb4bd12c90c115f014ddd99`; otra base no valida.
- El flujo de instalación depende de un script remoto (`install-unfold.sh`), de una cuenta gratuita en superii.site y de aprobar una petición de dispositivo: riesgo de cadena de suministro a considerar en entornos controlados.
- Requiere un runtime específico (rama de llama.cpp de shan18 con soporte Dory2); en runtimes GGUF estándar que no implementen el modelo, el GGUF puede no cargar.
- El repositorio indica 0 descargas y 0 likes y fue creado el mismo día de la consulta; no hay validación comunitaria acumulada.
- Para una primera descarga de una única variante, el GGUF standalone de 2,69 GB es más pequeño que descargar base y cápsula (2,84 GB); la ventaja solo aparece con varias variantes o con la base ya presente.
- No se especifica el proceso de cuantización ni si la cuantización Q4_K_M se aplicó antes o después de la modificación OBLITERATED, lo que impide estimar la degradación acumulada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superiilab/Sii-Dory2.0-4B-OBLITERATED-INT4-Q4_K_M
- Descarga de la cápsula: https://huggingface.co/superiilab/Sii-Dory2.0-4B-OBLITERATED-INT4-Q4_K_M/resolve/main/Dory2.0-4B-OBLITERATED-INT4-Q4_K_M.siic?download=true
- Licencia (fichero LICENSE): https://huggingface.co/superiilab/Sii-Dory2.0-4B-OBLITERATED-INT4-Q4_K_M/blob/main/LICENSE
- Modelo base niruai (NVIDIA Nemotron Labs Dory2.0-4B GGUF): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/6f16393cbbf5ad26a29b52dbc61e57852aaeac87
- GGUF base Q4_K_M exacto: https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/resolve/6f16393cbbf5ad26a29b52dbc61e57852aaeac87/Dory2.0-4B-Q4_K_M.gguf
- Modelo origen OBLITERATED-INT4: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF/tree/a130672d86c42f3084dfedb9e52eeb71e8fa37e6
- GGUF standalone Q4_K_M: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED-INT4-GGUF/resolve/a130672d86c42f3084dfedb9e52eeb71e8fa37e6/Dory2.0-4B-OBLITERATED-Q4_K_M.gguf
- Página de la release y chat local: https://superii.site/models/releases/sii/Dory2.0-4B-OBLITERATED-INT4-Q4_K_M
- Comprobar base: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q4_K_M
- Colección de cápsulas Dory2.0 4B: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Script de instalación de Sii Unfold: https://superii.site/install-unfold.sh
- Registro y acceso: https://superii.site/sign-up?redirect_url=%2Faccount
- Revisión probada de llama.cpp: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Recibo firmado original: https://superii.site/torrents/Dory2.0-4B-Q4_K_M/Dory2.0-4B-OBLITERATED-INT4-Q4_K_M.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Dataset de recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catálogo BitTorrent: https://superii.site/torrent#Dory2.0-4B-OBLITERATED-INT4-Q4_K_M
- Descarga directa: https://superii.site/receive?item=Dory2.0-4B-OBLITERATED-INT4-Q4_K_M
- Magnet: https://superii.site/receive?item=Dory2.0-4B-OBLITERATED-INT4-Q4_K_M&mode=magnet
- Torrent: https://superii.site/receive?item=Dory2.0-4B-OBLITERATED-INT4-Q4_K_M&mode=torrent
