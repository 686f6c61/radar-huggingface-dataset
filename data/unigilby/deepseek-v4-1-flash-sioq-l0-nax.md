# unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-nax

## Resumen

DeepSeek-V4.1-Flash-SiOQ-L0-nax es un empaquetado de pesos (weight pack) del modelo DeepSeek-V4.1-Flash, desarrollado por el usuario unigilby sobre el modelo base de DeepSeek. No se trata de un modelo nuevo ni de un reentrenamiento, sino de una redistribucion de los pesos originales en el formato propietario SiOQ (Sioq Optimized Quantization, en su variante L0 sin perdida) preconfigurado para su ejecucion en Apple Silicon mediante los kernels Metal 4.1 NAX y Metal 3.2 SIMD.

El problema que resuelve es la ineficiencia de ejecutar un modelo MoE de gran tamano en hardware Apple: el pack reduce el footprint de memoria cableada de la GPU a aproximadamente 282,1 GiB frente a los 291,0 GiB del release oficial, y acelera el prefill de forma notable (de 1.228 a 3.052 tok/s a 4K de contexto en un M5 Ultra). La promesa central es "lossless" en pesos: cero bits de perdida respecto al release, con divergencia KL mediana de 0,0007 frente al original.

Es relevante ahora porque demuestra una via practica para servir modelos frontier de tipo MoE en estaciones de trabajo Apple con memoria unificada de 512 GiB, sin GPU dedicada, usando decodificacion especulativa integrada (DSpark) y un contenedor `.sioq` con mmap zero-copy y verificacion CRC32C por shard. La informacion disponible no detalla el tamano de parametros del modelo base ni su longitud de contexto nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, segun tags del repo; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion de serving documentada: `--context 65536`) |
| Tipos de cuantizacion | SiOQ-L0 (lossless, 0 bits de perdida); variante alternativa SiOQ-2.9bpw citada en benchmarks; activaciones BF16 (A16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `.sioq` (contenedor `SIOQ0001`, layout_abi 1/nax, mmap zero-copy de 16 KiB, CRC32C por shard); repo en safetensors como tag |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash es un transformer con arquitectura MoE, segun los tags del repositorio y la nomenclatura del proyecto. La informacion disponible no especifica el numero de capas, dimensiones ocultas, numero de expertos ni el volumen de tokens de entrenamiento, por lo que estos datos deben consultarse en la model card oficial del modelo base.

La innovacion tecnica de este repositorio no reside en el entrenamiento sino en el formato de empaquetado y el motor de serving. El pack SiOQ-L0 preserva integramente los pesos del release (0 bits perdidos) y los reorganiza ("pre-swizzled") para dos rutas de kernel: Metal 4.1 NAX en Apple M5 Pro/Max/Ultra y Metal 3.2 SIMD en Apple M1-M4. El motor TensorFold (fork `sioq`, escrito en Zig) incorpora decodificacion especulativa DSpark y soporte de paralelismo (`--parallel 8`). Las tablas Engram (aproximadamente 190 GiB) se excluyen del repositorio y se cargan bajo demanda desde los shards oficiales via `--engram-dir`, lo que reduce la duplicacion de almacenamiento.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base DeepSeek-V4.1-Flash; el detalle concreto no esta disponible en la informacion proporcionada.
- Codigo y matematicas: presumiblemente soportadas por el modelo base, aunque no se documentan explicitamente en este repositorio.
- Tool calling / function calling: no documentado en la informacion disponible.
- Razonamiento multi-paso y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; el campo de idiomas figura como no disponible.
- Decodificacion especulativa DSpark integrada en el motor de serving.
- Serving con contexto de 65.536 tokens y paralelismo de 8 peticiones.
- Ejecucion nativa en Apple Silicon sin GPU dedicada, con memoria unificada de 512 GiB.

## Casos de uso

- Inferencia local de un modelo frontier en estaciones de trabajo Apple: el pack permite ejecutar DeepSeek-V4.1-Flash en un Mac Studio o Mac Pro con 512 GiB de memoria unificada, sin necesidad de clústeres de GPU NVIDIA, usando el motor TensorFold compilado para Metal.
- Desarrollo y evaluacion de agentes con contexto largo: la ventana de 65.536 tokens y el paralelismo de 8 peticiones permiten mantener conversaciones multi-turno extensas y pipelines de agentes con historial amplio en una sola maquina.
- Prototipado de aplicaciones de IA en entornos de investigacion con hardware Apple: util para laboratorios que ya disponen de equipos M3/M5 Ultra y quieren evitar el coste de GPU dedicadas, aprovechando los 83,83 tok/s documentados en M3 Ultra.
- Serving de baja latencia con decodificacion especulativa: el motor DSpark eleva el rendimiento en generacion de c=1 a c=16 celdas (de 60,24 a 111,51 tok/s en M3 Ultra), adecuado para asistentes interactivos donde la latencia percibida importa.
- Prefill intensivo de documentos largos: con 3.052-4.147 tok/s de prefill a 4K-16K en M5 Ultra, resulta apropiado para tareas de resumen, extraccion o RAG sobre documentos extensos.
- Referencia de formato y tooling: el repositorio y la libreria de referencia SiOQ sirven como base para empaquetar otros modelos MoE en formato `.sioq` y para validar integridad de pesos mediante CRC32C por shard.
- Evaluacion comparativa de formatos de cuantizacion: los benchmarks publicados permiten contrastar SiOQ-L0 frente a FITQ-t3 y TFQ5-3b en terminos de KL, flips de alta confianza y throughput.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre Apple M5 Ultra (512 GiB, Metal 4.1 NAX), mismo motor de serving, 44 prompts de evaluacion, divergencia KL sobre vocabulario completo de 129.280 tokens, decodificacion especulativa DSpark (`--parallel 8 --context 65536`):

| Checkpoint / formato | RAM GPU cableada | KL vs release (media / mediana) | Flips HC70 | GM 20 celdas `sparkDash` (c=1 / c=4 / c=16) | Prefill 4K / 8K / 16K (tok/s) |
|---|---:|---:|---:|---:|---:|
| Release oficial (`orig`, act. A8) | 291,0 GiB | 0,0000 / 0,0000 | 0/42 | 119,61 (88,7 / 120,2 / 179,8) | 1.228 / 1.410 / 1.514 |
| **SiOQ-L0-nax (este repo, act. A16 BF16)** | **282,1 GiB** | 0,0119 / 0,0007 | **0/42** | **148,44 (97,1 / 157,5 / 213,5)** | **3.052 / 3.732 / 4.147** |
| SiOQ-2.9bpw-nax (clase 256 GiB) | 210,1 GiB | 0,0124 / 0,0010 | 0/42 | 103,05 (62,5 / 106,9 / 146,3) | 1.584 / 1.798 / 1.919 |
| FITQ-t3 (3,0 bpw uniforme) | 206,8 GiB | 0,0387 / 0,0038 | 0/42 | 76,57 (47,0 / 75,0 / 126,2) | 1.900 / 2.260 / 2.480 |
| TFQ5-3b (3,0 bpw uniforme) | 212,1 GiB | 0,0372 / 0,0048 | 1/42 | 68,65 (55,1 / 82,8 / 54,2) | 788 / 944 / 1.042 |

En Apple M3 Ultra (512 GiB, Metal 3.2 SIMD, sin NAX), el mismo pack funciona de forma nativa con 281,7 GiB cableados y un GM de 20 celdas de 83,83 tok/s (c=1: 60,24; c=4: 86,10; c=8: 93,38; c=16: 111,51; estructurado c=16: 152,0 tok/s).

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 282,1 GiB cableados en M5 Ultra (NAX) y 281,7 GiB en M3 Ultra (SIMD). Requiere clase de 512 GiB de memoria unificada.
- GPU recomendadas: Apple M5 Pro / Max / Ultra (Metal 4.1 con NAX) para maximo rendimiento; Apple M1-M4 (Metal 3.2 SIMD) soportadas de forma nativa.
- No cabe en GPU de consumo con memoria dedicada (RTX 4090, 24 GB; A100 80 GB; H100 80 GB): el modelo completo excede ampliamente cualquier VRAM discreta convencional.
- Almacenamiento: el repositorio ocupa 295,8 GB; adicionalmente se necesitan los shards Engram oficiales de DeepSeek-V4.1-Flash (aproximadamente 190 GiB) cargados bajo demanda via NVMe.
- Opciones de despliegue: motor TensorFold (fork `sioq`, rama `sioq`, compilado con `zig build dsv41-metal-serve -Doptimize=ReleaseFast`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput documentado: prefill de 3.052-4.147 tok/s (4K-16K) en M5 Ultra; generacion de 60,24-111,51 tok/s en M3 Ultra segun concurrencia; 152,0 tok/s en modo estructurado c=16.
- Latencia: no disponible de forma explicita; el prefill acelerado y la decodificacion especulativa DSpark reducen la latencia frente al release oficial.

## Comparativa con modelos similares

Comparativa entre variantes de empaquetado del mismo modelo base, segun los datos publicados en la model card:

| Variante | RAM cableada | KL mediana | Flips HC70 | GM 20 celdas | Prefill 16K (tok/s) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| SiOQ-L0-nax (este repo) | 282,1 GiB | 0,0007 | 0/42 | 148,44 | 4.147 | MIT |
| SiOQ-2.9bpw-nax | 210,1 GiB | 0,0010 | 0/42 | 103,05 | 1.919 | MIT (presumible) |
| FITQ-t3 | 206,8 GiB | 0,0038 | 0/42 | 76,57 | 2.480 | no disponible |
| TFQ5-3b | 212,1 GiB | 0,0048 | 1/42 | 68,65 | 1.042 | no disponible |

No se dispone de datos para comparar con modelos de otros autores de la misma categoria (mismo tamano o tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo nuevo: cualquier limitacion del modelo base DeepSeek-V4.1-Flash (sesgos, alucinacion, cobertura idiomatica) se hereda integramente.
- Requiere hardware Apple Silicon con 512 GiB de memoria unificada; no es desplegable en GPU discretas convencionales ni en equipos de consumo.
- Depende de un motor de serving no estandar (fork TensorFold en Zig, rama `sioq`) y de un formato propietario `.sioq`; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Las tablas Engram no se incluyen en el repositorio: es obligatorio descargar los shards oficiales del modelo base y configurar `--engram-dir`, lo que anade complejidad operativa y dependencia de red/NVMe.
- El rendimiento en M1-M4 es notablemente inferior al de M5 con NAX (83,83 tok/s GM frente a 148,44 en M5 Ultra).
- La licencia MIT se hereda del modelo base, pero conviene verificar los terminos de uso del modelo DeepSeek-V4.1-Flash original para produccion comercial.
- La model card no documenta sesgos especificos, tasas de alucinacion ni evaluaciones de seguridad; estos datos deben obtenerse del modelo base.
- El repositorio tiene solo 34 descargas y 0 likes en el momento de la consulta, lo que implica una validacion comunitaria muy limitada.
- Los benchmarks publicados proceden del propio autor del pack; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-nax
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Especificacion del formato y libreria de referencia SiOQ: https://github.com/gilby/sioq
- Motor de serving TensorFold (fork, rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
