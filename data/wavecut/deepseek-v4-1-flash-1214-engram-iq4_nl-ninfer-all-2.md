# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all es un artefacto de cuantización publicado por WaveCut (usuario de Hugging Face) sobre el modelo base DeepSeek-V4.1-Flash-1214 de deepseek-ai. No es un modelo completo: contiene únicamente la tabla Engram del modelo, es decir, las dos matrices de embeddings n-gram (bloques 1 y 14) que DeepSeek-V4.1-Flash-1214 utiliza para direccionar representaciones asociadas a n-gramas de tokens. El fichero resultante pesa 110,9 GB e implementa 196.600 millones de parámetros en formato IQ4_NL.

El artefacto En formato NInfer v3 está pensado para ser cargado junto a las conversiones NInfer de los pesos del modelo que omiten la tabla Engram, de modo que el runtime pueda resolver las filas de n-gramas sin duplicar el resto de los tensores. El autor incluye las filas por separado para que las conversiones de cuantización publicadas por ISTA-DASLab, Atomic Chat y OpenUncensored puedan compartir este único fichero de tabla en lugar de replicarlo.

Su relevancia ahora: DeepSeek retrenó las tablas Engram en la release 1214, de modo que la tabla de la release 1017 (misma forma y mismos hashes, pero con otro SHA-256 de filas) es rechazada por NInfer. Este artefacto es la tabla correcta para la release 1214 y solo funciona con el fork NInfer-all (`iamwavecut/ninfer-all`), en concreto con el build compatible 2026-12-17.4 o posterior; el NInfer upstream no reconoce la familia de modelo ni los formatos `gguf_*` empleados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tabla Engram (embeddings n-gram direccionados por hash), dos bloques: bloque 1 y bloque 14 |
| Parámetros totales | 196.600.000.000 (196,6 B) en la tabla; el modelo base completo no se detalla en la información disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL (bloques de 144 bytes por fila de 256 valores) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v3), un único fichero `DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-ninfer-v3.ninfer` |

## Arquitectura y entrenamiento

El artefacto no es un transformer completo, sino el componente Engram del modelo DeepSeek-V4.1-Flash-1214. Cada uno de los dos bloques Engram (bloques 1 y 14) añade filas propias a su tabla: los n-gramas de 2, 3 y 4 tokens que terminan en una posición se hashean por cabeza de atención y direccionan 24 filas por token en cada bloque. El fichero contiene ambas tablas: 384.006.168 filas del primer bloque y 384.016.682 del segundo, para un total de 768.022.850 filas de 256 valores cada una (196,6 B parámetros) en bloques IQ4_NL de 144 bytes por fila.

El proceso de derivación parte de la tabla original del modelo 1214, que pasó por llama.cpp en el commit `b74d39007` con `convert_hf_to_gguf.py --ple-only --outtype bf16` y posteriormente `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl ... IQ4_NL` sin matriz de importancia. Después, el conversor de NInfer copió las filas al formato `.ninfer`. El fichero incluye un perfil de filas calientes (*hot-row profile*) de 345 MB para la opción `--ngram-residency ram-hot`, que ordena las filas según los n-gramas de tokens que las direccionan, calculado únicamente a partir de texto. El componente `engram` registra los bloques, sus conteos de filas, el formato y el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`), que NInfer compara para validar la tabla y rechazar la correspondiente a la release 1017.

La diferencia principal respecto a la tabla 1017 es que DeepSeek retrenó las tablas Engram para la release 1214: las formas y las constantes de hash son las mismas, pero cada modelo identifica su tabla propia mediante el SHA-256 de las filas. La configuración de filas calientes de 1214 y la de 1017 coinciden en cómo hashean los n-gramas.

## Capacidades

- El artefacto no ejecuta por sí mismo generación, razonamiento ni ninguna tarea de modelo: es una tabla de embeddings n-gram direccionada por hash.
- Soporte de n-gramas de 2, 3 y 4 tokens que terminan en una posición, hasheados por cabeza.
- 24 filas por token direccionadas en cada uno de los dos bloques Engram.
- Carga compatible con el perfil de filas calientes (`--ngram-residency ram-hot`) para acelerar la residencia en memoria.
- Validación por SHA-256 de las filas que permite a NInfer rechazar tablas de otra release.
- No tiene soporte de tool calling, agentes, visión, audio ni capacidades multilingües propias; estas dependen del modelo base y no se detallan en la información disponible.

## Casos de uso

- Cuantizaciones de DeepSeek-V4.1-Flash-1214 sin tabla Engram: cuando una conversión NInfer del modelo completo omite la tabla Engram, este fichero se carga como componente `engram` para resolver las filas de n-gramas. Es el caso documentado para las conversiones IQ1_M de ISTA-DASLab, IQ2_XXS de Atomic Chat y la edición Uncensored de OpenUncensored.
- Ejecución local de DeepSeek-V4.1-Flash-1214 con NInfer-all: el runtime del fork (`ghcr.io/iamwavecut/ninfer-all` o build 2026-12-17.4) consume este `.ninfer` junto con los pesos cuantizados para servir inferencia en hardware propio o alquilado.
- Despliegue por Docker: el artefacto está testeado para la imagen `ghcr.io/iamwavecut/ninfer-all`, lo que permite empaquetarlo en un contenedor reproducible para servicios internos de inferencia.
- Reproducción de la release 1214 en lugar de la 1017: si un pipeline o un benchmark necesita la tabla Engram retrenada de diciembre de 2026, este es el fichero correcto; NInfer rechaza automáticamente la tabla 1017 por el SHA-256 de filas.
- Optimización de residencia en memoria con `--ngram-residency ram-hot`: el perfil de filas calientes de 345 MB permite cargar en RAM únicamente las filas que más n-gramas de texto direccionan, reduciendo el coste de memoria de una tabla de 196,6 B parámetros.
- Investigación sobre embeddings n-gram con hash: la estructura documentada (n-gramas de 2–4 tokens, hash por cabeza, 24 filas por token) permite analizar cómo DeepSeek incorpora asociaciones n-gram en dos bloques del modelo.
- Distribución separada de artefactos: al publicar la tabla como fichero independiente, varias cuantizaciones del modelo pueden compartirla en lugar de empaquetarla varias veces, lo que simplifica la gestión de repositorios de pesos de 100 GB o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del fichero: 110.940.717.600 bytes (103,32 GiB) en IQ4_NL. La VRAM/RAM necesaria para cargarlo completo es del orden de 104 GiB, más el resto de pesos del modelo DeepSeek-V4.1-Flash-1214.
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB) de forma íntegra; requiere GPU de servidor tipo A100 80 GB (insuficiente en una sola unidad) o H100 80 GB, o bien memoria de sistema combinada.
- Alternativa de memoria reducida mediante `--ngram-residency ram-hot` con el perfil de filas calientes de 345 MB, que reduce la residente de la tabla a cambio de paginar el resto de filas.
- Opciones de despliegue documentadas: NInfer-all (fork `iamwavecut/ninfer-all`), build compatible 2026-12-17.4, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no lo soporta. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.
- El autor indica que paga alquileres de GPU para probar NInfer-all (cientos de dólares al mes) y busca patrocinadores, lo que sugiere entorno de pruebas con GPU alquiladas de gran memoria.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tabla Engram | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Este fichero: DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all | DeepSeek-V4.1-Flash-1214 | 1214, IQ4_NL, 768.022.850 filas, 196,6 B | `.ninfer` v3 | MIT | NInfer-all (fork) |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all (1017) | DeepSeek-V4.1-Flash-1017 | 1017, filas IQ4_NL de ISTA-DASLab | `.ninfer` v3 | no disponible en esta ficha | NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all | DeepSeek-V4.1-Flash-1214 | sin tabla: lee sus filas de este fichero | NInfer (modelo cuantizado IQ1_M) | no disponible en esta ficha | NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | DeepSeek-V4.1-Flash-1214 | sin tabla: lee sus filas de este fichero | NInfer (modelo cuantizado IQ2_XXS) | no disponible en esta ficha | NInfer-all |

No se dispone de comparativas de rendimiento (benchmarks) entre estas variantes en la información proporcionada. La diferencia funcional conocida es la compatibilidad: la tabla 1017 y la tabla 1214 tienen la misma forma y constantes de hash, pero cada modelo legitima su tabla por el SHA-256 de filas, de modo que NInfer rechaza la que no corresponde.

## Limitaciones y advertencias

- Este artefacto no es un modelo utilizable de forma autónoma: no genera texto ni responde consultas por sí solo. Necesita los pesos del modelo DeepSeek-V4.1-Flash-1214 en una conversión NInfer que omita la tabla Engram.
- Dependencia estricta de NInfer-all (fork `iamwavecut/ninfer-all`, build 2026-12-17.4 o compatible). El NInfer upstream no reconoce la familia de modelo ni los formatos `gguf_*`, por lo que la carga falla fuera de ese fork.
- Incompatibilidad con la tabla 1017: aunque tenga la misma forma, NInfer rechaza el fichero al no coincidir el SHA-256 de filas de la release 1214.
- Licencia MIT: no es el modelo base sino el artefacto de tabla; el uso comercial del modelo completo depende de la licencia del base_model DeepSeek-V4.1-Flash-1214, que no se detalla aquí.
- Tamaño elevado (103,32 GiB) para una sola tabla de embeddings; sin `--ngram-residency ram-hot` no hay reducción demostrada.
- No se documentan idiomas soportados ni evaluación de sesgos, alucinación o robustez para este componente; son propiedades del modelo base y no se han publicado en la información disponible.
- Dependencia de un build concreto del runtime: actualizaciones de NInfer-all pueden alterar el formato v3 o el manejo de `gguf_*`.
- El repositorio declara 138.596 descargas y 2 likes en el momento de la consulta; el proyecto NInfer-all depende de financiación del autor para sus pruebas, lo que implica riesgo de mantenimiento a largo plazo.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork del autor): https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
- Tabla Engram 1017 (predecesora): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Conversión IQ1_M de ISTA-DASLab: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Conversión IQ2_XXS de Atomic Chat: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Edición Uncensored IQ2_XXS de OpenUncensored: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Commit de llama.cpp empleado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Contacto de patrocinio del autor: https://selit.ski/#contact
