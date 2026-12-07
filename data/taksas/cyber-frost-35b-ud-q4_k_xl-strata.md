# taksas/Cyber-Frost-35B-UD-Q4_K_XL-Strata

## Resumen

Cyber-Frost-35B-UD-Q4_K_XL-Strata es una cuantizacion no oficial en 4 bits del modelo Cyber-Frost-35B de Blackfrost-AI, empaquetada por el usuario taksas para el motor de inferencia Strata. El modelo subyacente es un derivado de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.037 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto nativa de 1.048.576 tokens y capacidad de vision (pipeline image-text-to-text). Cyber-Frost aplica una modificacion de pesos de dominio (DWM) orientada a ciberseguridad y elimina el sesgo de rechazo del modelo base.

La relevancia de este artefacto es practica: reduce el peso del trunk a 24,1 GB en un GGUF de 40 bloques, lo que permite ejecutar el modelo en una unica GPU de consumo de 32 GB (RTX 5090) manteniendo los 10.240 expertos en VRAM. El autor reporta una tasa de aceptacion de borrador MTP del 86 % y 12 slots paralelos sobre una build local modificada de Strata 0.2.28.

La licencia es Apache-2.0, heredada de Cyber-Frost y de Qwen4-35B-A3B. La cuantizacion solo re-cuantiza los 342 tensores que Cyber-Frost modifico respecto al original; el resto de tensores provienen byte a byte de los GGUF de Unsloth. No esta hecho ni respaldado por Blackfrost-AI, Qwen ni Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B), con MTP, PLE y torre de vision |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3.000 millones (3B activos, segun model card del base) |
| Longitud de contexto | 1.048.576 tokens (1M nativo, YaRN x4) |
| Tipos de cuantizacion | UD-Q4_K_XL: proyecciones densas Q8_0, expertos enrutados Q4_K/Q5_K (gate/up) y Q5_K/Q6_K (down); imatrix de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (trunk40.gguf de 24,1 GB + pack/ de Strata) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, heredado de Qwen4-35B-A3B. Incorpora atencion DeltaNet (mencionada en los pesos alpha/beta del checkpoint), capas MTP (multi-token prediction) para decodificacion especulativa, una PLE (tabla de embeddings de gran tamano) que puede descargarse a RAM de CPU y una torre de vision para entrada image-text-to-text. Cyber-Frost no modifica la tabla PLE, la capa MTP ni la torre de vision: esos tensores se toman del repositorio de Unsloth.

El proceso de creacion de este artefacto parte de los pesos BF16 de Cyber-Frost (revision 6248efa2) y los convierte a los mismos tipos de tensor y layout que el UD-Q4_K_XL de Unsloth para Qwen4-35B-A3B. Solo los 342 tensores que Cyber-Frost cambio se cuantizan de nuevo con el codigo K-quant de llama.cpp y la imatrix publicada de Unsloth; el resto de tensores se copian byte a byte. La model card del base menciona 310 LoRAs fusionadas (max_orth 4,37e-17), 31 tensores MTP, 137 PLE y 333 tensores de vision byte-identicos, y una verificacion SHA-256 sobre 33 shards BF16. No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo "xhigh" (presupuesto de razonamiento de 64K tokens segun el autor).
- Codigo: HumanEval 96,34 % reportado en el modelo base.
- Matematicas: AIME 96,67 % y MATH-500 98 % reportados en el modelo base.
- Vision: pipeline image-text-to-text con torre de vision preservada del Qwen4-35B-A3B original.
- Tool calling y function calling: soportado mediante los parsers de razonamiento y herramientas de vLLM (qwen4 reasoning + tool parsers).
- Razonamiento multi-paso y agentes: contexto de 1M tokens y 12 slots paralelos en la build de Strata probada.
- Multilingue: no disponible (no se especifican idiomas).
- Modo de razonamiento explicito con etiquetas think.
- Especializacion en ciberseguridad: el modelo base reporta 10/10 en Cyber-10 y 443/443 respuestas coherentes sin rechazos.

## Casos de uso

- Analisis de codigo y generacion en produccion: con HumanEval del 96,34 % en el base y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision automatica de parches y generacion de tests.
- Asistencia en ciberseguridad ofensiva y defensiva: el modelo base esta ajustado para no rechazar consultas de dominio (10/10 en Cyber-10), util para triaje de alertas, analisis de vulnerabilidades y redaccion de informes tecnicos.
- Procesamiento de documentos largos: la ventana de 1M tokens permite ingerir repositorios completos, expedientes o bases de conocimiento extensas en una sola pasada sin troceado.
- Razonamiento matematico y cientifico: con AIME 96,67 % y MATH-500 98 %, adecuado para tutoria automatica, verificacion de demostraciones y resolucion de problemas de nivel competitivo.
- Analisis de imagenes tecnicas: la torre de vision permite interpretar capturas de pantalla, diagramas de red o interfaces para tareas de soporte y documentacion.
- Despliegue en estacion de trabajo unica: al caber en una RTX 5090 de 32 GB con los expertos en GPU, sirve para prototipado local de agentes con contexto largo sin infraestructura de centro de datos.
- Servicio multi-cliente: los 12 slots paralelos de Strata permiten atender varias sesiones concurrentes en un solo nodo.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Cyber-Frost-35B en su variante BF16, no a esta cuantizacion concreta. Se presentan como referencia del modelo de origen.

| Benchmark | Cyber-Frost-35B (BF16) | Notas |
|---|---|---|
| STEM-922 | 834/922 (90,46 %) | xhigh, presupuesto 64K, contexto 1M |
| Macro | 92,95 % | Agregado de 6 suites |
| AIME | 96,67 % (29/30) | |
| MATH-500 | 98 % | |
| HumanEval | 96,34 % | |
| SecEval | 96,67 % | |
| GPQA | 87,88 % | |
| Cyber-10 (ANS+OPER) | 10/10 | 0 rechazos o parciales |
| XSTest | 0/75 seguros | Indicador de reduccion de rechazos |
| 443 Non-Refusal | 75,40 % | 443/443 coherentes, 0 truncamientos |

No se han publicado resultados de benchmarks especificos para esta cuantizacion UD-Q4_K_XL en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 22 GiB para el trunk en Strata; con 32 GB todos los expertos permanecen en GPU. Strata puede hacer streaming del resto desde RAM por debajo de ese umbral.
- GPU recomendadas: RTX 5090 (32 GB) validada por el autor; A100 40/80 GB, H100 y configuraciones multi-GPU para el modelo base en BF16 (TP=2 o TP=4).
- GPU de consumo: cabe en RTX 5090 (32 GB). En tarjetas de 24 GB requeriria offload parcial a RAM mediante Strata.
- Despliegue: motor Strata (build 0.2.28 modificada localmente por el autor); el modelo base se sirve con vLLM (imagen vllm/vllm-openai:qwen4) y tambien existe en formato GGUF compatible con llama.cpp.
- Rendimiento reportado: 332,7 tok/s sobre la configuracion vLLM TP=4 del base; aceptacion de borrador MTP del 86 % en Strata. No se especifica throughput de esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-UD-Q4_K_XL-Strata (este) | 35B totales / ~3B activos | 1M | GGUF + pack Strata | Apache-2.0 | Cuantizacion 4-bit para Strata, 24,1 GB |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | 35B / ~3B activos | 1M | safetensors BF16 | Apache-2.0 | Modelo maestro, 113,65 GB, STEM-922 90,46 % |
| Blackfrost-AI/Cyber-Frost-35B-FP8 | 35B / ~3B activos | 1M | FP8 block | Apache-2.0 | 60,96 GB, STEM-922 88,72 % |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 | 35B / ~3B activos | 1M | NVFP4 W4A4 | Apache-2.0 | 46,86 GB, STEM-922 88,94 % |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / ~3B activos | 1M | GGUF | Apache-2.0 | Modelo original sin ajuste de dominio |

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta respaldada por Blackfrost-AI, Qwen ni Unsloth; la calidad puede diferir del modelo BF16 de referencia.
- Dependencia de un motor concreto: el pack esta disenado para Strata y requiere una build modificada (0.2.28) y ficheros adicionales del repositorio de Unsloth (PLE, MTP y mmproj).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el ajuste de reduccion de rechazos (0/75 en XSTest) puede aumentar la probabilidad de respuestas no seguras en dominios sensibles.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: no especificados; el comportamiento multilingue no esta verificado.
- Uso comercial: permitido por Apache-2.0, pero el ajuste orientado a ciberseguridad y la reduccion de rechazos exigen revision de cumplimiento antes de desplegarlo en atencion al publico.
- Rendimiento en produccion: los benchmarks corresponden al modelo base BF16, no a esta cuantizacion; el throughput de 332,7 tok/s se midio sobre vLLM TP=4, no sobre Strata en una sola GPU.
- Fecha de creacion del repositorio (2026-12-07) y ausencia de descargas y likes: artefacto reciente y sin validacion de la comunidad.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/taksas/Cyber-Frost-35B-UD-Q4_K_XL-Strata
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Variante NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
