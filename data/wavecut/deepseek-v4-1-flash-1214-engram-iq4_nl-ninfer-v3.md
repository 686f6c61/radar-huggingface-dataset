# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3 es un artefacto de cuantización publicado por WaveCut que contiene la tabla Engram del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) en formato NInfer v3, un formato propietario asociado al motor de inferencia NInfer-all. No es un modelo completo, sino un componente auxiliar: la tabla de n-gramas que los bloques Engram (bloques 1 y 14) consultan durante la inferencia para añadir memoria explícita de n-gramas de tokens.

El artefacto contiene 768.022.850 filas de 256 valores cada una (196.600 millones de parámetros) cuantizadas a IQ4_NL mediante llama.cpp, empaquetadas en un único fichero `.ninfer` de 103,32 GiB. Su propósito es servir como tabla de lectura externa (`--ngram-table`) para conversiones NInfer de DeepSeek-V4.1-Flash-1214 que no incluyan la tabla Engram, como la variante GSQ-RCO IQ2_XXS del mismo autor.

Es relevante porque DeepSeek rediseñó las tablas Engram para la revisión 1214 del modelo, de modo que las tablas de la revisión 1017 no son compatibles: cada modelo identifica su tabla por el SHA-256 de las filas y NInfer rechaza la tabla equivocada. Este artefacto proporciona las filas correctas para la revisión 1214.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram de n-gramas (2-, 3- y 4-gramas) para bloques 1 y 14 de DeepSeek-V4.1-Flash-1214 |
| Parametros totales | 196,6 mil millones (768.022.850 filas × 256 valores) |
| Parametros activos | no disponible (no es un modelo MoE completo; es un componente de tabla) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `--max-context 32768`) |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v3); el origen GGUF se convirtió con llama.cpp |

## Arquitectura y entrenamiento

El artefacto no es un transformer completo, sino la tabla Engram del modelo base DeepSeek-V4.1-Flash-1214. Los dos bloques Engram del modelo (bloques 1 y 14) añaden filas de su propia tabla: los 2-, 3- y 4-gramas que terminan en una posición, con hash por cabeza de atención, direccionan 24 filas por token en cada bloque. Este fichero contiene ambas tablas unificadas: 384.006.168 filas del primer bloque seguidas de 384.016.682 del segundo, totalizando 768.022.850 filas de 256 valores.

La cuantización se realizó partiendo de la release 1214: las tablas pasaron por llama.cpp en el commit `b74d39007` (`convert_hf_to_gguf.py --ple-only --outtype bf16` y después `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl ... IQ4_NL`, sin matriz de importancia), y el conversor de NInfer copió las filas al formato `.ninfer`. El perfil de filas calientes (`engram-broad-v1.hot`, 345 MB) se hereda de la tabla 1017 y se verificó contra el hash Engram de la revisión 1214. El componente `engram` del artefacto registra los bloques, sus recuentos de filas, el formato y el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`).

## Capacidades

- Tabla de memoria de n-gramas (2-, 3- y 4-gramas) para los bloques Engram 1 y 14 de DeepSeek-V4.1-Flash-1214.
- Resolución de filas por hash por cabeza de atención: 24 filas por token en cada bloque (48 filas por token en total).
- Perfil de filas calientes (`engram-broad-v1.hot`) para residencia selectiva en RAM (`--ngram-residency ram-hot`).
- Compatibilidad exclusiva con la revisión 1214 del modelo: NInfer rechaza la tabla si el SHA-256 de las filas no coincide.
- No es un modelo generativo por sí mismo: no genera texto, código ni razonamiento de forma autónoma; requiere el modelo base y el motor NInfer-all.
- No soporta tool calling, agentes ni capacidades multilingües propias (dependen del modelo base, no de este artefacto).

## Casos de uso

- Inferencia de DeepSeek-V4.1-Flash-1214 en NInfer-all: se descarga junto al artefacto del modelo (por ejemplo, la variante GSQ-RCO IQ2_XXS) y se pasa con `--ngram-table` a `ninfer-serve`, que sin la tabla rechaza el arranque.
- Despliegue en equipos con SSD y RAM limitada: con la residencia por defecto en disco, el motor lee las 48 filas por token desde el fichero a través de la caché de páginas del sistema operativo, de modo que la tabla puede residir en cualquier SSD.
- Servidores con RAM abundante: `--ngram-residency ram` carga la tabla completa en memoria para eliminar la latencia de lectura desde disco.
- Servidores con RAM intermedia: `--ngram-residency ram-hot` mantiene en RAM las filas mejor rankeadas por el perfil de filas calientes, hasta el límite fijado por `--ngram-ram-mib` (4.096 MiB por defecto).
- Reproducción de la conversión: el artefacto incluye el informe de conversión, `SHA256SUMS`, `NOTICE` y `LICENSE`, lo que permite verificar la integridad de las filas y auditar el proceso.
- Integración en pipelines de evaluación de modelos cuantizados: al ser un componente separado, permite sustituir o verificar la tabla Engram sin redistribuir los pesos completos del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 103,32 GiB para el fichero `.ninfer` (110.940.717.600 bytes), más 345 MB para el perfil de filas calientes.
- VRAM: no disponible; el artefacto es una tabla de lectura externa y no requiere cargarse íntegramente en VRAM. La memoria depende de la residencia elegida: disco (por defecto), `ram-hot` (hasta `--ngram-ram-mib`, 4.096 MiB por defecto) o `ram` (tabla completa en RAM).
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo de conversión usa `--device cpu` y el motor admite `--expert-residency host`.
- Cabe en GPU de consumo: no disponible; el requisito real es espacio en SSD y, opcionalmente, RAM del sistema.
- Opciones de despliegue: NInfer-all (rama `master` de `iamwavecut/ninfer-all`) mediante `ninfer-serve`; las builds estándar de NInfer no pueden leerlo, ya que la familia de modelo y los formatos `gguf_*` solo existen en esa línea.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Revisión del modelo | Filas | Cuantización | Tamaño | Licencia |
|---|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3 (este) | 1214 | 768.022.850 | IQ4_NL | 103,32 GiB | MIT |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 | 1017 | no disponible | IQ4_NL | no disponible | no disponible |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3 | 1214 | no disponible (modelo completo) | IQ2_XXS | no disponible | no disponible |

La tabla de la revisión 1017 tiene la misma forma y constantes de hash, pero las filas son distintas porque DeepSeek reentrenó las tablas Engram para la revisión 1214; NInfer rechaza la tabla cruzada. La variante GSQ-RCO IQ2_XXS es un artefacto de modelo completo que consume este fichero como tabla externa.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base DeepSeek-V4.1-Flash-1214 y el motor NInfer-all no puede ejecutarse ni generar texto.
- Incompatibilidad estricta con la revisión 1017: el SHA-256 de las filas hace que NInfer rechace la tabla si no corresponde a la revisión 1214.
- Las builds estándar de NInfer no pueden leer el artefacto; se requiere la rama `master` de `iamwavecut/ninfer-all`.
- El perfil de filas calientes se hereda de la tabla 1017 y solo se verificó contra el hash Engram de la revisión 1214; su optimalidad para la revisión 1214 no está documentada.
- La cuantización IQ4_NL se realizó sin matriz de importancia, lo que puede introducir pérdida de precisión en las filas frente a una cuantización con importancia.
- La licencia MIT del artefacto no aclara las condiciones de uso del modelo base DeepSeek-V4.1-Flash-1214, que deben consultarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- No hay información sobre idiomas soportados ni sobre sesgos o riesgo de alucinación específicos de este componente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all (rama master): https://github.com/iamwavecut/ninfer-all
- Documentación DeepSeek-V4.1 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/deepseek-v41.md#deepseek-v41-flash-1214
- Perfil de filas calientes: https://github.com/iamwavecut/ninfer-all/blob/master/docs/deepseek-v41.md#the-hot-row-profile
- Tabla de la revisión 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Artefacto GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
