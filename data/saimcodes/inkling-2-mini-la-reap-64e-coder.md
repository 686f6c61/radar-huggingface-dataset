# saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder

## Resumen

Inkling-2-Mini-LA-REAP-64E-Coder es un checkpoint derivado de thinkingmachines/Inkling-2-Mini, publicado por Muhammad Saim (@saimcodes). Se trata de un transformer con mezcla de expertos (MoE) y arquitectura en bucle (looped transformer) que ha sido comprimido mediante un metodo propio denominado Loop-Aware REAP (LA-REAP): una poda de expertos guiada por pasada que reduce los expertos enrutados de 128 a 64 por capa (50,0 % de dispersión, aproximadamente 14,15B de parametros totales segun la model card).

El modelo mantiene la precision nativa de almacenamiento NVFP4/MXFP8 del checkpoint base, la compatibilidad con el proyector de vision y el borrador especulativo DSpark (mtp.safetensors). Ademas, se ha ajustado con 600 secuencias descontaminadas (60 % codigo, 20 % tool calling, 10 % matematicas, 10 % UI) y se ha "curado" con 80 pasos de destilacion KL de enrutador cruzada entre pasadas.

Su relevancia radica en que demuestra un metodo reproductible para reducir el coste de despliegue de un MoE multimodal y de bucle, publicando codigo, paper (arXiv:2612.43567) y variantes GGUF. No obstante, el propio autor documenta una correccion de procedencia: las capas L16-L23 retuvieron los expertos 0-63 en orden de indice por un fallo en el scorer ante valores no finitos, y el paper excluye las comparativas afectadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en bucle (looped transformer), multimodal (image-text-to-text) |
| Parametros totales | ~14,15B (segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4/MXFP8 nativos en safetensors; 8-bit (modelopt); GGUF en la variante -GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 12,3 GB), GGUF en repo hermano |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini (commit c9d028302cd0), un MoE multimodal con capas repetidas en bucle. La compresion LA-REAP poda los expertos enrutados de 128 a 64 por capa de forma uniforme, conservando el proyector de vision y el borrador especulativo DSpark (mtp.safetensors) para decodificacion especulativa.

El afilado especifico para codigo se realizo con 600 secuencias descontaminadas y destilacion KL de enrutador/cross-pass en 80 pasos sin sobreajuste, con una trayectoria de CodeKLD de 0,2147 a 0,1879 y CodePPL de 1,5463 a 1,5017. Los detalles del metodo, incluida la destilacion de escalas de bloque GGUF anclada en L2, se describen en arXiv:2612.43567.

## Capacidades

- Generacion de texto y razonamiento, con especialidad en codigo y agentes de terminal.
- Soporte de tool calling / function calling.
- Multimodal: entrada de imagen y texto (pipeline image-text-to-text) mediante proyector de vision compatible.
- Decodificacion especulativa con el borrador DSpark incluido.
- Capacidades multilingues: no disponibles.
- Cualquier modo de pensamiento o capacidad de audio: no disponible en la informacion.

## Casos de uso

- Asistencia de programacion en IDE: el checkpoint esta especializado en codigo y mantiene tool calling, lo que permite integrarlo como backend de completado y generacion de parches.
- Agentes de terminal automatizados: la combinacion de codigo y tool calling lo hace adecuado para agentes que ejecutan y corrigen comandos de shell sobre el repositorio.
- Revision de codigo con contexto visual: al ser multimodal, puede analizar capturas de interfaz o diagramas junto con fragmentos de codigo.
- Generacion de codigo en CI/CD: puede llamarse desde pipelines para generar tests o documentacion tecnica a partir de diffs.
- Prototipado de agentes multi-paso: su arquitectura en bucle y la decodificacion especulativa favorecen cadenas de herramientas iterativas.
- Despliegue en GPU de consumo: con almacenamiento 8-bit y variante GGUF, resulta adecuado para entornos de prueba en estaciones de trabajo locales.
- Extraccion estructurada de datos desde documentos con codigo o capturas, mediante prompts con tool calling.

## Benchmarks y rendimiento

Datos publicados por el autor (Tier-0, sin curar; el paper excluye la comparativa 64E-Coder y el salto de MMLU-Pro por la correccion de procedencia citada):

| Expertos (disperc.) | Mean KLD | Top-1 Agree | WikiText-2 PPL | Code KLD | ARC-Challenge (250) | MMLU-Pro 10-way (200) |
|---|---:|---:|---:|---:|---:|---:|
| 128E (0,0 %) | 0,0496 | 98,47 % | 9,092 | 0,0034 | 95,2 % | 36,5 % |
| 96E (25,0 %) | 0,4397 | 83,12 % | 10,945 | 0,0760 | 93,6 % | 15,0 % |
| 80E (37,5 %) | 0,6503 | 78,83 % | 12,726 | 0,1682 | 92,0 % | 11,5 % |
| 64E (50,0 %) | 0,8451 | 74,04 % | 15,724 | 0,3189 | 71,6 % | 12,5 % |
| Ref. 128E UD-IQ2_XXS | — | — | — | — | 94,4 % | 33,5 % |

Trayectoria de cura del checkpoint 64E-Coder:

| Etapa | Code KLD | Code PPL | Code Top-1 | Mean KLD | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|
| Tier-0 (en disco) | 0,2147 | 1,5463 | 91,52 % | 1,1081 | 25,001 |
| Tier-1 KL (paso 50) | 0,1961 | 1,5127 | 92,21 % | 1,0917 | 24,656 |
| KL extendida (paso 80, publicada) | 0,1879 | 1,5017 | 92,27 % | 1,0843 | 24,468 |

## Requisitos de hardware

- Aviso del autor: el recuento de parametros no esta verificado; no debe inferirse VRAM del tamano del repo (12,3 GB) sin comprobacion.
- El propio autor recomienda, para servirlos en GPU de consumo de 12 GB, la variante saimcodes/Inkling-2-Mini-LA-Quant-GGUF (2,4-2,6 bpw, 128 expertos intactos), por lo que este checkpoint de 64 expertos no esta validado aun para ese tier.
- GPU recomendadas: no disponibles en la informacion; al ser ~14,15B con almacenamiento 8-bit/NVFP4, cabria esperar despliegue en GPUs professionales (A100/H100) o consumer de gama alta, sin dato confirmado.
- Opciones de despliegue: transformers (libreria declarada), GGUF (repo hermano, compatible con llama.cpp/Ollama), 8-bit via modelopt; vLLM/TGI no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E-Coder (este) | ~14,15B | no disponible | ver tabla (Code KLD 0,1879) | Apache-2.0 | HF, 136 descargas |
| Inkling-2-Mini-LA-Quant-GGUF | no disponible | no disponible | 128 expertos intactos | Apache-2.0 | HF (recomendado por el autor para 12 GB) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | referencia 128E (ARC 95,2 %, MMLU-Pro 36,5 %) | no disponible | HF |

## Limitaciones y advertencias

- Defecto documentado: un fallo en el scorer con valores no finitos dejo las capas L16-L23 con los expertos 0-63 en orden de indice, lo que invalida parte de la seleccion por saliencia en esas capas.
- El paper arXiv:2612.43567 excluye la comparativa de calibracion por dominio de 64E-Coder y el dato de caida de MMLU-Pro (36,5 % a 15,0 %); las tablas previas se mantienen solo a efectos de trazabilidad.
- El salto de rendimiento respecto al modelo base es notable (ARC-Challenge 71,6 % en la fila Tier-0 64E frente al 95,2 % de 128E); usar con cautela en produccion.
- Riesgo de alucinacion no medido; al ser un checkpoint podado y destilado, puede degradar tareas fuera de codigo y tool calling.
- Idiomas y contexto no documentados: no asumir soporte multilingue amplio.
- El autor recomienda NO usar este checkpoint para GPU de 12 GB, sino la variante LA-Quant-GGUF.

## Enlaces

- Modelo: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- Variante GGUF: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Variante LA-Quant-GGUF: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-Quant-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion: https://huggingface.co/collections/saimcodes/inkling-2-mini-loop-aware-compression-la-quant-and-la-reap-6b216e0be882b9463fb23586
- Paper: https://arxiv.org/abs/2612.43567
- PDF: https://arxiv.org/pdf/2612.43567
- AlphaXiv: https://www.alphaxiv.org/abs/2612.43567
- DOI: https://doi.org/10.48550/arXiv.2612.43567
- Preprint Zenodo: https://doi.org/10.5281/zenodo.25058774
- Codigo y benchmarks: https://github.com/saim-x/inkling-prune
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
