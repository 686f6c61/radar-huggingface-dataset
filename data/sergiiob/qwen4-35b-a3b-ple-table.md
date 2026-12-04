# SergiioB/Qwen4-35B-A3B-PLE-Table

## Resumen

Qwen4-35B-A3B-PLE-Table es un artefacto auxiliar publicado por el desarrollador independiente SergiioB para el modelo Qwen4-35B-A3B de Qwen (Alibaba). No es un modelo de lenguaje completo, sino una tabla de embeddings N-gram cuantizada en formato Lloyd-Max de 4 bits (`ngram_lm4_row128.bin`) que sustituye a la tabla de referencia INT8 de 19,37 GiB que viene empaquetada en los repositorios XeBit del modelo base. Su función es reducir a la mitad el espacio en disco y de descarga de la tabla PLE (Per-Layer Embedding) asociada al modelo.

El artefacto ocupa 9,54 GiB (10.240.233.472 bytes) y se organiza como 160.003.584 filas de 64 bytes cada una, con un codebook global Lloyd-Max de 16 centroides en FP32 almacenado en la cabecera. Está pensado para usarse con el runtime `SergiioB/xe-serve` sobre hardware Intel XPU (Arc Pro B70, Xe2), que soporta de forma nativa el formato `LM4_GLOBAL_ROW128`.

Su relevancia es práctica: permite ejecutar Qwen4-35B-A3B en hosts con 8-16 GB de RAM combinándolo con la residencia `--ngram-residency auto` de xe-serve (pico de 4,15 GiB de RAM del host) y compartir una única tabla compacta entre las tres variantes de cuantización XeBit del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings N-gram con cuantizacion Lloyd-Max (formato LM4_GLOBAL_ROW128); no es un modelo transformer |
| Parametros totales | No aplica (artefacto auxiliar); el modelo base Qwen4-35B-A3B es MoE de 35B |
| Parametros activos | No aplica al artefacto; el modelo base es A3B (3B activos) |
| Longitud de contexto | No disponible para la tabla; el servidor de ejemplo usa `--max-seq 8192` |
| Tipos de cuantizacion | Lloyd-Max 4 bits con codebook global de 16 centroides FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bin` binario propietario (`ngram_lm4_row128.bin`), 160.003.584 filas x 64 B |
| Tamano del fichero | 9,54 GiB (10.240.233.472 bytes) |
| SHA-256 | `9475c0fd3743901b4e1c70bd867eea7321840abee7a1ab2b6b36556db594194d` |
| Modelo base | `Qwen/Qwen4-35B-A3B` (commit `849378c8db0d4537b7c6731738147378729d8920`) |
| Runtime requerido | `SergiioB/xe-serve` (soporte nativo del formato) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado en el sentido habitual, sino una tabla de embeddings N-gram derivada del modelo base Qwen4-35B-A3B. Cada fila tiene 64 bytes y se codifica con un codebook global Lloyd-Max de 16 centroides en FP32 almacenado en la cabecera del fichero (campo `reserved[0..7]`). La decodificación se realiza mediante LUT L1, sin plegado Hadamard de pesos, a diferencia de la alternativa INT4-Had128.

La fidelidad de reconstrucción de la tabla es de 20,09 dB SQNR, frente a 18,6 dB de INT4-Had128 (9,83 GiB), es decir, mayor fidelidad con menor huella. La paridad de extremo a extremo frente a la referencia BF16 del modelo base se midió sobre Qwen4-35B-A3B-XeBit4 en una Intel Arc Pro B70 con el commit `303ee28` de xe-serve: con contexto de longitud 64, KL media de 0,000524 y similitud coseno de 0,9354; con contexto de 2052, KL media de 0,017085 y similitud coseno de 0,8738. La tabla INT8 de referencia obtiene KL de 0,000540 y 0,074034 respectivamente en esos mismos contextos. No se dispone de información sobre el proceso de generación de la tabla más allá de estas métricas.

## Capacidades

- Sustituye a la tabla PLE INT8 de referencia del modelo Qwen4-35B-A3B, reduciendo el espacio en disco y de descarga a la mitad (19,37 GiB a 9,54 GiB).
- Compatible con las tres variantes de cuantización XeBit del modelo base: XeBit4, XeBit3.6m y XeBit3.
- Permite ejecución en hosts con 8-16 GB de RAM mediante residencia automática en NVMe con caché acotada de 256 MiB y pico de 4,15 GiB de RAM del host.
- Decodificación por LUT L1 sin plegado Hadamard.
- Integración con servidor compatible con OpenAI en xe-serve (`--serve`, `--max-concurrent`, `--max-seq`).
- No aporta capacidades cognitivas propias: hereda las del modelo base Qwen4-35B-A3B al que acompaña.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en hosts con 8-16 GB de RAM: combinando esta tabla de 9,54 GiB con `--ngram-residency auto`, el runtime mantiene la tabla en NVMe con caché acotada y deja el modelo ejecutable en máquinas modestas sin fijar los 19,37 GiB de la tabla INT8 en memoria.
- Distribución de un único artefacto compartido entre las tres variantes XeBit: un equipo que sirva XeBit4, XeBit3.6m y XeBit3 puede apuntar `--ngram-table` al mismo `ngram_lm4_row128.bin` en lugar de descargar tres copias de la tabla INT8.
- Reducción de costes de almacenamiento y ancho de banda en pipelines de CI/CD: al excluir `ngram_int8_row128.bin` con `--exclude` y descargar solo la tabla compacta, se recorta el tamaño del artefacto descargado en cada build.
- Servicio de chat con API compatible con OpenAI sobre Intel XPU: el ejemplo de la model card levanta `xe-serve --serve --max-concurrent 8 --max-seq 8192 --port 8080`, adecuado para prototipos y entornos de evaluación en hardware Arc Pro B70.
- Evaluación de fidelidad de cuantización: útil para comparar el impacto de la tabla PLE en la perplejidad y el acuerdo top-1 frente a la referencia BF16 en distintos contextos (64 y 2052 tokens).
- Validación de integridad en despliegues: el SHA-256 publicado permite verificar la descarga antes de montar el runtime en producción.

## Benchmarks y rendimiento

Datos de paridad de extremo a extremo frente a la referencia BF16 de Qwen4-35B-A3B, medidos sobre Qwen4-35B-A3B-XeBit4 en 1x Intel Arc Pro B70 con xe-serve commit `303ee28`:

| Contexto | Tabla | Tamano | KL media (menor es mejor) | Similitud coseno (mayor es mejor) | Acuerdo top-1 |
|---|---|---:|---:|---:|---:|
| len_64 | `ngram_lm4_row128.bin` (esta repo) | 9,54 GiB | 0,000524 | 0,9354 | 15 == 15 |
| len_64 | `ngram_int8_row128.bin` (INT8) | 19,37 GiB | 0,000540 | 0,9064 | 15 == 15 |
| len_2052 | `ngram_lm4_row128.bin` (esta repo) | 9,54 GiB | 0,017085 | 0,8738 | 1435 == 1435 |
| len_2052 | `ngram_int8_row128.bin` (INT8) | 19,37 GiB | 0,074034 | 0,8782 | 1435 == 1435 |

Calidad de reconstrucción de la tabla (SQNR): 20,09 dB para Lloyd-Max 4 bits (9,54 GiB) frente a 18,6 dB para INT4-Had128 (9,83 GiB).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: la tabla compacta ocupa 9,54 GiB en disco; con `--ngram-residency auto` el pico de RAM del host es de 4,15 GiB (residencia en NVMe con `O_DIRECT` y caché de 256 MiB).
- Hosts objetivo: 8-16 GB de RAM según la model card.
- GPU: el ejemplo de referencia usa 1x Intel Arc Pro B70 (arquitectura Xe2); el runtime xe-serve está etiquetado para Intel XPU.
- GPU de consumo: no disponible; la información solo menciona hardware Intel Arc Pro B70.
- Despliegue: `SergiioB/xe-serve` en modo CLI (`--chat`) o servidor compatible con OpenAI (`--serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tamano | Formato | SQNR | KL media len_2052 | Licencia |
|---|---:|---|---:|---:|---|
| `ngram_lm4_row128.bin` (esta repo) | 9,54 GiB | LM4_GLOBAL_ROW128 | 20,09 dB | 0,017085 | Apache-2.0 |
| `ngram_int8_row128.bin` (referencia) | 19,37 GiB | INT8 row128 | No disponible | 0,074034 | Apache-2.0 |
| INT4-Had128 | 9,83 GiB | INT4 con Hadamard | 18,6 dB | No disponible | No disponible |

No se dispone de información sobre otros artefactos PLE comparables de otros autores.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen4-35B-A3B y el runtime `SergiioB/xe-serve`; no puede cargarse con transformers, vLLM ni llama.cpp.
- Dependencia de hardware: el runtime está orientado a Intel XPU (Xe2, Arc Pro B70); no se documenta soporte para NVIDIA, AMD u otras GPU.
- Formato binario propietario (`LM4_GLOBAL_ROW128`) sin conversión documentada a otros formatos.
- La fidelidad de la tabla decae con el contexto: la KL media pasa de 0,000524 en len_64 a 0,017085 en len_2052, aunque sigue siendo inferior a la de la tabla INT8 en ese contexto largo.
- Sin datos publicados sobre sesgos, alucinación o comportamiento multilingüe del artefacto; estas propiedades dependen del modelo base y no se evalúan en la model card.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- La licencia Apache-2.0 del artefacto no exime de verificar la licencia y condiciones del modelo base Qwen4-35B-A3B para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante XeBit4: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Variante XeBit3.6m: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3.6m
- Variante XeBit3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
