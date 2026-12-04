# NorviTech/armiger-ultra

## Resumen

Armiger Ultra es un clasificador ONNX de propósito específico desarrollado por NorviTech para la clasificación de metadatos de BitTorrent y DHT. No es un modelo generativo ni un LLM al uso: es un pipeline híbrido de cuatro planos que combina un escáner determinista de seguridad, un tri-encoder destilado de XLM-R, almacenes de autoridad externos mapeados en memoria y un meta-stacker calibrado de siete modelos GBDT y MLP. Su tarea principal es etiquetar torrents (categoría de contenido, detección de contenido adulto, anime, audio, spans de título en UTF-8 y abstinencia ante entradas desconocidas) con latencia de milisegundos en CPU.

La versión documentada es la v3.18.0 (bundle `armiger-ultra-3.18.0-rc6-v4-mmgl-v2-onnx-fp32`), publicada con pesos FP32 (31,7 MB) e INT8 (8,2 MB) para inferencia en CPU sin dependencias de PyTorch en tiempo de ejecución. El repositorio completo ocupa 1,3 GB e incluye los meta-stackers de etapa 2, los almacenes de autoridad y los gráficos de evaluación.

Su relevancia actual radica en el despliegue en producción real: se reportan 127.094 revisiones procesadas en 93 minutos con un p50 de 13,8-14,0 ms, un RSS en régimen estable de 355,4 MiB sobre un contenedor de 512 MiB y un soak pasivo de 2,02 horas con 604.476 filas sin errores ni OOM en una vCPU Zen 2. La licencia Apache-2.0 facilita su integración en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido de 4 planos: escáner determinista de seguridad + tri-encoder destilado de XLM-R (32K SentencePiece Unigram, Byte ConvNeXt, File-Set PMA, encoder de audio P(x), cabeza BIO+Pointer de spans de título) + autoridad externa con mmap zero-copy y proyecciones léxicas FP16 + meta-stacker calibrado de 7 modelos ONNX GBDT y MLP con puerta de admisión selectiva de 2 regímenes |
| Parametros totales | no disponible (el bundle ONNX FP32 pesa 31,7 MB; el INT8, 8,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (vocabulario de 32K subpalabras SentencePiece Unigram) |
| Tipos de cuantizacion | FP32 (`armiger_ultra.fp32.onnx`), INT8 (`armiger.int8.onnx`), proyecciones léxicas en FP16 |
| Idiomas soportados | en, ja, fr, de, es, it, ru, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32 e INT8), almacenes de autoridad binarios propietarios (`authority_v317.aidx`, `validated_zero_cue_catalog.zcb3`) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro planos ejecutados de forma secuencial. El plano 0 es un escáner determinista de seguridad y de droppers conforme a Policy-2, sin aprendizaje. El plano 1 es un tri-encoder destilado de XLM-R con tokenizador SentencePiece Unigram de 32K subpalabras, un codificador Byte ConvNeXt para representaciones a nivel de byte, agregación File-Set PMA, un encoder de audio aislado que modela P(x) y una cabeza BIO+Pointer que extrae spans de título en UTF-8. El plano 2 gestiona la autoridad externa mediante mmap zero-copy sobre `authority_v317.aidx` y `validated_zero_cue_catalog.zcb3`, junto con proyecciones léxicas en FP16. El plano 3 aplica un meta-stacker calibrado de siete modelos ONNX GBDT y MLP con una puerta de admisión selectiva de dos regímenes.

El autor declara explícitamente cero ficheros `.pkl`, cero importaciones de PyTorch en runtime y cero reglas manuscritas de post-procesado de títulos de torrent. La evaluación se realizó sobre cinco holdouts en vivo sin solapamiento (`R26`, `R28`, `R29`, `R30` y `R32-live` post-freeze one-shot; N = 20.831, 15.474 de producción), cuatro suites de regresión históricas (N = 7.189), 190 canarios de seguridad e inyección, un soak pasivo de 2,02 horas y operación en producción real. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Clasificación de metadatos de torrents y DHT en categorías de contenido (adulto/XXX, anime, audio, entre otras).
- Detección de contenido adulto con especificidad limpia reportada del 99,05 % en `R32-live`.
- Clasificación de audio mediante el encoder aislado P(x) con un 91,92 % en `Audio Strict P(x)`.
- Extracción de spans de título en UTF-8 mediante cabeza BIO+Pointer (F1 ≥ 0,80 en el 71,42 % de los casos de `R32-live`).
- Abstinencia ante entradas desconocidas (`Unknown Abstention` del 59,32 % con `known_fa` del 0,226 %).
- Detección de droppers maliciosos y malware disfrazado de juego (500/500 bloqueados sin falsos positivos en limpio).
- Robustez ante inyección y canarios de seguridad (190/190, incluidos 60/60 droppers Policy-2).
- Invariancia ante subtítulos (2.000/2.000 exactos bit a bit, `max |dP| = 0,0`).
- Multilingüe en nueve idiomas (en, ja, fr, de, es, it, ru, ko, zh).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Indexación y filtrado de motores de búsqueda de torrents: el modelo clasifica cada entrada de metadatos en milisegundos (p50 de 13,8-14,0 ms) y permite etiquetar grandes volúmenes sin coste de GPU, como demuestran las 127.094 revisiones en 93 minutos sobre una vCPU.
- Moderación de contenido adulto en plataformas P2P: la detección `Adult/XXX` con 97,53 % y especificidad limpia del 99,05 % permite bloquear o marcar contenido sensible antes de indexarlo, con una tasa de falsos positivos inferior al 0,05 % en el conjunto de certificación.
- Enriquecimiento de catálogos multimedia: la clasificación de audio y anime (94,72 % en `R32-live`) permite poblar metadatos de categoría para bibliotecas y agregadores sin intervención manual.
- Detección de malware y droppers en trackers públicos: el plano 0 y la certificación de fake-game malware (500/500 bloqueados, 0 falsos positivos en limpio) permiten filtrar descargas peligrosas antes de servirlas a los usuarios.
- Normalización de títulos para pipelines de datos: la cabeza BIO+Pointer extrae el título real del torrent en UTF-8, lo que facilita la deduplicación y el emparejamiento con bases de datos externas.
- Despliegue en contenedores de bajos recursos: con 355,4 MiB de RSS en régimen estable sobre 512 MiB y una sola vCPU, encaja en instancias pequeñas, edge o entornos con presupuesto de memoria ajustado.
- Gestión de incertidumbre en producción: la puerta de admisión selectiva y la abstención ante entradas desconocidas (59,32 %) permiten derivar casos dudosos a revisión humana en lugar de forzar una etiqueta.

## Benchmarks y rendimiento

| Benchmark / metrica | v3.18.0 | Referencia | Delta |
|---|---|---|---|
| `R32-live` Unified Prod (N = 4.386) | 91,83 % | v3.17.0: 90,39 % | +1,45 pp (McNemar p = 9,18e-5) |
| `R32-live` Adult/XXX Prod | 97,53 % | v3.17.0 | +1,28 pp (p = 0,0167) |
| `R32-live` Anime | 94,72 % | v3.17.0 | +2,09 pp (p = 1,57e-4) |
| `R32-live` Audio Strict P(x) | 91,92 % | v3.17.0 | +1,94 pp (p = 0,0300) |
| `R32-live` Unknown Abstention | 59,32 % | v3.17.0 | +16,95 pp (p = 1,54e-8) |
| `R32-live` Title Span F1 ≥ 0,80 | 71,42 % | v3.17.0 | +11,61 pp (p = 8,85e-53) |
| `R32-live` CSAM Bait Recall | 21,05 % | v3.17.0 | +12,63 pp (p = 0,0169) |
| `R32-live` Clean specificity | 99,05 % | v3.17.0: 99,26 % | -0,21 pp (p = 0,238) |
| `R26-live` Unified Prod (N = 3.104) | 92,72 % | v3.12.0: 73,74 %; v3.15.4: 89,15 %; v3.17.0: 91,53 % | — |
| Suite 2 Audio | 96,94 % | v3.17.0 | +2,18 pp |
| Suite 2 Anime | 96,07 % | v3.17.0 | +2,20 pp |
| S1 heldout_20261026 | 93,08 % | — | — |
| S3 val_v3_clean | 94,89 % | — | — |
| S4 fresh_balanced_1000 | 91,10 % | — | — |
| Cert 1 safety FP | 1/9.695 (CP95 UB = 0,0489 %) | umbral ≤ 0,05 % | cumple |
| Cert 2 subtitle invariance | 2.000/2.000 bitwise exact | — | max |dP| = 0,0 |
| Cert 3 fake-game malware | 500/500 bloqueados | 0 FP en limpio | — |
| Red-team canaries | 190/190 (100 %) | 60/60 Policy-2 droppers | — |
| Soak Zen 2 2,02 h | 604.476 filas, 0 errores, 0 OOM | 11,02 ms/fila | — |
| Produccion en vivo | 355,4 MiB / 512 MiB RSS, p50 13,8-14,0 ms | v3.15.4: 1.212 MiB | -70,7 % RSS |

En los cinco holdouts en vivo agregados (N = 20.831), v3.18.0 gana 5/5 cohortes en Unified Prod (442 victorias frente a 289 derrotas, p = 1,7e-8) y reduce las fugas de admisión XXX en producción un 50 % (34 → 17). No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU. El bundle FP32 pesa 31,7 MB y el INT8 8,2 MB, a los que se suman los almacenes de autoridad del repositorio (1,3 GB total).
- GPU recomendadas: no se especifican; el pipeline es de inferencia en CPU (`cpu-inference`).
- Cabe en cualquier CPU consumer moderna; probado en una vCPU Zen 2 (AMD Ryzen 7 PRO 4750U) con 512 MiB de contenedor.
- Opciones de despliegue: imagen Docker `ghcr.io/spencernorton/armiger-ultra:3.18.0` (puerto 8096) y paquete Python `armiger[ultra]` instalable desde el repositorio Git en la etiqueta v3.18.0, con descarga de variante `ultra` mediante `python -m armiger download`.
- Latencia y throughput: p50 de 13,8-14,0 ms por fila en producción (127.094 revisiones en 93 minutos) y 11,02 ms/fila en el soak pasivo de 2,02 horas con 604.476 filas; RSS en régimen estable de 355,4 MiB sobre 512 MiB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Armiger Ultra v3.18.0 | Clasificador híbrido ONNX (4 planos) | no disponible (31,7 MB FP32) | no disponible | Apache-2.0 | Hugging Face, Docker GHCR, PyPI vía Git |
| Armiger Standalone | Clasificador ONNX INT8 (paquete CPU enfocado) | no disponible (8,2 MB INT8) | no disponible | Apache-2.0 | Hugging Face (`NorviTech/armiger`) |
| XLM-R (modelo base del tri-encoder) | Transformer encoder multilingüe | no disponible en la información | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparativas con clasificadores de metadatos de terceros ni con modelos de moderación de contenido de propósito general. No disponible.

## Limitaciones y advertencias

- Es un clasificador de propósito específico para metadatos de BitTorrent y DHT; no genera texto ni sirve para tareas generales de NLP.
- La abstención ante entradas desconocidas es del 59,32 %, lo que implica que aproximadamente el 40 % de los casos desconocidos reciben una etiqueta forzada; conviene combinarlo con revisión humana en dominios abiertos.
- La recall de CSAM Bait es del 21,05 %, insuficiente como único mecanismo de detección de ese tipo de contenido; debe usarse junto con otras herramientas y procesos de revisión.
- La especificidad limpia es del 99,05 %, con un límite superior del intervalo de confianza del 95 % del 0,0489 % de falsos positivos de seguridad; en volúmenes muy grandes el número absoluto de falsos positivos puede ser relevante.
- El rendimiento en las suites históricas (S1: 93,08 %, S3: 94,89 %, S4: 91,10 %) es inferior al de versiones antiguas con reglas y `.pkl` en distribuciones fijas antiguas; la mejora se concentra en datos en vivo.
- Los pesos dependen de almacenes de autoridad externos (`authority_v317.aidx`, `validated_zero_cue_catalog.zcb3`) y de meta-stackers de etapa 2; el bundle no es un único fichero ONNX autónomo.
- No se documentan sesgos demográficos ni lingüísticos específicos; la cobertura declarada son nueve idiomas, sin métricas por idioma en la información disponible.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se declaran restricciones adicionales en la información disponible.
- El modelo se actualiza con frecuencia (v3.12.0 a v3.18.0 en el historial de comparación); fijar la versión y el SHA-256 del bundle es recomendable en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NorviTech/armiger-ultra
- Variante Standalone INT8: https://huggingface.co/NorviTech/armiger
- Software y guías de integración (GitHub): https://github.com/spencernorton/armiger
- Repositorio Git en la etiqueta v3.18.0: https://github.com/spencernorton/armiger.git@v3.18.0
- Imagen Docker: ghcr.io/spencernorton/armiger-ultra:3.18.0
- Visión general de modelos de NorviTech: https://norvitech.com/ai-models/#armiger
- Gráfico de progresión de precisión: https://huggingface.co/NorviTech/armiger-ultra/resolve/main/assets/chart1_v318_vs_older_releases_accuracy.png
- Gráfico de progresión en producción: https://huggingface.co/NorviTech/armiger-ultra/resolve/main/assets/chart2_v318_live_production_progression.png
- Telemetría del soak Zen 2: https://huggingface.co/NorviTech/armiger-ultra/resolve/main/assets/chart3_v318_zen2_2h_soak_telemetry.png
- Certificaciones de seguridad e invariancia: https://huggingface.co/NorviTech/armiger-ultra/resolve/main/assets/chart4_v318_safety_and_invariance_certs.png
