# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3

## Resumen

Este repositorio no contiene un modelo completo, sino la tabla Engram cuantizada del modelo DeepSeek-V4.1-Flash-1214, empaquetada como artefacto NInfer v3 por el usuario WaveCut. Se trata de un componente auxiliar de 768.022.850 filas (196,6B parámetros en formato IQ4_NL) que almacena las tablas n-gram de los bloques 1 y 14 del modelo base, y que los conversores de NInfer consultan cuando el artefacto principal se publica sin tabla Engram.

El artefacto solo es legible por NInfer-all, el fork de NInfer mantenido por iamwavecut; las builds estándar de NInfer no reconocen ni la familia de modelo ni los formatos `gguf_*` empleados. Por tanto, su relevancia es acotada: sirve a quienes ejecutan conversiones de DeepSeek-V4.1-Flash-1214 en esa línea concreta de herramientas, no como modelo autónomo de inferencia.

El archivo principal ocupa 110.940.717.600 bytes (103,32 GiB) y va acompañado de un perfil de filas calientes de 345 MB para el modo `--ngram-residency ram-hot`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram (n-gram) de bloques 1 y 14 del modelo base; no es un modelo completo |
| Parametros totales | 196,6B (768.022.850 filas de 256 valores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` v3 (NInfer-all); origen GGUF vía llama.cpp |

## Arquitectura y entrenamiento

El componente contiene las dos tablas Engram del modelo DeepSeek-V4.1-Flash-1214: la del primer bloque (384.006.168 filas) y la del bloque 14 (384.016.682 filas). Cada bloque añade filas propias; los n-gramas de 2, 3 y 4 tokens que terminan en una posición se hashean por cabeza y direccionan 24 filas por token en cada bloque. Las tablas de la release 1214 fueron reentrenadas por DeepSeek respecto a la 1017, por lo que NInfer valida la tabla mediante el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`) y rechaza la tabla de la versión anterior.

El proceso de cuantización partió de la release original: `convert_hf_to_gguf.py --ple-only --outtype bf16` en llama.cpp (commit `b74d39007`) y después `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl` sin matriz de importancia, seguido de la conversión a NInfer con `--recipe deepseek_v41_gguf --components engram`. El perfil de filas calientes (`engram-broad-v1.hot`, 345 MB) ordena las filas según los n-gramas de tokens que las direccionan, contados únicamente a partir del texto.

## Capacidades

- No es un modelo generativo: no produce texto, código, razonamiento ni matemáticas por sí mismo.
- Actúa como memoria n-gram auxiliar consultada por el modelo DeepSeek-V4.1-Flash-1214 durante la inferencia en NInfer-all.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (depende del modelo base, no de este artefacto).
- Capacidades multilingües: no disponibles.
- Modo de residencia `ram-hot` para mantener en memoria las filas más consultadas.
- Verificación de integridad mediante SHA-256 de las filas y fichero `SHA256SUMS`.

## Casos de uso

- Ejecución de DeepSeek-V4.1-Flash-1214 en NInfer-all: este artefacto se carga como componente `engram` junto al resto de pesos del modelo, de modo que el modelo base pueda resolver sus n-gramas durante la inferencia.
- Conversiones propias del modelo base: si se genera un artefacto NInfer de DeepSeek-V4.1-Flash-1214 sin tabla Engram, se referencia este fichero como fuente para el componente `engram`.
- Reproducción de resultados: el SHA-256 de las filas permite verificar que la tabla coincide con la de la release 1214 y no con la 1017.
- Despliegue con residencia parcial en RAM: el perfil `ram-hot` de 345 MB permite usar `--ngram-residency ram-hot` en máquinas con VRAM limitada.
- Integración en pipelines de conversión: el comando documentado (`python -m tools.convert --recipe deepseek_v41_gguf --components engram`) sirve como plantilla para automatizar la generación de artefactos.
- Auditoría de cuantización: al haberse generado con `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl` sin matriz de importancia, el fichero permite comparar el impacto de IQ4_NL frente a otras cuantizaciones de la misma tabla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el fichero ocupa 103,32 GiB en disco; la carga completa requiere al menos esa cantidad de memoria, aunque el modo `--ngram-residency ram-hot` permite residencia parcial con un perfil de 345 MB.
- GPU recomendadas: no disponible. El proceso de conversión documentado se ejecutó con `--device cpu`.
- GPU de consumo: no disponible; el tamaño del artefacto (103,32 GiB) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), mediante releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer no lo soportan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Contenido | Formato | Compatibilidad | Licencia |
|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3 (este) | Tablas Engram 1214, IQ4_NL | `.ninfer` v3 | Solo NInfer-all | MIT |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all | Tablas Engram 1017, IQ4_NL | NInfer | NInfer-all | no disponible |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | Conversión GSQ-RCO IQ2_XXS del modelo base | NInfer | NInfer-all | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base completo | no disponible | Hugging Face / NInfer | no disponible |

## Limitaciones y advertencias

- No es un modelo utilizable por sí solo: sin el resto de pesos de DeepSeek-V4.1-Flash-1214 y sin NInfer-all no puede ejecutarse.
- Incompatible con NInfer estándar: la familia de modelo y los formatos `gguf_*` solo existen en el fork NInfer-all.
- Incompatible con la tabla Engram de la release 1017: NInfer rechaza la tabla si el SHA-256 de las filas no coincide.
- Requiere builds concretos de NInfer-all (el autor cita la build compatible 2026-12-17.4).
- Tamaño elevado (103,32 GiB) que impide su carga completa en GPUs de consumo.
- La cuantización IQ4_NL se realizó sin matriz de importancia, lo que puede degradar la precisión respecto a cuantizaciones con calibración.
- La licencia MIT del artefacto no implica que el modelo base tenga la misma licencia; hay que verificar las condiciones de DeepSeek-V4.1-Flash-1214.
- El autor solicita patrocinio para costear las GPU empleadas en el mantenimiento de NInfer-all, lo que supone un riesgo de continuidad del proyecto.
- Sesgos y riesgo de alucinación: no disponibles para este artefacto; dependen del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Conversión GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Documentación DeepSeek-V4.1 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/deepseek-v41.md#deepseek-v41-flash-1214
- Commit de llama.cpp empleado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
