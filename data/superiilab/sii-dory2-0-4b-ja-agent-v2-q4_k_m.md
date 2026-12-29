# superiilab/Sii-Dory2.0-4B-JA-Agent-v2-Q4_K_M

## Resumen

Sii-Dory2.0-4B-JA-Agent-v2-Q4_K_M es una cápsula de distribución ("Sii Capsule") publicada por superiilab que permite reconstruir de forma verificada un GGUF Q4_K_M de 2,69 GB correspondiente al modelo Dory2.0 4B en su variante japonesa para agentes (JA Agent v2), derivado de NVIDIA Nemotron Labs Dory2.0 4B y cuantizado por niruai. No es un modelo entrenado desde cero: es un contenedor firmado con Ed25519 que, partiendo de una base Q4_K_M concreta de niruai y de un delta de 277,76 MB, restaura bit a bit el GGUF publicado por tak633b, comprobando el resultado con el SHA-256 del publisher original.

La relevancia práctica es de ingeniería de despliegue: con la base ya descargada, el coste de obtener esta variante baja un 89,69 % (277,76 MB frente a 2,69 GB), y las seis variantes Q4_K_M del catálogo comparten una única base de 2,69 GB, con un total de 3,81 GB frente a 16,16 GB si se descargasen por separado. La restauración se ejecuta con Sii Unfold v0.5.1 en macOS sobre Apple Silicon; el release registró 13,96 s para una restauración en un M1 Pro con la base disponible, sin contar el tiempo de descarga.

El modelo subyacente es un Dory2.0 4B (arquitectura Nemotron, parámetros activos no disponibles) orientado a uso agéntico en japonés. La información pública disponible cubre el empaquetado, las huellas criptográficas, el runtime y el linaje de cuantización, pero no incluye detalles de entrenamiento, benchmarks ni especificaciones internas del modelo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (linaje NVIDIA Nemotron Labs Dory2.0) |
| Parametros totales | 4B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (este release); el catálogo incluye también Q8_0 |
| Idiomas soportados | no disponible (la variante se etiqueta como JA Agent v2, orientación japonesa para agentes) |
| Licencia | openmdw-1.1 (declarada como "other" en metadatos, con Licencia en el repositorio) |
| Formato de pesos | GGUF (cápsula `.siic` firmada + restauración a `dory2.0-4b-ja-v2-Q4_K_M.gguf` de 2.693.928.320 bytes) |

Datos adicionales del empaquetado:

| Elemento | Valor |
|---|---|
| Tamaño de la cápsula | 277.764.945 bytes (277,76 MB) |
| SHA-256 de la cápsula | `040e0bf5dc19d67379039df750aa1eab0c5b77a4b23cb6493867fb793a37ea5f` |
| SHA-256 del GGUF restaurado | `eb1b3f8b6dcaf1c434280d177363a8c842caac39432bc113685d412b7842f90a` |
| Base requerida | `Dory2.0-4B-Q4_K_M.gguf` de niruai, 2.693.927.648 bytes, SHA-256 `33983d7eaee7fb9617af05f98b6cad81e636153d6cb4bd12c90c115f014ddd99` |
| Cliente | Sii Unfold v0.5.1 (macOS, Apple Silicon), SHA-256 `6be955b30c6e10c175275eff7c7aef1e76d7ceb0735a334ec41dce66357a803f` |
| Tamaño del repo | 0,3 GB |
| Fecha de creación / actualización | 2026-12-29T09:53:15Z / 2026-12-29T09:57:55Z |

## Arquitectura y entrenamiento

No hay información pública sobre la arquitectura interna del modelo subyacente más allá de su pertenencia a la familia NVIDIA Nemotron Labs Dory2.0 con 4B de parámetros. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni técnicas como decodificación especulativa o atención lineal. El único parámetro de ejecución mencionado es el "loop count", que se describe como un ajuste del runtime y no del modelo.

Lo que sí está documentado es la cadena de derivación: el GGUF de tak633b (`dory2.0-4b-ja-v2-Q4_K_M.gguf`, commit `7bb5bb35...`) se genera a partir de la cuantización Q4_K_M de niruai sobre el modelo Dory2.0 4B de NVIDIA Nemotron Labs. La cápsula de superiilab almacena únicamente el delta frente a esa base y aplica verificación criptográfica en dos puntos: firma del `.siic` con clave Ed25519 pública del proyecto y comprobación del SHA-256 del GGUF resultante contra el registrado por el publisher original, de modo que cualquier corrupción de descarga o base incorrecta aborta la restauración.

## Capacidades

- Generación de texto autoregresiva con un tamaño de 4B parámetros (capacidades concretas no documentadas).
- Orientación declarada a uso agéntico en japonés ("JA Agent v2"), presumiblemente con soporte de tool calling y razonamiento multi-paso, aunque no se detalla en la información disponible.
- Ejecución local en Apple Silicon mediante un fork de llama.cpp probado (`shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`).
- Ajuste de "loop count" como parámetro de runtime para controlar el número de iteraciones de agente.
- Capacidades multilingües, visión, audio y thinking mode: no disponibles en la documentación.

## Casos de uso

- Agentes locales en un Mac con Apple Silicon: el modelo se restaura en minutos con Sii Unfold y se ejecuta con el fork de llama.cpp en modo chat local, sin salida a la nube, lo que encaja en flujos de asistencia personal o automatización de escritorio.
- Flujos agénticos en japonés: la variante JA Agent v2 está pensada para interacciones de agente en japonés (tareas encadenadas, uso de herramientas y control de iteraciones mediante loop count), útil en prototipos de asistentes para mercado japonés.
- Distribución reproducible en equipos con ancho de banda limitado: al necesitar solo 277,76 MB adicionales sobre una base ya presente, resulta adecuado para equipos que despliegan varias variantes Q4_K_M del mismo tronco (las seis variantes suman 3,81 GB con la base compartida frente a 16,16 GB independientes).
- Verificación de cadena de suministro de modelos: el par cápsula + recibo firmado (`.siit`) con key Ed25519 permite auditar SHA-256 de base, cápsula y GGUF restaurado antes de cargar el modelo en producción, un patrón interesante para pipelines regulados que exijan integridad de artefactos.
- Evaluación rápida de modelos en portátiles: con un GGUF Q4_K_M de ~2,69 GB, es viable cargarlo en MacBooks con 8-16 GB de memoria unificada para comparar calidad de agente en japonés antes de invertir en modelos mayores.
- Espejo y replicación entre máquinas: el catálogo incluye descarga directa, magnet y archivo torrent, útil para replicar el GGUF en entornos aislados o sin acceso a Hugging Face combinando la base de niruai y la cápsula de superiilab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento publicado es operativo, no de calidad del modelo: 13,96 segundos para una restauración completa en un M1 Pro con la base ya disponible, excluyendo el tiempo de descarga. La latencia y el throughput de inferencia no están documentados.

## Requisitos de hardware

- VRAM o memoria unificada estimada: ~2,7 GB para los pesos Q4_K_M más overhead de contexto y KV cache; no hay cifra oficial, solo la advertencia de que la aplicación "necesita memoria suficiente para ejecutar el modelo completo".
- GPU recomendadas: no disponibles. El release está probado y documentado para Apple Silicon (M1 Pro verificada), con cliente Sii Unfold v0.5.1 solo para macOS.
- GPU consumer: previsiblemente cabe en GPUs consumer con 4 GB o más de VRAM y en Macs con 8-16 GB de memoria unificada; no consta certificación oficial.
- Opciones de despliegue: Sii Unfold (restauración) + fork de llama.cpp `shan18/llama.cpp` en el commit `c7a2009584dce855eb7dece379010e89f1ceb521`; vLLM, TGI y Ollama no están mencionados ni verificados.
- Almacenamiento: reservar espacio para la base (2,69 GB), el GGUF restaurado (2,69 GB) y ficheros temporales; la cápsula ocupa 277,76 MB.
- Conectividad: la descarga desde Super ii requiere cuenta gratuita; el uso de BitTorrent comparte la IP con los pares y consume ancho de banda de subida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Empaquetado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Dory2.0-4B-JA-Agent-v2-Q4_K_M | 4B | no disponible | Cápsula `.siic` de 277,76 MB + base Q4_K_M | openmdw-1.1 | Hugging Face + espejos Super ii / torrent |
| tak633b/dory2.0-4b-ja-agent-gguf (standalone) | 4B | no disponible | GGUF Q4_K_M de 2,69 GB | heredada del modelo base | Hugging Face |
| niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4B | no disponible | GGUF Q4_K_M de 2,69 GB | heredada de NVIDIA Nemotron Labs | Hugging Face |

Comparativa de rendimiento: no disponible para los tres, dado que no hay benchmarks publicados en la información consultada. La diferencia entre ellos es exclusivamente el mecanismo de distribución e integridad: la cápsula reduce el download un 89,69 % si la base ya está presente, a cambio de requerir Sii Unfold en macOS Apple Silicon; para una primera descarga de una sola variante, el GGUF standalone de 2,69 GB es ligeramente menor.

## Limitaciones y advertencias

- La cápsula no contiene el modelo completo: sin la base exacta `Dory2.0-4B-Q4_K_M.gguf` de niruai (commit `6f16393c...`) la restauración falla o no produce el GGUF esperado; la base se descarga aparte y también se verifica por SHA-256.
- Restauración documentada solo para macOS Apple Silicon con Sii Unfold v0.5.1; no hay procedimiento oficial para Linux ni Windows.
- El cliente de descarga se instala mediante un script remoto (`install-unfold.sh`) y requiere cuenta gratuita en Super ii; auditar el instalador antes de ejecutarlo.
- El uso de BitTorrent expone la IP a terceros y puede consumir ancho de banda de subida.
- Licencia declarada como "other" en los metadatos con `openmdw-1.1` como licencia efectiva: revisar el fichero LICENSE del repositorio y la licencia del modelo base antes de cualquier uso comercial, ya que no hay texto de licencia resumido en la información disponible.
- El fork de llama.cpp especificado (`shan18/llama.cpp`) es un requisito de compatibilidad Dory2; usar una build estándar de llama.cpp puede no cargar el GGUF correctamente.
- Idiomas, sesgos, riesgo de alucinación y límites de contexto no están documentados; al tratarse de un modelo de 4B, cabe asumir menor fiabilidad en tareas complejas, pero no hay datos que lo confirmen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día: disponibilidad y soporte comunitario todavía sin verificar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superiilab/Sii-Dory2.0-4B-JA-Agent-v2-Q4_K_M
- Descarga directa de la cápsula: https://huggingface.co/superiilab/Sii-Dory2.0-4B-JA-Agent-v2-Q4_K_M/resolve/main/Dory2.0-4B-JA-Agent-v2-Q4_K_M.siic?download=true
- Licencia: https://huggingface.co/superiilab/Sii-Dory2.0-4B-JA-Agent-v2-Q4_K_M/blob/main/LICENSE
- Página del release y chat local: https://superii.site/models/releases/sii/Dory2.0-4B-JA-Agent-v2-Q4_K_M
- Comprobación de base (Space): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q4_K_M
- Colección de las diez cápsulas Dory: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Modelo base (niruai): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/6f16393cbbf5ad26a29b52dbc61e57852aaeac87
- GGUF original (tak633b): https://huggingface.co/tak633b/dory2.0-4b-ja-agent-gguf/tree/7bb5bb35bd7434cabccdf76fcd9e43db620569fe
- GGUF standalone: https://huggingface.co/tak633b/dory2.0-4b-ja-agent-gguf/resolve/7bb5bb35bd7434cabccdf76fcd9e43db620569fe/dory2.0-4b-ja-v2-Q4_K_M.gguf
- Runtime llama.cpp probado: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Recibo firmado: https://superii.site/torrents/Dory2.0-4B-Q4_K_M/Dory2.0-4B-JA-Agent-v2-Q4_K_M.siit
- Clave pública Ed25519: https://superii.site/keys/superii_ed25519.pk
- Recibos verificados (dataset): https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catálogo torrent: https://superii.site/torrent#Dory2.0-4B-JA-Agent-v2-Q4_K_M
- Descarga directa espejo: https://superii.site/receive?item=Dory2.0-4B-JA-Agent-v2-Q4_K_M
- Magnet: https://superii.site/receive?item=Dory2.0-4B-JA-Agent-v2-Q4_K_M&mode=magnet
- Archivo torrent: https://superii.site/receive?item=Dory2.0-4B-JA-Agent-v2-Q4_K_M&mode=torrent
- Referencia original NVIDIA Nemotron Labs Dory2.0 4B: https://huggingface.co/NVIDIA-Nemotron-Labs (enlace parcial en la model card; URL completa no disponible)
