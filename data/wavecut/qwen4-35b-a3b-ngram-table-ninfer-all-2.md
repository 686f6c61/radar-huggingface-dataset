# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino la tabla de n-gramas (n-gram table) del modelo Qwen4-35B-A3B empaquetada como artefacto para NInfer v3, un motor de inferencia derivado de NInfer. La tabla almacena los tensores `per_layer_token_embd` (PLE) del modelo en tres formatos de fila (BF16, Q8_0 e IQ4_NL) y es un requisito para que cualquier conversión de Qwen4-35B-A3B a NInfer pueda ejecutarse, ya que el motor lee 16 filas por token desde disco en lugar de cargarlas en VRAM.

El artefacto lo publica el usuario WaveCut y está pensado exclusivamente para NInfer-all, el fork de NInfer mantenido por iamwavecut, ya que las compilaciones estándar de NInfer no reconocen la familia de modelos ni los formatos `gguf_*` empleados. La tabla contiene 160.003.584 filas de 128 valores (20.500 millones de parámetros) distribuidas en 16 cabezas de hash sobre n-gramas de 2 y 3 tokens del contexto.

Su relevancia es operativa: permite ejecutar Qwen4-35B-A3B (un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos) en configuraciones con poca VRAM, a cambio de espacio en disco y uso de page cache. El repositorio acumula 182.697 descargas y 7 likes, con licencia Apache 2.0 y un tamaño total de 74,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de n-gramas (PLE, per-layer embedding) para el modelo Qwen4-35B-A3B; el modelo base es un transformer MoE |
| Parametros totales | 20.500 millones en la tabla (160.003.584 filas x 128 valores); el modelo base Qwen4-35B-A3B tiene 35.000 millones |
| Parametros activos | 3.000 millones (corresponden al modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (38,15 GiB), Q8_0 (20,27 GiB), IQ4_NL (10,73 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3); el modelo base se distribuye en GGUF |

## Arquitectura y entrenamiento

La tabla de n-gramas contiene 160.003.584 filas de 128 valores, lo que suma 20.500 millones de parámetros, organizados en 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens del contexto, cada cabeza con sus filas en un desplazamiento propio. En cada paso de generación, el motor lee las 16 filas que direccionan los n-gramas del token actual. Las filas se copiaron byte a byte de los tensores `per_layer_token_embd` de la tabla BF16 de ISTA-DASLab y de las publicaciones GGUF de Unsloth.

El artefacto no ha sido entrenado por WaveCut: es una conversión de formato y empaquetado de los pesos originales. La tabla BF16 (40.960.921.600 bytes, filas de 256 bytes) reproduce las filas originales bit a bit. Las variantes Q8_0 e IQ4_NL son cuantizaciones de esas mismas filas. Los autores de los modelos GSQ-RCO advierten que Q8_0 puede degradar la salida y desaconsejan las tablas de 4 bits en cualquier circunstancia; IQ4_NL no debe usarse nunca con los modelos GSQ-RCO.

La innovación técnica relevante es el modo de residencia en disco: con `--ngram-residency disk` (valor por defecto), el motor lee 16 filas por token desde el fichero y nunca carga la tabla en memoria de GPU, de modo que una tabla mayor solo consume espacio en disco y page cache.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas heredadas del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial del artefacto: almacenamiento de la tabla de n-gramas en tres formatos de fila para su lectura desde disco por NInfer-all.
- Ejecución con residencia en disco que evita cargar la tabla en VRAM.

## Casos de uso

- Inferencia de Qwen4-35B-A3B con VRAM limitada: el motor lee 16 filas por token desde el fichero `.ninfer` sin cargar la tabla en GPU, lo que permite ejecutar el modelo en tarjetas con menos memoria de la que exigiría la tabla completa en BF16.
- Despliegue en entornos con disco abundante y GPU modesta: la tabla BF16 ocupa 38,15 GiB en disco y solo consume page cache, por lo que un servidor con NVMe y una GPU de gama media puede servir el modelo sin sacrificar calidad de las filas.
- Reproducción exacta de resultados: al usar la tabla BF16, las filas son las originales bit a bit, lo que resulta adecuado para validar conversiones de Qwen4-35B-A3B a NInfer y comparar salidas frente a las publicaciones GGUF de Unsloth o ISTA-DASLab.
- Experimentación con cuantizaciones de la tabla: las variantes Q8_0 (20,27 GiB) e IQ4_NL (10,73 GiB) permiten medir el impacto en la calidad de la salida cuando el espacio en disco es la restricción principal.
- Integración en pipelines de inferencia basados en NInfer-all: el artefacto encaja en despliegues que ya usan el fork (imagen Docker `ghcr.io/iamwavecut/ninfer-all` o binarios de las releases) y necesitan la tabla correspondiente a cada cuantización del modelo base.
- Evaluación de modelos GSQ-RCO: para los modelos GSQ-RCO IQ2_S e IQ3_S, la tabla recomendada es Q8_0; este repositorio permite disponer de esa tabla sin reconstruirla desde los GGUF originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la tabla no se carga en VRAM en el modo por defecto (`--ngram-residency disk`), por lo que el consumo de GPU corresponde únicamente al modelo Qwen4-35B-A3B cuantizado; no se proporcionan cifras concretas de VRAM.
- Espacio en disco: 38,15 GiB para la tabla BF16 (recomendada), 20,27 GiB para Q8_0 y 10,73 GiB para IQ4_NL; el repositorio completo ocupa 74,2 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; la información solo indica que la tabla no ocupa VRAM.
- Opciones de despliegue: NInfer-all (fork de NInfer), desde las releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`; las compilaciones estándar de NInfer no son compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Artefacto | Tabla que referencia | Tamaño de la tabla | Uso previsto |
|---|---|---|---|
| Este repositorio (WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all) | BF16, Q8_0, IQ4_NL | 38,15 / 20,27 / 10,73 GiB | Tabla de n-gramas para todas las conversiones de Qwen4-35B-A3B a NInfer |
| WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all | IQ4_NL | 10,73 GiB | Modelo UD-IQ1_S con tabla de 4 bits |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | Q8_0 | 20,27 GiB | Modelo GSQ-RCO IQ2_S |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all | Q8_0 | 20,27 GiB | Modelo GSQ-RCO IQ3_S |
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | IQ4_NL | 10,73 GiB | Modelo UD-IQ4_XS |
| WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all | Q8_0 | 20,27 GiB | Modelo NVFP4 Abliterated |
| WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all | IQ4_NL | 10,73 GiB | Modelo UD-Q4_K_M |
| WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all | Q8_0 | 20,27 GiB | Modelo Q8_0 |

El modelo base subyacente es Qwen4-35B-A3B (MoE de 35.000 millones de parámetros totales y 3.000 millones activos), disponible en GGUF a través de Unsloth y en cuantizaciones GSQ-RCO a través de ISTA-DASLab.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona en NInfer-all, el fork de iamwavecut; las compilaciones estándar de NInfer no reconocen la familia de modelos ni los formatos `gguf_*`. Se requiere NInfer-all desde el commit `e626020593` o posterior, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- Degradación por cuantización de la tabla: los autores de los modelos GSQ-RCO advierten de que Q8_0 puede degradar la salida y desaconsejan las tablas de 4 bits en cualquier circunstancia; IQ4_NL no debe usarse nunca con los modelos GSQ-RCO.
- Dependencia de disco: la tabla BF16 ocupa 38,15 GiB y se lee desde disco en cada token (16 filas por token), por lo que el rendimiento depende de la velocidad del almacenamiento y del page cache.
- El artefacto no es un modelo entrenado: no incorpora capacidades propias más allá de las del modelo base Qwen4-35B-A3B.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas en la información disponible.
- El autor solicita patrocinio para financiar el alquiler de GPU de NInfer-all; no afecta al uso del artefacto, pero indica que el mantenimiento del fork depende de financiación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit e626020593: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Página de releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- NInfer (upstream): https://github.com/Neroued/ninfer
- Discusión sobre cuantización de la tabla en ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- Modelo base GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Contacto del autor para patrocinio: https://selit.ski/#contact
