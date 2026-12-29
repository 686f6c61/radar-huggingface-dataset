# vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw

## Resumen

Cyber-Frost-35B-SAGE-REXL3-5.64bpw es una cuantizacion EXL3/REXL3 del modelo Cyber-Frost-35B de Blackfrost AI, derivado a su vez de Qwen4-35B-A3B. El modelo es un MoE multimodal de 40 capas con arquitectura hibrida que combina 30 capas de Gated DeltaNet (atencion lineal) con 10 capas de QSA sparse full-attention, 256 expertos enrutados top-8 mas un experto compartido, codificador de vision ViT, cabeza MTP especulativa y una tabla de n-gramas hasheada en BF16 sin cuantizar.

La cuantizacion emplea SAGE, un metodo de cuantizacion de precision mixta propietario del autor (no publicado), que reduce el tronco del modelo a 5,64 bits por peso: 25,66 GiB residentes en GPU mas un sidecar de n-gramas de 38,15 GiB en RAM/host. La calidad medida frente al checkpoint BF16 original es alta: 96,16 % de top-1 agreement y KLD media de 0,0148.

Es relevante ahora porque permite ejecutar un modelo de 35B con contexto nativo de 262K tokens (hasta 1M) en GPUs consumer de 32 GB como la RTX 5090, o en configuraciones de 48 GB y DGX Spark, manteniendo capacidades de ciberseguridad red-team/purple-team, razonamiento, codigo, tool use y vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas hibridas GDN + QSA sparse full-attention MoE (256 expertos enrutados top-8 + 1 compartido), ViT, MTP y tabla n-gram BF16 |
| Parametros totales | No disponible de forma verificada (recuento sin verificar; el autor no lo especifica) |
| Parametros activos | No disponible de forma verificada |
| Longitud de contexto | 262.144 tokens nativos; hasta 1M en 48 GB+ o DGX Spark |
| Tipos de cuantizacion | EXL3/REXL3 (SAGE, precision mixta, 5,64 bpw); KV cache en Q4, Q8/INT8 y BF16/FP16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards de tronco + parche MTP + ngram_embedding.safetensors); libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen4-35B-A3B en su variante MoE: 40 capas, de las cuales 30 son de atencion lineal Gated DeltaNet con estado recurrente fijo (~0,10 GiB por slot, independiente del contexto) y 10 son QSA sparse full-attention. El MoE dispone de 256 expertos enrutados top-8 mas un experto compartido. Incluye un codificador de vision ViT, una cabeza MTP (multi-token prediction) para decodificacion especulativa integrada y un sidecar PLE de n-gramas hasheado sin cuantizar en BF16.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. La cuantizacion SAGE de la capa de salida EXL3 utiliza valores de K distintos por tensor, que el kernel lee del propio tensor trellis (self-describing). La tabla de n-gramas permanece en BF16 sin cuantizar y se transmite desde NVMe o permanece en RAM del host, sin consumir VRAM dedicada.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion y analisis de codigo.
- Capacidades de ciberseguridad, orientadas a red-team y purple-team.
- Tool calling y function calling.
- Uso en flujos de agentes.
- Vision: procesamiento image-text-to-text mediante el codificador ViT.
- Capacidades multilingues (ingles y otros idiomas).
- Decodificacion especulativa integrada mediante cabeza MTP y opcion DFlash2.
- Atencion con contexto larguísimo (262K nativos, hasta 1M) gracias al diseno hibrido GDN + QSA.

## Casos de uso

- Auditoria de seguridad y red-team automatizado: el modelo puede generar y analizar informacion de pruebas de penetracion, razonar sobre vectores de ataque y organizar la respuesta ante incidentes en sesiones multi-turno con contexto amplio (262K tokens), lo que permite mantener a la vista informes extensos y configuraciones de sistemas.
- Asistente de codigo en pipelines CI/CD: con soporte de tool calling, puede integrarse en flujos automatizados para revisiones de codigo, generacion de parches y validacion de cambios, usando el contexto extendido para leer repositorios y registros de compilacion.
- Analisis de documentos tecnicos extensos con vision: la combinacion de vision y contexto largo permite procesar diagramas de red, capturas de interfaces de administracion o informes escaneados junto con texto asociado.
- Investigacion en purpule-team y deteccion de amenazas: el modelo puede razonar sobre cadenas de ataque y proponer detecciones, aprovechando su entrenamiento orientado a ciberseguridad.
- Despliegue en estaciones de trabajo con GPU consumer: al caber en una RTX 5090 (32 GB) con contexto de hasta ~459K en Q4, es adecuado para desarrollo local asistido sin conexion a la nube.
- Razonamiento sobre trazas largas y registros: la arquitectura hibrida reduce el coste de KV cache en contexto extendido, permitiendo analizar logs largos o transcripciones extensas en tareas de depuracion.
- Inferencia multimodal para soporte tecnico: el modelo puede recibir imagenes de errores o configuraciones junto con texto y responder con instrucciones concretas, utilizables en asistencia interna especializada.

## Benchmarks y rendimiento

Metricas de calidad de la cuantizacion frente al checkpoint BF16 original:

| Metrica | Valor |
|---|---|
| Top-1 Agreement | 96,16 % |
| Mean KLD | 0,0148 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 25,66 GiB (27,55 GB) residentes en GPU con vision; 24,82 GiB en modo solo texto.
- Sidecar de n-gramas: 38,15 GiB (40,96 GB) en BF16, transmitido desde NVMe o residente en RAM del host; consume 0 bytes de VRAM dedicada.
- Estado fijo de runtime: ~1,75 GiB adicionales para estado GDN/conv y scratch.
- KV cache: 7.744 B/token en Q4, 12.012 B/token en Q8 y 23.232 B/token en FP16 (incluyendo la capa MTP y el indice QSA).
- GPU de 32 GB (RTX 5090, ~30,8 GiB utiles): contexto maximo ~459K en Q4 y ~295K en Q8; 524K en Q4 solo texto. A 131K cabe en FP16 (30,2 GiB).
- GPU de 48 GB (RTX 6000 Ada/L40S, ~46,5 GiB utiles): 1M+ en Q4/Q8; ~840K en FP16.
- 96 GB o 1x DGX Spark (~92-121 GiB): 1M+ en FP16, Q8 y Q4.
- Cabe en GPU consumer de 32 GB (RTX 5090); no cabe en GPUs de 24 GB.
- Libreria de inferencia: exllamav3 (EXL3/REXL3). Receta de servicio para DGX Spark y RTX 4090 disponible en el repositorio del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-SAGE-REXL3-5.64bpw | 35B (MoE, segun nombre; recuento no verificado) | 262K nativos, hasta 1M | EXL3/REXL3 5,64 bpw | Apache-2.0 | Hugging Face, exllamav3 |
| Blackfrost-AI/Cyber-Frost-35B | 35B (base) | 262.144 (segun model card) | BF16 original | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (MoE, A3B) | no disponible | BF16 | no disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | 35B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta orientado a ciberseguridad (red-team/purple-team); su uso debe ajustarse a marcos legales y eticos. Puede producir contenido ofensivo o sensible.
- Riesgo de alucinacion propio de los modelos de lenguaje; no se han publicado evaluaciones especificas de fiabilidad factual.
- El metodo SAGE no esta publicado, lo que dificulta la reproducibilidad de la cuantizacion.
- El tamano de parametros indicado en el nombre no ha sido verificado; no debe inferirse VRAM a partir de el.
- El sidecar de n-gramas en BF16 ocupa 38,15 GiB en host/NVMe; requiere al menos 64 GB de RAM para cachearlo en memoria o almacenamiento NVMe rapido para streaming.
- La licencia Apache-2.0 se indica en el repositorio, pero el modelo base y sus terminos deben verificarse antes de uso comercial en produccion.
- No se dispone de datos de benchmarks estandar ni de latencia/throughput, por lo que la evaluacion en produccion requiere pruebas propias.
- El soporte multilingue se declara de forma generica; no se detallan idiomas concretos ni su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Receta de servicio: https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-recipe
