# unigilby/DeepSeek-V4.1-Flash-SiOQ-2.9bpw-nax

## Resumen

DeepSeek-V4.1-Flash-SiOQ-2.9bpw-nax es un paquete de pesos cuantizados del modelo DeepSeek-V4.1-Flash, publicado por el usuario unigilby. No se trata de un modelo entrenado desde cero, sino de una recompresión del modelo base de DeepSeek orientada a su ejecución en Macs con Apple Silicon y 256 GiB de memoria unificada. Emplea un esquema de cuantización heterogéneo denominado SiOQ que asigna distintas precisiones a los expertos de la arquitectura MoE en función de su frecuencia de activación.

La innovación principal reside en el uso de un histograma de activación del router (matriz `[40][384]`, 1,34 millones de tokens, coeficiente de Gini 0,7518) para clasificar los expertos en tres niveles: el 15 % más activo se mantiene en MXFP4 sin pérdida (4,25 bpw), el 25 % siguiente se comprime a 3,00 bpw con trellis FWHT-128 y el 60 % restante, los expertos fríos, a 2,50 bpw. El resultado es un almacenamiento de 2,86 bpw con una precisión efectiva de 3,54-3,83 bpw en los expertos activos.

El paquete está pensado para el motor de inferencia TensorFold (rama `sioq`) y el contenedor `.sioq`, con un footprint de GPU cableada de 210,1 GiB. La relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo de gama alta (Apple M5 Ultra) con decodificación especulativa integrada, aunque su ecosistema de software es muy específico y no está soportado por las herramientas estándar de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con router de 40x384; formato de pesos SiOQ |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuracion de referencia (`--context 65536`) |
| Tipos de cuantizacion | MXFP4 sin perdida (4,25 bpw), trellis FWHT-128 a 3,00 bpw y 2,50 bpw; almacenamiento agregado 2,86 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.sioq` (contenedor propio, ABI `SIOQ0001`, `layout_abi = 1 / nax`, mmap zero-copy de 16 KiB, CRC32C por shard); safetensors como tag del repo |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, una arquitectura MoE de DeepSeek. Este repositorio no entrena ni ajusta el modelo: redistribuye los pesos del modelo base en un formato cuantizado. La cuantización SiOQ opera a nivel de banco de expertos, con descriptores de 32 bytes por experto que seleccionan el nivel de precisión según la estadística de activación del router. Los expertos más calientes conservan precisión MXFP4, mientras que la cola fría se comprime con un esquema trellis FWHT-128.

El paquete excluye las tablas Engram del repositorio para no duplicar aproximadamente 190 GiB de shards upstream sin modificar; estas se cargan bajo demanda desde los ficheros oficiales de DeepSeek-V4.1-Flash mediante el parámetro `--engram-dir`. El motor de referencia es TensorFold (rama `sioq`), escrito en Zig, con decodificación especulativa DSpark integrada y soporte de Metal 4.1 NAX en Apple M5 Ultra y Metal 3.2 SIMD en M1-M4.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash (no se detallan capacidades específicas en la información disponible).
- Decodificación especulativa integrada (DSpark) en el motor TensorFold.
- Ejecución con paralelismo de 8 peticiones (`--parallel 8`) y contexto de 65.536 tokens.
- Carga de tablas Engram bajo demanda desde NVMe.
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el paquete cabe en 210,1 GiB de memoria unificada en un Mac con 256 GiB, lo que permite ejecutar un MoE grande en hardware de escritorio sin GPU dedicada.
- Servicio de chat multi-turno con contexto largo: la configuración de referencia usa 65.536 tokens de contexto y 8 peticiones en paralelo, adecuada para asistentes con historial extenso.
- Evaluación de técnicas de cuantización: el repositorio incluye comparativas KL frente a formatos uniformes de 3,0 bpw, útil para investigadores que estudien cuantización mixta en MoE.
- Prototipado de pipelines con decodificación especulativa: el motor DSpark permite medir el impacto del draft especulativo en throughput de decodificación concurrente.
- Despliegue en entornos con restricciones de memoria: el esquema de niveles permite mantener precisión en expertos calientes y comprimir la cola, reduciendo el footprint frente a cuantizaciones uniformes.
- Investigación sobre enrutamiento MoE: el histograma de activación del router y los descriptores por experto facilitan el análisis de la distribución de carga entre expertos.

## Benchmarks y rendimiento

Datos medidos en Apple M5 Ultra con el mismo motor de servicio, 44 prompts de evaluación, divergencia KL sobre el vocabulario completo de 129.280 tokens y decodificación especulativa DSpark (`--parallel 8 --context 65536`):

| Checkpoint / formato | RAM GPU cableada | KL vs release (media / mediana) | KL vs SiOQ-L0 (media / mediana) | HC70 flips | GM 20 celdas sparkDash (c=1 / c=4 / c=16) | Prefill 4K / 8K / 16K (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| SiOQ-2.9bpw-nax (este repo) | 210,1 GiB | 0,0124 / 0,0010 | 0,0217 / 0,0012 | 0/42 | 103,05 (62,5 / 106,9 / 146,3) | 1.584 / 1.798 / 1.919 |
| FITQ-t3 (uniforme 3,0 bpw) | 206,8 GiB | 0,0387 / 0,0038 | 0,0257 / 0,0044 | 0/42 | 76,57 (47,0 / 75,0 / 126,2) | 1.900 / 2.260 / 2.480 |
| TFQ5-3b (uniforme 3,0 bpw) | 212,1 GiB | 0,0372 / 0,0048 | 0,0360 / 0,0061 | 1/42 | 68,65 (55,1 / 82,8 / 54,2) | 788 / 944 / 1.042 |

El autor reporta además una divergencia KL tres veces menor y un throughput de decodificación concurrente entre un 35 % y un 50 % superior frente a formatos uniformes de 3,0 bpw con el mismo footprint. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 256 GiB recomendados (footprint cableado de 210,1 GiB con margen para KV-cache).
- Hardware objetivo: Apple M5 Ultra con Metal 4.1 NAX (`nax`) y Apple M1-M4 con Metal 3.2 SIMD (`msimd`).
- Almacenamiento: el repo ocupa 213,7 GB; las tablas Engram (~190 GiB) deben residir aparte y cargarse desde NVMe.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) según el footprint declarado.
- Motor de despliegue: TensorFold rama `sioq` (compilación con `zig build -Doptimize=ReleaseFast`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput de prefill medido: 1.584 / 1.798 / 1.919 tok/s a 4K / 8K / 16K.
- Decodificación concurrente (GM sparkDash): 62,5 / 106,9 / 146,3 según concurrencia 1 / 4 / 16.

## Comparativa con modelos similares

| Modelo / formato | Parámetros | Contexto | KL vs release (media) | RAM GPU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| SiOQ-2.9bpw-nax (este repo) | no disponible | 65.536 | 0,0124 | 210,1 GiB | MIT | Hugging Face (0 descargas) |
| FITQ-t3 (uniforme 3,0 bpw) | no disponible | no disponible | 0,0387 | 206,8 GiB | no disponible | mencionado en la model card |
| TFQ5-3b (uniforme 3,0 bpw) | no disponible | no disponible | 0,0372 | 212,1 GiB | no disponible | mencionado en la model card |

No se dispone de datos de parámetros totales ni de comparativas con otros modelos de la misma categoría fuera de los formatos de cuantización citados.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes; no hay validación comunitaria independiente.
- Requiere el motor TensorFold (rama `sioq`) y el contenedor `.sioq`; no es compatible con herramientas estándar de inferencia.
- Las tablas Engram no están incluidas: sin los ficheros upstream el modelo no funciona correctamente.
- El hardware objetivo es muy específico (Apple Silicon con 256 GiB); no es desplegable en GPU convencionales.
- Los benchmarks proceden del propio autor y no han sido replicados externamente.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT, que permite uso comercial, pero hereda las condiciones del modelo base DeepSeek-V4.1-Flash.
- El esquema de cuantización mixta puede degradar el comportamiento en dominios que activen expertos de la cola fría con mayor frecuencia de la prevista por el histograma.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-2.9bpw-nax
- Especificación y librería de referencia SiOQ: https://github.com/gilby/sioq
- Motor de servicio TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
