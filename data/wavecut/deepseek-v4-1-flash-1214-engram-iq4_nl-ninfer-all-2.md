# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all

## Resumen

Este repositorio contiene un artefacto de la tabla Engram del modelo DeepSeek-V4.1-Flash-1214, empaquetado en formato NInfer v3 y publicado por el usuario WaveCut. No es un modelo completo, sino un componente aislado: la tabla de n-gramas Engram (768.022.850 filas de 256 valores, equivalentes a 196.600 millones de parametros) cuantizada a IQ4_NL con llama.cpp. Se usa junto a conversiones de NInfer del modelo base que no incluyen su propia tabla.

El artefacto es relevante porque DeepSeek reentreno las tablas Engram para la version 1214 del modelo, y esta tabla es incompatible con la de la release 1017: NInfer identifica cada tabla por el SHA-256 de sus filas y rechaza la otra. Ademas, el formato solo funciona en NInfer-all, el fork de NInfer mantenido por iamwavecut, no en NInfer upstream. El fichero ocupa 103,32 GiB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram (n-gram) de dos bloques (bloques 1 y 14) del modelo DeepSeek-V4.1-Flash-1214 |
| Parametros totales | 196.600 millones (768.022.850 filas x 256 valores) |
| Parametros activos | no disponible (es un componente, no un modelo MoE completo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF |

## Arquitectura y entrenamiento

El fichero contiene las dos tablas Engram del modelo base: el bloque 1 con 384.006.168 filas y el bloque 14 con 384.016.682 filas, combinadas en un unico artefacto. Cada posicion de token direcciona 24 filas por cabeza en cada bloque mediante hashes de n-gramas de 2, 3 y 4 tokens. Las filas originales se convirtieron con llama.cpp (commit b74d39007) usando `convert_hf_to_gguf.py --ple-only --outtype bf16` y `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl`, sin matriz de importancia; despues, el conversor de NInfer copio las filas al formato `.ninfer`.

Incluye un perfil de filas calientes (hot-row profile) de 345 MB para `--ngram-residency ram-hot`, que ordena las filas segun los n-gramas de tokens que las direccionan, contados solo a partir de texto. El componente `engram` registra los bloques, sus recuentos de filas, el formato y el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`). No se dispone de datos sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Almacenamiento y direccionamiento de n-gramas (2-, 3- y 4-gramas) para el mecanismo Engram de DeepSeek-V4.1-Flash-1214.
- Residencia selectiva de filas calientes en RAM mediante el perfil incluido (`--ngram-residency ram-hot`).
- Compatible unicamente con NInfer-all (fork de NInfer); NInfer upstream no puede leerlo.
- No es un modelo generativo por si mismo: requiere las conversiones NInfer del modelo base para funcionar.
- No dispone de capacidades propias de generacion, tool calling, agentes ni multilingues; estas dependen del modelo base.
- Verificacion de integridad mediante SHA-256 de las filas y fichero `SHA256SUMS`.

## Casos de uso

- Inferencia de DeepSeek-V4.1-Flash-1214 en NInfer-all: este artefacto actua como tabla Engram de las conversiones NInfer que no la incluyen, como la GSQ-RCO IQ2_XXS de Atomic Chat, permitiendo ejecutar el modelo completo con el mecanismo Engram operativo.
- Despliegue con residencia en RAM: el perfil hot-row de 345 MB permite usar `--ngram-residency ram-hot` para mantener en memoria las filas mas consultadas y reducir accesos a disco en entornos con RAM limitada.
- Reproduccion de la conversion: las instrucciones y commits documentados (llama.cpp b74d39007 y `tools.convert`) permiten regenerar el artefacto a partir de la release original para auditoria o ajuste de cuantizacion.
- Investigacion sobre mecanismos Engram: investigadores que estudien el direccionamiento por n-gramas pueden analizar las 768 millones de filas y el perfil de acceso sin descargar el modelo completo.
- Integracion en pipelines Docker: la imagen `ghcr.io/iamwavecut/ninfer-all` permite desplegar el artefacto en entornos contenedorizados junto al resto de componentes del modelo.
- Verificacion de integridad en produccion: el SHA-256 de filas y `SHA256SUMS` permiten validar que la tabla no se ha corrompido tras la descarga de 103,32 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero ocupa 103,32 GiB en disco; se requiere espacio libre equivalente mas margen para la conversion o descarga.
- RAM adicional de 345 MB si se usa `--ngram-residency ram-hot` para el perfil de filas calientes.
- VRAM: no disponible; depende del modelo base completo con el que se combine, no del artefacto aislado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; el artefacto por si solo no es inferible.
- Opciones de despliegue: NInfer-all (releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No es compatible con vLLM, llama.cpp directo, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Formato | Tamano | Compatibilidad | Licencia |
|---|---|---|---|---|---|
| Este artefacto (Engram IQ4_NL, 1214) | DeepSeek-V4.1-Flash-1214 | NInfer v3 | 103,32 GiB | Solo NInfer-all | MIT |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all (tabla 1017) | DeepSeek-V4.1-Flash (release 1017) | NInfer v3 | no disponible | Solo NInfer-all | MIT |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | DeepSeek-V4.1-Flash-1214 | NInfer (GSQ-RCO IQ2_XXS) | no disponible | NInfer-all | no disponible |

La diferencia clave frente a la tabla 1017 es que DeepSeek reentreno las tablas Engram para 1214; aunque comparten forma y constantes de hash, NInfer rechaza la tabla equivocada porque cada modelo nombra la suya por el SHA-256 de las filas. El artefacto GSQ-RCO es una conversion del modelo completo que lee sus filas de esta tabla.

## Limitaciones y advertencias

- No es un modelo autonomo: sin las conversiones NInfer del modelo base no puede ejecutarse.
- Incompatible con NInfer upstream; solo funciona en NInfer-all, el fork de iamwavecut.
- Incompatible con la tabla Engram de la release 1017; NInfer la rechaza por el SHA-256 de las filas.
- La cuantizacion IQ4_NL se hizo sin matriz de importancia, lo que puede degradar la calidad respecto a cuantizaciones con calibracion.
- El proyecto depende de financiacion personal del autor para alquiler de GPU; el mantenimiento a largo plazo no esta garantizado.
- El modelo base y sus datos de entrenamiento no estan documentados en esta ficha; sesgos, alucinaciones y limitaciones de idioma deben evaluarse en la model card de deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Licencia MIT declarada en el artefacto, pero conviene verificar las condiciones de la licencia del modelo base antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Conversion GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentacion de conversion DeepSeek-V4.1: https://github.com/iamwavecut/ninfer-all/blob/master/docs/deepseek-v41.md#deepseek-v41-flash-1214
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Contacto del autor (patrocinio): https://selit.ski/#contact
