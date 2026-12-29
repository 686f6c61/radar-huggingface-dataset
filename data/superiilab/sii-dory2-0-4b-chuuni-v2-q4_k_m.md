# superiilab/Sii-Dory2.0-4B-Chuuni-v2-Q4_K_M

## Resumen

Sii-Dory2.0-4B-Chuuni-v2-Q4_K_M es una "cápsula" de distribución firmada publicada por superiilab que permite reconstruir el GGUF cuantizado en Q4_K_M del modelo Dory2-4B-Chuuni-v2 de Mattres, a su vez derivado del NVIDIA Nemotron Labs Dory2.0 4B. No es un modelo nuevo: es un contenedor diferencial (formato `.siic`) de 294,02 MB que, aplicado sobre el Q4_K_M base de niruai (2,69 GB), restaura bit a bit el GGUF original de 2,69 GB verificándolo contra su SHA-256.

Su relevancia es de ingeniería de distribución, no de capacidades: con la base ya descargada se ahorra un 89,09 % de transferencia, y los seis lanzamientos Q4_K_M de la colección comparten una única base, ocupando 3,81 GB frente a los 16,16 GB de las descargas independientes. Incluye firma Ed25519 y recibos verificados, con un tiempo medido de restauración de 13,50 s en un M1 Pro.

El modelo subyacente es un transformer denso de 4.000 millones de parámetros orientado a ejecución local en Apple Silicon mediante llama.cpp. La model card disponible no documenta la arquitectura interna, los datos de entrenamiento ni los benchmarks del modelo ponderado, por lo que esos apartados quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia NVIDIA Nemotron Labs Dory2.0); detalles internos no disponibles |
| Parametros totales | 4B (según el identificador del modelo y del espacio base) |
| Parametros activos | No aplica (modelo denso; no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (este lanzamiento); la colección incluye también Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Other, con nombre openmdw-1.1 (enlace a LICENSE en el repositorio) |
| Formato de pesos | GGUF (Q4_K_M); distribución en cápsula diferencial `.siic` con recibo firmado `.siit` |

## Arquitectura y entrenamiento

La cápsula no aporta información sobre el entrenamiento del modelo subyacente. La cadena de procedencia declarada es: NVIDIA Nemotron Labs Dory2.0 4B (BF16) como modelo original, niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF como base cuantizada Q4_K_M, y Mattres/Dory2-4B-Chuuni-v2 como ajuste publicado sobre ese linaje. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

El elemento técnico destacable es el mecanismo de cápsula: un binario `.siic` de 294.024.313 bytes (SHA-256 `b6d44476…627862ba`) que, junto con la base `Dory2.0-4B-Q4_K_M.gguf` de 2.693.927.648 bytes (SHA-256 `33983d7e…014ddd99`), produce el GGUF restaurado `Dory2-4B-Chuuni-v2-Q4_K_M.gguf` de 2.693.942.304 bytes (SHA-256 `a57664b0…af0c4a3`). La integridad se garantiza mediante firma Ed25519 del cliente Sii Unfold v0.5.1 (SHA-256 del cliente `6be955b3…57a803f`) y comprobación SHA-256 del archivo restaurado. El número de repeticiones ("loop count") es una configuración del runtime, no un parámetro del peso.

## Capacidades

- El lanzamiento es un artefacto de distribución: su función principal es restaurar el GGUF Q4_K_M verificable de Dory2-4B-Chuuni-v2.
- Verificación criptográfica: firma del contenedor y comprobación SHA-256 del archivo restaurado frente al publicado por el autor original.
- Descarga diferencial sobre una base compartida por seis variantes Q4_K_M.
- Procesamiento local en Apple Silicon con llama.cpp y un entorno compatible con Dory2.
- Capacidades generativas del modelo subyacente (texto, código, razonamiento): no disponibles en la documentación proporcionada.
- Soporte de tool calling, agentes, multilingüismo, visión o modo de razonamiento extendido: no disponible en la información suministrada.

## Casos de uso

- Distribución reproducible de modelos en equipos con ancho de banda limitado: con la base niruai Q4_K_M ya presente, la descarga de esta variante es de 294,02 MB en lugar de 2,69 GB, lo que facilita desplegar múltiples ajustes ("chuuni v2" y compañía) sobre un mismo esqueleto de pesos.
- Auditoría de cadena de suministro de modelos: el mantenedor puede verificar el `.siic` contra su SHA-256 y el recovery contra el identificador de commit `4343924e…` del repositorio de Mattres antes de servir el GGUF en un registro interno.
- Espejos y redes de distribución: los enlaces directos, magnet y torrent de superii.site permiten replicar la cápsula y el recibo `.siit` en una infraestructura propia sin volver a alojar los 2,69 GB completos.
- Portabilidad a estaciones de trabajo Mac: el flujo oficial (Sii Unfold + `sii-open`) está diseñado para macOS en Apple Silicon, con una restauración medida de 13,50 s en M1 Pro con base disponible, lo que encaja en validación local antes de integrar el GGUF en una aplicación de chat.
- Almacenamiento masivo de catálogos: seis variantes Q4_K_M con base compartida ocupan 3,81 GB totales frente a 16,16 GB en descargas independientes, útil en servidores de artefactos que replican decenas de cuantizaciones.
- Evaluación de cuantizaciones en CI: el pipeline puede restaurar el GGUF, comprobar los tres SHA-256 documentados y fallar la build si la cuantización publicada no coincide, antes de ejecutar pruebas de inferencia con llama.cpp (revisión `c7a20095…`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K ni de ningún otro conjunto para Dory2.0 4B ni para la variante Chuuni v2 en la model card proporcionada.

El único dato de rendimiento medido y publicado es la restauración de la cápsula: 13,50 segundos en un M1 Pro con la base disponible, excluyendo el tiempo de descarga.

## Requisitos de hardware

- Almacenamiento: 2,69 GB para el GGUF restaurado; 2,99 GB si se descarga la base más la cápsula; conviene reservar espacio adicional para archivos temporales durante la restauración.
- Memoria para inferencia: el archivo Q4_K_M pesa 2,69 GB; el runtime debe disponer de memoria suficiente para cargar el modelo completo, aunque la cifra exacta de VRAM o memoria unificada no está publicada.
- GPU y equipos recomendados: Apple Silicon Mac, plataforma objetivo soportada por Sii Unfold v0.5.1 (macOS). No se indican requisitos para NVIDIA A100, H100 u otras GPUs.
- GPU de consumo: su ausencia no está documentada tampoco; no hay datos publicados que confirmen compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: llama.cpp en la revisión probada `c7a2009584dce855eb7dece379010e89f1ceb521` (fork de shan18), entorno compatible con Dory2, y aplicación de chat oficial de superii.site. No se menciona vLLM, TGI ni Ollama.
- Latencia y throughput de inferencia: no disponibles. El único dato temporal es la restauración de 13,50 s en M1 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Dory2.0-4B-Chuuni-v2-Q4_K_M (esta ficha) | 4B | Cápsula `.siic` (294,02 MB) + base Q4_K_M (2,69 GB) | No disponible | openmdw-1.1 (other) | Hugging Face, espejos y BitTorrent vía superii.site |
| Mattres/Dory2-4B-Chuuni-v2 (upstream) | 4B | GGUF Q4_K_M autónomo, 2,69 GB | No disponible | No disponible en la información | Hugging Face (commit `4343924e…`) |
| niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (base) | 4B | GGUF (cuantizados Q4_K_M y Q8_0) | No disponible | No disponible en la información | Hugging Face (commit `6f16393c…`) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (original) | 4B | BF16 | No disponible | No disponible en la información | Hugging Face (commit `d6a…`, referencia truncada en la card) |

El solapamiento entre estos cuatro es total en parámetros (4B) y licencia declarada en el repositorio de la cápsula; la diferencia está en el formato de distribución y en el coste de transferencia, no en capacidades.

## Limitaciones y advertencias

- Solo es útil si ya se dispone de la base niruai Q4_K_M correcta: sin ella, la descarga combinada (2,99 GB) es mayor que el GGUF autónomo (2,69 GB).
- La base Q8_0 es diferente de la Q4_K_M; mezclar bases invalida la restauración y la comprobación SHA-256.
- El flujo oficial depende del cliente propietario Sii Unfold v0.5.1 y de una cuenta gratuita de superii.site, lo que introduce una dependencia externa en un proceso de verificación de integridad.
- Los enlaces de descarga alojados por superii.site requieren registro; BitTorrent expone la dirección IP y consume ancho de banda de subida.
- El número de repeticiones de inferencia ("loop count") es un ajuste del runtime: cambios en ese valor pueden alterar el comportamiento observable del modelo.
- No hay datos publicados sobre sesgos, alucinación, idiomas soportados ni longitud de contexto para Dory2.0 4B en la información disponible; cualquier uso en producción debe validarse empíricamente.
- Licencia nominada "openmdw-1.1" bajo la etiqueta "other": conviene revisar el archivo LICENSE antes de un uso comercial, ya que las condiciones no se describen en la card.
- Los pesos se distribuyen en cuantización Q4_K_M, con la consiguiente pérdida de precisión frente al BF16 original de NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superiilab/Sii-Dory2.0-4B-Chuuni-v2-Q4_K_M
- Página de la cápsula y chat local: https://superii.site/models/releases/sii/Dory2.0-4B-Chuuni-v2-Q4_K_M
- Modelo upstream de Mattres: https://huggingface.co/Mattres/Dory2-4B-Chuuni-v2/tree/4343924ebef2016442a8c93b6a6642aebb46d198
- Base cuantizada de niruai: https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/6f16393cbbf5ad26a29b52dbc61e57852aaeac87
- Modelo original de NVIDIA Nemotron Labs: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección de las diez cápsulas Dory: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Explorador de cápsulas: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q4_K_M
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Revisión probada de llama.cpp: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Recibo firmado: https://superii.site/torrents/Dory2.0-4B-Q4_K_M/Dory2.0-4B-Chuuni-v2-Q4_K_M.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Catálogo de torrents: https://superii.site/torrent#Dory2.0-4B-Chuuni-v2-Q4_K_M
- Descarga directa: https://superii.site/receive?item=Dory2.0-4B-Chuuni-v2-Q4_K_M
- Magnet: https://superii.site/receive?item=Dory2.0-4B-Chuuni-v2-Q4_K_M&mode=magnet
