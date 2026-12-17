# yammeringing/Kimi-K3.1-Pro-EXL3-FP8M

## Resumen

Kimi-K3.1-Pro-EXL3-FP8M es una cuantizacion derivada del modelo multimodal moonshotai/Kimi-K3.1-Pro, publicada por el usuario yammeringing. Se trata de un checkpoint preparado especificamente para servir en un cluster de 8 nodos NVIDIA DGX Spark (GB10) mediante un fork de vLLM, con un peso total de 785,9 GB repartidos en 92 sidecars EXL3 y safetensors densos fragmentados.

El modelo mantiene la arquitectura MoE del original (92 capas MoE con 896 expertos cada una, 247.296 matrices) y aplica un esquema de cuantizacion mixto: los expertos enrutados usan tiles trellis EXL3_K2_LUT_E4M3 a ~2,0 bits por peso, mientras que la parte densa (MLP compartido) se cuantiza en FP8 (float8_e4m3fn). Las capas de atencion MLA/KDA/DSA-indexer, embeddings, router gate, normas y la torre de vision MoonViT-3D permanecen en BF16.

Su relevancia es practica: el modelo padre en BF16 requiere ~110 GiB por rank con TP8 y no cabe en los 8 Sparks, mientras que esta version carga a 96,97 GiB/rank con un presupuesto de KV de 279.883 tokens a contexto 262.144. No es un checkpoint compatible con vLLM o Transformers estandar: exige un fork concreto y un formato de sidecar `exl3-v1` que upstream no soporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (92 capas MoE, 896 expertos por capa) con atencion MLA/KDA/DSA-indexer y torre de vision MoonViT-3D |
| Parametros totales | no disponible (peso total del artefacto: 785,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3_K2_LUT_E4M3 (~2,0 bpw) en expertos enrutados; FP8 float8_e4m3fn con weight_scale escalar en MLP denso; BF16 en atencion, embeddings, router, normas y vision |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1-Pro License (Moonshot AI), etiquetada como "other" |
| Formato de pesos | safetensors (densos fragmentados) + sidecars `exl3-v1` (`exl3-layer-*.safetensors` y `exl3-manifest.json`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Kimi-K3.1-Pro original: un transformer MoE con 92 capas de mezcla de expertos, cada una con 896 expertos, lo que suma 247.296 matrices de experto. La atencion combina mecanismos MLA (Multi-head Latent Attention), KDA y un indexador DSA, y el modelo incluye una torre de vision MoonViT-3D, lo que explica su pipeline `image-text-to-text`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta ficha es la cuantizacion. Los expertos enrutados se convierten desde el MXFP4 del original a tiles trellis EXL3_K2_LUT_E4M3 con rotaciones de Hadamard solo de signos, busqueda de `g_scale` y refit de rotacion; la similitud coseno media frente al origen es 0,951961 (minimo 0,942244). El MLP denso se pasa a FP8 con similitud coseno minima de 0,999645 frente al padre BF16. El productor declarado es `wimshurst-exl3-v1` y los slots se re-fragmentan en carga, de modo que los mismos ficheros sirven para cualquier grado de tensor parallelism admitido por el loader. El objetivo del FP8 en la parte densa es precisamente reducir el consumo por rank para que el modelo quepa en 8 Sparks.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento permanente: el modelo siempre piensa y expone el parametro `reasoning_effort` con niveles low, high y max.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre MoonViT-3D en BF16.
- Contexto largo de 262.144 tokens, con presupuesto de KV de 279.883 tokens en la configuracion validada.
- Decodificacion especulativa con drafter DSpark (k=7) y muestreo greedy con rechazo por bloque.
- Soporte de vision obligatoria en el endpoint: la suite de validacion "strict + required-vision" paso 10/10.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede ingerir hasta 262.144 tokens de contexto y combinar texto con capturas o paginas escaneadas gracias a la torre MoonViT-3D, lo que permite resumir informes, contratos o expedientes completos sin trocear.
- Revision de codigo sobre repositorios grandes: con contexto de 256K y modo de razonamiento configurable, es viable cargar varios ficheros y discutir cambios, aunque la latencia de prefill largo (unos 10 minutos para 250K tokens) obliga a cachear el prefijo.
- Asistente de investigacion con recuperacion de agujas en contexto largo: las pruebas needle a 139K y 250K al 50% de profundidad pasaron en cache fria, cache caliente y control sin cache, lo que respalda tareas de QA sobre corpus extensos.
- Servicio multimodal en infraestructura DGX Spark: el checkpoint esta disenado para un cluster de 8 nodos GB10 con TP8/PP1/DCP1 sobre RoCE, por lo que encaja en despliegues on-premise con esa flota concreta.
- Evaluacion de cuantizacion en produccion: util para equipos que quieran medir el impacto de EXL3 a ~2 bpw frente al BF16 en tareas reales, con la advertencia de que la calidad mas alla de la similitud coseno y las pruebas needle no esta medida.
- Generacion aumentada con decodificacion especulativa: el drafter DSpark con k=7 y aceptacion agrupada del 28,4% permite acelerar la decodificacion en ventanas de servicio, util en cargas interactivas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son operativos: decodificacion de secuencia unica a 14,7 tok/s en contexto corto y 11,0 tok/s con prompt de 128K; aceptacion de DSpark del 28,4% en banco a temperatura 0 y longitud media aceptada de ~3,5-4; carga a 96,97 GiB/rank con `gpu-memory-utilization: 0.87`; y ~10 minutos por brazo de prefill de 250K tokens.

## Requisitos de hardware

- VRAM estimada: 96,97 GiB por rank en la configuracion validada (TP8), con `gpu-memory-utilization: 0.87`; el artefacto completo pesa 785,9 GB.
- GPU recomendadas: 8 nodos NVIDIA DGX Spark (GB10, sm_121a) interconectados por RoCE; no hay datos de despliegue en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no, el checkpoint requiere un cluster de 8 nodos DGX Spark.
- Opciones de despliegue: fork `ianlevesque/vllm` en el commit `05aee063487ad6bfdace3b7c478ca92f0df4f4c4` (rama `k31-parser-fix/2026-11`), FlashInfer 0.7.4 con cinco carries b12x, Torch 2.14.0 e InstantTensor 0.2.2, todo compilado para sm_121a. No funciona con vLLM upstream ni con Transformers estandar.
- Configuracion de servicio: TP8/PP1/DCP1, `FLASHINFER_MLA_SPARSE_SM120`, KV en `fp8_ds_mla`, `moe-backend: b12x`, `load-format: instanttensor`, prefix caching activado, contexto 262.144.
- Latencia y throughput: 14,7 tok/s en decodificacion de secuencia unica a contexto corto y 11,0 tok/s con prompt de 128K; prefill de 250K en torno a 10 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-EXL3-FP8M (este) | no disponible (785,9 GB en disco) | 262.144 | EXL3 ~2 bpw + FP8 denso | Kimi K3.1-Pro License | Hugging Face, requiere fork de vLLM |
| moonshotai/Kimi-K3.1-Pro (padre) | no disponible | no disponible | BF16 (~110 GiB/rank a TP8) | Kimi K3.1-Pro License | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un checkpoint estandar: upstream vLLM no tiene loader para el formato de sidecar `exl3-v1`; hace falta el fork concreto y las versiones fijadas de FlashInfer, Torch e InstantTensor.
- En kernels `7.0.0-*-nvidia-64k` con driver 615.x es obligatorio un shim de prefault de copia paginable de 64 KiB (incluido en el documento de despliegue); sin el, la preparacion EXL3 se queda colgada en una copia host-a-device.
- El prefill largo es lento: los brazos de 250K tokens tardaron unos 10 minutos cada uno.
- Durante la carga aparecen rafagas no fatales de `NV_ERR_NO_MEMORY` en los logs de NVIDIA; el motor sirvio correctamente a traves de ellas.
- La calidad mas alla de la similitud coseno y las pruebas needle no esta medida para esta derivada.
- El muestreo probabilistico corrompe la salida en contexto largo en esta familia; el drafter debe usar muestreo greedy con rechazo por bloque.
- Restricciones de licencia: la Kimi K3.1-Pro License incluye una clausula de ingresos por Model-as-a-Service (seccion 2) y una clausula de visualizacion (seccion 3); las derivadas pueden publicarse manteniendo el aviso.
- Idiomas soportados y sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yammeringing/Kimi-K3.1-Pro-EXL3-FP8M
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Drafter DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Fork de vLLM: https://github.com/ianlevesque/vllm (commit `05aee063487ad6bfdace3b7c478ca92f0df4f4c4`, rama `k31-parser-fix/2026-11`)
- Fork de FlashInfer: https://github.com/ianlevesque/flashinfer
- Documento de despliegue incluido en el repo: `KIMI-K3.1-PRO-EXL3-FP8M-SPARK-DEPLOYMENT.md`
- Licencia: fichero `LICENSE` del repositorio
