# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3

## Resumen

Qwen4-35B-A3B-ngram-table-NInfer-v3 es un artefacto auxiliar publicado por WaveCut para el motor de inferencia NInfer, no un modelo de lenguaje completo. Contiene las tablas n-gram de la capa de embedding por capa (PLE) del modelo Qwen4-35B-A3B empaquetadas en formato propietario `.ninfer` v3, en tres variantes de precision: BF16, Q8_0 e IQ4_NL. Cualquier conversion NInfer de Qwen4-35B-A3B que se publique sin su tabla correspondiente lee sus filas desde uno de estos ficheros.

El modelo base es Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos por token, del que este repositorio solo distribuye los tensores `per_layer_token_embd` copiados byte a byte desde los GGUF de ISTA-DASLab y Unsloth. La tabla alberga 160.003.584 filas de 128 valores (20.500 millones de parametros) organizadas en 16 cabeceras hash sobre los n-gramas de 2 y 3 tokens del contexto; cada token lee las 16 filas que direccionan sus n-gramas.

Su relevancia es practica: permite ejecutar conversiones NInfer de Qwen4-35B-A3B en el motor NInfer-all, que lee las filas desde disco (`--ngram-residency disk`, valor por defecto) sin cargar la tabla en VRAM. El repositorio ocupa 74,2 GB y acumula 77.015 descargas, lo que refleja su uso como dependencia obligatoria de esas conversiones. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de la capa PLE de Qwen4-35B-A3B (16 cabeceras hash sobre n-gramas de 2 y 3 tokens); el modelo base es un transformer MoE |
| Parametros totales | 20.500 millones en la tabla (160.003.584 filas x 128 valores); el modelo base Qwen4-35B-A3B declara 35.000 millones, no verificado en la informacion disponible |
| Parametros activos | No disponible en la informacion proporcionada (el nombre del modelo base sugiere 3.000 millones activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (256 bytes/fila), Q8_0 (136 bytes/fila), IQ4_NL (72 bytes/fila) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (formato propietario de NInfer-all); no es safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una copia byte a byte de los tensores `per_layer_token_embd` de los GGUF de referencia. La tabla BF16 (38,15 GiB, SHA-256 `e777baa9…`) reproduce integramente el fichero `ngram/Qwen4-35B-A3B-ngram-BF16.gguf` de ISTA-DASLab, que a su vez coincide con el checkpoint de Qwen (se compararon los 40.960.917.504 bytes). La tabla IQ4_NL (10,73 GiB, SHA-256 `cd720cc0…`) proviene del segundo shard de las conversiones UD-IQ1_S a UD-Q4_K_XL de Unsloth, y la Q8_0 (20,27 GiB, SHA-256 `3d2a20b5…`) del segundo shard de UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL y Q8_0 del mismo autor.

La geometria es fija: 160.003.584 filas de 128 valores, con 16 cabeceras hash que direccionan los n-gramas de 2 y 3 tokens del contexto, cada cabecera con sus filas en un desplazamiento propio. En ejecucion, cada token lee las 16 filas correspondientes. El motor identifica la tabla requerida mediante constantes hash, formato de fila y SHA-256 de las filas, y avisa si la tabla cargada no es la que el modelo declara. Ninguna conversion publicada declara la tabla BF16, por lo que con ella aparece ese aviso.

## Capacidades

- Almacenamiento y suministro de las filas PLE que necesitan las conversiones NInfer de Qwen4-35B-A3B para funcionar.
- Lectura selectiva de 16 filas por token desde disco, sin cargar la tabla en memoria de GPU.
- Compatibilidad con cualquier tabla de la misma geometria y constantes hash, en cualquiera de los tres formatos de fila.
- Verificacion de integridad mediante SHA-256 de las filas y ficheros `SHA256SUMS`.
- No aporta por si mismo generacion de texto, razonamiento, codigo, vision ni tool calling: esas capacidades dependen del modelo base Qwen4-35B-A3B, no verificadas en la informacion disponible.
- Requiere builds de NInfer-all (rama `master`), no los builds estandar de NInfer.

## Casos de uso

- Despliegue de Qwen4-35B-A3B con NInfer-all: cualquier conversion NInfer del modelo que se publique sin tabla lee sus filas de este repositorio; sin el, el motor no arranca correctamente.
- Ejecucion en GPU con VRAM ajustada: al residir la tabla en disco y no en VRAM, permite servir el modelo en tarjetas donde la tabla completa no cabria, a costa de espacio en disco y presion sobre la cache de paginas.
- Servicio de inferencia en un solo RTX 3090: la medicion publicada con GSQ-RCO IQ3_S, KV en BF16 y todos los expertos en GPU alcanza 169-171 tok/s en decodificacion sin drafts.
- Validacion de integridad en pipelines de despliegue: comprobar los SHA-256 de las filas y de `SHA256SUMS` antes de publicar una conversion evita servir tablas corruptas o de geometria incorrecta.
- Reproduccion de resultados: la tabla BF16 permite replicar exactamente la perplejidad de referencia (5,044166 sobre el corpus `perplexity-1m` de 1.044.551 tokens) en experimentos de evaluacion.
- Archivado y auditoria de conversiones: conservar la tabla junto a su informe de conversion permite auditar que filas exactas consumio una conversion historica.
- Ahorro de disco en entornos con restricciones: la variante IQ4_NL (10,73 GiB) reduce el espacio frente a los 38,15 GiB de BF16, aunque el autor la desaconseja.

## Benchmarks y rendimiento

Mediciones publicadas para GSQ-RCO IQ3_S en una RTX 3090 (335 W), release 2026-12-07.2, KV en BF16, todos los expertos en GPU y tabla leida desde fichero:

| Metrica | BF16 | Q8_0 | IQ4_NL |
|---|---:|---:|---:|
| Perplejidad (`perplexity-1m`, 1.044.551 tokens) | 5,044166 | 5,044284 | 5,044783 |
| Diferencia respecto a BF16 (IC 95%, 496 ventanas) | — | +0,002% ± 0,042% | +0,012% ± 0,049% |
| Decodificacion sin drafts (tok/s), dos ejecuciones | 169,0 / 171,0 | no disponible | no disponible |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM: la tabla no ocupa VRAM en el modo por defecto (`--ngram-residency disk`); el consumo lo determina el modelo base y la KV cache, no este repositorio.
- Disco: 38,15 GiB para BF16, 20,27 GiB para Q8_0 y 10,73 GiB para IQ4_NL, mas el tamano de la conversion del modelo que la acompania (repositorio completo: 74,2 GB).
- GPU recomendadas: la unica medicion publicada usa una RTX 3090; no hay datos para A100, H100 ni otras tarjetas en la informacion disponible.
- Cabe en GPU de consumo: si, en el sentido de que la tabla no consume VRAM; la viabilidad depende del modelo base, no verificado.
- Despliegue: exclusivamente NInfer-all (rama `master`, commit `e626020593` o posterior); los builds estandar de NInfer no leen estos ficheros. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 169-171 tok/s en decodificacion sin drafts con GSQ-RCO IQ3_S en RTX 3090; no hay datos de throughput con otras configuraciones.

## Comparativa con modelos similares

| Artefacto | Formato de fila | Tamano | Perplejidad | Licencia |
|---|---|---:|---:|---|
| Tabla BF16 (este repo) | BF16, 256 B/fila | 38,15 GiB | 5,044166 | Apache 2.0 |
| Tabla Q8_0 (este repo) | Q8_0, 136 B/fila | 20,27 GiB | 5,044284 | Apache 2.0 |
| Tabla IQ4_NL (este repo) | IQ4_NL, 72 B/fila | 10,73 GiB | 5,044783 | Apache 2.0 |

No hay otros repositorios de tablas n-gram para Qwen4-35B-A3B identificados en la informacion disponible; las alternativas comparables son las tres variantes de este mismo repositorio.

## Limitaciones y advertencias

- No es un modelo utilizable de forma autonoma: sin una conversion NInfer de Qwen4-35B-A3B y el motor NInfer-all, el repositorio no produce inferencia.
- Solo funciona con NInfer-all; los builds estandar de NInfer no reconocen la familia de modelo ni los formatos `gguf_*`.
- La tabla IQ4_NL no debe usarse nunca con los modelos GSQ-RCO: sus autores la cuantizaron contra la tabla BF16 y advierten de degradacion de salida, ademas de desaconsejar tablas de 4 bits en cualquier caso.
- La tabla Q8_0 puede degradar la salida segun los autores de los modelos GSQ-RCO; solo se recomienda cuando el espacio en disco es realmente escaso.
- La tabla BF16 es la unica recomendada, pero ninguna conversion publicada la declara, por lo que el motor emite un aviso al usarla.
- El rendimiento depende de la cache de paginas del sistema: con la tabla en disco, la primera lectura tras desalojar las paginas penaliza la latencia (las mediciones de tok/s se tomaron con las paginas desalojadas previamente).
- La informacion sobre sesgos, alucinacion, idiomas y contexto del modelo base no esta disponible en la documentacion de este repositorio y debe consultarse en la model card de Qwen4-35B-A3B.
- El repositorio incluye una solicitud de patrocinio del autor; no afecta a la licencia Apache 2.0, que permite uso comercial con atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all (rama `master`): https://github.com/iamwavecut/ninfer-all
- Commit de referencia `e626020593`: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Discusion sobre cuantizacion de la tabla (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14
- Conversion UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Conversion GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3
- Conversion GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3
- Conversion UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Conversion NVFP4 Abliterated: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3
- Conversion UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Conversion Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
