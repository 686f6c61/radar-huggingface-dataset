# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all es un artefacto derivado del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario WaveCut. No es un modelo completo, sino la tabla Engram (memoria n-gram) del modelo base, cuantizada a IQ4_NL y empaquetada en el formato v3 de NInfer-all, un fork de NInfer mantenido por el propio autor.

El artefacto resuelve un problema muy concreto: las conversiones de DeepSeek-V4.1-Flash-1214 a NInfer que se publican sin su tabla Engram necesitan leer las filas de esta tabla para funcionar. La tabla contiene 768.022.850 filas de 256 valores (196.600 millones de parametros equivalentes) correspondientes a los dos bloques Engram del modelo (bloques 1 y 14), cuantizadas a IQ4_NL con llama.cpp.

Es relevante porque DeepSeek retreno las tablas Engram para la version 1214, y NInfer valida cada tabla mediante el SHA-256 de sus filas, por lo que la tabla de la version 1017 no sirve. Ademas, el artefacto solo es legible por NInfer-all (fork de iamwavecut), no por NInfer estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram (memoria n-gram) para un transformer DeepSeek-V4.1; no es un modelo completo |
| Parametros totales | 196.600 millones (768.022.850 filas x 256 valores) |
| Parametros activos | No aplica (artefacto de tabla, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v3); el GGUF intermedio se uso solo para la conversion |

## Arquitectura y entrenamiento

El artefacto contiene las tablas Engram de los bloques 1 y 14 del modelo base DeepSeek-V4.1-Flash-1214. Cada bloque anade filas propias: los 2-, 3- y 4-gramas que terminan en una posicion, hasheados por cabeza, direccionan 24 filas por token en cada bloque. El primer bloque aporta 384.006.168 filas y el segundo 384.016.682, sumando 768.022.850 filas de 256 valores cada una.

El proceso de generacion paso por llama.cpp en el commit `b74d39007` (`convert_hf_to_gguf.py --ple-only --outtype bf16` y despues `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl ... IQ4_NL`, sin matriz de importancia). Posteriormente, el conversor de NInfer copio las filas al formato `.ninfer` v3. El archivo incluye un perfil de filas calientes (hot-row profile) de 345 MB para `--ngram-residency ram-hot`, que ordena las filas segun los n-gramas de token que las direccionan, contados a partir de texto. El componente `engram` registra los bloques, sus recuentos de filas, el formato y el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`).

## Capacidades

- No es un modelo generativo autonomo: es una tabla de memoria n-gram que da soporte a las conversiones de DeepSeek-V4.1-Flash-1214 en NInfer-all.
- Habilita la lectura de filas Engram para los bloques 1 y 14 del modelo base.
- Soporta el modo de residencia `ram-hot` mediante el perfil de filas calientes incluido.
- Solo funciona con NInfer-all (fork de iamwavecut), no con NInfer estandar.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades multilingues propias.

## Casos de uso

- Ejecucion de DeepSeek-V4.1-Flash-1214 en NInfer-all: este artefacto aporta la tabla Engram necesaria para que las conversiones del modelo base (por ejemplo, la GSQ-RCO IQ2_XXS de Atomic Chat) lean sus filas y funcionen correctamente.
- Despliegue en memoria RAM con `--ngram-residency ram-hot`: el perfil de filas calientes de 345 MB permite mantener en RAM las filas mas frecuentes y reducir accesos a disco.
- Reproduccion de conversiones: el archivo incluye `SHA256SUMS`, `NOTICE` y `LICENSE`, lo que facilita verificar la integridad de la tabla en pipelines de conversion.
- Investigacion sobre memorias n-gram en LLMs: permite estudiar como los 2-, 3- y 4-gramas hasheados por cabeza direccionan filas en bloques Engram concretos.
- Integracion en imagenes Docker: al estar disponible `ghcr.io/iamwavecut/ninfer-all`, se puede desplegar en entornos contenedorizados junto con el modelo base.
- Validacion de compatibilidad: util para comprobar que una conversion de DeepSeek-V4.1-Flash-1214 acepta la tabla 1214 y rechaza la 1017 mediante el hash SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo ocupa 110.940.717.600 bytes (103,32 GiB); el perfil de filas calientes anade 345 MB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- No cabe en GPU de consumo (el artefacto supera los 100 GiB); requiere almacenamiento en disco y, segun el modo de residencia, RAM adicional.
- Opciones de despliegue: NInfer-all (rama `master` de iamwavecut/ninfer-all) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`; NInfer estandar no lo soporta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all (este) | Tabla Engram IQ4_NL, formato NInfer v3 | 196,6B parametros equivalentes, 103,32 GiB | No disponible | MIT | Solo NInfer-all |
| DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all (tabla 1017) | Tabla Engram IQ4_NL, formato NInfer v3 | Misma forma y constantes de hash | No disponible | MIT | Solo NInfer-all; rechazada por modelos 1214 |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS (GGUF de Atomic Chat) | Modelo completo cuantizado | No disponible | No disponible | No disponible | NInfer-all (consume esta tabla) |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base DeepSeek-V4.1-Flash-1214 no genera texto ni ejecuta tareas.
- Incompatible con NInfer estandar: la familia de modelo y los formatos `gguf_*` solo existen en la linea NInfer-all.
- Incompatible con la tabla de la version 1017: NInfer valida el SHA-256 de las filas y rechaza la tabla equivocada.
- Requiere almacenamiento de mas de 100 GiB y, en modo `ram-hot`, RAM adicional.
- El autor solicita patrocinio para costear las GPU de NInfer-all; no hay garantia de mantenimiento a largo plazo.
- No se dispone de informacion sobre sesgos, alucinacion o idiomas del modelo base en la informacion proporcionada.
- Licencia MIT en el artefacto, pero conviene revisar la licencia del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Documentacion DeepSeek-V4.1 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/deepseek-v41.md#deepseek-v41-flash-1214
- Tabla 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Conversion GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Contacto del autor: https://selit.ski/#contact
