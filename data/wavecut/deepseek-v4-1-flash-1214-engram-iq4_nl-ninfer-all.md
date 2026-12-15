# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all

## Resumen

`WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all` es un artefacto cuantizado del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario WaveCut. No es un modelo completo, sino la tabla Engram del modelo convertida al formato NInfer v3: un fichero de 103,32 GiB que contiene las filas de la memoria n-gram (Engram) de los bloques 1 y 14, cuantizadas a IQ4_NL con llama.cpp.

La relevancia de este artefacto es muy acotada: solo funciona en NInfer-all, un fork de NInfer mantenido por el propio autor, y no es compatible con NInfer estándar ni con runtimes convencionales como llama.cpp, vLLM u Ollama. Sirve como componente auxiliar para conversiones de DeepSeek-V4.1-Flash-1214 que no incluyan su propia tabla Engram.

No se dispone de información sobre la arquitectura completa del modelo base, sus parámetros totales, longitud de contexto, idiomas o benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto: tabla Engram de n-gramas, bloques 1 y 14) |
| Parametros totales | no disponible para el modelo base; 196,6B parametros en la tabla Engram |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (filas de 256 valores en bloques de 144 bytes) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v3, solo NInfer-all) |

## Arquitectura y entrenamiento

El artefacto contiene las dos tablas Engram del modelo base: la del bloque 1 (384.006.168 filas) y la del bloque 14 (384.016.682 filas), sumando 768.022.850 filas de 256 valores cada una, es decir, 196,6B parámetros en total. Cada posición de token direcciona 24 filas por bloque mediante n-gramas de 2, 3 y 4 tokens hasheados por cabeza. Las filas se cuantizaron a IQ4_NL con llama.cpp en el commit `b74d39007`, usando `convert_hf_to_gguf.py --ple-only --outtype bf16` y `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl` sin matriz de importancia. Posteriormente, el conversor de NInfer copió las filas al formato `.ninfer`.

La model card indica que DeepSeek reentrenó las tablas Engram para la versión 1214 respecto a la 1017, por lo que este fichero contiene las filas de 1214 y no es intercambiable con la tabla de 1017: cada modelo nombra su tabla por el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`) y NInfer rechaza la tabla del otro. El perfil de filas calientes (345 MB, para `--ngram-residency ram-hot`) es el de la tabla 1017, que la configuración 1214 hashea igual. No se proporciona información sobre datos de entrenamiento, RLHF/DPO ni innovaciones del modelo base.

## Capacidades

- No se dispone de información sobre las capacidades del modelo base en la documentación proporcionada.
- El artefacto en sí solo aporta la tabla Engram (memoria n-gram) para el runtime NInfer-all.
- No hay datos sobre tool calling, agentes, razonamiento, visión, audio ni multilingüismo.
- El artefacto requiere NInfer-all (rama `master` de iamwavecut/ninfer-all); NInfer estándar no puede leerlo.

## Casos de uso

- Conversión de DeepSeek-V4.1-Flash-1214 a NInfer: este fichero se usa como componente Engram cuando una conversión publicada no incluye su propia tabla, tal como se documenta para el artefacto GSQ-RCO IQ2_XXS de Atomic Chat.
- Despliegue local con NInfer-all: usuarios que ejecuten el fork de NInfer pueden cargar la tabla para habilitar la memoria n-gram del modelo en inferencia con residencia en RAM (`--ngram-residency ram-hot`).
- Investigación sobre memorias n-gram en LLM: el artefacto permite estudiar el direccionamiento por n-gramas de 2, 3 y 4 tokens hasheados por cabeza en los bloques 1 y 14.
- Reproducción de cuantizaciones: sirve como referencia para reproducir el pipeline `convert_hf_to_gguf.py --ple-only` + `llama-quantize` a IQ4_NL documentado en el repositorio.
- Integración en pipelines de CI de NInfer-all: el fichero incluye `SHA256SUMS`, `NOTICE`, `LICENSE` y un informe de conversión, lo que facilita la verificación de integridad en automatizaciones.
- Evaluación comparativa de tablas Engram 1017 frente a 1214: al mantener la misma forma y constantes de hash, permite comparar el efecto del reentrenamiento de las tablas en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el fichero ocupa 110.940.717.600 bytes (103,32 GiB), más 345 MB adicionales para el perfil de filas calientes si se usa `--ngram-residency ram-hot`.
- VRAM/RAM: no disponible; el artefacto es una tabla de memoria n-gram y su residencia depende de la configuración de NInfer-all (la opción `ram-hot` sugiere carga en RAM del perfil caliente).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente NInfer-all (GitHub `iamwavecut/ninfer-all` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Contenido | Formato | Compatibilidad | Licencia |
|---|---|---|---|---|
| Este artefacto (1214, IQ4_NL) | Tablas Engram de bloques 1 y 14, 768.022.850 filas, 196,6B parámetros | `.ninfer` v3 | Solo NInfer-all | MIT |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer.all (1017) | Tablas Engram de la release 1017, mismas formas y constantes de hash | `.ninfer` v3 | Solo NInfer-all | MIT |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all | Conversión GSQ-RCO IQ2_XXS que lee sus filas de este fichero | `.ninfer` v3 | Solo NInfer-all | MIT |

No se dispone de información sobre modelos comparables fuera del ecosistema NInfer.

## Limitaciones y advertencias

- No es un modelo autónomo: es una tabla Engram que debe combinarse con el resto de componentes de DeepSeek-V4.1-Flash-1214.
- Solo funciona en NInfer-all; las builds estándar de NInfer no pueden leerlo porque la familia de modelo y los formatos `gguf_*` solo existen en esa rama.
- Incompatible con la tabla Engram de la release 1017: NInfer rechaza la tabla equivocada porque cada modelo la nombra por el SHA-256 de sus filas.
- El perfil de filas calientes proviene de la tabla 1017, no de la 1214, aunque la configuración 1214 hashea igual.
- No se dispone de información sobre sesgos, alucinación, limitaciones de contexto o idioma del modelo base.
- La licencia MIT del artefacto no aclara las condiciones de uso comercial del modelo base DeepSeek-V4.1-Flash-1214, que no se detallan en la información proporcionada.
- El autor solicita patrocinio para costear alquileres de GPU de NInfer-all, lo que indica que el mantenimiento del runtime depende de financiación externa.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer.all
- Conversión GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación de DeepSeek-V4.1 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/deepseek-v41.md#deepseek-v41-flash-1214
- NInfer (upstream): https://github.com/Neroued/ninfer
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Contacto del autor: https://selit.ski/#contact
