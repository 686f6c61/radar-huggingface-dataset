# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all

## Resumen

`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all` no es un modelo de lenguaje completo, sino un artefacto auxiliar: la tabla n-gram del embedding por capa (PLE, *per-layer embedding*) del modelo Qwen4-35B-A3B, empaquetada en formato NInfer v3 para el motor NInfer-all (fork de NInfer mantenido por el autor, WaveCut). Contiene 160.003.584 filas de 128 valores (unos 20,5B parámetros) correspondientes a 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto, y se publica en tres formatos de fila: BF16 (38,15 GiB, recomendado), Q8_0 (20,27 GiB) e IQ4_NL (10,73 GiB).

Su relevancia es operativa: cualquier conversión NInfer de Qwen4-35B-A3B publicada sin tabla lee sus filas de uno de estos ficheros, y el motor lee 16 filas por token desde disco (`--ngram-residency disk`), sin cargar la tabla en VRAM, por lo que el tamaño solo consume espacio en disco y caché de página. El artefacto está restringido a NInfer-all: las builds estándar de NInfer no pueden leerlo, ya que la familia de modelo y los formatos `gguf_*` solo existen en el fork. Licencia Apache 2.0, 139.718 descargas y 7 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embedding por capa (PLE) para Qwen4-35B-A3B; 16 cabezas hash sobre n-gramas de 2 y 3 tokens |
| Parámetros totales | 20,5B en la tabla (160.003.584 filas × 128 valores) |
| Parámetros activos | 16 filas por token (no es un MoE; el modelo base sí lo es) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (38,15 GiB), Q8_0 (20,27 GiB), IQ4_NL (10,73 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto `.ninfer` v3 (NInfer-all); filas derivadas de GGUF BF16 |
| Tamaño del repositorio | 74,2 GB |
| Modelo base | `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`, `unsloth/Qwen4-35B-A3B-GGUF` |
| Librería | `ninfer` |

## Arquitectura y entrenamiento

El artefacto no entrena nada: replica byte a byte los tensores `per_layer_token_embd` de la tabla BF16 de ISTA-DASLab (`ngram/Qwen4-35B-A3B-ngram-BF16.gguf`) y de las releases GGUF de Unsloth, y los reempaqueta en el formato `.ninfer` v3. La estructura es una tabla de 160.003.584 filas de 128 valores BF16 (256 bytes por fila), con 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto, cada cabeza con sus filas en un desplazamiento propio. En cada paso de decodificación, el motor direcciona 16 filas a partir de los n-gramas del contexto actual.

Las tres variantes difieren solo en la precisión de fila: BF16 (40.960.921.600 bytes, 38,15 GiB) es la copia exacta del original; Q8_0 (20,27 GiB) e IQ4_NL (10,73 GiB) son cuantizaciones. Los autores de los modelos GSQ-RCO cuantizaron contra la tabla BF16 y advierten que Q8_0 puede degradar la salida y que no recomiendan tablas de 4 bits bajo ninguna circunstancia; por eso IQ4_NL no debe usarse nunca con los modelos GSQ-RCO. El motor lee las filas desde disco con `--ngram-residency disk` (valor por defecto), de modo que una tabla mayor solo ocupa disco y caché de página, no VRAM.

## Capacidades

- Suministro de la tabla n-gram requerida por las conversiones NInfer de Qwen4-35B-A3B que se publican sin ella.
- Lectura selectiva de 16 filas por token desde disco, sin residencia en GPU.
- Tres formatos de fila intercambiables según espacio en disco y tolerancia a degradación.
- Compatibilidad exclusiva con NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde el commit `e626020593`; las builds estándar de NInfer no soportan la familia de modelo ni los formatos `gguf_*`.
- Distribución como imagen Docker `ghcr.io/iamwavecut/ninfer-all` o mediante releases de GitHub.
- No es un modelo generativo por sí mismo: no aporta capacidades de texto, código, visión ni tool calling propias.

## Casos de uso

- Inferencia de Qwen4-35B-A3B con NInfer-all en equipos con VRAM limitada: al leer la tabla desde disco, se libera la VRAM que ocuparía una tabla de 20,5B parámetros y se permite ejecutar el modelo base en GPUs donde de otro modo no cabría.
- Reproducción exacta de resultados: usar la variante BF16 (copia byte a byte del original) para validar salidas frente a las releases GGUF de Unsloth o ISTA-DASLab sin introducir error de cuantización en la tabla.
- Despliegue en contenedores: la imagen `ghcr.io/iamwavecut/ninfer-all` más el artefacto montado en un volumen permiten servir Qwen4-35B-A3B en entornos orquestados sin compilar el fork.
- Evaluación de compromisos precisión/espacio: comparar BF16, Q8_0 e IQ4_NL sobre el mismo modelo base para medir la degradación real en una tarea concreta antes de decidir el formato de tabla en producción.
- Integración con modelos GSQ-RCO cuantizados: emplear la tabla Q8_0 (o BF16) que esos modelos esperan, evitando IQ4_NL según la advertencia de los autores de GSQ-RCO.
- Archivado y auditoría de artefactos: el repositorio incluye SHA-256 de las filas, lo que permite verificar la integridad de la tabla frente al GGUF BF16 de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "measured differences" entre formatos de tabla, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM: la tabla no se carga en GPU con `--ngram-residency disk` (valor por defecto); solo consume espacio en disco y caché de página. La VRAM necesaria corresponde al modelo Qwen4-35B-A3B en sí, no a este artefacto.
- Disco: 38,15 GiB para BF16, 20,27 GiB para Q8_0 y 10,73 GiB para IQ4_NL; el repositorio completo ocupa 74,2 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende del modelo base, no de la tabla.
- Despliegue: NInfer-all (releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all`), desde el commit `e626020593`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Tabla que declara | Modelo asociado |
|---|---|---|
| `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all` (este) | BF16, Q8_0, IQ4_NL | Todas las conversiones NInfer de Qwen4-35B-A3B |
| `WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all` | IQ4_NL | Qwen4-35B-A3B UD-IQ1_S |
| `WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all` | Q8_0 | Qwen4-35B-A3B GSQ-RCO IQ2_S |
| `WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all` | Q8_0 | Qwen4-35B-A3B GSQ-RCO IQ3_S |
| `WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all` | IQ4_NL | Qwen4-35B-A3B UD-IQ4_XS |
| `WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all` | Q8_0 | Qwen4-35B-A3B NVFP4 Abliterated |
| `WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all` | IQ4_NL | Qwen4-35B-A3B UD-Q4_K_M |
| `WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all` | Q8_0 | Qwen4-35B-A3B Q8_0 |

No hay modelos comparables de otra familia en la información disponible: el artefacto es específico del ecosistema NInfer-all.

## Limitaciones y advertencias

- Solo funciona en NInfer-all; las builds estándar de NInfer no leen la familia de modelo ni los formatos `gguf_*`.
- Requiere NInfer-all desde el commit `e626020593`; versiones anteriores no lo soportan.
- IQ4_NL no debe usarse nunca con los modelos GSQ-RCO; los autores de esos modelos advierten además que Q8_0 puede degradar la salida.
- El artefacto no es un modelo autónomo: sin el modelo base Qwen4-35B-A3B y el motor NInfer-all no produce nada.
- El autor solicita patrocinio para costear alquileres de GPU de varios cientos de dólares al mes, lo que indica riesgo de continuidad del mantenimiento del fork.
- No se dispone de datos sobre sesgos, alucinación, idiomas ni contexto, al no ser un modelo generativo.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribución y aviso.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer upstream: https://github.com/Neroued/ninfer
- Modelo base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Discusión sobre cuantización de la tabla: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- Modelo base Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Contacto del autor: https://selit.ski/#contact
