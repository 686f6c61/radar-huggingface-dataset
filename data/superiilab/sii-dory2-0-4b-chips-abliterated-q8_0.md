# superiilab/Sii-Dory2.0-4B-CHiPS-Abliterated-Q8_0

## Resumen
Sii-Dory2.0-4B-CHiPS-Abliterated-Q8_0 es una reedición cuantizada en formato GGUF Q8_0 del modelo Dory2.0 4B de NVIDIA Nemotron Labs, en una variante "CHiPS Abliterated" publicada por Kujirachan y redistribuida por superiilab dentro de su ecosistema Sii Capsule. No se trata de un modelo entrenado desde cero, sino de una cápsula de reconstrucción: un archivo `.siic` de 39,44 MB que, junto con la base Q8_0 exacta publicada por niruai (4,39 GB), permite reconstruir bit a bit el GGUF original de 4,39 GB, verificado mediante SHA-256 y firma Ed25519.

La propuesta es técnica y de empaquetado, no de capacidades nuevas. El modelo subyacente es un transformer de 4.000 millones de parámetros en cuantización Q8_0; la capa "abliterated" procede de una modificación de Kujirachan (eliminación de direcciones de rechazo en los pesos) y el resto del linaje se remonta al modelo base NVIDIA Nemotron-Labs Dory2.0-4B. La relevancia actual está en el ahorro de ancho de banda: descargar la cápsula representa un 99,10 % menos de tráfico que bajar el GGUF completo, útil para distribuir variantes sobre una base común.

No hay información sobre ventana de contexto, idiomas, número de tokens de entrenamiento ni benchmarks en la documentación disponible. Las cifras de licencia, verificaciones criptográficas y tamaños de archivo son los únicos datos verificables de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la información disponible) |
| Parámetros totales | 4B (según nombre del modelo, no detallado en la model card) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q8_0 (cuantización de 8 bits por bloque) |
| Idiomas soportados | No disponibles |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF; distribución en cápsula `.siic` con recibo `.siit` |
| Tamaño del archivo restaurado | 4.386.262.048 bytes (≈4,39 GB) |
| Tamaño de la cápsula | 39.438.021 bytes (≈39,44 MB) |
| Base necesaria | `Dory2.0-4B-Q8_0.gguf`, 4.386.247.392 bytes |
| Verificación | SHA-256 por archivo y firma Ed25519 |
| Repo size (HF) | 0,0 GB (según metadata de Hugging Face) |
| Fecha de creación | 2026-12-29 |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna, la composición del dataset, el número de tokens ni procesos de RLHF/DPO. Por el nombre del repositorio se identifica como Dory2.0-4B de NVIDIA Nemotron Labs, redistribuido en GGUF por niruai y posteriormente modificado por Kujirachan en la variante "CHiPS Abliterated". El término "abliterated" hace referencia a una técnica de modificación de pesos que elimina las direcciones asociadas a comportamientos de rechazo, aunque la model card no documenta el procedimiento, los datasets usados ni el impacto medido sobre capacidades.

El elemento técnico destacable de esta ficha no es la arquitectura del modelo, sino el mecanismo de distribución "Sii Capsule". La cápsula actúa como un delta comprimido que, combinado con la base Q8_0 exacta (identificador de revisión fijado en `6f16393cbbf5ad26a29b52dbc61e57852aaeac87`), reconstruye el archivo GGUF publicado por Kujirachan en la revisión `3bbd93108bd40bc25564eabb6a4d31744f62aeae`. El cliente Sii Unfold (v0.5.1 para macOS Apple Silicon, SHA-256 `6be955b3…a803f`) verifica la firma del recibo, comprueba el SHA-256 del archivo restaurado y declara un tiempo de restauración de 8,41 segundos en un M1 Pro. Todas las releases Q8_0 del mismo conjunto comparten la base de 4,39 GB, de modo que el total para las cuatro variantes es de 5,29 GB frente a 17,55 GB descargando los GGUF independientes.

## Capacidades
- Generación de texto en formato GGUF ejecutable con runtimes compatibles con Dory2 (llama.cpp y derivados).
- Compatibilidad declarada con `llama.cpp` en la revisión `shan18/llama.cpp@c7a20095`, con el parámetro "loop count" configurable en tiempo de ejecución.
- Distribución compacta mediante cápsula `.siic` con recibo firmado `.siit` y verificación SHA-256 de todos los artefactos.
- Integración con el cliente Sii Unfold en macOS Apple Silicon para descarga, verificación y restauración.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- Modo "thinking" o etiquetas think: no consta en la model card.

## Casos de uso
- Replicación de infraestructura en macOS Apple Silicon: un equipo con la base Q8_0 ya descargada puede reconstruir en segundos la variante abliterada sin volver a transferir 4,39 GB, porque la cápsula pesa 39,44 MB y firma contra el SHA-256 del archivo publicado por Kujirachan.
- Distribución de variantes sobre una base común: un usuario que quiera probar las cuatro releases Q8_0 de Dory2.0 solo descarga una base de 4,39 GB más las cápsulas de decenas de megabytes, con un total de 5,29 GB frente a 17,55 GB de descargas independientes.
- Auditoría y verificación de cadena de custodia: cada cápsula incluye recibo firmado Ed25519 y hashes SHA-256 del base, la cápsula y el GGUF restaurado; el dataset `Sii-Verified-Receipts` actúa como registro verificable en Hugging Face.
- Despliegue local de un modelo de 4B en memoria unificada: en Apple Silicon, un runtime compatible con Dory2 en `llama.cpp` puede abrir el GGUF restaurado de 4,39 GB si el sistema dispone de memoria suficiente para el modelo completo.
- Distribución entre pares mediante BitTorrent y espejos de Super ii, útil cuando se quiere distribuir la variante abliterada sin servir el GGUF completo desde el nodo principal.
- Integración con el catálogo Sii Capsule Explorer para comprobar qué base corresponde a cada cápsula antes de descargarla, evitando restaurar contra una base incorrecta.
- Evaluación comparativa de variantes "abliterated": al compartir los Q8_0 de un mismo linaje base, investigadores pueden medir diferencias de comportamiento entre modificaciones sin repetir descargas de gigabytes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento presentes se refieren a la restauración, no a la inferencia: 8,41 segundos en un M1 Pro con la base disponible, excluyendo el tiempo de descarga. La documentación advierte que el rendimiento depende del almacenamiento y del hardware.

## Requisitos de hardware
- VRAM / memoria estimada para inferencia: no disponible en la información. No se indica footprint en RAM del GGUF Q8_0 (4,39 GB de pesos) ni el overhead del runtime.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Plataforma declarada: macOS sobre Apple Silicon; Sii Unfold v0.5.1 está distribuido para macOS Apple Silicon y se probó en M1 Pro.
- Runtimes: `llama.cpp` (revisión probada `shan18/llama.cpp@c7a20095`), con el parámetro "loop count" como ajuste en tiempo de ejecución. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Requisitos de disco: espacio para la base (4,39 GB), el GGUF restaurado (4,39 GB) y archivos temporales.
- Latencia y throughput: no disponibles; la documentación solo indica que la app necesita memoria suficiente para cargar el modelo completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Dory2.0-4B-CHiPS-Abliterated-Q8_0 | 4B | No disponible | GGUF Q8_0 en cápsula `.siic` (39,44 MB) | openmdw-1.1 | Hugging Face (0 descargas, 0 likes) |
| Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF | 4B | No disponible | GGUF completo (4,39 GB) | No disponible | Hugging Face |
| niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4B | No disponible | GGUF base Q8_0 (4,39 GB) | No disponible | Hugging Face |
| NVIDIA-Nemotron-Labs-Dory2.0-4B (modelo base) | 4B | No disponible | No disponible | No disponible | No disponible en la información |

Las tres primeras filas corresponden al mismo linaje, diferenciándose solo por la forma de distribución y la modificación de pesos; la cuarta es el modelo de referencia indicado por el nombre de los repositorios.

## Limitaciones y advertencias
- La información no documenta la arquitectura, el contexto, los idiomas, los datos de entrenamiento ni los benchmarks del modelo subyacente; cualquier uso en producción debe validarse de forma independiente.
- Riesgo de alucinación: no evaluado ni documentado en la model card.
- Al tratarse de una variante "abliterated", los pesos han sido modificados para eliminar ciertos comportamientos de rechazo; el efecto sobre seguridad, utilidad y sesgo no está medido en la información disponible.
- Licencia openmdw-1.1 etiquetada como "other" en Hugging Face; el uso comercial y las condiciones exactas deben revisarse en el archivo LICENSE enlazado, ya que no se detallan en la model card.
- La cápsula no es un modelo autónomo: requiere la base `Dory2.0-4B-Q8_0.gguf` exactamente en la revisión indicada. Una base distinta hará fallar la verificación.
- Requiere Sii Unfold, cliente macOS Apple Silicon, y un registro en superii.site. El instalador se distribuye mediante `curl | sh`; conviene revisarlo antes de ejecutarlo.
- Para una primera descarga de un único modelo, el GGUF independiente (4,39 GB) es más pequeño que descargar la base y la cápsula por separado (4,43 GB).
- No se documenta compatibilidad con GPUs NVIDIA, AMD ni con servidores Linux; el procedimiento descrito está orientado a macOS Apple Silicon.
- Los recuentos del repositorio en Hugging Face son 0 descargas y 0 likes, con 0,0 GB de tamaño reportado, lo que sugiere que la publicación acaba de crearse y no hay evidencia pública de uso.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/superiilab/Sii-Dory2.0-4B-CHiPS-Abliterated-Q8_0
- Descarga directa de la cápsula: https://huggingface.co/superiilab/Sii-Dory2.0-4B-CHiPS-Abliterated-Q8_0/resolve/main/Dory2.0-4B-CHiPS-Abliterated-Q8_0.siic?download=true
- LICENSE: https://huggingface.co/superiilab/Sii-Dory2.0-4B-CHiPS-Abliterated-Q8_0/blob/main/LICENSE
- Repo base (Kujirachan): https://huggingface.co/Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF
- Revisión base usada por la cápsula: https://huggingface.co/Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF/tree/3bbd93108bd40bc25564eabb6a4d31744f62aeae
- GGUF standalone: https://huggingface.co/Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF/resolve/3bbd93108bd40bc25564eabb6a4d31744f62aeae/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-Q8_0.gguf
- Base niruai (repositorio): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Base niruai (revisión exacta): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/6f16393cbbf5ad26a29b52dbc61e57852aaeac87
- Base niruai (descarga directa Q8_0): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/resolve/6f16393cbbf5ad26a29b52dbc61e57852aaeac87/Dory2.0-4B-Q8_0.gguf
- Sii Capsule Explorer: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q8_0
- Colección de las diez Dory Capsules: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Página del modelo en Super ii: https://superii.site/models/releases/sii/Dory2.0-4B-CHiPS-Abliterated-Q8_0
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro en Super ii: https://superii.site/sign-up
- Recibo original firmado: https://superii.site/torrents/Dory2.0-4B-Q8_0/Dory2.0-4B-CHiPS-Abliterated-Q8_0.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Datasets de recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catálogo de torrents: https://superii.site/torrent#Dory2.0-4B-CHiPS-Abliterated-Q8_0
- Descarga directa en Super ii: https://superii.site/receive?item=Dory2.0-4B-CHiPS-Abliterated-Q8_0
- Magnet: https://superii.site/receive?item=Dory2.0-4B-CHiPS-Abliterated-Q8_0&mode=magnet
- Revisión de llama.cpp probada: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
