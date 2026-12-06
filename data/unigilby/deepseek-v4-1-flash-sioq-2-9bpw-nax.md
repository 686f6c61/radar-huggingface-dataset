# unigilby/DeepSeek-V4.1-Flash-SiOQ-2.9bpw-nax

## Resumen

DeepSeek-V4.1-Flash-SiOQ-2.9bpw-nax es un empaquetado de pesos cuantizados del modelo DeepSeek-V4.1-Flash, publicado por el usuario unigilby. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos en formato SiOQ (un esquema de cuantizacion heterogenea guiada por histograma) disenada especificamente para Macs con Apple Silicon y 256 GiB de memoria unificada. El objetivo es hacer viable la inferencia local de un modelo MoE de gran tamano en hardware de consumo de gama alta, manteniendo una fidelidad alta respecto al modelo original.

La innovacion principal reside en el empaquetado por niveles de precision dentro de cada banco de expertos MoE: los expertos mas activados se mantienen en MXFP4 sin perdida, mientras que los expertos tibios y frios se comprimen con trellis FWHT-128 a 3,00 y 2,50 bpw respectivamente. El resultado es un almacenamiento medio de 2,86 bpw (redondeado a 2,9 bpw) con una precision activa efectiva de 3,54-3,83 bpw, lo que segun el autor reduce la divergencia KL hasta 3 veces frente a formatos uniformes de 3,0 bpw.

El modelo base, DeepSeek-V4.1-Flash, es un MoE de DeepSeek con licencia MIT. Este empaquetado hereda esa licencia y se distribuye con un peso de repositorio de 213,7 GB, con una huella en GPU de 210,1 GiB. Esta pensado para el motor de serving TensorFold (fork de gilby, rama sioq) sobre Metal 4.1 NAX en M5 Ultra y Metal 3.2 SIMD en M1-M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo base DeepSeek-V4.1-Flash; empaquetado SiOQ mixed-tier |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion de serving documentada con `--context 65536`) |
| Tipos de cuantizacion | MXFP4 (4,25 bpw) para expertos calientes; trellis FWHT-128 3,00 bpw para tibios; trellis FWHT-128 2,50 bpw para frios; media 2,86 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con contenedor ABI `.sioq` (SIOQ0001, layout_abi 1/nax, SIOQ_TIER_MIXED_EXPERT_BANK, mmap zero-copy de 16 KiB, CRC32C por shard) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (DeepSeek-V4.1-Flash), del que no se detallan en la informacion disponible el numero de parametros totales ni activos, ni la composicion del dataset de entrenamiento. Lo que si se documenta es el proceso de cuantizacion post-entrenamiento aplicado por unigilby: se midio un histograma de activaciones del router de forma `[40][384]` sobre 1,34 millones de tokens, con un coeficiente de Gini de 0,7518, lo que revela una distribucion muy desigual de activacion entre expertos.

A partir de ese histograma, SiOQ asigna tres niveles de precision dentro de cada banco de expertos mediante descriptores de 32 bytes por experto: el 15% mas activo se mantiene en MXFP4 sin perdida, el 25% siguiente se comprime a 3,00 bpw con trellis FWHT-128, y el 60% mas frio baja a 2,50 bpw con la misma tecnica. El empaquetado excluye las tablas Engram (unas 190 GiB de shards upstream sin modificar) para no duplicarlas, y estas se cargan bajo demanda desde el repositorio oficial mediante `--engram-dir`. El motor de serving incorpora decodificacion especulativa DSpark integrada.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base DeepSeek-V4.1-Flash, si bien la informacion disponible no detalla tareas especificas.
- Soporte de contexto largo: ventana configurable de hasta 65.536 tokens en la configuracion de serving documentada.
- Inferencia local en Apple Silicon: disenado para M5 Ultra (Metal 4.1 NAX) y M1-M4 (Metal 3.2 SIMD).
- Decodificacion especulativa: el motor TensorFold incorpora DSpark, que acelera la generacion.
- Serving concurrente: soporta `--parallel 8` para multiples peticiones simultaneas.
- Capacidades de codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en estacion de trabajo Apple: un equipo con M5 Ultra y 256 GiB puede ejecutar el modelo con 210,1 GiB de huella en GPU, dejando margen para KV-cache y contexto largo. Es el escenario para el que fue disenado.
- Desarrollo y prototipado sin dependencia de la nube: al correr sobre el motor TensorFold con endpoint HTTP local (`127.0.0.1:8080`), permite integrar el modelo en flujos de desarrollo que requieren privacidad de datos.
- Serving concurrente de baja latencia: con `--parallel 8` y decodificacion especulativa, el autor reporta un GM de 103,05 en la metrica sparkDash 20-Cell, adecuado para atender varias sesiones simultaneas en local.
- Procesamiento de documentos largos: la ventana de 65.536 tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran reproducir el shootout de cinco formatos descrito en la model card y medir divergencia KL frente al modelo original.
- Despliegue en laboratorio con hardware de consumo de gama alta: alternativa a clusters GPU para experimentacion con modelos MoE de gran escala, a costa de throughput inferior al de A100/H100.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M5 Ultra, mismo motor de serving, 44 prompts de evaluacion, KL sobre vocabulario completo de 129.280 tokens, decodificacion especulativa DSpark (`--parallel 8 --context 65536`):

| Checkpoint / formato | RAM GPU | KL vs release (media / mediana) | KL vs SiOQ-L0 (media / mediana) | HC70 flips | sparkDash GM (c=1 / c=4 / c=16) | Prefill 4K / 8K / 16K (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| SiOQ-2.9bpw-nax (este repo) | 210,1 GiB | 0,0124 / 0,0010 | 0,0217 / 0,0012 | 0/42 | 103,05 (62,5 / 106,9 / 146,3) | 1.584 / 1.798 / 1.919 |
| FITQ-t3 (uniforme 3,0 bpw) | 206,8 GiB | 0,0387 / 0,0038 | 0,0257 / 0,0044 | 0/42 | 76,57 (47,0 / 75,0 / 126,2) | 1.900 / 2.260 / 2.480 |
| TFQ5-3b (uniforme 3,0 bpw) | 212,1 GiB | 0,0372 / 0,0048 | 0,0360 / 0,0061 | 1/42 | 68,65 (55,1 / 82,8 / 54,2) | 788 / 944 / 1.042 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 210,1 GiB en GPU segun el autor; requiere un Mac con 256 GiB de memoria unificada para dejar margen a KV-cache y contexto.
- GPU compatibles: Apple M5 Ultra (Metal 4.1 NAX) como objetivo principal; Apple M1-M4 (Metal 3.2 SIMD) soportados via variante `msimd`.
- GPU de consumo tipo NVIDIA (RTX 4090, etc.): no soportado; el formato `.sioq` y el motor TensorFold estan orientados a Apple Silicon.
- Almacenamiento: repositorio de 213,7 GB, mas las tablas Engram upstream (~190 GiB) servidas por NVMe bajo demanda.
- Despliegue: motor TensorFold (fork gilby, rama `sioq`), compilado con `zig build dsv41-metal-serve -Doptimize=ReleaseFast`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: prefill de 1.584 a 1.919 tok/s entre 4K y 16K de contexto; decodificacion concurrente con GM de 103,05 en sparkDash a c=16.

## Comparativa con modelos similares

| Modelo | Tipo | Huella | bpw | KL vs release (media) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| SiOQ-2.9bpw-nax (este repo) | Cuantizacion heterogenea MoE | 210,1 GiB | 2,86 | 0,0124 | MIT | Hugging Face |
| FITQ-t3 | Cuantizacion uniforme | 206,8 GiB | 3,0 | 0,0387 | no disponible | Referenciado en la model card |
| TFQ5-3b | Cuantizacion uniforme | 212,1 GiB | 3,0 | 0,0372 | no disponible | Referenciado en la model card |
| DeepSeek-V4.1-Flash (upstream) | Modelo original sin cuantizar | no disponible | 16 (fp8/original) | referencia | MIT | Hugging Face (deepseek-ai) |

## Limitaciones y advertencias

- Dependencia de hardware muy especifica: solo funciona en Apple Silicon con 256 GiB de memoria unificada; no es portable a GPU NVIDIA ni a equipos con menos RAM.
- Dependencia de un fork no oficial del motor: TensorFold rama `sioq` es mantenido por el autor del empaquetado, con menor garantia de soporte que frameworks como vLLM o llama.cpp.
- Las tablas Engram no estan incluidas: es obligatorio descargar los shards upstream (~190 GiB) y apuntar `--engram-dir`, lo que anade complejidad operativa y espacio en disco.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base DeepSeek-V4.1-Flash.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Fidelidad de cuantizacion: aunque la KL media es baja (0,0124), la mediana (0,0010) enmascara colas de mayor divergencia; conviene validar en la tarea concreta antes de produccion.
- Licencia MIT: permite uso comercial, pero al ser un derivado conviene revisar tambien las condiciones del modelo base.
- Cero likes y 524 descargas en el momento de la consulta: adopcion muy baja, sin validacion independiente de los benchmarks reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-2.9bpw-nax
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Especificacion del formato SiOQ y libreria de referencia: https://github.com/gilby/sioq
- Motor de serving TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
