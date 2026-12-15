# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3

## Resumen

Qwen4-35B-A3B-ngram-table-NInfer-v3 es un artefacto de tablas n-gram para el modelo Qwen4-35B-A3B, distribuido por el usuario WaveCut en formato propietario NInfer v3. No es un modelo de lenguaje en si mismo, sino el componente de tablas n-gram correspondiente a la capa de embeddings por capa (PLE) del modelo base, empaquetado para el motor de inferencia NInfer-all (un fork de NInfer). El repositorio ocupa 74,2 GB y contiene tres variantes de tabla en distintos formatos de fila: BF16 (38,15 GiB), Q8_0 (20,27 GiB) e IQ4_NL (10,73 GiB).

El artefacto resuelve un problema concreto de despliegue: las conversiones NInfer de Qwen4-35B-A3B publicadas sin su tabla n-gram necesitan leer las filas desde uno de estos ficheros. La tabla contiene 160.003.584 filas de 128 valores (20,5B parametros) organizadas en 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto. El motor lee 16 filas por token desde disco (`--ngram-residency disk`, valor por defecto) y nunca carga la tabla en VRAM, por lo que el tamano de la tabla solo consume espacio en disco y page cache.

Es relevante porque la cuantizacion de la tabla afecta directamente a la calidad de salida: los autores de los modelos GSQ-RCO advierten de que Q8_0 puede degradar la salida y no recomiendan tablas de 4 bits bajo ninguna circunstancia. La version BF16 es la recomendada por conservar las filas originales bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embeddings por capa (PLE) para Qwen4-35B-A3B; 16 cabezas hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 20,5B parametros en la tabla (160.003.584 filas x 128 valores) |
| Parametros activos | No aplica (artefacto de tabla, no modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (38,15 GiB), Q8_0 (20,27 GiB), IQ4_NL (10,73 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino una extraccion de las tablas n-gram del modelo base Qwen4-35B-A3B. La tabla contiene 160.003.584 filas de 128 valores cada una, lo que suma 20,5B parametros. Estas filas corresponden a los tensores `per_layer_token_embd` de la tabla BF16 de ISTA-DASLab y de los releases GGUF de Unsloth, copiados byte a byte. La estructura interna emplea 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto, cada cabeza con sus filas en un offset propio; cada token lee las 16 filas que direccionan sus n-gramas.

El formato de fila varia segun la variante: BF16 usa 256 bytes por fila (38,15 GiB), Q8_0 ocupa 20,27 GiB e IQ4_NL ocupa 10,73 GiB. La tabla BF16 mide exactamente 40.960.921.600 bytes y coincide byte a byte con `ngram/Qwen4-35B-A3B-ngram-BF16.gguf` de ISTA-DASLab, que a su vez coincide con la tabla del checkpoint de Qwen. No se dispone de informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas del modelo base en la informacion proporcionada.

## Capacidades

- Proporciona las tablas n-gram necesarias para que las conversiones NInfer de Qwen4-35B-A3B funcionen correctamente.
- Soporta tres formatos de fila (BF16, Q8_0, IQ4_NL) con distintos compromisos de calidad y espacio en disco.
- Lectura bajo demanda desde disco: el motor lee 16 filas por token con `--ngram-residency disk` y no carga la tabla en VRAM.
- Compatible exclusivamente con NInfer-all (fork de NInfer, rama `master`), no con NInfer upstream.
- Requiere NInfer-all desde el commit `e626020593` o posterior.
- No es un modelo generativo: no genera texto, codigo ni razonamiento por si mismo; es un componente auxiliar del motor de inferencia.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en NInfer-all: usar la tabla BF16 como componente obligatorio cuando se ejecuta cualquiera de las conversiones NInfer de Qwen4-35B-A3B publicadas sin su tabla, garantizando que las filas n-gram coinciden bit a bit con el modelo original.
- Entornos con disco limitado: emplear la variante Q8_0 (20,27 GiB) cuando el espacio en disco es escaso, asumiendo la advertencia de los autores de GSQ-RCO sobre posible degradacion de la salida.
- Modelos GSQ-RCO cuantizados: usar Q8_0 o BF16 (nunca IQ4_NL) con los modelos GSQ-RCO IQ2_S e IQ3_S, ya que los autores cuantizaron contra la tabla BF16 y desaconsejan explicitamente las tablas de 4 bits.
- Modelos UD (Unsloth Dynamic): usar IQ4_NL con los modelos UD-IQ1_S, UD-IQ4_XS y UD-Q4_K_M, que declaran IQ4_NL como tabla asociada.
- Modelos NVFP4 Abliterated y Q8_0: usar la tabla Q8_0 segun la correspondencia declarada en la model card.
- Investigacion sobre n-gram embeddings: analizar o replicar la estructura de 16 cabezas hash sobre n-gramas de 2 y 3 tokens extrayendo las filas del fichero BF16, que conserva los valores originales sin perdida.
- Validacion de cuantizaciones: comparar las diferencias medidas entre tablas BF16, Q8_0 e IQ4_NL para evaluar el impacto de la cuantizacion de la tabla en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "diferencias medidas" entre tablas, pero no incluye los valores numericos en el extracto proporcionado.

## Requisitos de hardware

- VRAM para inferencia: la tabla no se carga en VRAM con `--ngram-residency disk` (valor por defecto); solo consume espacio en disco y page cache.
- Espacio en disco: 38,15 GiB (BF16), 20,27 GiB (Q8_0) o 10,73 GiB (IQ4_NL) solo para la tabla, mas el modelo Qwen4-35B-A3B cuantizado correspondiente.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; la tabla no ocupa VRAM, pero el modelo base Qwen4-35B-A3B (35B parametros, MoE con 3B activos) determina los requisitos reales de VRAM.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), desde el commit `e626020593` o posterior, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no soporta estos artefactos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Tabla asociada | Tamano de tabla | Uso recomendado |
|---|---|---|---|
| Qwen4-35B-A3B-ngram-table-NInfer-v3 (este) | BF16 / Q8_0 / IQ4_NL | 38,15 / 20,27 / 10,73 GiB | BF16 recomendada; Q8_0 solo con disco escaso; IQ4_NL nunca con GSQ-RCO |
| Qwen4-35B-A3B-UD-IQ1_S-NInfer-all | IQ4_NL | 10,73 GiB | Modelos UD-IQ1_S |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | Q8_0 | 20,27 GiB | Modelos GSQ-RCO IQ2_S |
| Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all | Q8_0 | 20,27 GiB | Modelos GSQ-RCO IQ3_S |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | IQ4_NL | 10,73 GiB | Modelos UD-IQ4_XS |
| Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all | Q8_0 | 20,27 GiB | Modelos NVFP4 Abliterated |
| Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all | IQ4_NL | 10,73 GiB | Modelos UD-Q4_K_M |
| Qwen4-35B-A3B-Q8_0-NInfer-all | Q8_0 | 20,27 GiB | Modelos Q8_0 |

No se dispone de comparativa con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusividad de motor: los builds estandar de NInfer no pueden leer estos artefactos; la familia de modelo y los formatos `gguf_*` solo existen en NInfer-all.
- Requisito de version: NInfer-all desde el commit `e626020593` o posterior; versiones anteriores no lo soportan.
- Degradacion por cuantizacion: los autores de GSQ-RCO advierten de que Q8_0 puede degradar la salida y no recomiendan tablas de 4 bits bajo ninguna circunstancia.
- Incompatibilidad IQ4_NL con GSQ-RCO: nunca usar la tabla IQ4_NL con los modelos GSQ-RCO.
- No es un modelo autonomo: no genera texto ni responde consultas por si mismo; es un componente auxiliar del motor.
- Espacio en disco: la tabla BF16 ocupa 38,15 GiB adicionales al modelo cuantizado.
- Sesgos, alucinacion y limitaciones de idioma: no disponible en la informacion proporcionada (dependen del modelo base Qwen4-35B-A3B).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las conversiones asociadas pueden tener condiciones adicionales no detalladas en la informacion proporcionada.
- Dependencia de page cache: el rendimiento de lectura desde disco puede depender del estado de la cache del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer upstream: https://github.com/Neroued/ninfer
- Modelo base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Discusion sobre cuantizacion de tablas GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- Modelo base Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Contacto del autor: https://selit.ski/#contact
