# vcruz305/Zero-Cool-Mini-SAGE-REXL3-4.58bpw

## Resumen

Zero-Cool-Mini-SAGE-REXL3-4.58bpw es una cuantizacion EXL3/REXL3 del modelo Blackfrost-Research/Zero-Cool-Mini, un especialista en seguridad, programacion e ingenieria de ML desarrollado por Blackfrost_AI / Blackfrost Research. El checkpoint original deriva de Thinking Machines Inkling-2-Mini (via Blackfrost-AI/Inkling-2-Mini-Derisked) y emplea la arquitectura propietaria `Inkling2LoopForConditionalGeneration`, un transformer con mezcla de expertos (MoE) de 24 capas con bucle de 48 pasadas, torre de vision (ViT) y modulo de decodificacion especulativa MTP. Este paquete concreto, publicado por el usuario vcruz305, reduce los pesos a 4,58 bits por peso mediante el metodo SAGE, no documentado publicamente.

El modelo reporta 26.400 millones de parametros totales con solo 3.400 millones activos por token (5.400 millones efectivos considerando las tres pasadas del bucle). Es multimodal nativo (texto y vision), soporta tool calling y razonamiento multi-paso, y esta orientado a casos de uso de ciberseguridad defensiva y operaciones de red-team autorizadas. La cuantizacion ocupa 15,00 GiB en dispositivo, lo que permite ejecutarlo en GPUs de consumo de 24 GB con contextos de hasta aproximadamente 650K tokens.

La relevancia actual reside en que combina contexto largo (262.144 tokens nativos, ampliables a 1M con cache KV Q4), capacidades multimodales y un footprint que cabe en una RTX 4090, manteniendo una fidelidad alta frente al checkpoint original (99,12% de coincidencia top-1 y KLD medio de 0,0025). El modelo base esta marcado como vista previa privada y el metodo de cuantizacion SAGE no esta publicado, lo que limita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (MoE con bucle de 24 capas / 48 pasadas + ViT + MTP draft) |
| Parametros totales | 26.400 millones (modelo base); 7.934.518.656 segun safetensors del repo cuantizado |
| Parametros activos | 3.400 millones por token; 5.400 millones efectivos en 3 pasadas de bucle |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con cache KV Q4 en 32 GB+ |
| Tipos de cuantizacion | EXL3/REXL3 a 4,58 bits por peso (metodo SAGE, mixto); cache KV Q4, Q8 o BF16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | other (licencia personalizada, no estandar) |
| Formato de pesos | safetensors (3 shards de tronco + `mtp.safetensors`), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo original se construye sobre la arquitectura `Inkling2LoopForConditionalGeneration`, un diseno MoE con 24 capas que se ejecutan en un bucle de 48 pasadas, lo que incrementa el computo efectivo por token sin aumentar el numero de parametros activos. Incluye una torre de vision (ViT) para entrada image-text-to-text y un modulo MTP (multi-token prediction) que actua como borrador especulativo para decodificacion acelerada. La cuantizacion SAGE aplica precision mixta sobre los tensores EXL3; cada tensor lleva su propio valor `K` autodescriptivo en el trellis, que los kernels leen en tiempo de carga.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base esta etiquetado como "vista previa privada" con pesos candidatos a release, una receta de servicio SGLang DSPARK verificada y un harness de benchmarks reproducible con bloqueo SHA-256, pero esos artefactos no se incluyen en este repositorio. La innovacion tecnica mas destacable es la decodificacion especulativa integrada (MTP / DFlash2) junto con el bucle de capas, que multiplica el razonamiento por parametro activo.

## Capacidades

- Generacion de texto y razonamiento multi-paso con bucle de capas para profundidad de computo.
- Capacidades multimodales: entrada de imagen y texto (pipeline image-text-to-text) mediante torre ViT.
- Programacion y generacion de codigo, con enfasis en entornos de seguridad y MLOps.
- Tool calling / function calling para integracion en agentes y pipelines.
- Operaciones de seguridad: red-team autorizado, analisis defensivo y tareas de ciberseguridad.
- Ingenieria de ML (MLOps): automatizacion de pipelines, configuracion y despliegue.
- Capacidades multilingues (ingles y otros idiomas, sin listado detallado).
- Decodificacion especulativa nativa mediante el sidecar `mtp.safetensors` (MTP / DFlash2).
- Contexto largo de hasta 262.144 tokens nativos, ampliable a 1M con cache KV Q4.

## Casos de uso

- Analisis de seguridad defensiva: el modelo puede revisar configuraciones, logs y politicas en busca de debilidades, aprovechando su especializacion en ciberseguridad y su contexto de 262K tokens para correlacionar eventos de multiples fuentes.
- Red-team autorizado: generacion de hipotesis de ataque, planes de prueba y payloads de validacion en entornos controlados, gracias a su ajuste especifico en operaciones de red-team.
- Asistencia en programacion de produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y parches, con la ventaja de un footprint de 15 GiB que cabe en una RTX 4090.
- Automatizacion de MLOps: generacion de configuraciones de despliegue, scripts de orquestacion y diagnosticos de pipelines, apoyandose en su especializacion en ingenieria de ML.
- Analisis de documentos tecnicos con imagenes: al ser multimodal, puede procesar diagramas de arquitectura, capturas de paneles y documentacion escaneada junto con texto en una sola ventana de contexto.
- Agentes multi-paso con contexto largo: la ventana de 262K tokens (hasta 1M con KV Q4) permite mantener historiales extensos de herramientas, resultados y razonamiento en tareas de agente sostenidas.
- Despliegue en estaciones de trabajo con GPU de consumo: con 15 GiB de pesos y cache KV Q4 de 8.704 B/token, puede ejecutarse en RTX 4090/3090 (24 GB) con contextos de aproximadamente 650K tokens, habilitando asistentes locales sin dependencia de la nube.

## Benchmarks y rendimiento

La model card del paquete cuantizado reporta unicamente metricas de fidelidad frente al checkpoint original, no benchmarks de tareas estandar:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 (greedy) | 99,12% |
| KLD medio (float64, vocabulario completo) | 0,0025 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del modelo original menciona un harness de benchmarks reproducible, pero sus resultados no se reproducen en este repositorio.

## Requisitos de hardware

- Pesos en dispositivo: 15,00 GiB (16.106.119.432 bytes) en 3 shards de tronco mas el sidecar `mtp.safetensors`.
- Cache KV Q4: 8.704 B/token para las 8 pasadas de atencion completa; 9.792 B/token con la capa de borrador especulativo. Estado fijo de ventana deslizante/convolucion: aproximadamente 0,17 GiB. Scratch de runtime: aproximadamente 1,5 GiB.
- RTX 4090 / RTX 3090 (24 GB): contexto maximo estimado de aproximadamente 650K tokens con borrador y 735K sin borrador; no cabe el contexto completo de 1M (requeriria 25,2-26,2 GiB).
- RTX 5090 (32 GB): contexto completo de 1M (hasta 1,48-1,67M); VRAM total para 1M de aproximadamente 25,2 GiB sin borrador y 26,2 GiB con borrador.
- 48 GB o mas / 1x DGX Spark: contexto completo de 1M con cache KV Q4, Q8 o BF16; aproximadamente 32,8-34,8 GiB con KV Q8.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del checkpoint) y TabbyAPI mediante el fork incluido en la receta del autor; la model card menciona un "stealth engine" que se publicara en las proximas semanas.
- Receta de ejecucion: repositorio github.com/vcruz305/Inkling-2-Mini-SAGE-EXL3-recipe, con configuraciones para `rtx-4090/` y `dgx-spark/` y decodificacion especulativa MTP / DFlash2 integrada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Zero-Cool-Mini-SAGE-REXL3-4.58bpw | 26,4B totales / 3,4B activos | 262K nativo; 1M con KV Q4 | other | EXL3 safetensors, ExLlamaV3 |
| Blackfrost-Research/Zero-Cool-Mini (original) | 26,4B totales / 3,4B activos | 262K nativo | other | safetensors sin cuantizar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria (por ejemplo, alternativas MoE de 20-30B con capacidades multimodales) en la informacion proporcionada.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado, lo que impide auditar o reproducir el proceso de cuantizacion.
- El modelo base esta marcado como "vista previa privada" con pesos candidatos a release; puede haber cambios o retirada del checkpoint.
- La licencia es "other" (personalizada); es imprescindible revisar los terminos del modelo original antes de cualquier uso comercial.
- La model card no documenta sesgos conocidos, composicion del dataset ni procesos de alineacion (RLHF/DPO), por lo que el riesgo de sesgo y alucinacion no puede evaluarse con rigor.
- La especializacion en seguridad y red-team implica riesgos de uso dual; el modelo esta orientado a operaciones autorizadas, pero no se documentan salvaguardas.
- El contexto nativo es de 262.144 tokens; el millon de tokens depende de cache KV Q4 y de al menos 32 GB de VRAM.
- La lista de idiomas solo menciona "multilingual" sin detalle; el rendimiento fuera del ingles no esta verificado.
- La ejecucion requiere un fork especifico de ExLlamaV3 y TabbyAPI; no hay soporte nativo en vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- La model card menciona un "stealth engine" aun no publicado; el procedimiento de carga actual depende de la receta externa del autor.
- El repositorio tiene muy pocas descargas (3) y ningun "like", lo que sugiere una validacion comunitaria practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vcruz305/Zero-Cool-Mini-SAGE-REXL3-4.58bpw
- Modelo base: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo intermedio: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo de origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta de ejecucion (ExLlamaV3 fork + TabbyAPI): https://github.com/vcruz305/Inkling-2-Mini-SAGE-EXL3-recipe
