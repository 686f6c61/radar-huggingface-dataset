# NorviTech/armiger-ultra

## Resumen

Armiger Ultra v4.0.0 (Foundry Gen-4) es un clasificador de texto especializado en metadatos de lanzamientos, desarrollado por NorviTech. No es un modelo generativo ni un LLM: es un sistema de clasificación de pipeline `text-classification` que procesa nombres de release, listas de ficheros y contadores opcionales de swarm para predecir categorías (tipo de medio, audio, anime, adulto, junk, trampas de malware). Sustituye el antiguo ensemble FP32 de ~310 MB por un runtime CPU-first en Rust con ONNX INT8 de 26,1 MB, un 12x más pequeño en disco y sin dependencias de PyTorch en tiempo de ejecución.

La arquitectura combina un featurizer Rust de una sola pasada, un codificador Potion-128M podado y cuantizado a INT8 (17,0 MB mapeado en memoria), representaciones léxicas dispersas INT8 de 131K/65K dimensiones, una cascada Core de dos niveles (Tier-0 resuelve el 78,8 % de los casos; el 21,2 % restante escala a Tier-1 y a un refinador GBDT de 106 dimensiones) y un clasificador binario de audio aislado. Todo el conjunto pesa 26,1 MB en 15 ficheros activos.

Es relevante porque demuestra una pauta de despliegue extrema para clasificación en producción: inferencia a 2,28 ms por fila en un vCPU AMD Zen 2 con 512 MiB de RAM, sin fugas de memoria y con defensa fail-closed frente a ejecutables disfrazados. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de clasificacion: featurizer Rust + encoder Potion-128M podado INT8 + lexical sparse INT8 + cascada Core de dos niveles (Tier-0/Tier-1) + refiner GBDT 106-D + clasificador binario de audio + modulos de seguridad/politica ONNX |
| Parametros totales | no disponible (el autor no publica el recuento; el encoder base es Potion-128M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion sobre nombre de release y lista de ficheros, no generacion) |
| Tipos de cuantizacion | INT8 (ONNX); se conservan artefactos legacy FP32 (`armiger_ultra.fp32.onnx`, 31,7 MB) por compatibilidad |
| Idiomas soportados | en y multilingual (segun tags de la model card; sin detalle de cobertura) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`, `.pidx`, `.npz`); sin `.pkl` ni runtime PyTorch |

## Arquitectura y entrenamiento

El sistema es una cascada de clasificadores, no un transformer generativo. La primera etapa es un featurizer Rust de una sola pasada que alimenta un encoder Potion-128M podado y cuantizado a INT8 (`potion_gen4_int8.pidx`, 17,0 MB) junto con representaciones léxicas dispersas INT8 (`slex_core_rc2.npz`, `slex_audio_px_rc2.npz`) de 131K y 65K dimensiones. La cascada Core tiene dos niveles: Tier-0 INT8 (1,4 MB) resuelve el 78,8 % de los lanzamientos directamente; el 21,2 % incierto escala a Tier-1 INT8 (1,7 MB) y a un `Meta-Refiner` GBDT de 106 dimensiones (2,7 MB). El audio se modela con un clasificador binario aislado (`armiger_audio_p_gen4.int8.onnx`) más un módulo ortogonal de metadatos de 64 dimensiones, con extensión y eliminación de directorios de subtítulos previas a la ventana.

La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset, pero sí documenta protocolos de evaluación estrictos: holdouts post-freeze con `N = 1.200` y `N = 1.820`, validación leave-one-provider-out (LOTO) con tres proveedores, y una auditoría ciega sobre 26.000 ítems no vistos. Incluye módulos de seguridad fail-closed (`safety_tier2_v6_local.onnx`, `policy2_rider_v3.onnx`) entrenados para detectar ejecutables disfrazados, con 6/6 fixtures de red-team marcados y 2/2 controles benignos respetados. No se documenta RLHF ni DPO por tratarse de clasificación supervisada.

## Capacidades

- Clasificación de metadatos de lanzamientos en 11 categorías (Cat-11), con precisión global del 94,82 % en el holdout `R35-live`.
- Clasificación limpia de 10 categorías (Cat-10) con 96,83 % en el mismo holdout.
- Predicción binaria de audio P(x) con 93,21 % de acierto y cero descartes por desconocido.
- Detección de anime con 95,96 % de precisión.
- Detección de contenido adulto con F1 de 96,96 % en el holdout de calibración.
- Detección de junk con 98,35 % en el holdout de calibración.
- Defensa de trampas de malware: 1.320 trampas de ejecutable disfrazado detectadas frente a 539 en v3.18.0, con 0 admisiones inseguras sobre 26.000 ítems.
- Invariancia a subtítulos: 0/1.000 y 0/200 volteos en pruebas offline y HTTP, con `max |dP| = 0,0000000000`.
- Clasificación multilingüe según tags de la model card (sin detalle de idiomas cubiertos).
- No soporta generación de texto, tool calling, agentes, visión ni audio como modalidad de entrada.

## Casos de uso

- Indexación de catálogos torrent: el modelo clasifica automáticamente cada release entrante en categorías de medio, audio y anime a 2,28 ms por fila, lo que permite procesar millones de entradas por hora en un solo vCPU sin GPU.
- Moderación de contenido adulto y junk en plataformas de compartición: el F1 de 96,96 % en adulto y el 98,35 % en junk permiten filtrar listados antes de publicación con umbrales de confianza ajustables.
- Defensa frente a ejecutables disfrazados en trackers públicos: los módulos Policy-2 y Safety v6 marcan trampas de malware a partir de metadatos y listas de ficheros, con 0 admisiones inseguras en la auditoría de 26.000 ítems.
- Enriquecimiento de metadatos en pipelines de búsqueda (Bitmagnet, Rats Search): el runtime Rust precompilado se integra como servicio HTTP o como backend embebido para etiquetar resultados en tiempo de consulta.
- Despliegue en contenedores de recursos mínimos: con 106,2 MiB de RAM estable y 1 vCPU, cabe en instancias de borde o sidecars junto a otros servicios sin competir por memoria.
- Clasificación de audio y subtítulos en bibliotecas multimedia: el clasificador binario aislado y la invariancia a extensiones de subtítulos permiten etiquetar pistas de audio sin inspeccionar el payload.
- Auditoría de catálogos heredados: la cascada de dos niveles resuelve el 78,8 % de casos en Tier-0, lo que abarata el reprocesamiento masivo de fondos históricos.
- Filtrado previo en sistemas de recomendación: las etiquetas de medio, anime y adulto alimentan ranking y políticas de exclusión con latencia de milisegundos.

## Benchmarks y rendimiento

| Benchmark | v4.0.0 | v3.18.0 | Delta |
|---|---|---|---|
| R35-live Cat-11 (N=1.200) | 94,82 % | 93,15 % | +1,67 pp (p=0,0045) |
| R35-live Clean Cat-10 (N=1.103) | 96,83 % | 96,29 % | +0,54 pp |
| R35-live Audio P(x) (N=280) | 93,21 % | 91,42 % | +1,79 pp |
| R35-live Anime (N=297) | 95,96 % | 96,30 % | paridad (p=1,00) |
| cal_c Cat-11 (N=1.820) | 94,29 % | 93,13 % | +1,16 pp (p=0,022) |
| cal_c Clean Cat-10 | 95,40 % | 95,12 % | +0,28 pp |
| cal_c Media Exact | 95,23 % | 93,86 % | +1,37 pp |
| cal_c Junk | 98,35 % | 91,15 % | +7,20 pp |
| cal_c Adult F1 | 96,96 % | 95,90 % | +1,06 pp |
| cal_c Anime | 97,29 % | 97,07 % | +0,22 pp |
| Shadow blind (26.000 items) | 230 victorias | 163 victorias | 58,5 % (p=0,00085) |

Rendimiento operativo: 2,28 ms/fila en B32 sobre AMD Zen 2 (1 vCPU, 512 MiB), 2,89x más rápido que v3.18.0 (6,60 ms/fila); 104,8 MiB de RAM anónima máxima (3,23x menos que 338,8 MiB); deriva de -0,49 MiB/hora activa. En telemetría de producción de 16 horas: 5,93 ms de latencia (2,78x más rápido que 16,51 ms) y 106,2 MiB de RAM estable. Paridad numérica ONNX Runtime 1.19.2: 512/512 cabeceras con `max |diff| = 3e-5`.

## Requisitos de hardware

- VRAM: no aplica; es un modelo CPU-first sin requisito de GPU.
- RAM: 106,2 MiB en régimen estable de contenedor; 104,8 MiB de máximo anónimo en la prueba de soak.
- CPU: validado en 1 vCPU AMD Zen 2; el runtime Rust está compilado para `linux/amd64` y `linux/arm64`.
- GPU recomendadas: no aplica; no se documenta soporte CUDA.
- Cabe en cualquier equipo consumer, incluidos dispositivos de borde y contenedores de 512 MiB.
- Despliegue: Docker Compose multiarquitectura (linux/amd64 y linux/arm64), paquete Python vía `pip install "armiger @ git+https://github.com/spencernorton/armiger.git@v4.0.0"`, servicio HTTP autónomo e integración con Bitmagnet y Rats Search.
- Latencia y throughput: 5,93 ms por intento en producción en vivo; 2,28 ms/fila en B32; 847.242 revisiones completadas en 16 horas sobre 1 vCPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (clasificación de metadatos de releases con runtime Rust + ONNX INT8). La model card solo compara con la generación anterior del propio modelo, v3.18.0. Las alternativas genéricas de clasificación de texto no son directamente comparables por diferencia de dominio, formato de pesos y objetivos de despliegue.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Armiger Ultra v4.0.0 | no disponible | no disponible | Apache-2.0 | ONNX + Rust | 26,1 MB, CPU-first, 2,28 ms/fila |
| Armiger v3.18.0 | ensemble FP32 ~310 MB | no disponible | Apache-2.0 | FP32 | 6,60 ms/fila, 338,8 MiB RAM |
| Alternativas genericas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no inspecciona payloads de medios ni certifica la seguridad de una descarga: las salidas de seguridad, adulto, junk y malware son estimaciones de metadatos o banderas de política.
- Solo procesa nombres de release, listas de ficheros y contadores opcionales de swarm; no analiza contenido binario ni texto libre.
- La cobertura de idiomas no está detallada: los tags indican `en` y `multilingual`, pero no se especifica qué idiomas ni con qué calidad.
- No se publica el recuento de parámetros totales ni el volumen de entrenamiento, lo que dificulta reproducir o auditar el ajuste.
- Los resultados de benchmarks proceden del propio autor; no hay evaluaciones independientes publicadas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en clasificación: la cascada resuelve el 78,8 % en Tier-0 y el resto escala, con umbrales de confianza que pueden producir errores en metadatos ambiguos.
- Los módulos de seguridad están diseñados fail-closed, pero solo se validaron con 6 fixtures de red-team y 2 controles benignos; la cobertura de ataques reales es limitada.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las dependencias del runtime Rust y del encoder Potion-128M antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/NorviTech/armiger-ultra
- Repositorio GitHub: https://github.com/spencernorton/armiger
- Modelos NorviTech: https://norvitech.com/ai-models/#armiger-ultra
- Gráfico de precisión y auditoría shadow: https://huggingface.co/NorviTech/armiger-ultra/resolve/main/assets/chart1_v400_vs_v318_accuracy_and_shadow.png
- Gráfico de progresión de producción: https://huggingface.co/NorviTech/armiger-ultra/resolve/main/assets/chart2_v400_live_production_progression.png
- Gráfico de telemetría soak Zen 2: https://huggingface.co/NorviTech/armiger-ultra/resolve/main/assets/chart3_v400_zen2_2h_soak_telemetry.png
- Gráfico de arquitectura y certificaciones: https://huggingface.co/NorviTech/armiger-ultra/resolve/main/assets/chart4_v400_architecture_and_safety_certs.png
