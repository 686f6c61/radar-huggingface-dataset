# SergiioB/Qwen4-35B-A3B-PLE-Table

## Resumen

Qwen4-35B-A3B-PLE-Table es un repositorio de artefacto auxiliar, no un modelo de lenguaje completo: contiene una tabla N-gram de embeddings por capa (PLE, Per-Layer Embedding) cuantizada a 4 bits mediante un codebook Lloyd-Max global de 16 centroides, destinada a acelerar la decodificación especulativa del modelo base Qwen/Qwen4-35B-A3B (repositorio de referencia `849378c8db0d4537b7c6731738147378729d8920`, licencia Apache-2.0). Lo publica el usuario SergiioB como complemento de su runtime `xe-serve`, orientado a GPUs Intel Xe2 (Arc Pro B70) mediante la extensión intel-xpu.

El archivo principal, `ngram_lm4_row128.bin`, ocupa 9,54 GiB (10.240.233.472 bytes) y se organiza en 160.003.584 filas de 64 bytes cada una, con formato `LM4_GLOBAL_ROW128` (formato 3). Su función es sustituir la tabla de referencia INT8 de 19,37 GiB que viene incluida en los repositorios de cuantización XeBit, reduciendo a la mitad el espacio en disco y la descarga, y permitiendo ejecutar el modelo en máquinas con 8-16 GB de RAM gracias a la residencia en NVMe con caché acotada de 256 MiB (`--ngram-residency auto`, pico de 4,15 GiB de RAM del host).

El repositorio está marcado como reemplazado ("superseded") por `SergiioB/Qwen4-35B-A3B-PLE`, que unifica en un solo lugar la tabla completa INT8 y esta versión compacta de 4 bits para los cuatro niveles de cuantización de `xe-serve v0.5.0` (XeBit4.3, 4.9, 6.1 y 8.6). Es relevante porque demuestra que una tabla PLE cuantizada con Lloyd-Max a 4 bits supera en fidelidad de reconstrucción a INT4-Had128 (20,09 dB frente a 18,6 dB de SQNR) con menor huella y sin plegado de pesos con Hadamard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla N-gram de embeddings por capa (PLE) con codebook Lloyd-Max global; no es un transformer completo |
| Parametros totales | No disponible (artefacto de tabla: 160.003.584 filas x 64 B) |
| Parametros activos | No disponible (no es MoE; el modelo base Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | No disponible en esta ficha (depende del modelo base; en la model card se evalúa con `len_64` y `len_2052`) |
| Tipos de cuantizacion | Lloyd-Max 4-bit global con codebook FP32 de 16 centroides (`LM4_GLOBAL_ROW128`, formato 3) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propietario `ngram_lm4_row128.bin` (64 B/row, cabecera con codebook en `reserved[0..7]`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de extremo a extremo, sino una tabla de consulta N-gram cuantizada que se usa como mecanismo de predicción auxiliar (PLE, Per-Layer Embedding) durante la decodificación especulativa del modelo base Qwen/Qwen4-35B-A3B. La tabla tiene 160.003.584 filas de 64 bytes; cada fila se decodifica mediante una tabla de búsqueda L1 contra un codebook gaussiano Lloyd-Max de 16 centroides en FP32 almacenado en la cabecera del archivo (`reserved[0..7]`). No se aplica plegado de pesos con transformada de Hadamard.

La innovación técnica principal es la cuantización Lloyd-Max global a 4 bits, que logra un SQNR de reconstrucción de 20,09 dB frente a 18,6 dB de INT4-Had128, con un tamaño de 9,54 GiB frente a 9,83 GiB. En paridad de extremo a extremo contra la referencia BF16 de Qwen4-35B-A3B (medida en `Qwen4-35B-A3B-XeBit4` sobre 1x Intel Arc Pro B70, commit `303ee28` de `xe-serve`), la tabla obtiene KL media de 0,000524 y similitud coseno de 0,9354 en contexto de 64 tokens (frente a 0,000540 y 0,9064 de la tabla INT8), y KL media de 0,017085 y coseno de 0,8738 en contexto de 2052 tokens (frente a 0,074034 y 0,8782 de INT8). La coincidencia Top-1 es total en ambos casos (15 == 15 y 1435 == 1435). No se documentan datos de entrenamiento del modelo base ni detalles del proceso de construcción de la tabla.

## Capacidades

- Decodificación especulativa basada en N-gramas para el modelo base Qwen4-35B-A3B, con soporte de `--mtp-k 2` en `xe-serve`.
- Compartición de una única tabla compacta entre los tres niveles de cuantización XeBit del modelo base (XeBit4, XeBit3.6m, XeBit3).
- Residencia en memoria configurable: modo `auto` con lectura `O_DIRECT` desde NVMe y caché acotada de 256 MiB (pico de 4,15 GiB de RAM del host).
- Compatibilidad nativa con el runtime `SergiioB/xe-serve` y GPUs Intel Xe2 (Arc Pro B70).
- Servidor compatible con la API de OpenAI (`--serve`, `--max-concurrent 8`, `--max-seq 8192`, puerto 8080).
- Verificación de integridad mediante SHA-256 (`9475c0fd3743901b4e1c70bd867eea7321840abee7a1ab2b6b36556db594194d`).
- No aporta capacidades de generación, razonamiento, código o visión por sí misma: estas dependen íntegramente del modelo base Qwen4-35B-A3B.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en estaciones con 8-16 GB de RAM: la tabla de 9,54 GiB con residencia automática en NVMe permite cargar el modelo y la tabla PLE sin fijar los 19,37 GiB de la tabla INT8 en memoria del sistema.
- Servidores de inferencia con GPUs Intel Arc Pro B70: integración directa con `xe-serve --serve` para exponer un endpoint compatible con OpenAI con hasta 8 peticiones concurrentes y secuencia máxima de 8192 tokens.
- Reducción del coste de descarga y almacenamiento en flotas: al compartir una única tabla de 9,54 GiB entre los tres niveles XeBit, se evita duplicar 19,37 GiB por cada variante cuantizada del modelo.
- Decodificación especulativa acelerada en entornos con presupuesto de memoria ajustado: la tabla PLE actúa como predictor de tokens candidatos (`--mtp-k 2`) manteniendo la paridad KL frente a la referencia BF16.
- Evaluación comparativa de métodos de cuantización de tablas PLE: el repositorio publica métricas de SQNR, KL media, similitud coseno y acuerdo Top-1 frente a INT8 e INT4-Had128, útiles para investigar compresión de tablas de embeddings.
- Integración en pipelines de CI/CD para validar integridad de artefactos: el hash SHA-256 publicado permite verificar la descarga antes de montar el modelo en producción.
- Experimentación con cuantización Lloyd-Max de 4 bits en tablas N-gram grandes: el formato `LM4_GLOBAL_ROW128` con codebook de 16 centroides sirve como referencia reproducible para otros desarrolladores.

## Benchmarks y rendimiento

Datos de fidelidad de la tabla (no del modelo base) publicados en la model card:

| Metrica | Valor |
|---|---|
| SQNR de reconstruccion (`ngram_lm4_row128.bin`, Lloyd-Max 4-bit) | 20,09 dB |
| SQNR de reconstruccion (INT4-Had128) | 18,6 dB |
| Tamano tabla Lloyd-Max 4-bit | 9,54 GiB |
| Tamano tabla INT4-Had128 | 9,83 GiB |
| Tamano tabla INT8 de referencia | 19,37 GiB |

Paridad de extremo a extremo frente a Qwen4-35B-A3B BF16, medida en `Qwen4-35B-A3B-XeBit4` sobre 1x Intel Arc Pro B70 (commit `303ee28` de `xe-serve`):

| Contexto | Tabla | Tamano | KL media (menor es mejor) | Similitud coseno | Acuerdo Top-1 |
|---|---|---:|---:|---:|---:|
| `len_64` | `ngram_lm4_row128.bin` (este repo) | 9,54 GiB | 0,000524 | 0,9354 | 15 == 15 |
| `len_64` | `ngram_int8_row128.bin` (INT8) | 19,37 GiB | 0,000540 | 0,9064 | 15 == 15 |
| `len_2052` | `ngram_lm4_row128.bin` (este repo) | 9,54 GiB | 0,017085 | 0,8738 | 1435 == 1435 |
| `len_2052` | `ngram_int8_row128.bin` (INT8) | 19,37 GiB | 0,074034 | 0,8782 | 1435 == 1435 |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma específica para la tabla; el modelo base se ejecuta en GPUs Intel Xe2 (Arc Pro B70) con cuantización XeBit4/XeBit3.6m/XeBit3.
- RAM del host: pico de 4,15 GiB con `--ngram-residency auto` (lectura `O_DIRECT` desde NVMe y caché acotada de 256 MiB); el repositorio está pensado para hosts de 8-16 GB de RAM.
- Almacenamiento: 9,54 GiB para la tabla compacta, más el tamaño del repositorio XeBit elegido (que puede descargarse excluyendo la tabla INT8 de 19,37 GiB con `--exclude "ngram_int8_row128.bin"`).
- GPU recomendadas: Intel Arc Pro B70 (Xe2); no se documenta soporte para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: no disponible; el hardware objetivo documentado es Intel Arc Pro B70.
- Opciones de despliegue: `SergiioB/xe-serve` (modo CLI y modo servidor compatible con OpenAI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `Qwen4-35B-A3B-PLE-Table` (este repo) | `ngram_int8_row128.bin` (INT8, incluida en XeBit) | `SergiioB/Qwen4-35B-A3B-PLE` (repositorio unificado) |
|---|---|---|---|
| Tipo de artefacto | Tabla PLE N-gram cuantizada | Tabla PLE N-gram de referencia | Repositorio que agrupa ambas tablas |
| Tamano | 9,54 GiB | 19,37 GiB | 9,54 GiB (LM4) + 19,37 GiB (INT8) |
| Cuantizacion | Lloyd-Max 4-bit global, 16 centroides | INT8 | Ambas |
| SQNR de reconstruccion | 20,09 dB | No disponible | No disponible |
| Paridad KL `len_64` | 0,000524 | 0,000540 | No disponible |
| Paridad KL `len_2052` | 0,017085 | 0,074034 | No disponible |
| Compatibilidad | XeBit4, XeBit3.6m, XeBit3 | XeBit4, XeBit3.6m, XeBit3 | Cuatro niveles `xe-serve v0.5.0` (XeBit4.3, 4.9, 6.1, 8.6) |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Estado | Reemplazado (superseded) | Incluido en repos XeBit | Activo (recomendado) |

## Limitaciones y advertencias

- El repositorio está marcado como reemplazado: las nuevas descargas deberían usar `SergiioB/Qwen4-35B-A3B-PLE`, que unifica las dos tablas y soporta los cuatro niveles `xe-serve v0.5.0`.
- No es un modelo autónomo: sin el modelo base Qwen4-35B-A3B y el runtime `xe-serve`, la tabla no produce salida de texto.
- Dependencia fuerte de un runtime propietario y de una familia de GPUs concreta (Intel Xe2, Arc Pro B70); no se documenta compatibilidad con NVIDIA, AMD ni con servidores estándar como vLLM o llama.cpp.
- La tabla está vinculada a un commit concreto del modelo base (`849378c8db0d4537b7c6731738147378729d8920`); cambios en el modelo base pueden invalidar la paridad medida.
- Los datos de paridad KL y SQNR provienen de una única configuración de hardware (1x Intel Arc Pro B70) y un único commit de `xe-serve` (`303ee28`), por lo que no hay evidencia de generalización a otros entornos.
- No se documentan idiomas soportados ni sesgos del modelo base en esta ficha; cualquier sesgo o riesgo de alucinación proviene de Qwen4-35B-A3B, no de la tabla.
- La licencia Apache-2.0 permite uso comercial, pero el runtime `xe-serve` tiene su propia licencia y condiciones que deben verificarse por separado.
- El repositorio tiene 0 descargas y 1 "like" en el momento de los datos; la madurez y el soporte de la comunidad son muy limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Repositorio unificado recomendado: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime xe-serve (GitHub): https://github.com/SergiioB/xe-serve
- Cuantizacion XeBit4: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Cuantizacion XeBit3.6m: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Cuantizacion XeBit3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
