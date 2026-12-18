# wimmmm/deepseek-v4.1-flash-iq2xxs

## Resumen

`wimmmm/deepseek-v4.1-flash-iq2xxs` es una cuantización comunitaria en formato IQ2_XXS del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1017`, un modelo de lenguaje de arquitectura mixture-of-experts (MoE) de DeepSeek. La conversión ha sido realizada por el usuario `wimmmm` mediante la herramienta `rad-convert` (Radiance 2.4.1) y está orientada específicamente al runtime Radiance sobre GPUs AMD RDNA4 (gfx1201), no a llama.cpp.

El objetivo de esta versión es reducir el peso del checkpoint oficial (originalmente en FP8 para el tronco y MXFP4 para los expertos) hasta unos 250,42 GiB, de modo que el modelo pueda ejecutarse en configuraciones multi-GPU de consumo profesional AMD con memoria agregada de 128 GiB (4 × Radeon AI PRO R9700 de 32 GiB) apoyándose en un pool de memoria host de 200.000 MiB y un tier en disco. La ventana de contexto configurada es de 1.048.576 tokens, aunque el propio autor advierte que se trata de un límite de capacidad y no de una longitud de recuperación verificada.

La relevancia de esta ficha radica en que documenta un caso poco habitual: cuantización agresiva de un MoE de gran tamaño para hardware AMD no NVIDIA, con instrucciones reproducibles de descarga, verificación SHA-256 y despliegue con Podman, además de mediciones de throughput en un entorno concreto (4 × R9700, 251 GiB de RAM, 96 núcleos). No se aplicó abliteration ni otras ediciones de comportamiento; la cuantización, sin embargo, puede alterar las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE); tronco oficial en FP8 y expertos en MXFP4 antes de la cuantización |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (límite de capacidad configurado, no verificado como longitud de recuperación) |
| Tipos de cuantizacion | IQ2_XXS uniforme en expertos enrutados (gate/up y down, 40 capas); mezcla Q6_K, Q5_K y Q8_0 en atención y expertos compartidos; Q6_K en embeddings y cabeza de salida; IQ4_NL en Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario del runtime Radiance); tamaño del repo 268,9 GB, archivo del modelo 250,42 GiB |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1017` |
| Runtime probado | Radiance 2.6.0 (`docker.io/stilldeadcode/radiance:2.6.0`) |
| Hardware objetivo | AMD RDNA4 (gfx1201), p. ej. Radeon AI PRO R9700 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 40 capas de expertos enrutados. La conversión parte del checkpoint oficial en FP8 para el tronco y MXFP4 para los expertos, y aplica una matriz de importancia específica de la release (procedente de `unsloth/DeepSeek-V4.1-Flash-1017-GGUF`), fusionando las estadísticas de gate y up y difundiendo las entradas de capa a nombres por experto. El nombre de la cuantización (IQ2_XXS) describe únicamente a los expertos enrutados, no al conjunto del archivo: la atención, los expertos compartidos y algunos tensores pequeños se mantienen en precisión mixta (Q6_K, Q5_K, Q8_0 o punto flotante).

Se omite por completo el módulo de visión y el componente DSpark, y la decodificación especulativa queda desactivada (`num-speculative-tokens: 0`, `spec-ngram: 0`). El componente Engram se cuantiza a IQ4_NL con tablas hash derivadas del tokenizador y la configuración correspondientes. Se incrusta una plantilla de chat mínima, sin conmutador de modo de razonamiento ni soporte de tool calls; el autor indica que la plantilla deja el razonamiento al criterio del runtime y que los benchmarks históricos solicitaban respuestas directas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo chat mediante la plantilla embebida; el autor no documenta capacidades específicas de razonamiento, código o matemáticas más allá de las pruebas de humo (por ejemplo, aritmética simple como 17 + 25).
- Sin soporte de tool calling ni function calling: la plantilla embebida no los implementa.
- Sin conmutador de modo de razonamiento (thinking) en la plantilla; el comportamiento de razonamiento queda a cargo del runtime.
- Sin capacidades de visión: el módulo de visión se omitió durante la conversión.
- Sin decodificación especulativa activa (DSpark omitido, n-gram desactivado).
- Capacidad multilingüe: no disponible (el campo de idiomas no está informado).
- No se aplicó abliteration ni edición de comportamiento; las capacidades son las del checkpoint base, sujetas a posibles cambios por la cuantización.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD RDNA4: el modelo está pensado para ejecutarse con TP4 sobre 4 × Radeon AI PRO R9700 (32 GiB cada una) más un pool de memoria host de 200.000 MiB y tier en disco, lo que permite disponer de un MoE de gran tamaño en hardware AMD sin depender de CUDA.
- Experimentación con contextos muy largos: la configuración admite hasta 1.048.576 tokens con caché KV en FP8 y `max-num-seqs: 4`; es adecuado para probar cargas de contexto extenso, siempre que se tenga en cuenta que el autor no ha verificado la longitud real de recuperación.
- Evaluación de cuantizaciones extremas: sirve como referencia para estudiar el impacto de IQ2_XXS en expertos MoE frente a cuantizaciones menos agresivas, comparando salidas y throughput en el mismo runtime.
- Servicio de chat autocontenido en red local: el ejemplo de despliegue expone una API compatible con `/v1/chat/completions` en `127.0.0.1:8000` sin autenticación, apta para entornos de confianza y pruebas internas.
- Benchmarking de runtimes alternativos: el autor compara Radiance 2.6.0 con una build denominada baKon, por lo que el modelo puede utilizarse para medir diferencias de rendimiento entre implementaciones sobre el mismo checkpoint cuantizado.
- Reproducibilidad y auditoría de artefactos: el flujo de descarga incluye verificación SHA-256 del archivo `.rad` y un manifiesto de imagen con digest, lo que facilita pipelines de validación de modelos en entornos de investigación.
- Pruebas de humo automatizadas: el autor ejecuta una suite de 8 pruebas que comprueban fragmentos de respuesta esperados y detectan salidas vacías o repetitivas; el modelo puede integrarse en suites similares para validar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta pruebas de humo (8/8 superadas en la build upstream 2.6.0; la build fork marcó texto repetido en la prueba de divisibilidad) y mediciones de throughput de decodificación en 4 × Radeon AI PRO R9700, 251 GiB de RAM y 96 núcleos, con generación greedy y hasta 128 tokens de salida por petición:

| Runtime | Peticiones | Tokens generados | tok/s agregados | tok/s por stream |
|---|---:|---:|---:|---:|
| 2.6.0 | 1 | 128 | 54,6 | 54,6 |
| 2.6.0 | 4 | 140 | 65,6 | 16,4 |
| 2.6.0 | 8 | 280 | 96,9 | 12,1 |
| baKon | 1 | 128 | 52,9 | 52,9 |
| baKon | 4 | 512 | 142,7 | 35,7 |
| baKon | 8 | 280 | 95,0 | 11,9 |

El autor advierte que se trata de una única ejecución registrada por imagen, que las paradas tempranas afectan a las comparaciones y que con 8 peticiones concurrentes y `max-num-seqs: 4` parte del tiempo corresponde a encolamiento.

## Requisitos de hardware

- VRAM: el archivo del modelo ocupa 250,42 GiB; la configuración de referencia usa 4 × Radeon AI PRO R9700 de 32 GiB (128 GiB de VRAM agregada) con `tp: 4`, `placement: expert_tiered`, `weights-disk-tier: true` y un pool de host de 200.000 MiB, por lo que parte de los pesos y del estado reside en RAM y en disco.
- RAM del sistema: 251 GiB en la máquina de referencia; el autor exige al menos 251 GiB de espacio para el modelo más caché y espacio de runtime.
- GPU recomendadas: AMD RDNA4 (gfx1201), en concreto Radeon AI PRO R9700; no hay datos de funcionamiento en GPUs NVIDIA ni en otras arquitecturas AMD.
- GPU de consumo: no cabe en una GPU de consumo individual; requiere configuración multi-GPU con memoria agregada y apoyo de RAM y disco.
- Despliegue: runtime Radiance 2.6.0 mediante Podman (`docker.io/stilldeadcode/radiance:2.6.0`), con acceso a `/dev/kfd` y `/dev/dri`, `--privileged`, `--network host` y `--ulimit memlock=-1`. No es compatible con llama.cpp; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 54,6 tok/s por stream con una petición y 96,9 tok/s agregados con ocho peticiones en Radiance 2.6.0 (ver tabla de benchmarks); no se reportan métricas de latencia de primera token.
- Almacenamiento: el repo ocupa 268,9 GB; el autor recomienda partir de un directorio vacío y reservar espacio para caché de Hugging Face, runtime y tier de disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wimmmm/deepseek-v4.1-flash-iq2xxs` | No disponible | 1.048.576 tokens (límite configurado) | Solo throughput: 54,6 tok/s (1 stream), 96,9 tok/s agregados (8 peticiones) en 4 × R9700 | MIT | Hugging Face; runtime Radiance |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `unsloth/DeepSeek-V4.1-Flash-1017-GGUF` | No disponible | No disponible | No disponible | No disponible | Hugging Face; formato GGUF para llama.cpp |

La comparación se limita a estos tres artefactos porque la información proporcionada no incluye datos de parámetros, contexto ni benchmarks de los dos primeros, ni de otros modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización IQ2_XXS en los expertos enrutados puede degradar la calidad de las salidas; el autor lo advierte explícitamente y la build fork mostró texto repetido en la prueba de divisibilidad.
- No se ha verificado la longitud real de recuperación de contexto: 1.048.576 tokens es un límite de capacidad configurado, no una garantía de rendimiento en contextos largos.
- La plantilla de chat embebida no implementa tool calls ni conmutador de modo de razonamiento, lo que limita el uso en pipelines de agentes.
- El módulo de visión y DSpark se omitieron, por lo que no hay capacidades multimodales ni decodificación especulativa.
- El formato `.rad` es específico del runtime Radiance y no es portable a llama.cpp, vLLM, Ollama o TGI.
- El despliegue de ejemplo usa `--privileged`, `--network host` y una API sin autenticación en `127.0.0.1:8000`; el autor indica que solo debe usarse con imágenes de confianza.
- El modelo requiere al menos 251 GiB de espacio y una máquina con 251 GiB de RAM en la configuración de referencia; el throughput medido corresponde a una única ejecución por imagen y con paradas tempranas que afectan a las comparaciones.
- La licencia MIT se aplica al artefacto cuantizado; no se dispone de información sobre los términos del modelo base ni sobre sesgos conocidos o idiomas soportados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-iq2xxs
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Matriz de importancia / GGUF de referencia: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Commit de la release 2.6.0: https://codeberg.org/StillDeadcode/radiance/commit/63965a4e2c146b131a54d2e28e8e4b3ab8fabc86
- Imagen de contenedor: `docker.io/stilldeadcode/radiance:2.6.0` (digest `sha256:faa9d6fdc7cccf7dd180270893461c48e81061db1df3e2df60a49045daaf8f6a`)
- Repositorio de imágenes de comparación (baKon): https://quay.io/repositor (URL truncada en la información proporcionada)
