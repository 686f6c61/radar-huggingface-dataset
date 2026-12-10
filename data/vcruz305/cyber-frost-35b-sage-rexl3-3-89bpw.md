# vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw

## Resumen

Cyber-Frost-35B-SAGE-REXL3-3.89bpw es una cuantizacion EXL3/REXL3 del modelo Blackfrost-AI/Cyber-Frost-35B, un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen4-35B-A3B. El pack lo publica el usuario vcruz305 en colaboracion con Blackfrost AI y esta pensado para ejecutar un modelo MoE de gran contexto en GPU de consumo, concretamente en tarjetas de 24 GB como la RTX 4090 o la RTX 3090, manteniendo ventanas de 262K tokens o superiores.

La arquitectura subyacente es `Qwen4MoeForConditionalGeneration`: 40 capas con un esquema hibrido de Gated DeltaNet (atencion lineal) y QSA (atencion completa dispersa), 256 expertos enrutados con top-8 mas un experto compartido, codificador de vision ViT, cabeza MTP para decodificacion especulativa y una tabla n-gram hasheada en BF16 sin cuantizar. El pack emplea un metodo propio de cuantizacion de precision mixta denominado SAGE, no publicado, a 3,89 bits por peso, con una huella residente en GPU de 18,54 GiB (19,91 GB) y un sidecar n-gram de 38,15 GiB que se mantiene en RAM o se transmite desde NVMe sin consumir VRAM.

Su relevancia practica es que permite desplegar un MoE multimodal con contexto de hasta 1M tokens en hardware de gama alta de consumo, con una fidelidad declarada frente al checkpoint BF16 de origen de 95,11% de acuerdo top-1 y una divergencia KL media de 0,0256. El modelo esta orientado a ciberseguridad (red-team y purple-team), programacion, razonamiento y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas hibridas Gated DeltaNet + QSA (atencion completa dispersa), MoE con 256 expertos enrutados top-8 + 1 compartido, codificador de vision ViT, cabeza MTP especulativa y tabla n-gram hasheada BF16 |
| Parametros totales | 9.951.848.944 (segun safetensors del repo); el nombre comercial indica 35B y el modelo base se denomina 35B-A3B |
| Parametros activos | No disponible con precision; el sufijo A3B del modelo base sugiere aproximadamente 3B activos por token (dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | Hasta 1M tokens segun la tabla de ajuste de VRAM; 262K+ garantizado en 24 GB con Q4 y decodificacion especulativa |
| Tipos de cuantizacion | EXL3/REXL3 a 3,89 bits por peso con metodo SAGE de precision mixta; cache KV en Q4, Q8 o FP16/BF16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3), 3 shards de tronco + parche del mezclador MTP + `ngram_embedding.safetensors` sin cuantizar |

## Arquitectura y entrenamiento

El modelo base combina atencion lineal y atencion completa en una estructura hibrida: 30 de las 40 capas usan Gated DeltaNet, con un estado recurrente y de convolucion fijo de aproximadamente 0,10 GiB por slot que no crece con el contexto, mientras que 10 capas de tronco mas 1 capa MTP emplean QSA con atencion completa dispersa. La capa MoE enruta cada token a 8 de 256 expertos mas un experto compartido. Incorpora un codificador de vision para entrada image-text-to-text, una cabeza MTP para decodificacion especulativa y una tabla n-gram hasheada en BF16 que se mantiene sin cuantizar como sidecar de 38,15 GiB.

La cuantizacion SAGE es un metodo de precision mixta propio del autor del pack, no publicado, aplicado sobre EXL3. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. La fidelidad de la cuantizacion se mide contra el checkpoint BF16 de origen con logits en float64 y vocabulario completo: 95,11% de acuerdo top-1 y KLD media de 0,0256. Existe un pack hermano a 5,64 bpw con 96,16% de acuerdo top-1 y KLD de 0,0148.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion y analisis de codigo, con orientacion a tareas de seguridad.
- Capacidades de ciberseguridad: escenarios red-team y purple-team.
- Vision: pipeline image-text-to-text con codificador ViT de 0,83 GiB.
- Tool calling y function calling (etiqueta tool-use en el repo).
- Modo conversacional multi-turno con contexto muy largo.
- Decodificacion especulativa mediante cabeza MTP y soporte de DFlash2 como drafter externo.
- Multilingue, con ingles como idioma principal.
- Contexto extensible hasta 1M tokens con cache KV cuantizada.

## Casos de uso

- Analisis de seguridad de codigo en pipelines CI/CD: el modelo puede revisar diffs y parches con contexto de repositorio amplio gracias a ventanas de 262K o mas, y devolver hallazgos estructurados mediante tool calling.
- Ejercicios de red-team controlados: generacion de hipotesis de ataque, tecnicas de evasion y guiones de prueba sobre entornos autorizados, aprovechando su ajuste especifico en ciberseguridad.
- Triaje de alertas SOC: procesamiento de logs y trazas largas en una sola ventana de contexto, con salida en formato JSON mediante function calling para integrarse en el SIEM.
- Asistente de desarrollo en local: autocompletado y refactorizacion sobre una RTX 4090 con 18,54 GiB de pesos residentes y cache KV en Q4, sin depender de la nube.
- Analisis de documentos tecnicos con imagenes: diagramas de red, capturas de paneles y esquemas combinados con texto largo, gracias al codificador de vision y al contexto extendido.
- Agente autonomo de investigacion: planificacion multi-paso con llamadas a herramientas y memoria de conversacion larga, apoyandose en la cabeza MTP para reducir latencia de generacion.
- Auditoria de configuraciones y cumplimiento: ingestión de ficheros de infraestructura y politicas en una unica ventana para detectar desviaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de fidelidad de cuantizacion frente al checkpoint BF16 de origen.

| Metrica | 3,89 bpw (este pack) | 5,64 bpw (pack hermano) |
|---|---|---|
| Acuerdo top-1 | 95,11% | 96,16% |
| KLD media | 0,0256 | 0,0148 |

## Requisitos de hardware

- VRAM de pesos: 18,54 GiB con vision (17,71 GiB solo texto), mas aproximadamente 1,75 GiB fijos de estado GDN, convolucion y scratch en un solo slot activo.
- Sidecar n-gram: 38,15 GiB en BF16 sin cuantizar, alojado en RAM de host o transmitido desde NVMe; consume 0 bytes de VRAM.
- Cache KV por token: 7.744 B/tok en Q4, 12.012 B/tok en Q8 y 23.232 B/tok en FP16, contando las 10 capas QSA, la capa MTP y el indice QSA agrupado.
- RTX 4090 / RTX 3090 (24 GB): contexto maximo de aproximadamente 339K con Q4 y 219K con Q8; 262K en Q4 ocupa 22,2 GiB.
- RTX 5090 (32 GB): 1M+ tokens con Q4 y aproximadamente 917K con Q8; FP16 hasta 262K.
- RTX 6000 Ada / L40S (48 GB): 1M tokens en FP16 con 43,0 GiB.
- DGX Spark (96 GB): 1M tokens en FP16 mas sidecar n-gram en RAM y DFlash2.
- Despliegue: ExLlamaV3 (libreria declarada); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-SAGE-REXL3-3.89bpw | 9,95B en safetensors (nominal 35B-A3B) | Hasta 1M | EXL3 3,89 bpw | Apache 2.0 | Enfoque en ciberseguridad, multimodal, requiere ExLlamaV3 |
| Cyber-Frost-35B-SAGE-REXL3-5.64bpw | Mismo base | Hasta 1M | EXL3 5,64 bpw | Apache 2.0 | Mayor fidelidad (96,16% top-1), mayor huella en VRAM |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | Nominal 35B-A3B | No disponible | BF16 sin cuantizar | Apache 2.0 | Checkpoint de referencia; no cabe en GPU de consumo |
| Qwen/Qwen4-35B-A3B | Nominal 35B-A3B | No disponible | Multiples | No disponible en la informacion | Modelo upstream del que deriva la arquitectura |

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado, lo que impide auditar como se asigno la precision por capa.
- La fidelidad de 95,11% top-1 implica que aproximadamente 1 de cada 20 tokens difiere del modelo BF16; en tareas de seguridad puede ser relevante.
- El sidecar n-gram de 38,15 GiB exige RAM de host abundante o almacenamiento NVMe rapido; sin el, el comportamiento puede degradarse.
- El modelo esta afinado para ciberseguridad ofensiva y defensiva; existe riesgo de uso dual y de generar contenido operativo sensible.
- El idioma principal es el ingles; el soporte multilingue no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en dominios tecnicos especializados.
- Dependencia exclusiva de ExLlamaV3: no hay pesos GGUF ni soporte declarado para otros runtimes.
- La discrepancia entre el nombre comercial (35B) y los parametros reales en safetensors (9,95B) debe tenerse en cuenta al planificar recursos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Blackfrost y de Qwen4.

## Enlaces

- Hugging Face del pack: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano 5,64 bpw: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw
- Drafter DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
