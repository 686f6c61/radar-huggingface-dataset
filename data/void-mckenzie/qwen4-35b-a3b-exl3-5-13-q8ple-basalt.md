# void-mckenzie/Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt

## Resumen

Este repositorio contiene un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B cuantizado con EXL3 a 5.13 bits por peso (bpw), preparado por el usuario void-mckenzie para el motor de inferencia Basalt. Se trata de una conversión derivada de la cuantización de turboderp (`turboderp/Qwen4-35B-A3B-exl3`, rama `5.13bpw_h6_ng8`) que conserva los expertos MoE en EXL3 y reutiliza el resto de secciones (tabla PLE Q8_0, tokenizer, torre de visión, drafter DFlash 2 y metadatos) de un pack previo de 6.08 bpw.

El modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con licencia Apache-2.0. La relevancia de este empaquetado radica en que reduce el peso de los expertos a 5.13 bpw manteniendo una tabla de embeddings n-gram (PLE) en Q8_0 de 20,3 GiB, lo que permite ejecutar el modelo en configuraciones con memoria limitada descargando parte de los expertos a RAM del sistema.

El repositorio ocupa 48,1 GB, requiere Basalt 0.7.2 o superior y está pensado para despliegues en una sola tarjeta gráfica con decodificación especulativa DFlash 2 y contexto máximo configurable de hasta 256.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con hyper-connections; cuantización EXL3 tipo 172 en expertos |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 256.000 tokens (configurable con `--max-context`) |
| Tipos de cuantizacion | EXL3 5.13 bpw en expertos; Q6_K en tensores densos/shared-expert/hyper-connection/head/embedding; Q8_0 en token embedding y tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack propio del motor Basalt; 44,8 GiB, 48.122.754.776 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con hyper-connections (representadas como `hc8` en el pack). En esta conversión, los expertos MoE se almacenan con cuantización EXL3 a 5.13 bits por peso, usando trellises `mul1` con factores fp16 `suh`/`svh` y un reparto gate = up = down según la mezcla de 5.13 bpw del checkpoint original. Los tensores densos, expertos compartidos, hyper-connections, cabeza de salida y embeddings se heredan byte a byte del pack de 6.08 bpw en bloques Q6_K, con el token embedding en Q8_0.

La tabla PLE (n-gram) se mantiene en Q8_0 (20,3 GiB) tomada del pack BASE, ya que la tabla `ng8` del checkpoint original tiene filas de 128 valores frente a los 160 que espera el motor, por lo que se descarta. La decodificación especulativa se realiza con el drafter DFlash 2 (no se incluye drafter MTP). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades detalladas del base no disponibles en esta ficha).
- Soporte de visión mediante la torre de visión incluida en el pack.
- Decodificación especulativa con drafter DFlash 2 para acelerar la generación.
- Contexto largo de hasta 256.000 tokens con KV cache en int8 (`--kv int8`).
- Ejecución con descarga parcial de expertos a RAM del sistema para tarjetas con VRAM limitada.
- Tabla PLE de n-gramas para lookups de embeddings; opción `--ple-io ram` para acelerar las consultas.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en una sola GPU con VRAM limitada: el pack permite cargar el modelo en tarjetas donde no caben 35B en precisión completa, descargando expertos a RAM del sistema y manteniendo la tabla PLE en disco o en RAM (`--ple-io ram`).
- Procesamiento de documentos largos: con contexto de hasta 256.000 tokens y KV cache int8, es adecuado para resumir o analizar contratos, informes o bases de código extensas en una sola pasada.
- Asistentes con visión: la torre de visión incluida permite tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Generación acelerada con decodificación especulativa: el drafter DFlash 2 reduce la latencia en cargas interactivas de chat o generación de código.
- Despliegue en investigación con motor Basalt: útil para experimentar con cuantización EXL3 a 5.13 bpw y comparar calidad frente al pack de 6.08 bpw.
- Servidor de inferencia local con contexto largo: `basalt serve --model ... --kv int8 --max-context 256000` para servir peticiones de hasta 256k tokens en una sola tarjeta.
- Evaluación de cuantizaciones MoE: como referencia reproducible (sha256 publicado) para medir el impacto de bajar de 6.08 a 5.13 bpw en expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 44,8 GiB en disco; la tabla PLE Q8_0 son 20,3 GiB. En tarjetas con VRAM insuficiente, los expertos pueden residir en RAM del sistema y la tabla PLE transmitirse desde el archivo o desde RAM (`--ple-io ram`, ~20,3 GiB).
- GPU recomendadas: no disponibles en la información proporcionada; el diseño de una sola tarjeta con descarga a RAM sugiere GPUs de gama alta con 24-48 GB de VRAM.
- Cabe en consumer GPU: no disponible de forma explícita; con descarga de expertos a RAM podría ejecutarse en GPUs consumer de 24 GB, aunque no se confirma.
- Opciones de despliegue: motor Basalt 0.7.2+ (`basalt serve --model Qwen4-35B-A3B-EXL3-5.13.basalt --kv int8 --max-context 256000`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se indica que `--ple-io ram` acelera los lookups de la tabla PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt (este) | 35B totales / 3B activos | 256.000 | EXL3 5.13 bpw + Q8_0 PLE | Apache-2.0 | `.basalt` (44,8 GiB) |
| Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt | 35B totales / 3B activos | 256.000 | EXL3 6.08 bpw + Q8_0 PLE | Apache-2.0 | `.basalt` (52,1 GB) |
| turboderp/Qwen4-35B-A3B-exl3 | 35B totales / 3B activos | no disponible | EXL3 (varias ramas, p. ej. 5.13 bpw) | Apache-2.0 | safetensors EXL3 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | pesos originales | Apache-2.0 | safetensors |

## Limitaciones y advertencias

- Es un pack derivado y auto-convertido por un usuario (void-mckenzie), no una publicación oficial de Qwen ni de turboderp; la reproducibilidad depende del sha256 publicado (`69e57608...`) y de Basalt 0.7.2+.
- Requiere el motor Basalt; no es directamente usable en vLLM, llama.cpp, Ollama o TGI según la información disponible.
- No incluye drafter MTP; la decodificación especulativa depende de DFlash 2 y `--drafter mtp` no aplica.
- La tabla PLE del checkpoint original (`ng8`) no se usa por incompatibilidad de dimensiones (128 vs 160 valores por fila); se sustituye por la Q8_0 del pack BASE.
- En tarjetas con poca VRAM, la descarga de expertos a RAM del sistema implica penalización de latencia y requiere suficiente RAM host.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero conviene verificar los términos del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/void-mckenzie/Qwen4-35B-A3B-EXL3-5.13-Q8PLE-Basalt
- Pack 6.08 Q8PLE (BASE): https://huggingface.co/void-mckenzie/Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt
- Checkpoint EXL3 de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
