# unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-nax

## Resumen

DeepSeek-V4.1-Flash-SiOQ-L0-nax es un paquete de pesos derivado del modelo DeepSeek-V4.1-Flash (desarrollado por DeepSeek) publicado por el usuario unigilby. No se trata de un modelo entrenado desde cero, sino de una redistribucion de los pesos originales en el formato propietario SiOQ-L0, un contenedor preorganizado ("pre-swizzled") para ejecucion eficiente sobre Apple Silicon mediante Metal 4.1 NAX y Metal 3.2 SIMD. El autor declara que el empaquetado es sin perdida ("lossless", 0 bits de perdida de pesos respecto al release oficial).

La propuesta de valor es el rendimiento en hardware de Apple: el autor reporta que este pack alcanza una huella de GPU cableada de aproximadamente 282,1 GiB y velocidades de prefill superiores al release oficial en su motor de serving TensorFold, con divergencia KL mediana de 0,0007 frente al modelo original. El modelo base es un MoE de gran escala, aunque la model card no detalla el numero de parametros totales ni activos.

Es relevante para investigadores y desarrolladores que quieran ejecutar localmente un modelo de la familia DeepSeek-V4.1 en equipos Apple de memoria unificada muy alta (clase 512 GiB), dado que el tamano del repositorio es de 295,8 GB y requiere hardware de gama extremadamente alta. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun tags; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en la configuracion de referencia del motor, `--context 65536`) |
| Tipos de cuantizacion | Formato propietario SiOQ-L0 sin perdida (0 bits de perdida); activaciones BF16 (A16); el release oficial usa activaciones FP8 (A8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `.sioq` (ABI `SIOQ0001`, layout_abi 1/nax), mmap zero-copy de 16 KiB, CRC32C por shard; safetensors como tag del repo |
| Tamano del repositorio | 295,8 GB |
| Huella de GPU cableada | ~282,1 GiB (clase 512 GiB de memoria unificada) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash es un transformer con arquitectura de mezcla de expertos (MoE), segun los tags del repositorio. La model card no aporta informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectonicas internas del modelo base.

La contribucion tecnica de este repositorio es el formato de empaquetado SiOQ-L0, que reorganiza los pesos para acceso eficiente en Metal (NAX en M5 Pro/Max/Ultra y SIMD en M1-M4), con verificacion de integridad por CRC32C y carga por mmap sin copia. El autor menciona decodificacion especulativa integrada ("DSpark") en el motor TensorFold, usada en la configuracion de evaluacion (`--parallel 8 --context 65536`). Las tablas Engram del modelo base se excluyen del repositorio y se cargan bajo demanda desde los shards oficiales mediante `--engram-dir`.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash; la model card no enumera capacidades concretas.
- Capacidades de codigo y matematicas: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales: no documentadas; el autor menciona tablas Engram (memoria asociativa) como componente del modelo base.
- Ejecucion local en Apple Silicon: soporte nativo en M1-M4 (Metal 3.2 SIMD) y aceleracion NAX en M5 Pro/Max/Ultra (Metal 4.1).
- Decodificacion especulativa: soportada por el motor TensorFold (`DSpark`).

## Casos de uso

- Investigacion local en Apple Silicon de gama alta: ejecutar un modelo MoE de gran escala en un Mac Studio o Mac Pro con 512 GiB de memoria unificada, sin depender de GPUs dedicadas, usando el motor TensorFold y este pack de pesos.
- Evaluacion comparativa de formatos de cuantizacion: el pack sirve como referencia "sin perdida" para medir divergencia KL y calidad frente a variantes comprimidas (SiOQ-2.9bpw, FITQ-t3, TFQ5-3b) con el mismo motor de serving.
- Serving de alto throughput en hardware Apple: con prefill reportado de 3.052-4.147 tok/s en M5 Ultra, adecuado para cargas de inferencia por lotes donde la latencia de red no es critica.
- Desarrollo y depuracion de kernels Metal: el formato `.sioq` y el motor TensorFold permiten probar optimizaciones SIMD/NAX sobre pesos reales de un modelo grande.
- Despliegue de un asistente de contexto largo (65.536 tokens) en entornos de laboratorio o prototipado, aprovechando la ventana de contexto configurada.
- Reproducibilidad de evaluaciones: al conservar los pesos exactos del release, sirve para replicar resultados del modelo oficial con activaciones BF16 en lugar de FP8.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M5 Ultra (512 GiB, Metal 4.1 NAX), 44 prompts de evaluacion, divergencia KL sobre vocabulario completo de 129.280 tokens, decodificacion especulativa DSpark (`--parallel 8 --context 65536`):

| Checkpoint / formato | RAM GPU cableada | KL vs release (media / mediana) | HC70 flips | GM 20 celdas (c=1 / c=4 / c=16) | Prefill 4K / 8K / 16K (tok/s) |
|---|---:|---:|---:|---:|---:|
| Release oficial (A8 act) | 291,0 GiB | 0,0000 / 0,0000 | 0/42 | 119,61 (88,7 / 120,2 / 179,8) | 1.228 / 1.410 / 1.514 |
| SiOQ-L0-nax (este repo, A16 BF16) | 282,1 GiB | 0,0119 / 0,0007 | 0/42 | 148,44 (97,1 / 157,5 / 213,5) | 3.052 / 3.732 / 4.147 |
| SiOQ-2.9bpw-nax (clase 256 GiB) | 210,1 GiB | 0,0124 / 0,0010 | 0/42 | 103,05 (62,5 / 106,9 / 146,3) | 1.584 / 1.798 / 1.919 |
| FITQ-t3 (3,0 bpw uniforme) | 206,8 GiB | 0,0387 / 0,0038 | 0/42 | 76,57 (47,0 / 75,0 / 126,2) | 1.900 / 2.260 / 2.480 |
| TFQ5-3b (3,0 bpw uniforme) | 212,1 GiB | 0,0372 / 0,0048 | 1/42 | 68,65 (55,1 / 82,8 / 54,2) | 788 / 944 / 1.042 |

Resultados en Apple M3 Ultra (512 GiB, Metal 3.2 SIMD, sin NAX): el mismo pack alcanza 83,83 tok/s de GM 20 celdas (c=1: 60,24; c=4: 86,10; c=8: 93,38; c=16: 111,51; estructurado c=16: 152,0 tok/s) con 281,7 GiB cableados.

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: aproximadamente 282,1 GiB cableados en M5 Ultra; 281,7 GiB en M3 Ultra. Requiere equipos de clase 512 GiB de memoria unificada.
- GPU recomendadas: Apple M5 Pro / Max / Ultra (Metal 4.1 NAX) para maxima aceleracion; Apple M1-M4 (Metal 3.2 SIMD) soportados sin NAX.
- GPU de consumo (RTX 4090, etc.): no aplicable; el formato esta orientado exclusivamente a Apple Silicon y el tamano excede con mucho la VRAM de cualquier GPU de consumo.
- Almacenamiento: repositorio de 295,8 GB, mas aproximadamente 190 GiB adicionales de tablas Engram del modelo base cargadas bajo demanda desde NVMe.
- Despliegue: motor TensorFold (rama `sioq`, compilado con Zig en `ReleaseFast`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3.052-4.147 tok/s (4K-16K) en M5 Ultra; GM de 148,44 en M5 Ultra y 83,83 tok/s en M3 Ultra.

## Comparativa con modelos similares

| Modelo / formato | Parametros | Contexto | RAM GPU | Calidad (KL mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SiOQ-L0-nax (este repo) | no disponible (MoE) | 65.536 | 282,1 GiB | 0,0007 | MIT | Hugging Face |
| Release oficial DeepSeek-V4.1-Flash (A8) | no disponible (MoE) | no disponible | 291,0 GiB | 0,0000 (referencia) | MIT | Hugging Face |
| SiOQ-2.9bpw-nax | no disponible (MoE) | 65.536 | 210,1 GiB | 0,0010 | MIT | Hugging Face |
| FITQ-t3 (3,0 bpw) | no disponible (MoE) | 65.536 | 206,8 GiB | 0,0038 | no disponible | Hugging Face |
| TFQ5-3b (3,0 bpw) | no disponible (MoE) | 65.536 | 212,1 GiB | 0,0048 | no disponible | Hugging Face |

Las alternativas comparadas son variantes de cuantizacion del mismo modelo base evaluadas por el autor; no se dispone de datos de modelos de otros desarrolladores para una comparacion cruzada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados por el autor.
- El modelo base es muy reciente (repo creado el 2026-12-03) y la ficha no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Requiere hardware Apple de clase 512 GiB de memoria unificada; no es ejecutable en GPUs convencionales ni en equipos de consumo.
- Depende de un motor de serving especifico (TensorFold, rama `sioq`) y de un formato propietario (`.sioq`); no hay soporte documentado en ecosistemas estandar como vLLM o llama.cpp.
- Las tablas Engram no estan incluidas y deben descargarse por separado desde el modelo base (unos 190 GiB adicionales), lo que anade complejidad operativa.
- La divergencia KL no es cero (media 0,0119) pese a la etiqueta "lossless"; la diferencia se atribuye al uso de activaciones BF16 frente a FP8 del release.
- La licencia MIT del modelo base se mantiene, pero conviene verificar las condiciones del modelo original DeepSeek-V4.1-Flash antes de uso comercial.
- No hay informacion sobre idiomas soportados ni sobre capacidades de tool calling, agentes o vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-nax
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Especificacion del formato y libreria de referencia: https://github.com/gilby/sioq
- Motor de serving TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
