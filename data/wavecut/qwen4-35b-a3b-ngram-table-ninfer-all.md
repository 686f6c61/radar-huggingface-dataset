# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un artefacto auxiliar: la tabla de n-gramas (PLE, *per-layer embedding*) del modelo Qwen4-35B-A3B, empaquetada en formato NInfer v3 para el motor NInfer-all, un fork de NInfer mantenido por el usuario WaveCut. La tabla almacena 160.003.584 filas de 128 valores (unos 20,5 mil millones de parámetros) que codifican 16 cabezales de hash sobre los n-gramas de 2 y 3 tokens del contexto, y se lee dinámicamente desde disco durante la inferencia.

Es relevante porque cualquier conversión de Qwen4-35B-A3B a NInfer publicada sin esta tabla necesita una de estas variantes para funcionar. El repositorio ofrece tres formatos de fila (BF16, Q8_0 e IQ4_NL) con distinto compromiso entre fidelidad y espacio en disco, y advierte explícitamente de que las tablas de 4 bits degradan la calidad, especialmente con los modelos GSQ-RCO del ISTA-DASLab.

El artefacto solo es compatible con NInfer-all (rama `master` de iamwavecut/ninfer-all); las builds estándar de NInfer no pueden leerlo. La licencia declarada es Apache 2.0 y el tamaño total del repositorio es de 74,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tabla de n-gramas (PLE, *per-layer embedding*) para Qwen4-35B-A3B; no es un modelo completo |
| Parámetros totales | 20,5B parámetros en la tabla (160.003.584 filas × 128 valores); el modelo base Qwen4-35B-A3B tiene 35B totales y 3B activos (MoE) |
| Parámetros activos | 3B en el modelo base (MoE); no aplica a la tabla en sí |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (38,15 GiB), Q8_0 (20,27 GiB), IQ4_NL (10,73 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF; requiere NInfer-all |
| Tamaño del repo | 74,2 GB |
| Cabezales de hash | 16 cabezales sobre n-gramas de 2 y 3 tokens |
| Residencia en inferencia | Lectura desde disco (`--ngram-residency disk`, por defecto); 16 filas por token, nunca se carga en VRAM |

## Arquitectura y entrenamiento

La tabla contiene los tensores `per_layer_token_embd` de la tabla BF16 de ISTA-DASLab y de las releases GGUF de Unsloth, copiados byte a byte. Cada fila tiene 128 valores y se direcciona mediante 16 cabezales de hash que operan sobre los n-gramas de 2 y 3 tokens del contexto; cada cabezal tiene sus filas en un desplazamiento propio. En cada paso de generación, el motor lee las 16 filas que direccionan los n-gramas del token actual.

No hay entrenamiento propio en este repositorio: es un artefacto de conversión y empaquetado. El modelo base Qwen4-35B-A3B es un transformer MoE de 35B parámetros totales y 3B activos; los detalles de su entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La innovación destacable de este artefacto es el mecanismo de residencia en disco: la tabla nunca se carga en memoria de GPU, por lo que un formato mayor solo consume espacio en disco y caché de página.

## Capacidades

- El artefacto en sí no genera texto ni tiene capacidades de modelo; su función es proporcionar las filas de la tabla PLE que el motor NInfer-all lee durante la inferencia de Qwen4-35B-A3B.
- Habilitar la ejecución de conversiones NInfer de Qwen4-35B-A3B que no incluyen su tabla de n-gramas.
- Tres formatos de fila seleccionables según el compromiso fidelidad/espacio: BF16 (recomendado, filas originales bit a bit), Q8_0 (solo si el disco es muy escaso) e IQ4_NL (desaconsejado; nunca con modelos GSQ-RCO).
- Lectura eficiente de 16 filas por token desde disco con `--ngram-residency disk`.
- Compatibilidad exclusiva con NInfer-all (commit `e626020593` o posterior); no funciona con NInfer estándar.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento propios; esas capacidades, si existen, pertenecen al modelo base Qwen4-35B-A3B y no están documentadas aquí.

## Casos de uso

- Ejecutar conversiones NInfer de Qwen4-35B-A3B sin tabla: si se ha descargado un artefacto de conversión que no incluye la tabla PLE, este repositorio aporta el fichero que el motor necesita para arrancar.
- Despliegue en máquinas con VRAM limitada: al leerse la tabla desde disco y no cargarse en GPU, se puede servir Qwen4-35B-A3B en equipos donde la tabla BF16 (38,15 GiB) no cabría en VRAM, a costa de espacio en disco y caché de página.
- Evaluación de fidelidad de cuantizaciones: comparar las salidas del modelo usando la tabla BF16 frente a Q8_0 o IQ4_NL permite medir el impacto de cuantizar la tabla en la calidad de generación.
- Reproducción de resultados de los modelos GSQ-RCO: los autores de GSQ-RCO cuantizaron contra la tabla BF16, por lo que usar la variante BF16 es la forma de reproducir sus resultados sin degradación añadida.
- Investigación sobre n-gramas y PLE: el artefacto expone la estructura completa de 160 millones de filas y 16 cabezales de hash, útil para analizar cómo el modelo base codifica n-gramas de contexto.
- Integración en pipelines de inferencia con NInfer-all: el repositorio incluye la imagen Docker `ghcr.io/iamwavecut/ninfer-all` y builds compatibles (2026-12-17.4) para desplegar el motor con la tabla montada desde disco.
- Selección de formato según presupuesto de disco: en entornos con menos de 40 GiB libres se puede optar por Q8_0 (20,27 GiB) asumiendo la advertencia de posible degradación; IQ4_NL (10,73 GiB) queda reservado a casos extremos y nunca con GSQ-RCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "diferencias medidas" entre formatos de tabla, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM para la tabla: 0 GiB en GPU con el modo por defecto (`--ngram-residency disk`); la tabla se lee desde disco y solo ocupa caché de página.
- Espacio en disco: 38,15 GiB (BF16, recomendado), 20,27 GiB (Q8_0) o 10,73 GiB (IQ4_NL, desaconsejado).
- VRAM adicional: la correspondiente al modelo base Qwen4-35B-A3B en la cuantización elegida (35B totales, 3B activos); no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el autor menciona que paga alquileres de GPU de varios cientos de dólares al mes para el desarrollo de NInfer-all, sin especificar modelos.
- Opciones de despliegue: NInfer-all (rama `master`, commit `e626020593` o posterior), builds de la página de releases (compatible 2026-12-17.4) o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar no es compatible.
- Latencia y throughput: no disponibles; dependen del modelo base, la cuantización y el almacenamiento, y la lectura de 16 filas por token añade E/S desde disco (mitigada por caché de página).

## Comparativa con modelos similares

| Artefacto | Formato de tabla | Tamaño | Uso recomendado | Compatibilidad |
|---|---|---|---|---|
| Este repo (BF16) | BF16, 256 bytes/fila | 38,15 GiB | Recomendado, filas originales bit a bit | NInfer-all |
| Este repo (Q8_0) | Q8_0 | 20,27 GiB | Solo si el disco es muy escaso | NInfer-all |
| Este repo (IQ4_NL) | IQ4_NL | 10,73 GiB | Desaconsejado; nunca con GSQ-RCO | NInfer-all |
| Tabla BF16 de ISTA-DASLab (`ngram/Qwen4-35B-A3B-ngram-BF16.gguf`) | GGUF | No disponible | Fuente original de las filas | GGUF/NInfer estándar |
| Conversiones NInfer sin tabla (p. ej. `WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all`) | N/A | Variable | Requieren una de estas tablas para funcionar | NInfer-all |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all (fork de iamwavecut); las builds estándar de NInfer no pueden leerlo.
- La tabla IQ4_NL está desaconsejada por el autor y nunca debe usarse con los modelos GSQ-RCO; Q8_0 puede degradar la salida según la advertencia de los autores de GSQ-RCO.
- Los autores de GSQ-RCO cuantizaron sus modelos contra la tabla BF16, por lo que cualquier otro formato introduce una discrepancia respecto a las condiciones de cuantización.
- El modo por defecto lee 16 filas por token desde disco: sin suficiente caché de página o con almacenamiento lento, la latencia puede aumentar.
- No es un modelo desplegable por sí mismo: sin el modelo base Qwen4-35B-A3B y el motor NInfer-all no produce salida.
- No hay información sobre sesgos, alucinación, idiomas ni contexto del modelo base en este repositorio.
- El autor solicita patrocinio para mantener los alquileres de GPU de NInfer-all; el proyecto depende de un único mantenedor y de un fork no upstream.
- Licencia Apache 2.0 declarada; verificar el cumplimiento de las licencias del modelo base y de los artefactos de origen (ISTA-DASLab, Unsloth) antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo compatible: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Página de releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- NInfer upstream (Neroued): https://github.com/Neroued/ninfer
- Discusión de ISTA-DASLab sobre cuantización de la tabla: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Conversiones relacionadas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Contacto del autor (patrocinio): https://selit.ski/#contact
