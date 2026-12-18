# Xylolabs/gemma-4-12B-GGUF

## Resumen

Gemma 4 12B es un modelo multimodal de Google DeepMind, miembro de la familia Gemma 4 de pesos abiertos, que procesa texto, imagen, video y audio (este ultimo de forma nativa en los tamanos E2B, E4B y 12B) y genera texto. La version aqui descrita es una cuantizacion GGUF publicada por Xylolabs para su uso con `llama.cpp`, que incluye los pesos de texto y omite las proyecciones de entrada de vision y audio (disponibles como ficheros `mmproj` separados).

El modelo base cuenta con 11.907.350.576 parametros y una ventana de contexto de hasta 128K tokens segun la model card de Gemma 4 (los modelos pequenos de la familia declaran 128K; los medianos, 256K). Incorpora modos de razonamiento configurables (etiquetas think) y soporte multilingue en mas de 140 idiomas, aunque la ficha de la cuantizacion solo declara `en` y `ko`.

Su relevancia radica en que permite ejecutar un modelo multimodal de 12B en GPUs de consumo de 24 GB o en Apple Silicon manteniendo hasta 32K de contexto con la cuantizacion Q8_0 (12,7 GB), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; dense y MoE en la familia, variante concreta de 12B no disponible) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (model card de Gemma 4 para modelos pequenos); hasta 32K en Q8_0 segun Xylolabs |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (imatrix) |
| Idiomas soportados | en, ko (segun metadatos de la cuantizacion); la familia Gemma 4 declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecar `gemma-4-12B.imatrix`; `mmproj` BF16 y Q8_0 para multimodal |

## Arquitectura y entrenamiento

La model card upstream describe Gemma 4 como una familia de modelos multimodales con arquitecturas tanto densas como de mezcla de expertos (MoE), disenada para razonamiento con modos de pensamiento configurables. El modelo 12B es el miembro "Unified" que integra audio y vision de forma nativa sin codificadores separados (enfoque encoder-free), lo que reduce el tamano de despliegue para dispositivos de consumo. Procesa texto e imagen con soporte de relacion de aspecto y resolucion variables, video y audio.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs emplea una matriz de importancia (`gemma-4-12B.imatrix`, 15 MB) para las variantes IQ, y ofrece metricas de fidelidad frente a los pesos BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2 y texto held-out).

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension de imagen con relacion de aspecto y resolucion variables (via `mmproj`).
- Comprension de video.
- Comprension de audio nativa (sin codificador separado) en el modelo 12B.
- Generacion de codigo y capacidades agenticas mejoradas segun la model card de Gemma 4.
- Soporte multilingue amplio en la familia (mas de 140 idiomas); la cuantizacion declara en y ko.
- Uso conversacional e integracion con `llama.cpp` (`llama-completion`, `llama-mtmd-cli`).
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling.

## Casos de uso

- Asistente local multimodal en portatil o Mac Apple Silicon: con Q8_0 (12,7 GB) cabe en 24 GB de VRAM o memoria unificada y permite consultas sobre imagenes y audio sin envio de datos a la nube.
- Transcripcion y analisis de audio en local: el modelo 12B procesa audio de forma nativa, adecuado para resumir reuniones o notas de voz en entornos con requisitos de privacidad.
- Analisis de video para revision de contenido: la entrada de video permite clasificar o describir clips en pipelines de moderacion o catalogacion.
- Atencion al cliente automatizada: la ventana de contexto de hasta 128K (32K en Q8_0) permite conversaciones multi-turno con historial extenso y documentos de referencia.
- Generacion de codigo asistida en IDE local: el modelo puede ejecutarse con `llama.cpp` en estaciones de trabajo sin GPU de datacenter, integrándose en flujos de autocompletado o revision.
- Razonamiento con modo de pensamiento para tareas de matematicas o logica: las etiquetas think permiten activar cadenas de razonamiento cuando se requiere precision.
- Despliegue en dispositivos de consumo: las cuantizaciones Q4_K_M (7,4 GB) y Q3_K_M (6,1 GB) permiten ejecucion en GPUs de 8-12 GB con perdida controlada de fidelidad.

## Benchmarks y rendimiento

La cuantizacion de Xylolabs publica metricas de fidelidad frente a los pesos BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out | Top-1 medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 12,670 GB | 0,002641 | 98,196% | 0,004226 | 98,078% | 98,137% | 5/7 |
| Q6_K | 9,786 GB | 0,006105 | 97,069% | 0,008533 | 96,569% | 96,819% | 4/7 |
| Q5_K_M | 8,547 GB | 0,012492 | 95,824% | 0,017216 | 95,412% | 95,618% | 5/7 |
| Q4_K_M | 7,381 GB | 0,036705 | 93,363% | 0,048709 | 92,451% | 92,907% | 5/7 |
| Q4_K_S | 7,024 GB | 0,042997 | 92,794% | 0,057802 | 91,490% | 92,142% | 5/7 |
| IQ4_XS | 6,635 GB | 0,051350 | 92,078% | 0,069030 | 89,000% | 90,539% | 4/7 |
| Q3_K_M | 6,087 GB | 0,127171 | 86,873% | 0,174189 | 83,843% | 85,358% | 5/7 |
| Q2_K | 4,830 GB | 0,436462 | 76,696% | 0,607151 | 69,804% | 73,250% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 4,8 GB (Q2_K) y 12,7 GB (Q8_0) solo para pesos; anadir margen para el contexto KV (hasta 32K en Q8_0).
- GPU recomendadas: 24 GB o superiores (RTX 3090, RTX 4090, A100, H100) para Q8_0 con contexto largo; GPUs de 8-12 GB para Q4_K_M y Q3_K_M.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB (Q4_K_M), RTX 4070/4080 y RTX 4090 (Q8_0 con contexto amplio).
- Apple Silicon: soportado hasta 32K de contexto con Q8_0 segun el autor.
- Opciones de despliegue: `llama.cpp` version `b8730` o superior (`llama-completion`, `llama-mtmd-cli` con `--mmproj`); otros motores compatibles con GGUF (Ollama, LM Studio) no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 12B GGUF (Xylolabs) | 11,9B | 128K (32K en Q8_0) | Texto, imagen, video, audio (via mmproj) | Apache 2.0 | GGUF |
| Gemma 4 E4B | no disponible | 128K | Texto, imagen, video, audio | Apache 2.0 | no disponible |
| Gemma 4 26B A4B (MoE) | no disponible | 256K | Texto, imagen, video | Apache 2.0 | no disponible |
| Gemma 4 31B | no disponible | 256K | Texto, imagen, video | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion GGUF omite las proyecciones de vision y audio; para entrada multimodal es obligatorio cargar el fichero `mmproj` correspondiente con `llama-mtmd-cli`.
- Q2_K y Q3_K_M muestran perdidas notables de fidelidad (top-1 medio del 73,250% y 85,358% frente a BF16); no se recomiendan para tareas sensibles a la precision.
- La ficha de la cuantizacion solo declara ingles y coreano; el soporte multilingue de la familia (mas de 140 idiomas) no esta verificado para esta cuantizacion.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan evaluaciones especificas de sesgo o seguridad.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- Requiere `llama.cpp` `b8730` o superior; versiones anteriores pueden no cargar el modelo correctamente.
- El contexto maximo practico depende de la cuantizacion y del hardware; el autor limita a 32K en Q8_0 con 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
