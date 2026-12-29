# superiilab/Sii-Dory2.0-4B-EEU-Abliterated-Q4_K_M

## Resumen

Sii-Dory2.0-4B-EEU-Abliterated-Q4_K_M es una "cápsula" de distribución publicada por superiilab que permite reconstruir, mediante parches firmados, el GGUF Q4_K_M exacto publicado por EEU a partir del modelo Dory2.0 4B de NVIDIA Nemotron Labs. No es un modelo entrenado por superiilab: es un mecanismo de entrega diferencial (formato `.siic` + recibo `.siit`) que descarga 302,01 MB en lugar de 2,69 GB si el usuario ya dispone de la base Q4_K_M coincidente de niruai, con verificación SHA-256 del archivo restaurado.

El modelo subyacente es un transformer de 4B parámetros en cuantización Q4_K_M (2,69 GB), en su variante "Abliterated", que elimina total o parcialmente los mecanismos de rechazo del modelo original. La propuesta es relevante ahora por dos motivos: el creciente interés en variantes abliterated para investigación de seguridad y alineamiento, y la aparición de formatos de distribución de pesos basados en deltas verificados criptográficamente, orientados a Apple Silicon.

La ficha documenta tanto el artefacto de distribución como el modelo que contiene, indicando de forma explícita qué datos no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de NVIDIA Nemotron Labs Dory2.0 4B; detalles internos no disponibles) |
| Parametros totales | 4B (según el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (esta variante); el ecosistema Sii Capsule incluye también Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (el campo `license` aparece como `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (restaurado); artefacto de distribución en formato propietario `.siic` con recibo `.siit` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base NVIDIA Nemotron Labs Dory2.0 4B en la documentación proporcionada. El nombre indica un transformer de 4B parámetros, y la variante "Abliterated" procede del modelo EEU/EEU-Dory2.0-4B-Abliterated-GGUF, que a su vez deriva de niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF. No hay datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon RLHF o DPO. Tampoco se documenta el procedimiento exacto de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones), más allá de la etiqueta en el nombre.

La innovación técnica destacable en este repositorio no está en el modelo sino en el mecanismo de entrega: Sii Capsule. El archivo `.siic` (302.009.681 bytes, SHA-256 `f0898ae6da0eff6312c6514b91ada8f8aa0e27f6e8539ab76f06f0d2a5feafef`) se aplica sobre la base Q4_K_M de niruai (`Dory2.0-4B-Q4_K_M.gguf`, 2.693.927.648 bytes) para reconstruir el GGUF de EEU (`EEU-Dory2.0-4B-Abliterated-Q4_K_M.gguf`, 2.693.942.400 bytes, SHA-256 `11f0f67bccc75f71bf7546102c98190d27e5b1fae9e2ed1f07c15bd7e510ea6a`). La herramienta Sii Unfold (v0.5.1, SHA-256 de cliente `6be955b30c6e10c175275eff7c7aef1e76d7ceb0735a334ec41dce66357a803f`) verifica la firma Ed25519 del recibo y el hash del resultado. El autor reporta 13,55 segundos para una restauración en un M1 Pro con la base disponible, excluyendo la descarga.

## Capacidades

- Generación de texto y conversación, heredadas del modelo Dory2.0 4B, en la variante abliterated (sin mecanismos de rechazo).
- Razonamiento y matemáticas: no confirmado en la información disponible.
- Generación de código: no confirmado en la información disponible.
- Tool calling / function calling: no confirmado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingüismo: no confirmado; los idiomas soportados no están disponibles.
- Capacidades especiales: la variante abliterated orientada a investigación de seguridad y alineamiento; verificación criptográfica integrada del artefacto (SHA-256, firma Ed25519, recibos verificados).

## Casos de uso

- Investigación de alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration sobre el comportamiento de rechazo en un modelo de 4B, comparándolo con el Dory2.0 base sin modificar.
- Distribución de variantes de cuantización en entornos con ancho de banda limitado: descargar 302,01 MB en lugar de 2,69 GB por variante cuando ya se tiene la base Q4_K_M, útil para entornos donde se gestionan múltiples variantes (el autor documenta 6 releases Q4_K_M que comparten la misma base, 3,81 GB frente a 16,16 GB en descargas independientes).
- Ejecución local en Apple Silicon: el flujo Sii Unfold está diseñado para macOS en Apple Silicon, con un runtime compatible con Dory2 (revisión de llama.cpp probada por el autor) y la instrucción de chat local documentada en el sitio de superii.
- Verificación de integridad de pesos en cadena de suministro: los recibos firmados y los hashes permiten auditar que el GGUF restaurado coincide byte a byte con el publicado por EEU, un caso de uso de seguridad de modelos.
- Reproducibilidad de experimentos: la existencia de SHA-256 publicados y de una relación explícita de cuantización respecto a la base permite reconstruir exactamente el artefacto evaluado en un estudio.
- Despliegue de un modelo 4B cuantizado para prototipado de aplicaciones conversacionales en local, sin restricciones de contenido, con las advertencias de licencia y de riesgo descritas más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M pesa 2,69 GB (2.693.942.400 bytes); se requiere memoria suficiente para cargar el modelo completo y el contexto, según indica el autor ("The app needs enough memory to run the full model").
- GPU recomendadas: no disponible. El flujo documentado está orientado a Apple Silicon (macOS), con prueba de restauración en M1 Pro.
- Compatibilidad con GPU de consumo: no disponible como dato explícito; el tamaño de 2,69 GB en Q4_K_M es compatible en principio con GPUs de consumo con suficiente VRAM, pero el autor no documenta pruebas.
- Opciones de despliegue: Sii Unfold v0.5.1 (macOS Apple Silicon) para restaurar el GGUF; runtime compatible con Dory2, con una revisión específica de llama.cpp probada (`shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato medido es el tiempo de restauración: 13,55 s en M1 Pro con la base disponible, excluyendo la descarga y sujeto a variación según almacenamiento y hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Distribución |
|---|---|---|---|---|---|
| Sii-Dory2.0-4B-EEU-Abliterated-Q4_K_M (esta cápsula) | 4B | No disponible | GGUF restaurado desde `.siic` | OpenMDW-1.1 | Cápsula firmada de 302,01 MB sobre base niruai Q4_K_M |
| EEU/EEU-Dory2.0-4B-Abliterated-GGUF | 4B | No disponible | GGUF Q4_K_M | No disponible | GGUF independiente de 2,69 GB |
| niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4B | No disponible | GGUF Q4_K_M | No disponible | GGUF independiente de 2,69 GB (modelo base de la cápsula) |

Los tres artefactos comparten el mismo modelo subyacente en la práctica: la cápsula no añade un modelo distinto, sino un método de distribución y verificación. No se dispone de datos de benchmarks ni de contexto que permitan comparar rendimiento en tareas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La abliteration elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de respuestas dañinas o inapropiadas; sin benchmarks ni evaluaciones de seguridad publicadas no puede cuantificarse.
- Riesgo de alucinación: no disponible para este modelo; aplica el riesgo general de un modelo de 4B cuantizado a Q4_K_M.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: se declara OpenMDW-1.1 con el campo `license` como `other`. Debe revisarse el archivo LICENSE del repositorio para conocer las condiciones exactas de uso comercial; no se ofrecen garantías desde esta ficha.
- Dependencia de la base: la cápsula no funciona sola; requiere el GGUF Q4_K_M exacto de niruai (hash `33983d7eaee7fb9617af05f98b6cad81e636153d6cb4bd12c90c115f014ddd99`) y debe dejarse espacio en disco para la base, el GGUF restaurado y archivos temporales. Para una primera descarga de un único modelo, el GGUF independiente de EEU (2,69 GB) es más pequeño que base + cápsula (3,00 GB).
- Ecosistema restringido: el flujo de restauración está documentado únicamente para macOS en Apple Silicon con Sii Unfold v0.5.1; no se documentan alternativas para Linux o Windows.
- Cuenta requerida y telemetría de descarga: las descargas alojadas en superii y el instalador requieren una cuenta gratuita; las descargas por BitTorrent exponen la IP a los pares.
- Verificación: deben comprobarse independently los SHA-256 del `.siic` y del GGUF restaurado antes de usar el modelo; el recibo `.siit` y la clave pública Ed25519 se publican para ello.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; tamaño del repo 0,3 GB; creado y actualizado el mismo día, lo que indica publicación muy reciente y ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superiilab/Sii-Dory2.0-4B-EEU-Abliterated-Q4_K_M
- Modelo base de niruai: https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- GGUF upstream de EEU (Abliterated): https://huggingface.co/EEU/EEU-Dory2.0-4B-Abliterated-GGUF/tree/ed34e2b6d63d398e6b872abdccd20c26ee39b520
- Descarga directa del GGUF de EEU: https://huggingface.co/EEU/EEU-Dory2.0-4B-Abliterated-GGUF/resolve/ed34e2b6d63d398e6b872abdccd20c26ee39b520/EEU-Dory2.0-4B-Abliterated-Q4_K_M.gguf
- Página del lanzamiento e instrucciones de chat local: https://superii.site/models/releases/sii/Dory2.0-4B-EEU-Abliterated-Q4_K_M
- Explorador de cápsulas (verificación de base): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q4_K_M
- Colección de diez cápsulas Dory: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Descarga de la cápsula: https://huggingface.co/superiilab/Sii-Dory2.0-4B-EEU-Abliterated-Q4_K_M/resolve/main/Dory2.0-4B-EEU-Abliterated-Q4_K_M.siic?download=true
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro de usuario: https://superii.site/sign-up?redirect_url=%2Faccount
- Revisión de llama.cpp probada: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Recibo firmado original: https://superii.site/torrents/Dory2.0-4B-Q4_K_M/Dory2.0-4B-EEU-Abliterated-Q4_K_M.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catálogo BitTorrent: https://superii.site/torrent#Dory2.0-4B-EEU-Abliterated-Q4_K_M
- Descarga directa alojada: https://superii.site/receive?item=Dory2.0-4B-EEU-Abliterated-Q4_K_M
- Magnet: https://superii.site/receive?item=Dory2.0-4B-EEU-Abliterated-Q4_K_M&mode=magnet
- Archivo torrent: https://superii.site/receive?item=Dory2.0-4B-EEU-Abliterated-Q4_K_M&mode=torrent
