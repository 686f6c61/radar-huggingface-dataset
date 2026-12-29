# superiilab/Sii-Dory2.0-4B-Chuuni-v2-Q8_0

## Resumen

Sii-Dory2.0-4B-Chuuni-v2-Q8_0 es una cápsula de distribución diferencial ("Sii Capsule") publicada por superiilab que permite reconstruir el archivo GGUF `Dory2-4B-Chuuni-v2-Q8_0.gguf` de 4,39 GB a partir de una descarga de 325,52 MB, siempre que el usuario disponga de la base Q8_0 coincidente de niruai (`NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`). No es un modelo entrenado desde cero: es un artefacto de empaquetado y verificación criptográfica sobre el modelo Dory2.0 4B de NVIDIA Nemotron Labs, en la variante de cuantización Q8_0 afinada por Mattres (Chuuni v2).

El problema que resuelve es el coste de almacenamiento y ancho de banda al distribuir múltiples variantes cuantizadas del mismo modelo base: según la model card, las cuatro variantes Q8_0 comparten una única base de 4,39 GB y, en conjunto, ocupan 5,29 GB frente a los 17,55 GB de las descargas independientes, lo que supone una reducción del 92,58 % en la descarga de cada variante. La integridad se garantiza mediante firmas Ed25519, hashes SHA-256 publicados y un recibo firmado (`.siit`).

Es relevante ahora porque propone un mecanismo reproducible de distribución de pesos verificables para Apple Silicon, con una restauración medida de 13,17 segundos en un M1 Pro cuando la base ya está disponible, orientado a despliegues locales de modelos de 4B parámetros en cuantización Q8_0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de NVIDIA Nemotron Labs Dory2.0 4B; la model card no detalla la arquitectura) |
| Parámetros totales | 4B (según el nombre del modelo y el modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (variante distribuida); el ecosistema de cápsulas incluye también Q4_K_M con base separada |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta de Hugging Face: other) |
| Formato de pesos | GGUF (restaurado desde cápsula `.siic`; recibo `.siit`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo subyacente. El artefacto descrito es una cápsula de reconstrucción: contiene un parche diferencial firmado que, aplicado sobre la base Q8_0 de niruai (`Dory2.0-4B-Q8_0.gguf`, 4.386.247.392 bytes, SHA-256 `135dc961...e6b385`), produce el GGUF restaurado `Dory2-4B-Chuuni-v2-Q8_0.gguf` de 4.386.261.856 bytes con SHA-256 `2c4c01cc...b625f7`.

El modelo base procede de NVIDIA Nemotron Labs (Dory2.0 4B, publicado en BF16) y del GGUF compartido por niruai; la variante Chuuni v2 corresponde al ajuste publicado por Mattres en una revisión concreta de su repositorio. La innovación técnica destacable está en el plano de la distribución, no del modelado: verificación de firma Ed25519 de la cápsula, comprobación SHA-256 del archivo restaurado contra el hash del publicador, soporte de descarga por BitTorrent y espejos, y un cliente (`Sii Unfold` v0.5.1 para macOS en Apple Silicon) que automatiza la restauración.

## Capacidades

- Generación de texto en local mediante runtimes compatibles con GGUF y con Dory2.
- Ejecución en Apple Silicon a través de la aplicación de chat de Super ii y de una revisión probada de llama.cpp (`shan18/llama.cpp`, commit `c7a20095`).
- Configuración de "loop count" como parámetro de runtime (el significado funcional no se detalla en la model card).
- Verificación de integridad de pesos: firma de cápsula, SHA-256 del GGUF restaurado y recibo firmado.
- Descarga diferencial: reconstrucción del GGUF completo a partir de una base compartida entre variantes.
- Tool calling, function calling, agentes, visión, audio, modo de razonamiento y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: restaurar el GGUF Q8_0 sobre la base niruai y abrirlo con el runtime Dory2-compatible para chat offline, aprovechando la restauración de 13,17 s medida en un M1 Pro.
- Distribución de múltiples variantes del mismo modelo: publicar varias cápsulas (por ejemplo, las cuatro variantes Q8_0 de la colección Dory) compartiendo una única base para reducir el almacenamiento total de 17,55 GB a 5,29 GB.
- Cadena de suministro de modelos verificable: usar los hashes SHA-256 publicados y el recibo `.siit` firmado con Ed25519 para auditar que los pesos desplegados coinciden exactamente con los publicados por el autor original.
- Entornos con ancho de banda limitado: descargar 325,52 MB en lugar de 4,39 GB cuando la base ya está en el equipo, útil en redes corporativas o conexiones lentas.
- Distribución P2P en investigación: emplear el magnet o el archivo torrent de Super ii para compartir la cápsula entre nodos de un laboratorio, teniendo en cuenta que BitTorrent expone la IP.
- Reproducibilidad de experimentos: fijar la revisión exacta de la base (`6f16393c...`) y del GGUF de Mattres (`4343924e...`) para garantizar que las evaluaciones se ejecutan sobre pesos idénticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es operativo: la restauración de la cápsula tardó 13,17 segundos en un M1 Pro con la base ya disponible, excluyendo el tiempo de descarga y sujeto a variaciones según almacenamiento y hardware.

## Requisitos de hardware

- El GGUF restaurado ocupa 4,39 GB en disco; el espacio necesario debe cubrir la base Q8_0 (4,39 GB), el GGUF restaurado y los archivos temporales.
- VRAM/unified memory estimada: no disponible en la model card; el texto advierte de que la aplicación necesita memoria suficiente para ejecutar el modelo completo.
- Hardware objetivo declarado: Apple Silicon (macOS), con prueba documentada en un M1 Pro.
- GPU dedicadas (A100, H100, RTX 4090), GPU de consumo, vLLM, Ollama o TGI: no disponibles en la información proporcionada.
- Runtime verificado: revisión concreta de llama.cpp (`shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`) y la aplicación Sii Unfold v0.5.1 (SHA-256 del cliente `6be955b3...7a803f`).
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tamaño de descarga | Tamaño restaurado | Requiere base | Verificación |
|---|---:|---:|---|---|
| Sii Capsule Dory2.0-4B-Chuuni-v2 Q8_0 (este) | 325,52 MB | 4,39 GB | Sí (base Q8_0 de niruai) | Firma Ed25519 + SHA-256 + recibo `.siit` |
| Base Q8_0 de niruai (Dory2.0-4B) | 4,39 GB | 4,39 GB | No | SHA-256 publicado |
| GGUF independiente de Mattres (Chuuni v2 Q8_0) | 4,39 GB | 4,39 GB | No | Revisión fijada en Hugging Face |
| Conjunto de 4 cápsulas Q8_0 + base compartida | 5,29 GB total | 4 × 4,39 GB | Sí | Firma Ed25519 + SHA-256 |
| Descargas independientes equivalentes | 17,55 GB total | 4 × 4,39 GB | No | Variable |

Comparativa frente a otros modelos de 4B (Llama, Qwen, Gemma, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias

- La cápsula no es autónoma: sin la base Q8_0 coincidente de niruai no puede restaurarse; para una primera descarga de un solo modelo, el GGUF independiente de 4,39 GB es más pequeño que base más cápsula (4,71 GB).
- Requiere instalar el cliente Sii Unfold y, según la model card, iniciar sesión o crear una cuenta en Super ii; las descargas alojadas en Super ii también exigen cuenta gratuita.
- Las descargas por BitTorrent comparten la dirección IP con los pares y pueden consumir ancho de banda de subida.
- La licencia declarada es openmdw-1.1 con etiqueta `other`; las condiciones concretas de uso comercial deben consultarse en el archivo LICENSE del repositorio, así como las del modelo base de NVIDIA y del ajuste de Mattres.
- El modelo se distribuye en Q8_0, una cuantización de alta precisión pero de 4,39 GB; no se ofrecen variantes más ligeras en esta cápsula (las Q4_K_M usan otra base).
- No hay información sobre sesgos, riesgo de alucinación, contexto máximo, idiomas soportados ni rendimiento en tareas, por lo que no pueden evaluarse antes de desplegarlo.
- La ejecución verificada se limita a Apple Silicon y a una revisión concreta de llama.cpp; otros runtimes o versiones no están validados en la documentación disponible.
- Debe reservarse espacio en disco para la base, el GGUF restaurado y archivos temporales simultáneamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superiilab/Sii-Dory2.0-4B-Chuuni-v2-Q8_0
- Página del release: https://superii.site/models/releases/sii/Dory2.0-4B-Chuuni-v2-Q8_0
- Descarga de la cápsula: https://huggingface.co/superiilab/Sii-Dory2.0-4B-Chuuni-v2-Q8_0/resolve/main/Dory2.0-4B-Chuuni-v2-Q8_0.siic?download=true
- Verificador de base (Space): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q8_0
- Colección de cápsulas Dory2.0: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Base Q8_0 de niruai: https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- GGUF original de Mattres: https://huggingface.co/Mattres/Dory2-4B-Chuuni-v2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia: https://huggingface.co/superiilab/Sii-Dory2.0-4B-Chuuni-v2-Q8_0/blob/main/LICENSE
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Revisión probada de llama.cpp: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Recibo firmado: https://superii.site/torrents/Dory2.0-4B-Q8_0/Dory2.0-4B-Chuuni-v2-Q8_0.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catálogo de torrents: https://superii.site/torrent#Dory2.0-4B-Chuuni-v2-Q8_0
- Descarga directa en Super ii: https://superii.site/receive?item=Dory2.0-4B-Chuuni-v2-Q8_0
- Magnet: https://superii.site/receive?item=Dory2.0-4B-Chuuni-v2-Q8_0&mode=magnet
- Torrent: https://superii.site/receive?item=Dory2.0-4B-Chuuni-v2-Q8_0&mode=torrent
