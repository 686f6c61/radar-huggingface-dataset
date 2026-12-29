# OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4

## Resumen

`OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4` no es un modelo generativo completo, sino una tabla de embeddings n-gram por capa (Per-Layer Embedding, PLE) cuantizada en formato HINT4 y compartida entre distintos paquetes de pesos de `Qwen/Qwen4-35B-A3B`. La publica el usuario `OpensourceWTF` el 29 de diciembre de 2026 bajo licencia Apache 2.0, y su función es servir de componente auxiliar al motor de inferencia Quicksilver `qwen4`, que decodifica las filas directamente desde SSD mediante `mmap`/`pread`.

La tabla contiene 160.003.584 filas de 128 valores cada una, empaquetadas a 76 bytes por fila (4,75 bits por valor), lo que suma 11,33 GiB (12,16 GB) repartidos en 8 ficheros `.safetensors` y 128 shards. Frente a los 38,15 GiB que ocuparía la misma tabla en `bf16`, la compresión es de aproximadamente 3,4 veces. Su interés radica en que un único fichero sirve a todos los paquetes de pesos `HINT*-P4` del modelo base, evitando duplicar la tabla en cada distribución y reduciendo el ancho de banda de lectura exigido al almacenamiento.

El objetivo técnico declarado por el autor es evitar la dequantización a `fp16`/`bf16` y decodificar directamente a `int8`, aprovechando las operaciones MMA nativas `int8 × int8` de los tensor cores Metal 4 (NAX) en Apple Silicon. La decodificación es determinista (0 ULP) y no emplea tablas LUT en memoria compartida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram por capa (PLE) para el modelo base `Qwen/Qwen4-35B-A3B`; no es un modelo transformer completo |
| Parametros totales | 12.160.272.384 (según metadatos del Hub; 160.003.584 filas × 128 valores) |
| Parametros activos | No aplica (no es MoE; es un componente auxiliar de un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo base y del motor) |
| Tipos de cuantizacion | HINT4, formato `L4G16M8-B128F-V2`, 4,75 bits/valor, 76 bytes/fila; decodificación a `int8` y salida en `bfloat16` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (8 ficheros, 128 shards) |

Detalles adicionales del formato:

| Propiedad | Valor |
|---|---|
| Tabla de fórmulas | `halfbits-s384-o192-ns16-nd16-b13-d18-abs` (16s × 16d IEEE half-bits) |
| Constantes `f32` | `k_scale = 0x1.0f06b0p+14f`, `k_shift = 0x1.4a1c1ep+0f` |
| Geometría de fila | 128 valores: 64 B de códigos de 4 bits + 8 B de selectores `u8` + 4 B de escala de fila `f32` |
| Tasa efectiva y tamaño | 4,750 bits/valor; 11,33 GiB / 12,16 GB en disco |
| Método de cuantización | GPTQ sobre la grama de la proyección PLE balanceada `[Wk; Wv]` (`tools/quantize/quantize_ple_ngram.py --format hint4v2 --gram balanced`) |

## Arquitectura y entrenamiento

El componente almacena la tabla PLE n-gram del modelo `Qwen/Qwen4-35B-A3B`. Cada fila agrupa 128 valores divididos en 8 grupos de 16; cada valor se codifica con un nibble de 4 bits y cada grupo lleva un byte selector con dos campos de 4 bits (`m = sel & 15`, `k = sel >> 4`). La reconstrucción se obtiene construyendo un nivel `int8` casi gaussiano a partir de aritmética de bits IEEE-754 `half` (`fma` + `rint`), sin LUT en memoria compartida, y escalando con la escala `f32` de la fila hasta `bfloat16` con redondeo al par más cercano.

Este dataset no ha sido entrenado por el autor: es una cuantización derivada del modelo base. La cuantización se realizó con GPTQ aplicado sobre la grama de la proyección balanceada `[Wk; Wv]` de la tabla PLE. El formato admite streaming desde disco: el motor Quicksilver `qwen4` lee las filas con `mmap`/`pread` y decodifica de forma determinista con 0 ULP de error. No se documentan datos de entrenamiento, composición del dataset ni procesos de RLHF/DPO, al no tratarse de un modelo entrenado en este repositorio.

## Capacidades

- No genera texto por sí mismo: es una tabla de embeddings auxiliar que el motor `qwen4` consulta durante la inferencia de `Qwen/Qwen4-35B-A3B`.
- Proporciona la tabla PLE n-gram compartida para todos los paquetes de pesos `HINT*-P4` compatibles (actualmente `OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4`).
- Decodificación determinista en GPU Apple Silicon con tensor cores Metal 4 (NAX) mediante MMA `int8 × int8`.
- Streaming directo desde SSD (`mmap`/`pread`) con 76 bytes por fila, minimizando el ancho de banda de lectura.
- Reutilización de una sola tabla entre distintos paquetes de pesos: no es necesario descargarla por cada variante.
- Permite definir una ruta alternativa con la variable de entorno `MLX_SERVE_QWEN4_NGRAM_TABLE`.
- Compatible únicamente con versiones del motor `quicksilver-ai/qwen4` superiores a `0.1.0` (la decodificación HINT4 de PLE no está en `0.1.0`).

## Casos de uso

- Despliegue del modelo base `Qwen4-35B-A3B` en Apple Silicon: el fichero se coloca junto a un paquete `HINT*-P4` y `qsrv` lo consume automáticamente, reduciendo el espacio en disco de 38,15 GiB a 11,33 GiB.
- Servidores con múltiples variantes de pesos: al compartir una única tabla entre varios `HINT*-P4`, se evita duplicar 11,33 GiB por cada variante instalada.
- Inferencia con memoria unificada limitada en Mac: la tabla streamed desde SSD a 76 bytes/fila permite servir modelos 35B-A3B sin cargar en RAM la tabla completa en `bf16`.
- Pipelines de evaluación de cuantizaciones: sirve como componente fijo mientras se comparan distintos paquetes de pesos `HINT*-P4` con la misma tabla PLE, aislando el efecto de la cuantización de las capas del efecto de la tabla.
- Integración en flujos de descarga distribuida con `hf download`, fijando `MLX_SERVE_QWEN4_NGRAM_TABLE` a una ruta común en sistemas de almacenamiento compartido (NFS o similar) para varios nodos.
- Reproducción de decodificación determinista (0 ULP) en entornos de investigación que requieren resultados bit-exactos entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La tabla ocupa 11,33 GiB (12,16 GB) en disco; no requiere cargarse íntegramente en VRAM, ya que el motor `qwen4` la lee en streaming desde SSD con `mmap`/`pread`.
- Requiere GPU Apple Silicon con tensor cores Metal 4 (NAX) para las operaciones MMA `int8 × int8`; no se documenta soporte para GPU NVIDIA o AMD.
- Recomendada unidad SSD de alta velocidad: el streaming de 76 bytes por fila busca minimizar el ancho de banda de lectura, por lo que un SSD lento impacta la latencia.
- No cabe en tarjetas grafica consumer convencionales (RTX, etc.) porque el motor objetivo es exclusivamente Metal/Apple Silicon; no se documentan alternativas CUDA.
- Opciones de despliegue: motor `quicksilver-ai/qwen4` (instalable con `qpk install github:quicksilver-ai/qwen4`), servidor `qsrv --engine qwen4 --model ./Qwen4-35B-A3B-HINT8-E4-P4`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables publicados con el mismo formato HINT4. La alternativa directa es la misma tabla sin cuantizar en `bf16`, con 38,15 GiB, que ocuparía aproximadamente 3,4 veces más espacio y exigiría mayor ancho de banda de lectura en SSD, además de la dequantización a 16 bits dentro del bucle de cómputo.

| Aspecto | NGRAM-HINT4 (este repo) | Tabla PLE en `bf16` |
|---|---|---|
| Tamaño en disco | 11,33 GiB (12,16 GB) | 38,15 GiB |
| Bits por valor | 4,750 | 16 |
| Bytes por fila | 76 | 256 |
| Tipo de cómputo | `int8 × int8` nativo (Metal 4) | `fp16`/`bf16` tras dequantizar |
| LUT en memoria compartida | 0 bytes | No aplica |
| Licencia | Apache 2.0 | Apache 2.0 (modelo base) |
| Requisito de motor | `qwen4` > 0.1.0 | Motor `qwen4` con soporte `bf16` |

No se dispone de otros repositorios HINT4 comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: no puede usarse sin un paquete de pesos compatible como `OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4` y el motor `quicksilver-ai/qwen4` en versión > 0.1.0.
- La decodificación HINT4 de PLE no está implementada en `qwen4` 0.1.0; con esa versión el fichero no funciona.
- Dependencia exclusiva de Apple Silicon y Metal 4 (NAX); no hay soporte documentado para CUDA, ROCm o CPU.
- La cuantización a 4,75 bits/valor introduce pérdida respecto a `bf16`; el autor declara 0 ULP de determinismo en la decodificación, pero no documenta la degradación de calidad del modelo resultante.
- El repositorio no documenta qué idiomas soporta el modelo base a través de esta tabla, ni qué longitudes de contexto admite.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- No se han publicado benchmarks, latencias ni throughputs que permitan verificar el rendimiento declarado.
- La licencia Apache 2.0 cubre la tabla, pero el uso comercial del modelo base `Qwen/Qwen4-35B-A3B` se rige por los términos de Qwen, que deben revisarse por separado.
- Las etiquetas `turbonax`, `quicksilver`, `hint`, `ple` y `ngram` indican un formato experimental y de nicho; cualquier despliegue en producción requiere validar primero la compatibilidad exacta de versiones del motor.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Paquete de pesos compatible: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Quicksilver `qwen4`: https://github.com/quicksilver-ai/qwen4
- Cuantizador y especificación del formato (`turbonax`): https://github.com/davidtai/turbonax
