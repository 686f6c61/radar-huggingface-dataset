# unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-sm12x

## Resumen

DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-sm12x es un pack híbrido de cuantización de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario unigilby y empaquetado con la librería TensorFold. No es un modelo entrenado desde cero, sino una redistribución de pesos del modelo base de DeepSeek preparada específicamente para ejecutarse en dos nodos NVIDIA DGX Spark GB10 (`sm_121a`, 128 GB de memoria unificada cada uno) mediante paralelismo de expertos TP2 sobre RoCE/NCCL.

La propuesta técnica combina una base fría residente en memoria de 66,48 GiB por Spark, cuantizada con el esquema CPT-I8 CurveTQ ROT_NONE a 2,00-2,50 bits por peso, con un "compañero caliente" en NVMe que contiene los pesos MXFP4 originales sin tocar (4,25 bpw) de los 384 expertos enrutados por capa. Un pool dinámico de 20 GiB por Spark promueve los expertos más solicitados a la GPU en tiempo de ejecución, de modo que el modelo conserva fidelidad numérica casi lossless en las rutas activas mientras reduce la huella de memoria estática.

El interés actual de este pack es que demuestra una vía práctica para servir un modelo MoE de gran tamaño con contexto de 163.840 tokens en hardware de escritorio de gama alta (dos DGX Spark), con benchmarks verificados en vivo que reportan 93,0% de acierto en una suite de calidad de 228 ítems, un 99,1% de acuerdo con la referencia lossless de 512 GB y velocidades de prefill de hasta 846,4 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención MLA, 40 capas, 384 expertos enrutados por capa, 40 expertos compartidos, torre de visión y 3 capas MTP DSpark integradas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 163.840 tokens (configurada en los benchmarks; `TF_DSV41_CONTEXT=163840`) |
| Tipos de cuantizacion | CPT-I8 CurveTQ ROT_NONE (`state_bits=12`, `SIOQ_SCALE_TILE128_FP16`), 2,00 bpw en capas internas L4-L35 y 2,50 bpw en capas externas L0-L3 y L36-L39; compañero caliente MXFP4 a 4,25 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SiOQ (`.sioq` y `.sioqhi`, formato mmap zero-copy de TensorFold, alineado a 4 KiB para sm12x) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con atención MLA (Multi-head Latent Attention), 384 expertos enrutados por capa y 40 expertos compartidos. Incluye además una torre de visión, 8 tensores de proyección Engram y tres capas MTP (Multi-Token Prediction) DSpark integradas para decodificación especulativa. El pack no modifica el entrenamiento: los pesos del trunk (embeddings, `lm_head`, atención MLA, expertos compartidos, torre de visión, capas MTP y proyecciones Engram, 3.921 tensores en total) se conservan sin pérdida (0 bits perdidos) en 17,48 GiB totales.

La innovación del pack está en la capa de cuantización y ejecución. SiOQ (Silicon-Optimized Quantization) es un formato de pesos mmap zero-copy y una pila de empaquetado y kernels de precisión mixta orientada a maximizar el ancho de banda de memoria por generación de ISA. Sobre los 40 bloques MoE enrutados se aplica CPT-I8 CurveTQ ROT_NONE con `state_bits=12`, usando 2,50 bpw en las 8 capas externas y 2,00 bpw en las 32 internas, con kernels CUDA para `sm_121a` sin stack ni spill. El modo DynaMoE mantiene en NVMe los pesos MXFP4 originales de los 384 expertos por capa (269 GiB en total, 134,5 GiB por rango en TP2, fijados criptográficamente por `weights_sha256` frente a los pesos fríos) y promueve dinámicamente los expertos más calientes a un pool de 20 GiB por Spark (1.125 slots activos por Spark, 2.250 expertos MXFP4 lossless en TP2). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento ("thinking") verificado en el benchmark de matemáticas (`17 × 23` superado a 45,3 tok/s).
- Razonamiento matemático y de código: la decodificación con DSpark MTP alcanza 28,9 tok/s en matemáticas y 32,5 tok/s en código en `c=1`.
- Tool calling paralelo: el benchmark reporta 2/2 llamadas paralelas correctas (Tokio y París).
- Decodificación especulativa mediante las tres capas MTP DSpark integradas en el modelo base.
- Contexto largo de hasta 163.840 tokens, con prueba NIAH superada en 114.062 tokens (aguja exacta `74928163`, 806,1 tok/s, 141,5 s).
- Capacidades de visión heredadas de la torre de visión del modelo base (conservada sin pérdida en el trunk).
- Soporte de tablas Engram externas en NVMe (~94,4 GiB por Spark, 0 B de VRAM) para memoria de largo plazo.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat de contexto largo en dos DGX Spark: el pack mantiene 163.840 tokens de ventana con 108 GiB de RAM por Spark y 13 GiB de margen libre, lo que permite conversaciones multi-turno muy extensas sin degradar la huella de memoria estática.
- Asistente de razonamiento matemático y de código en producción: el modo thinking y las capas MTP DSpark ofrecen 28,9-32,5 tok/s en decodificación `c=1`, suficiente para asistentes interactivos de programación y resolución de problemas.
- Agentes con tool calling paralelo: el benchmark valida 2/2 llamadas paralelas correctas, lo que permite orquestar agentes que consultan varias herramientas en una sola ronda.
- Análisis de documentos extensos y recuperación de información: la prueba NIAH a 114.062 tokens con 806,1 tok/s de prefill hace viable indexar y consultar corpus largos en un solo paso.
- Evaluación de cuantizaciones y reproducibilidad de investigación: el pack incluye la suite de calidad de 228 ítems de TensorFold con acuerdo del 99,1% frente a la referencia lossless de 512 GB, útil para estudios de fidelidad de cuantización.
- Despliegue en hardware de escritorio de gama alta: dos DGX Spark GB10 con 256 GB de memoria unificada total y RoCE/NCCL permiten servir un MoE de 40 capas y 384 expertos sin clúster de datacenter.
- Inferencia multimodal con torre de visión: la torre de visión se conserva sin pérdida en el trunk, por lo que el pack mantiene las capacidades de visión del modelo base.

## Benchmarks y rendimiento

Benchmarks verificados en vivo sobre 2× NVIDIA DGX Spark GB10 TP2 (`TF_DSV41_DYNAMOE_HOT_GIB=20`, contexto 163.840, DSpark MTP y Engram TP2):

| Metrica | Resultado verificado | vs Spark TP2 estatico 2.9bpw-sm12x |
|---|---:|---:|
| Carga en frio del modelo | 98,5 s (108 GiB usados / 13 GiB libres por Spark) | 2 GiB menos de RAM por Spark |
| Matematicas + thinking (`17 × 23`) | PASS (45,3 tok/s) | +32,5% |
| Tool calling paralelo | 2/2 PASS (Tokio, Paris) | Ambos PASS |
| Decodificacion DSpark MTP `c=1` (quicksort / codigo / matematicas / chat) | 36,1 / 32,5 / 28,9 / 22,3 tok/s | Comparable (+6,3% en matematicas) |
| Escalado de prefill (`pp282 / pp2163 / pp8661`) | 424,5 / 776,9 / 846,4 tok/s | 1,78× / 2,82× / 2,99× mas rapido |
| NIAH con contexto de 131K (114.062 tok) | PASS (806,1 tok/s, 141,5 s, aguja exacta `74928163`) | 2,76× mas rapido |

Suite de calidad oficial de TensorFold (228 ítems, `tools/quality_suite.py`):

| Pack | Global (228) | GSM8K | MMLU | Instrucciones | Contexto largo | Acuerdo vs L0 512 GB |
|---|---:|---:|---:|---:|---:|---:|
| L0-nax (referencia lossless 512 GB) | 212/228 (93,0%) | 95/100 | 89/100 | 20/20 | 8/8 | Referencia |
| Spark TP2 2.9bpw-sm12x (estatico) | 212/228 (93,0%) | 96/100 | 88/100 | 20/20 | 8/8 | 222/228 (97,4%) |
| Spark TP2 DynaMoE-2.1bpw-sm12x (20 GiB caliente/Spark) | 212/228 (93,0%) | 96/100 | 88/100 | 20/20 | 8/8 | 226/228 (99,1%) |

## Requisitos de hardware

- Memoria: 108 GiB de RAM unificada usados por Spark (8,9 GiB de trunk, 66,48 GiB de base fría EP y 19,99 GiB de pool caliente MXFP4) sobre 128 GB totales, con 13 GiB libres de margen.
- Almacenamiento: el repositorio ocupa 450,4 GB; el compañero caliente MXFP4 en NVMe suma 269 GiB (134,5 GiB por rango en TP2) y las tablas Engram externas ~94,4 GiB por Spark.
- GPU: 2× NVIDIA DGX Spark GB10 (`sm_121a`, `layout_abi=3`, alineación de 4 KiB), con paralelismo de expertos TP2 sobre RoCE/NCCL de doble raíl.
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el pack está compilado y dimensionado para `sm_121a` y requiere la memoria unificada de dos Spark.
- Despliegue: TensorFold (`tensorfold-dsv41` / `tf-dsv41`, rama `sioq-v093`), compilado con `zig build dsv41-serve -Dsm=121`; lanzar primero el Rank 1 y después el Rank 0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación `c=1` de 22,3-36,1 tok/s según tarea; prefill de 424,5-846,4 tok/s según longitud; carga en frío de 98,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-sm12x (este pack) | no disponible (MoE 40 capas, 384 expertos) | 163.840 | 93,0% suite 228 ítems; 99,1% acuerdo vs L0 | MIT | Hugging Face, librería TensorFold, 450,4 GB |
| DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-sm12x | no disponible (mismo modelo base) | no disponible | 93,0% suite 228 ítems; 97,4% acuerdo vs L0; 2,76× más lento en NIAH 131K | MIT | Hugging Face, 195 GiB en disco, sin NVMe |
| L0-nax (referencia lossless 512 GB) | no disponible (mismo modelo base) | no disponible | 93,0% suite 228 ítems (referencia) | no disponible | Referencia interna de TensorFold, 512 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El pack está acoplado a hardware específico: kernels CUDA para `sm_121a` y `layout_abi=3 (sm12x)`, por lo que no es portable a otras GPU sin recompilación o sin kernels compatibles.
- La inferencia requiere el compañero caliente MXFP4 en NVMe (269 GiB) y, opcionalmente, las tablas Engram (~94,4 GiB por Spark); sin ellos, el rendimiento y la fidelidad caen al modo estático (97,4% de acuerdo frente al 99,1%).
- La cuantización a 2,00-2,50 bpw en las capas frías introduce pérdida numérica en los expertos no promovidos al pool caliente; el pack mitiga esto con DynaMoE, pero no lo elimina.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del pack; deben evaluarse sobre el modelo base.
- El modelo base y el pack no documentan el número de parámetros totales ni activos, lo que dificulta estimar costes de cómputo fuera del hardware objetivo.
- La licencia MIT del pack no necesariamente cubre los términos del modelo base; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; se trata de un pack reciente sin validación comunitaria amplia.
- Los benchmarks reportados son del autor del pack y se midieron en un entorno concreto (2× DGX Spark GB10, RoCE, configuración específica de variables de entorno); no se han replicado de forma independiente.

## Enlaces

- Hugging Face del pack: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-DynaMoE-2.1bpw-sm12x
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio TensorFold (rama `sioq-v093`): https://github.com/gilby/TensorFold/tree/sioq-v093
- Pack alternativo estático 2.9bpw: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-SiOQ-2.9bpw-sm12x
- Tablas Engram TP2: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1214-engram-tp2
