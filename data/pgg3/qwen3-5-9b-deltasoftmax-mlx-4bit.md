# pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit

## Resumen

Qwen3.5-9B-DeltaSoftmax-MLX-4bit es una version cuantizada a 4 bits, en formato MLX, del modelo Qwen3.5-9B modificado con la tecnica Delta-Softmax Attention, desarrollada por Ping Guo y colaboradores (arXiv:2612.20844). El modelo base es Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parametros, y sobre el se aplica una modificacion del mecanismo de atencion orientada a lograr un consumo de memoria constante durante la generacion, independiente de la longitud de la secuencia.

La innovacion principal es el mecanismo de "key-selective erasure" (borrado selectivo de claves) mediante un kernel de borrado basado en casquete esferico coseno con umbral, que permite mantener hechos persistentes en memoria sin decaimiento y con un coste de 0,0 B por token desde 4K hasta 262K tokens. El autor publica el modulo FP32 original (130 MB), esta variante MLX 4-bit (4,82 GiB de pesos) y una variante MLX 8-bit.

Es relevante porque propone una alternativa a las tecnicas habituales de gestion de contexto largo (ventanas deslizantes, atencion dispersa, compresion de KV cache) con un objetivo de memoria constante y recall sin limite, y lo empaqueta en un formato ejecutable en Macs con Apple Silicon de 16 GB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atencion Delta-Softmax (key-selective erasure) |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 262K tokens (evaluado en el rango 4K-262K con memoria constante) |
| Tipos de cuantizacion | 4-bit affine (group_size=64) en el backbone; tensores `erase_kernel` (120) en FP32; existe variante MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B y sustituye el mecanismo de atencion estandar por Delta-Softmax Attention, descrita en el paper "Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling" (Guo et al., 2026). La tecnica aplica un borrado selectivo de claves mediante un umbral sobre un casquete esferico coseno, de modo que las claves asociadas a hechos persistentes sobreviven con decaimiento nulo mientras que el resto se elimina. El resultado declarado es un uso de memoria de 0,0 B/tok a lo largo de 4K-262K tokens.

En esta build MLX 4-bit, el backbone se cuantiza con cuantizacion afina de 4 bits y `group_size=64`, mientras que los 120 tensores del `erase_kernel` se conservan en FP32 para preservar la precision del mecanismo de borrado (el autor indica un SHA-256 de referencia `c42917f6...`). El runtime emplea un shader Metal personalizado (`mx.fast.metal_kernel`) con SIMDgroup para la supervivencia de paginas y una `DeltaSoftmaxPagedCache`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento de contexto largo con recall sin limite declarado y memoria constante entre 4K y 262K tokens.
- Ejecucion nativa en Apple Silicon mediante MLX y kernels Metal personalizados.
- Soporte de cuantizacion mixta: backbone en 4 bits y kernel de borrado en FP32.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Analisis de documentos extensos en local: el modelo puede procesar hasta 262K tokens con memoria constante, lo que permite resumir o consultar contratos, informes o libros completos en un Mac de 16 GB sin que el consumo de memoria crezca con la longitud de la entrada.
- Asistentes conversacionales de larga duracion: la propiedad de recall sin limite y decaimiento nulo para hechos persistentes es adecuada para sesiones prolongadas en las que el modelo debe recordar datos fijados al inicio de la conversacion.
- Procesamiento de codigo en repositorios grandes: con 262K tokens de contexto se pueden incluir varios ficheros y el historial de cambios en un mismo prompt para tareas de revision o generacion de parches.
- Inferencia privada en portatiles Apple Silicon: al ejecutarse con MLX en Macs de 16 GB o mas (6,51 GB de pico con prompt corto), permite desplegar un modelo de 9B sin GPU dedicada ni conexion a la nube.
- Investigacion sobre mecanismos de atencion: el modelo sirve como referencia reproducible para comparar Delta-Softmax frente a atencion estandar en tareas de recuperacion de informacion a largo plazo.
- Evaluacion de cuantizacion mixta: la combinacion de backbone 4-bit con kernel FP32 permite estudiar el impacto de la precision en el mecanismo de borrado frente a la variante MLX 8-bit publicada por el mismo autor.
- Prototipado de pipelines RAG con contexto masivo: la memoria constante simplifica el dimensionamiento de recursos al no depender del numero de tokens acumulados en la KV cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una figura de escalado de memoria constante entre 4K y 262K tokens (`fig3_qwen35_9b_262k.png`) y cifras de memoria: 4,82 GiB de pesos y 6,51 GB de pico con prompt corto. No hay datos de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,82 GiB de pesos en 4-bit; pico de 6,51 GB con prompt corto segun el autor. El consumo adicional por token es de 0,0 B/tok declarado en el rango 4K-262K.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o mas (requisito explicito del autor). No se documenta soporte para GPU NVIDIA.
- Cabe en GPU consumer: si, en Macs con Apple Silicon de 16 GB o mas; no se indica compatibilidad con GPUs consumer de NVIDIA, AMD u otras.
- Opciones de despliegue: `mlx-lm` (rama `feat/delta-softmax-qwen35` del fork de pgg3, pendiente de fusion en PyPI), con comando `mlx_lm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-DeltaSoftmax-MLX-4bit | 9B | hasta 262K | 0,0 B/tok (4K-262K) | apache-2.0 | Hugging Face (MLX, 4-bit) |
| Qwen3.5-9B-DeltaSoftmax-MLX-8bit | 9B | hasta 262K | 0,0 B/tok (4K-262K) | apache-2.0 | Hugging Face (MLX, 8-bit) |
| Qwen3.5-9B-DeltaSoftmax (FP32) | 9B | hasta 262K | 0,0 B/tok (4K-262K) | apache-2.0 | Hugging Face (modulo FP32, 130 MB) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

Las tres variantes DeltaSoftmax comparten arquitectura y difieren en precision y formato; no se dispone de datos de rendimiento para comparar frente al Qwen3.5-9B original ni frente a otros modelos de 9B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion a 4 bits del backbone puede incrementar la degradacion respecto al modelo FP32.
- Limitaciones de contexto o idioma: el rango evaluado es 4K-262K tokens; no se documentan idiomas soportados ni comportamiento fuera de ese rango.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Dependencia de un fork no fusionado de `mlx-lm`: la instalacion requiere `git+https://github.com/pgg3/mlx-lm.git@feat/delta-softmax-qwen35`, lo que introduce riesgo de mantenimiento y de compatibilidad con versiones futuras.
- Solo Apple Silicon: el runtime depende de MLX y de un shader Metal personalizado; no hay soporte documentado para CUDA, ROCm ni CPU.
- Preservacion del kernel en FP32: los 120 tensores `erase_kernel` no se cuantizan, por lo que la build 4-bit no reduce la huella de esa parte del modelo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- La cuantizacion 4-bit con `group_size=64` puede afectar a tareas sensibles a precision; el autor publica una variante 8-bit como alternativa.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit
- Modulo FP32 DeltaSoftmax: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Build MLX 8-bit: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.20844
- Pagina de proyecto interactiva: https://papers.guo-ping.com/delta-softmax/
- Repositorio GitHub: https://github.com/pgg3/delta-softmax
- Fork de mlx-lm con soporte DeltaSoftmax: https://github.com/pgg3/mlx-lm/tree/feat/delta-softmax-qwen35
