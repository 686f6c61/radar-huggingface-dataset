# Thi2011/HPKIA-Qwen2.5-3B-p2

## Resumen

HPKIA-Qwen2.5-3B-p2 es un cartucho de pesos cuantizados del modelo Qwen/Qwen2.5-3B-Instruct, empaquetado en el formato binario `.hpkia v2.0` mediante el motor de compresion HPKIA v2.0 Open Reference Engine desarrollado por Thi2011. El modelo subyacente es un transformer de arquitectura Qwen2 con aproximadamente 3.000 millones de parametros, optimizado para instrucciones y ajustado originalmente por Alibaba Qwen. El cartucho resultante ocupa 1.862,77 MB y esta disenado para carga directa mediante `mmap`, sin `pickle`.

La relevancia de esta publicacion radica en su esquema de compresion: combina una transformada rapida de Walsh-Hadamard (`FWHT128`) con cuantizacion residual vectorial asimetrica (RVQ) y un runtime en Triton consciente del hardware. El perfil `p2` aplica FP8 a las matrices de atencion y RVQ con `G=4` y `L=2` a las capas feed-forward, con `L=3` en el bloque 0 y la capa de salida. El objetivo es reducir el peso en disco y permitir inferencia en GPUs consumer, con cifras reportadas por el autor de entre 46 y 61 tok/s en decodificacion (BF16 KV, contexto de 8K) sobre una RTX 5060 de 8 GB, y hasta 129,97 tok/s con el runtime nativo Go/CUDA v3.0.

El modelo se publica bajo licencia `qwen-research`, heredada del modelo base, y no cuenta con descargas ni likes en el momento de la consulta. La informacion disponible proviene integramente de la model card y de los metadatos de Hugging Face; no se han encontrado resultados de benchmarks publicados ni datos detallados sobre idiomas o composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (base: Qwen2.5-3B-Instruct) |
| Parametros totales | Aproximadamente 3.000 millones (modelo base); el cartucho `.hpkia` ocupa 1.862,77 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de ejecucion reportada con `max_seq=8192`, KV en BF16) |
| Tipos de cuantizacion | Perfil `p2`: FP8 en atencion; RVQ asimetrica `G=4, L=2` en FFN (`L=3` en bloque 0 y capa de salida); transformada FWHT128 |
| Idiomas soportados | No disponible |
| Licencia | `qwen-research` (campo `license: other`, con enlace a la licencia del modelo base Qwen2.5-3B-Instruct) |
| Formato de pesos | Cartucho binario `.hpkia v2.0` (lectura con `mmap`, sin `pickle`) |
| Libreria | `hpkia-v2` |
| Tamano del repositorio | 2,0 GB |
| Runtime compatible | Runtime nativo Go/CUDA v3.x (`hpkia.exe` y `hpkia-worker-v3.exe`) y toolchain Python/Triton `v2_triton` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer denso de arquitectura Qwen2 con atencion por grupos (GQA) y unos 3.000 millones de parametros. Sobre ese checkpoint, HPKIA v2.0 no reentrena los pesos, sino que los comprime mediante un pipeline especifico: aplica una transformada rapida de Walsh-Hadamard de 128 dimensiones (`FWHT128`) para decorrelacionar los activaciones, y a continuacion cuantiza de forma asimetrica mediante cuantizacion residual vectorial (RVQ). En el perfil `p2`, las matrices de atencion se almacenan en FP8 y las capas feed-forward recurren a RVQ con `G=4` centros por etapa y `L=2` etapas de residuo, elevando a `L=3` en el bloque 0 y en la capa de salida para proteger la fidelidad de esas proyecciones mas sensibles.

El runtime asociado, escrito en Triton para la version `v2_triton` y en Go con kernels CUDA para la version nativa `v3.x`, implementa la descompresion y las operaciones de atencion de forma consciente del hardware. La version nativa emplea grafos CUDA (`CUDAGraph`) para reducir el overhead de lanzamiento de kernels, lo que explica la mejora observada frente a la ruta Triton. No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni sobre procesos de RLHF, DPO o similares aplicados en esta publicacion; dichos detalles pertenecen a la model card de Qwen2.5-3B-Instruct y no se reproducen aqui.

## Capacidades

- Generacion de texto en modo instruccion, heredada del ajuste de Qwen2.5-3B-Instruct.
- Razonamiento paso a paso: la model card reporta una prueba cualitativa de algebra resuelta correctamente ("10 motos, 8 carros").
- Generacion de codigo: se reporta codigo Python limpio, incluido el ejemplo `agrupar_anagramas`.
- Salida estructurada: generacion de JSON puro validado en la suite cualitativa de CLI.
- Deteccion de premisas falsas: se reporta un caso resuelto con la respuesta "0 litros".
- Soporte de contexto largo: hasta 8.192 tokens segun la configuracion de ejecucion reportada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling, agentes, vision o audio: no se documentan en la informacion disponible.

## Casos de uso

- Generacion de codigo en local: el modelo puede utilizarse en un portatil o estacion de trabajo con GPU consumer de 8 GB para autocompletar y explicar funciones Python, gracias a la decodificacion de 46-61 tok/s en la ruta Triton y hasta 129,97 tok/s en la ruta nativa Go/CUDA.
- Extraccion de datos estructurados en pipelines ETL: la capacidad de emitir JSON puro permite integrar el modelo como paso de normalizacion o clasificacion de registros dentro de un pipeline local sin salida a la nube.
- Asistente de razonamiento matematico y algebraico: los ejemplos reportados de resolucion paso a paso y deteccion de premisas falsas lo hacen adecuado para tareas de tutoria o validacion de problemas aritmeticos basicos.
- Prototipado rapido de chatbots de instruccion: la ventana de 8K tokens permite conversaciones multi-turno de longitud media en un entorno local, util para pruebas de concepto antes de escalar a modelos mayores.
- Evaluacion de tecnicas de compresion: el cartucho sirve como referencia reproducible para comparar el impacto de FP8 y RVQ frente al checkpoint original en tareas de generacion de codigo y razonamiento.
- Despliegue en entornos sin Python: la ruta nativa Go/CUDA (`hpkia.exe`) permite ejecutar el modelo en sistemas Windows o servidores sin dependencias de Python ni Triton, simplificando el empaquetado y la distribucion.
- Educacion e investigacion sobre cuantizacion: el repositorio del motor HPKIA permite experimentar con perfiles alternativos (`p0`, `p1`, `p2`) y medir trade-offs entre tamano, velocidad y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones de rendimiento de inferencia y pruebas cualitativas realizadas por el autor:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion (`max_seq=8192`, KV BF16) | 46,0 – 61,1 tok/s | RTX 5060 8 GB, Windows WDDM, ruta Triton |
| Decodificacion (8K BF16) | 129,97 tok/s | RTX 5060 8 GB, runtime nativo Go/CUDA v3.0 con CUDAGraph |
| Prefill | 2.953,8 tok/s | RTX 5060 8 GB, runtime nativo Go/CUDA v3.0 |
| Pruebas cualitativas | Codigo Python, algebra paso a paso, deteccion de premisa falsa, JSON puro | CLI suite del autor |

No se han encontrado cifras de MMLU, HumanEval, GSM8K ni de otras evaluaciones estandar en la informacion proporcionada, por lo que no se comparan valores numericos con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: el cartucho ocupa 1.862,77 MB en disco; con KV en BF16 y contexto de 8K, el autor reporta ejecucion estable en una GPU de 8 GB (RTX 5060) sin detallar el pico exacto de VRAM.
- GPU recomendadas: el autor valida la RTX 5060 de 8 GB en Windows con WDDM. No hay datos para A100, H100, RTX 4090 ni otras GPU.
- GPU consumer: si, cabe en GPUs de 8 GB segun la evidencia reportada por el autor; no hay validacion en GPUs de 6 GB o menos.
- Opciones de despliegue: runtime nativo Go/CUDA v3.x (`hpkia.exe` y `hpkia-worker-v3.exe`) y toolchain Python/Triton `v2_triton` (`python -m engine.v2_triton chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,0-61,1 tok/s en decodificacion con la ruta Triton y 129,97 tok/s con la ruta nativa Go/CUDA; prefill de 2.953,8 tok/s en la ruta nativa, todo sobre RTX 5060 de 8 GB.
- Requisitos de software: la ruta nativa requiere descargar los ejecutables desde GitHub Releases; la ruta Triton requiere clonar el repositorio HPKIA e instalarlo con `pip install -e .`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen2.5-3B-p2 (este) | ~3B | 8.192 tokens | `.hpkia v2.0`, 1.862,77 MB | qwen-research | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (original) | ~3B | Hasta 128K tokens segun el modelo base, no verificado en esta publicacion | Safetensors (formato habitual de Qwen), tamano no disponible | qwen-research | Amplia, referenciado como base |
| Otras variantes cuantizadas de Qwen2.5-3B (GGUF, AWQ, GPTQ) | ~3B | Depende del runtime | No disponible | Sujeta a la licencia del base | Comunitaria, no verificada en esta informacion |

La comparativa se limita al modelo base y a la categoria generica de cuantizaciones comunitarias. No hay datos de rendimiento de benchmarks que permitan una comparacion cuantitativa frente a alternativas de la misma talla.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `qwen-research` puede limitar o condicionar el uso comercial; es necesario revisar la licencia del modelo base antes de cualquier despliegue en produccion.
- Sin benchmarks publicados: no existen cifras de MMLU, HumanEval, GSM8K ni evaluaciones estandar que permitan estimar la degradacion de calidad introducida por la cuantizacion FP8 + RVQ frente al checkpoint original.
- Rendimiento medido por el autor: las cifras de tok/s provienen de pruebas unicas en una RTX 5060 con Windows WDDM y no estan verificadas de forma independiente.
- Sesgos: no disponible; se heredarian del modelo base Qwen2.5-3B-Instruct, no documentados en esta publicacion.
- Riesgo de alucinacion: no cuantificado; el modelo base es de 3B parametros y la cuantizacion agresiva puede aumentar la probabilidad de errores facticos, sin datos que lo confirmen.
- Idiomas: la informacion no detalla la cobertura linguistica del modelo empaquetado.
- Restricciones de contexto: las mediciones se limitan a 8K tokens; no se documenta si el cartucho soporta contextos mayores que los del modelo base.
- Dependencia del entorno: la ruta nativa solo se ha validado en Windows con WDDM; el soporte en Linux o en GPUs de otras arquitecturas no esta documentado.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen2.5-3B-p2
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Releases del runtime nativo Go/CUDA: https://github.com/thiag02011/HPKIA/releases
