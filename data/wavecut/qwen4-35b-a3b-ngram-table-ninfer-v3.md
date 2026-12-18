# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3

## Resumen

`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3` no es un modelo de lenguaje en sentido estricto, sino un artefacto auxiliar de inferencia: la tabla n-gram del embedding por capa (PLE, *per-layer embedding*) de Qwen4-35B-A3B, empaquetada en formato NInfer v3 para el motor NInfer-all. Contiene 160.003.584 filas de 128 valores (aproximadamente 20,5 mil millones de parametros) organizadas en 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto, y cada token lee las 16 filas que direccionan sus n-gramas.

El artefacto lo publica el usuario WaveCut y deriva de los GGUF de ISTA-DASLab (`Qwen4-35B-A3B-GSQ-RCO-GGUF`) y de Unsloth (`Qwen4-35B-A3B-GGUF`), copiando byte a byte los tensores `per_layer_token_embd` de la tabla BF16 original. Su relevancia practica es que cualquier conversion NInfer de Qwen4-35B-A3B publicada sin su tabla lee las filas de uno de estos ficheros, de modo que este repositorio cubre esa dependencia para toda la familia de cuantizaciones del modelo.

Se distribuye en tres formatos de fila (BF16 de 38,15 GiB, Q8_0 de 20,27 GiB e IQ4_NL de 10,73 GiB) bajo licencia Apache 2.0. El motor lee 16 filas por token desde disco (`--ngram-residency disk`, valor por defecto) y nunca carga la tabla en memoria de GPU, por lo que el coste de una tabla mayor es espacio en disco y cache de paginas, no VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram del embedding por capa (PLE) de Qwen4-35B-A3B; 16 cabezas hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 20,5B en la tabla (160.003.584 filas x 128 valores) |
| Parametros activos | 16 filas leidas por token (equivalente a 16 x 128 valores por token) |
| Longitud de contexto | No disponible (depende del modelo Qwen4-35B-A3B que la consume) |
| Tipos de cuantizacion | BF16 (38,15 GiB), Q8_0 (20,27 GiB), IQ4_NL (10,73 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF; tamano del repo 74,2 GB |

## Arquitectura y entrenamiento

El fichero no es un modelo entrenado de forma autonoma, sino una extraccion de los tensores `per_layer_token_embd` de la tabla BF16 publicada por ISTA-DASLab (`ngram/Qwen4-35B-A3B-ngram-BF16.gguf`) y de las releases GGUF de Unsloth, copiados byte a byte. La tabla se estructura en 160.003.584 filas de 128 valores, con 16 cabezas hash que mapean los n-gramas de 2 y 3 tokens del contexto a filas concretas, cada cabeza con su propio desplazamiento. En cada paso de decodificacion, el motor lee las 16 filas direccionadas por los n-gramas activos.

El formato empleado es NInfer v3, especifico del fork NInfer-all (rama `master` de `iamwavecut/ninfer-all`), no soportado por NInfer upstream: la familia de modelo y los formatos `gguf_*` solo existen en ese fork. La version minima compatible es el commit `e626020593` y la build de release `2026-12-17.4`. El acceso a disco es el modo por defecto (`--ngram-residency disk`), con 16 filas por token, sin carga de la tabla en VRAM.

## Capacidades

- Proporciona la tabla n-gram requerida por las conversiones NInfer de Qwen4-35B-A3B que no la incluyen.
- Tres formatos de fila seleccionables segun espacio en disco: BF16 (recomendado, filas originales bit a bit), Q8_0 (solo con poco disco) e IQ4_NL (desaconsejado).
- Lectura bajo demanda desde disco: 16 filas por token, sin residencia en GPU.
- Compatible con los artefactos de la familia Qwen4-35B-A3B publicados por WaveCut (UD-IQ1_S, GSQ-RCO IQ2_S, GSQ-RCO IQ3_S, UD-IQ4_XS, NVFP4 Abliterated, UD-Q4_K_M, Q8_0).
- No genera texto, no razona, no soporta tool calling ni agentes por si mismo: es una dependencia de inferencia.

## Casos de uso

- Ejecucion de Qwen4-35B-A3B en NInfer-all: el caso principal. Cualquier conversion NInfer del modelo publicada sin tabla lee sus filas de este repositorio, por lo que instalarlo es requisito para arrancar la inferencia.
- Despliegue con presupuesto de disco ajustado: usar la variante Q8_0 (20,27 GiB frente a 38,15 GiB en BF16) cuando el almacenamiento es la restriccion y la degradacion de salida es aceptable.
- Reproduccion bit a bit de resultados: la variante BF16 contiene las filas originales sin perdida, adecuada para validar conversiones o comparar cuantizaciones contra la referencia de ISTA-DASLab.
- Uso con modelos GSQ-RCO: los autores de GSQ-RCO cuantizaron contra la tabla BF16 y advierten de que Q8_0 puede degradar la salida y de que las tablas de 4 bits no deben usarse en ningun caso; con esos modelos hay que emplear BF16.
- Servidores con GPU limitada: al no cargarse la tabla en VRAM, el modelo Qwen4-35B-A3B puede servirse en GPUs con poca memoria siempre que haya disco rapido y cache de paginas suficiente.
- Integracion en pipelines de evaluacion: permite montar el mismo modelo base con distintas tablas (BF16, Q8_0, IQ4_NL) y medir el impacto de la cuantizacion de la tabla n-gram en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona diferencias medidas entre formatos de tabla en una seccion `#measurements`, pero los valores no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: la tabla no se carga en GPU (`--ngram-residency disk`); el consumo de VRAM corresponde al modelo Qwen4-35B-A3B y a su cuantizacion, no a este artefacto.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del modelo Qwen4-35B-A3B que consuma la tabla.
- GPU de consumo: no se especifica compatibilidad; el requisito real es el del modelo base cuantizado.
- Almacenamiento: 38,15 GiB (BF16), 20,27 GiB (Q8_0) o 10,73 GiB (IQ4_NL); el repo completo ocupa 74,2 GB.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no lo soporta.
- Latencia y throughput: no disponibles; dependen del acceso a disco y de la cache de paginas del sistema.

## Comparativa con modelos similares

| Artefacto | Formato / tamano | Uso previsto | Licencia |
|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3 (este) | NInfer v3; BF16 38,15 GiB, Q8_0 20,27 GiB, IQ4_NL 10,73 GiB | Tabla n-gram para conversiones NInfer de Qwen4-35B-A3B | Apache 2.0 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | GGUF; tabla BF16 `ngram/Qwen4-35B-A3B-ngram-BF16.gguf` | Modelos GSQ-RCO con tabla incluida | No disponible en la informacion proporcionada |
| unsloth/Qwen4-35B-A3B-GGUF | GGUF | Releases GGUF de Qwen4-35B-A3B con tabla BF16 | No disponible en la informacion proporcionada |
| WaveCut/Qwen4-35B-A3B-*-NInfer-all (UD-IQ1_S, GSQ-RCO IQ2_S/IQ3_S, UD-IQ4_XS, NVFP4 Abliterated, UD-Q4_K_M, Q8_0) | NInfer-all | Modelos cuantizados que referencian una de las tablas de este repo | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo Qwen4-35B-A3B y el motor NInfer-all no tiene utilidad.
- Solo funciona en NInfer-all; las builds estandar de NInfer no pueden leerlo.
- La variante Q8_0 puede degradar la salida segun los autores de GSQ-RCO, que la desaconsejan salvo falta de disco.
- La variante IQ4_NL no debe usarse nunca con los modelos GSQ-RCO; con el resto, solo si Q8_0 tampoco cabe.
- El acceso desde disco introduce dependencia de la velocidad de almacenamiento y de la cache de paginas; no se han publicado cifras de latencia.
- El autor solicita patrocinio para cubrir el alquiler de GPU de NInfer-all; no afecta a la licencia, pero indica que el mantenimiento del fork depende de financiacion externa.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no disponibles para este artefacto (corresponden al modelo base Qwen4-35B-A3B).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit compatible: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Pagina de releases: https://github.com/iamwavecut/ninfer-all/releases
- Modelo base GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Discusion sobre cuantizacion de la tabla: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- Modelo base Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Artefactos WaveCut relacionados: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
