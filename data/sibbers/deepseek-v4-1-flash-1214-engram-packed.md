# Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed

## Resumen

`Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed` es un paquete de tablas Engram pre-empaquetadas para el modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario Sibbers con licencia MIT. No se trata de un modelo completo: es un activo complementario de unos 188,83 GiB que contiene únicamente las dos tablas Engram (capas 1 y 14) del release 1214 de DeepSeek-V4.1-Flash, en el formato de filas troceadas que el loader de `ashhart/TensorFold` lee directamente. Los pesos principales del modelo no están incluidos.

El propósito es operativo: los usuarios de TensorFold que sirven el modelo con la cuantización EXL3 2.9 bpw de Mia AiLab pueden evitar empaquetar localmente los dos shards de origen (unos 94 GiB cada uno). El paquete es una reempaquetado byte a byte de las filas FP8 originales, sin recuantización, de modo que las filas mantienen el embedding `F8_E4M3` de 256 bytes más su escala `F8_E8M0` de 8 bytes (264 B por fila).

Es relevante ahora porque el autor documenta una ruta de despliegue verificada sobre Apple Silicon (Apple M5 Ultra de 256 GB) con contexto de hasta 1M tokens, lo que convierte a este paquete en la vía práctica para ejecutar DeepSeek-V4.1-Flash en memoria unificada sin pasar por el proceso de empaquetado. La página del repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas Engram de embedding (filas `F8_E4M3` de 256 B + escala `F8_E8M0` de 8 B) empaquetadas en formato row-shard para TensorFold; el modelo base DeepSeek-V4.1-Flash usa MLA/CSA2 KV state segun la documentacion del autor |
| Parametros totales | no disponible (el paquete no contiene los pesos del modelo; solo las tablas Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable al paquete; el modelo base soporta hasta 1M tokens segun las mediciones del autor (`--context 1048576`) |
| Tipos de cuantizacion | Las tablas son FP8 originales (`F8_E4M3` con escala `F8_E8M0`), sin recuantizar; el modelo base se sirve con cuantizacion EXL3 2.9 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.bin` propietario de TensorFold (`engram-l1-r0of1.bin`, `engram-l14-r0of1.bin`, `engram-token-map.bin`, manifest y JSON asociados) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado por Sibbers: es un artefacto de empaquetado generado con la herramienta `tf-dsv41-engram-pack pack` a partir de los shards `model-00047-of-00048.safetensors` (capa 1) y `model-00048-of-00048.safetensors` (capa 14) del release `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Cada fila conserva el embedding `F8_E4M3` de 256 bytes y la escala `F8_E8M0` de 8 bytes del release original, con 264 bytes por fila. La capa 1 contiene 384.006.168 filas y la capa 14 contiene 384.016.682 filas.

El empaquetado es byte a byte (byte-preserving), sin recuantizacion. El autor documenta la verificacion con `tf-dsv41-engram-pack verify`: 200.004 filas releidas a traves del lector del servidor (100.000 aleatorias mas primera y ultima por capa) con 0 discrepancias. El manifest incluye 50 filas de muestra por capa para la comprobacion de arranque del servidor, y `engram-token-map.bin.json` registra los hashes del tokenizer y la configuracion, ademas del commit de `inference/engram.py` con el que se construyo el mapa de tokens. El repo no documenta datos de entrenamiento, RLHF ni DPO, ya que no es un modelo entrenado sino un asset derivado.

## Capacidades

- Las capacidades de generacion, razonamiento, codigo o matemáticas corresponden al modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, no a este paquete, que no contiene pesos de red.
- El paquete proporciona exclusivamente las tablas Engram de las capas 1 y 14 en formato `row-shard` legible por el loader de TensorFold (`engram-l1-r0of1.bin` y `engram-l14-r0of1.bin`).
- Incluye el mapa de tokens `engram-token-map.bin` y su JSON de metadatos, necesarios para el arranque y la comprobacion de integridad.
- Soporte de tool calling / function calling: no disponible en este paquete; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en este paquete; depende del modelo base.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash en Apple M5 Ultra de 256 GB: el paquete permite pasar directamente a la ejecucion con EXL3 2.9 bpw y Engram en streaming desde NVMe sin empaquetar localmente los dos shards de origen de unos 94 GiB cada uno.
- Arranque verificado en produccion: `engram-manifest.json` incluye 50 filas de muestra por capa, lo que permite validar la integridad de las tablas en el boot del servidor con `tensorfold-dsv41`.
- Reproducibilidad de despliegues: los hashes SHA-256 documentados para cada fichero (por ejemplo `240d0bb1cc3d16c25ecd3c3994cb1576fea481a2356318ef4004f8cecfafb8f1` para `engram-l1-r0of1.bin`) permiten fijar el artefacto exacto en un manifiesto de despliegue.
- Servicios con contexto muy largo: el autor documenta que con MLA/CSA2 KV state el modelo base cabe en 256 GB de memoria unificada con `--context 1048576` y `--parallel 4`, por lo que el paquete habilita servidores de largo contexto sobre hardware de sobremesa.
- Investigacion y benchmarking sobre TensorFold: el paquete evita reconstruir el formato row-shard para reproducir las mediciones del autor (paridad especulativa 7/7, celdas NLL teacher-forced).
- Evaluacion de cuantizacion comparativa: permite mantener constantes las tablas FP8 originales al comparar variantes de cuantizacion EXL3 del modelo base, ya que no se recuantizan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la informacion disponible. El autor documenta resultados de verificacion de integridad del paquete (200.004 filas comprobadas, 0 diferencias) y una paridad especulativa `7/7` (`drafted == plain`) en todos los workloads sobre el modelo base servido con EXL3 2.9 bpw en un Apple M5 Ultra de 256 GB, medido el 2026-12-26 con binario SHA-256 `0db220cae4e65bfc`, contexto `--context 327680 --prompt-cache-gib 0` y cold `cached_tokens = 0`. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 202.758.561.491 bytes (188,83 GiB) en disco; el modelo base se sirve con EXL3 2.9 bpw y aproximadamente 190+ GiB de pesos en memoria unificada.
- GPU recomendadas: la ruta documentada por el autor es Apple M5 Ultra de 256 GB con macOS 26+ (Metal 4); no se documentan configuraciones para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el autor solo valida Apple Silicon.
- Almacenamiento: el autor recomienda SSD NVMe local rapido para el directorio Engram (`<engram_dir>`), evitando montajes de red o discos USB externos.
- Opciones de despliegue: `tensorfold-dsv41` (build `dsv41-metal-serve` con Zig 0.17.0+ y la PR `#11889` fusionada localmente antes de su merge); el loader lee `engram-l{1,14}-r0of1.bin` y `engram-manifest.json` con `TF_DSV41_ENGRAM_DIR`. `engram-token-map.bin` debe estar junto a los shards del checkpoint o bajo `TF_DSV41_ASSETS`.
- Memoria cableada: comprobar `sysctl iogpu.wired_limit_mb` y elevarlo si el arranque lo solicita, dejando margen para macOS.
- Latencia y throughput estimados: no disponible en la informacion proporcionada, salvo la referencia a contexto `--context 327680` y `--parallel 1` en las mediciones citadas.

## Comparativa con modelos similares

No disponible. No se han documentado en la informacion proporcionada paquetes Engram alternativos ni modelos comparables en la misma categoria de activos de empaquetado.

| Aspecto | `Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed` | Alternativas documentadas |
|---|---|---|
| Contenido | Tablas Engram capas 1 y 14 (188,83 GiB) | no disponible |
| Formato | row-shard TensorFold (`F8_E4M3` + `F8_E8M0`) | no disponible |
| Licencia | MIT | no disponible |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` | no disponible |

## Limitaciones y advertencias

- Este repositorio no contiene los pesos del modelo: es un activo complementario para `deepseek-ai/DeepSeek-V4.1-Flash-1214` y no puede usarse por si solo para inferencia.
- Las tablas Engram dependen del release: el autor indica que son especificas del release 1214 y no sustituyen a las tablas de otro release o formato.
- Requiere el formato row-shard de TensorFold; no es directamente compatible con `llama.cpp`, vLLM ni Ollama.
- Requiere SSD NVMe local rapido; el autor desaconseja montajes de red y discos USB externos.
- La ruta de ejecucion requiere Zig 0.17.0+ y, en el momento de la documentacion, fusionar localmente la PR `#11889` (`6ad5f9eb61f7`) sobre `main`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que reduce las garantias de uso comunitario y soporte.
- La licencia MIT aplicada por Sibbers cubre este empaquetado, pero la disponibilidad y condiciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` deben verificarse por separado.
- Riesgo de alucinacion y sesgos conocidos: no disponibles, ya que dependen del modelo base y no se documentan en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Sibbers/DeepSeek-V4.1-Flash-1214-engram-packed
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion EXL3 citada: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
