# sirluk/Qwen3-8B-KVpop-4x

## Resumen

Qwen3-8B-KVpop-4x es una variante de Qwen3-8B (desarrollado por Alibaba Qwen) adaptada por el usuario sirluk para aplicar KVpop, un metodo de compresion de la cache KV basado en atencion dispersa. El modelo mantiene los pesos de Qwen3-8B (8.200 millones de parametros) y anade en cada capa de self-attention un pequeno scorer mLSTM por cabeza KV que predice que tokens antiguos seran utiles para consultas futuras, de modo que la cache de inferencia conserva solo tokens sink, un top-k puntuado y una ventana reciente.

La modificacion se destila con una longitud de contexto de 16.384 tokens y logra aproximadamente un 75 % de compresion de cache (4x): la cache mantiene como maximo 4.032 entradas por cabeza (4 sink + 3.772 de largo alcance puntuadas + 256 recientes). El repositorio es autocontenido: incluye codigo del modelo, cache personalizada, kernels mLSTM vendorizados y pesos, cargados mediante `trust_remote_code`. Es relevante porque permite reducir el coste de memoria y latencia de la cache KV en inferencia de contexto largo sin degradar el rendimiento en razonamiento matematico respecto al modelo denso original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con atencion dispersa KVpop (scorer mLSTM por cabeza KV) |
| Parametros totales | 8.200.394.880 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (contexto de destilacion) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | No disponible (heredados de Qwen3-8B, no declarados en la ficha) |
| Licencia | nxai-community-license (etiquetada como `other`) |
| Formato de pesos | safetensors (libreria transformers, `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8.200 millones de parametros, y lo modifica retroactivamente con KVpop. En cada capa de self-attention se anade un scorer mLSTM ligero por cabeza KV que asigna una puntuacion de importancia a los tokens antiguos; la cache de inferencia retiene `[tokens sink] + [top-k puntuados] + [ventana deslizante]`, con un presupuesto fijo de 4.032 entradas por cabeza a 16.384 tokens de contexto. El scorer es stateful y emplea una lectura diferida (delayed scoring): espera a que un token salga de la ventana reciente protegida antes de asignarle su puntuacion de largo alcance, lo que segun la ablacion del paper mejora la precision de token en 0,2 puntos porcentuales frente a la puntuacion inmediata tras 2.000 pasos de entrenamiento.

El repositorio es autocontenido y vendoriza los kernels mLSTM necesarios (`kvpop_mlstm_kernels.py`), sin requerir el paquete externo `mlstm_kernels`. Se ofrecen dos backends de cache con el mismo presupuesto: dinamico (por defecto, crece y poda) y estatico (`config.use_static_cache=True` o variable de entorno `USE_STATIC_CACHE=1`). Una actualizacion de 2026-11-25 corrige la normalizacion del scorer en decodificacion token a token para alinearla con la usada en entrenamiento y prefill (`step_normalizer="chunkwise"`), sin cambiar los pesos.

## Capacidades

- Generacion de texto conversacional en ingles (heredada de Qwen3-8B).
- Razonamiento matematico de competicion (AIME, HMMT) con pass@1 evaluado con 16 rollouts.
- Razonamiento multi-paso y modo de pensamiento propios de Qwen3.
- Inferencia con cache KV comprimida 4x (75 %) para contextos de hasta 16.384 tokens.
- Dos backends de cache seleccionables (dinamico y estatico).
- Soporte de `apply_chat_template` para formato conversacional.
- Tool calling / function calling: no disponible explicitamente en la ficha (heredado de Qwen3-8B).
- Capacidades multilingues: no disponible (no declaradas en la ficha).
- Vision / audio: no soportadas.

## Casos de uso

- Razonamiento matematico de competicion: el modelo mantiene un rendimiento medio de 0,44 en AIME 2024, AIME 2025, HMMT 2502 y HMMT 2511 (relativo 1,04 frente al Qwen3-8B denso), por lo que es adecuado para evaluaciones de matematicas avanzadas con presupuesto de cache reducido.
- Inferencia de contexto largo con memoria acotada: al limitar la cache a 4.032 entradas por cabeza a 16.384 tokens, permite servir conversaciones largas en GPUs con VRAM limitada donde el Qwen3-8B denso no cabria con la cache completa.
- Atencion al cliente multi-turno: la ventana reciente de 256 tokens mas los 3.772 tokens de largo alcance puntuados conservan el contexto relevante de conversaciones extensas sin crecer linealmente con la longitud.
- Procesamiento de documentos largos: resumen y preguntas sobre documentos de hasta 16.384 tokens con un coste de cache 4x menor, util en pipelines de extraccion de informacion.
- Despliegue en produccion con latencia sensible: segun el benchmark del paper a batch size 1 en Qwen3-8B con 75 % de compresion, KVpop reduce la latencia end-to-end a medida que crece la longitud de generacion frente a atencion densa y DMS.
- Investigacion en atencion dispersa: el repositorio autocontenido con scorer mLSTM y kernels vendorizados sirve como base reproducible para experimentar con compresion de cache KV.
- Generacion de codigo y asistencia tecnica: hereda las capacidades de Qwen3-8B para tareas de programacion, aunque la ficha no aporta benchmarks especificos de codigo.

## Benchmarks y rendimiento

Resultados de razonamiento matematico del checkpoint (pass@1 estimado con 16 rollouts por prompt; `Abs.` es la media de los cuatro benchmarks y `Rel.` es relativo al profesor denso):

| Modelo | Compresion | AIME 2024 | AIME 2025 | HMMT 2502 | HMMT 2511 | Avg. Abs. | Avg. Rel. |
|:------|:-----------:|----------:|----------:|----------:|----------:|----------:|----------:|
| Dense Qwen3-8B teacher | — | 0,58 | 0,49 | 0,28 | 0,37 | 0,43 | 1,00 |
| Qwen3-8B-KVpop-4x (este checkpoint) | 75 % | 0,58 | 0,50 | 0,32 | 0,38 | 0,44 | 1,04 |

Nota: estos resultados usan el decodificador corregido tras la actualizacion de 2026-11-25; los valores previos con el decodificador antiguo eran 0,57 / 0,48 / 0,31 / 0,38 (media 0,44). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en bfloat16 ocupan aproximadamente 16,4 GB (tamano del repo), por lo que se necesita una GPU con al menos ~18-20 GB de VRAM para cargar el modelo en precision completa; con cuantizacion a 8 bits o 4 bits el requisito bajaría, aunque la ficha no documenta cuantizaciones soportadas.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o mas (RTX 4090, RTX 3090) para bfloat16 con la cache KVpop comprimida.
- GPU consumer: cabe en RTX 4090 / 3090 en bfloat16; el requisito de CUDA es obligatorio porque el scorer usa un kernel Triton (umbrales top-k por prefijo) y el backend mLSTM no se ejecutan en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico backend documentado); el modelo no documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Se incluye `verify_generation.py` como comprobacion lista para ejecutar.
- Latencia y throughput: el paper reporta que, a batch size 1 en Qwen3-8B con 75 % de compresion, KVpop obtiene una latencia end-to-end sustancialmente menor que atencion densa y DMS a medida que crece la longitud de generacion; no se dan cifras absolutas en la ficha.
- Nota de ejecucion: el modelo se construye y carga en CPU, pero la generacion debe ejecutarse en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-KVpop-4x (este) | 8.200 M | 16.384 | 75 % (4x) | nxai-community-license | Hugging Face, transformers |
| Qwen/Qwen3-8B (profesor denso) | 8.200 M | No disponible en la ficha | Sin compresion | Qwen (no especificada en la ficha) | Hugging Face |
| DMS (referencia del paper) | No disponible | No disponible | No disponible | No disponible | No disponible |

En la comparativa de razonamiento matematico, el checkpoint KVpop-4x iguala o supera ligeramente al profesor denso (media 0,44 frente a 0,43; relativo 1,04) con un 75 % de compresion de cache, y en el benchmark de latencia del paper supera a atencion densa y DMS a batch size 1 a medida que crece la generacion.

## Limitaciones y advertencias

- Requiere GPU CUDA: los kernels Triton y mLSTM no funcionan en CPU; el modelo carga en CPU pero no genera.
- La licencia nxai-community-license es distinta de la de Qwen3-8B y debe revisarse antes de uso comercial; la ficha la etiqueta como `other`.
- Contexto de destilacion limitado a 16.384 tokens; el comportamiento mas alla de esa longitud no esta documentado.
- Idiomas soportados no declarados en la ficha; las capacidades multilingues de Qwen3-8B no estan verificadas para esta variante.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo de 8B, puede producir contenido incorrecto en tareas factuales.
- Sesgos conocidos no documentados en la ficha.
- Solo se documenta despliegue via transformers con `trust_remote_code`; no hay soporte confirmado para vLLM, llama.cpp, Ollama o TGI.
- La actualizacion de 2026-11-25 corrige la normalizacion del scorer en decodificacion; para reproducir el comportamiento anterior hay que anadir `"step_normalizer": "kernel"` en `mlstm_kernel_kwargs` de `config.json`.
- El repositorio tiene 30 descargas y 3 likes: es un checkpoint de investigacion con validacion comunitaria escasa.
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sirluk/Qwen3-8B-KVpop-4x
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper KVpop: https://arxiv.org/abs/2607.05061
- Licencia: https://huggingface.co/sirluk/Qwen3-8B-KVpop-4x/blob/main/LICENSE
