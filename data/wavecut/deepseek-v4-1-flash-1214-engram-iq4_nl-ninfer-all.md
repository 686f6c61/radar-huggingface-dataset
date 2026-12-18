# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un artefacto derivado: la tabla Engram del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, cuantizada a IQ4_NL y empaquetada en formato NInfer v3 para NInfer-all, un fork de NInfer mantenido por WaveCut. La tabla Engram es un componente de memoria de n-gramas que el modelo base consulta durante la inferencia; sin ella, las conversiones de DeepSeek-V4.1-Flash-1214 publicadas en NInfer no pueden resolver sus filas.

El archivo contiene las dos tablas Engram del modelo (bloques 1 y 14), con un total de 768.022.850 filas de 256 valores cada una, lo que equivale a unos 196.600 millones de parámetros en bloques IQ4_NL de 144 bytes por fila. El artefacto pesa 110.940.717.600 bytes (103,32 GiB) y solo funciona con NInfer-all, no con compilaciones estándar de NInfer.

Su relevancia es de nicho: interesa a quienes despliegan DeepSeek-V4.1-Flash-1214 en NInfer-all y necesitan la tabla Engram correspondiente a la release 1214, que DeepSeek reentrenó respecto a la release 1017 y que NInfer valida mediante el SHA-256 de las filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram (memoria de n-gramas) del modelo DeepSeek-V4.1-Flash-1214; arquitectura del modelo base no disponible |
| Parametros totales | 196.600 millones en la tabla Engram (768.022.850 filas x 256 valores) |
| Parametros activos | 24 filas por token en cada uno de los dos bloques Engram (no es MoE en sentido estricto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF |
| Tamano del artefacto | 110.940.717.600 bytes (103,32 GiB) |
| Bloques Engram | 2 (bloques 1 y 14): 384.006.168 y 384.016.682 filas |
| Perfil hot-row | 345 MB (`--ngram-residency ram-hot`) |
| SHA-256 de las filas | `7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e` |
| Runtime requerido | NInfer-all (fork `iamwavecut/ninfer-all`, build 2026-12-17.4) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: extrae y cuantiza la tabla Engram del modelo DeepSeek-V4.1-Flash-1214. Cada uno de los dos bloques Engram (bloques 1 y 14) añade filas a su propia tabla: los n-gramas de 2, 3 y 4 tokens que terminan en una posición se hashean por cabeza de atención y direccionan 24 filas por token en cada bloque. El archivo combina ambas tablas en un único componente: primero las 384.006.168 filas del bloque 1 y después las 384.016.682 del bloque 14.

El proceso de conversión pasó por llama.cpp en el commit `b74d39007` (`convert_hf_to_gguf.py --ple-only --outtype bf16` y `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl ... IQ4_NL`, sin matriz de importancia), y después el conversor de NInfer copió las filas al formato `.ninfer` con la receta `deepseek_v41_gguf` y el componente `engram`. El perfil hot-row se tomó de la tabla 1017: ordena las filas según los n-gramas de tokens que las direccionan, contados solo a partir de texto, y la configuración 1214 hashea igual que la 1017. Respecto a la tabla 1017 (filas IQ4_NL de ISTA-DASLab), DeepSeek reentrenó las tablas Engram para la release 1214; la forma y las constantes de hash son las mismas, pero cada modelo nombra su tabla por el SHA-256 de las filas y NInfer rechaza la tabla equivocada.

## Capacidades

- El artefacto en sí no genera texto ni razona: es un componente de memoria de n-gramas que el modelo base consulta durante la inferencia.
- Proporciona las filas Engram de la release 1214 de DeepSeek-V4.1-Flash-1214, necesarias para que las conversiones NInfer de ese modelo sin tabla propia funcionen.
- Soporta el modo de residencia `ram-hot` mediante un perfil de 345 MB que prioriza las filas más consultadas.
- Integración exclusiva con NInfer-all: las compilaciones estándar de NInfer no reconocen la familia de modelo ni los formatos `gguf_*` de esta línea.
- Las capacidades del modelo base (generación, código, tool calling, multilingüismo, etc.) no están documentadas en la información disponible.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1214 en NInfer-all: este artefacto aporta la tabla Engram que el runtime necesita para resolver las consultas de n-gramas del modelo; se carga junto al resto de componentes del modelo.
- Uso conjunto con conversiones sin tabla: las conversiones NInfer de DeepSeek-V4.1-Flash-1214 publicadas sin su tabla (por ejemplo, la GSQ-RCO IQ2_XXS de Atomic Chat) leen sus filas de este archivo, por lo que es un requisito para completar ese despliegue.
- Inferencia con memoria limitada: el perfil hot-row de 345 MB permite el modo `--ngram-residency ram-hot`, que mantiene en RAM solo las filas más direccionadas por n-gramas de texto y reduce la presión de memoria frente a cargar las 768 millones de filas completas.
- Reproducción de la conversión: el repositorio incluye el informe de conversión y los comandos exactos (`tools.convert --recipe deepseek_v41_gguf --components engram`), útil para auditar o replicar el proceso de cuantización a IQ4_NL.
- Verificación de integridad en pipelines de despliegue: el SHA-256 de las filas (`7deeffdb...`) y el archivo `SHA256SUMS` permiten comprobar que la tabla corresponde a la release 1214 y no a la 1017 antes de arrancar el servidor.
- Investigación sobre memoria de n-gramas: el artefacto documenta el tamaño y la estructura de las tablas Engram del modelo (dos bloques, hashing por cabeza, 24 filas por token), lo que sirve para estudiar el coste de memoria de esta técnica en modelos de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 110,9 GB para el archivo `.ninfer` (103,32 GiB), más 345 MB adicionales para el perfil hot-row si se usa `ram-hot`.
- VRAM/RAM: no disponible en la información proporcionada; el artefacto se convirtió con `--device cpu` y el modo `ram-hot` sugiere que parte de la tabla puede residir en RAM del sistema en lugar de VRAM.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, build 2026-12-17.4), disponible en sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer no lo soportan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Release | Formato | Tamano | Licencia |
|---|---|---|---|---|---|
| Este repositorio (WaveCut, 1214, IQ4_NL) | Tabla Engram 1214, bloques 1 y 14 | 1214 | NInfer v3 | 103,32 GiB | MIT |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all (tabla 1017) | Tabla Engram 1017 (filas IQ4_NL de ISTA-DASLab) | 1017 | NInfer v3 | No disponible | MIT |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | Conversión GSQ-RCO IQ2_XXS sin tabla propia; lee filas de este repositorio | 1214 | NInfer | No disponible | No disponible |

La diferencia clave entre las dos tablas Engram es la release: DeepSeek reentrenó las tablas para 1214 y NInfer valida el SHA-256 de las filas, por lo que la tabla 1017 no sirve para el modelo 1214 ni viceversa.

## Limitaciones y advertencias

- No es un modelo autónomo: no puede usarse para generar texto ni para ninguna tarea de inferencia por sí solo; requiere el modelo base DeepSeek-V4.1-Flash-1214 y el runtime NInfer-all.
- Dependencia de un fork: solo funciona con NInfer-all; las compilaciones estándar de NInfer no reconocen la familia de modelo ni los formatos `gguf_*` de esta línea.
- Incompatibilidad entre releases: la tabla 1214 es rechazada por el modelo 1017 y viceversa, porque NInfer compara el SHA-256 de las filas.
- El perfil hot-row se derivó de la tabla 1017 (ranking por n-gramas de texto), no de datos de uso real del modelo 1214; su eficacia en producción no está documentada.
- La cuantización IQ4_NL se hizo sin matriz de importancia, lo que puede afectar la fidelidad de las filas respecto al original en bf16.
- La licencia MIT del artefacto no aclara las condiciones de uso del modelo base DeepSeek-V4.1-Flash-1214, que deben consultarse en su propio repositorio.
- El autor solicita patrocinio para costear las GPU de desarrollo de NInfer-all; el proyecto depende de un único mantenedor.
- No hay información sobre sesgos, alucinación, idiomas ni contexto, ya que corresponden al modelo base y no están documentados aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Documentación de DeepSeek-V4.1 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/deepseek-v41.md#deepseek-v41-flash-1214
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Conversión GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Commit de llama.cpp usado en la cuantización: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Contacto del autor (patrocinio): https://selit.ski/#contact
