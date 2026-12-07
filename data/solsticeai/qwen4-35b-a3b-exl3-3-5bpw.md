# SolsticeAI/Qwen4-35B-A3B-EXL3-3.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.5bpw es una cuantizacion EXL3 de 3,5 bits por peso del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por SolsticeAI. Se trata de un modelo Mixture-of-Experts (MoE) multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. La cuantizacion reduce el peso del repositorio hasta 39,2 GB, lo que permite ejecutar un modelo de 35.000 millones de parametros totales en hardware mas modesto que el modelo original en precision completa.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Esta ficha corresponde exclusivamente al artefacto cuantizado: los pesos estan en formato EXL3 y requieren la libreria exllamav3 (version 1.7.0 o superior) para su carga y ejecucion. No es un modelo entrenado desde cero, sino una conversion del modelo base con licencia Apache-2.0.

La relevancia de esta publicacion radica en que ofrece una via practica para desplegar un MoE multimodal de gran tamano con una huella de memoria reducida, manteniendo una perplejidad medida de 7,5310 ± 0,0530 en wikitext-2. El repositorio incluye la tabla de embeddings n-gram, las capas cuantizadas y los ficheros de tokenizer y processor de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal (image-text-to-text) |
| Parametros totales | 35.000 millones (modelo base); 9.169.854.080 parametros en safetensors del repo cuantizado |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,5 bpw (bitrate final 3,56 excl. head con `--hq`; 3,62 bpw incl. head de 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. La variante multimodal (pipeline image-text-to-text) incorpora un procesador de imagenes y texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo base.

Esta ficha corresponde a la cuantizacion EXL3 realizada por SolsticeAI con exllamav3 v1.7.0 mediante el comando `convert.py -b 3.5 -hq -ngb 8`. La cuantizacion emplea la opcion `-hq` (high quality) y un tamano de grupo de n-gramas de 8 (`-ngb 8`). El repositorio incluye la tabla de embeddings n-gram (`ngram_embedding.safetensors`), las capas cuantizadas (`model-0000x-of-0000y.safetensors`) y los ficheros de tokenizer y processor de Qwen4, que requieren `trust_remote_code`. Se ha verificado la completitud del build y se ha medido la perplejidad en wikitext-2 (7,5310 ± 0,0530). Los scripts de conversion y el log de perplejidad estan en la carpeta `reproduce/` del repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text): el modelo puede recibir imagenes junto a instrucciones textuales.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar dialogos multi-turno combinando imagenes y texto, adecuado para interfaces de chat que reciben capturas, fotos o diagramas junto a preguntas del usuario.
- Analisis de documentos con imagenes: extraccion de informacion de capturas de pantalla, graficos o formularios, combinando la comprension visual con la generacion de texto del modelo.
- Despliegue en servidor compatible con OpenAI: mediante TabbyAPI (servidor compatible con la API de OpenAI) se puede exponer el modelo cuantizado como endpoint, integrandolo en aplicaciones existentes sin cambios de codigo.
- Prototipado e investigacion en entornos con VRAM limitada: la cuantizacion de 3,5 bpw reduce la huella frente al modelo en precision completa, permitiendo experimentar con un MoE de 35B en GPUs de gama alta de consumo o en estaciones de trabajo con menos memoria.
- Generacion de codigo asistida (heredada del modelo base): el modelo puede integrarse en flujos de desarrollo para autocompletado y explicacion de codigo, aunque no se documentan capacidades especificas de tool calling en esta ficha.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion EXL3 3,5 bpw frente a otras anchuras (el repo multi-quant SolsticeAI/Qwen4-35B-A3B-EXL3 agrupa todas las variantes) usando la perplejidad en wikitext-2 como referencia.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad wikitext-2 (EXL3 3,5 bpw, `--hq`) | 7,5310 ± 0,0530 |
| Bitrate final (excl. head) | 3,56 bpw |
| Bitrate final (incl. head de 6 bits) | 3,62 bpw |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 39,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas el margen para el contexto y el procesador de imagenes. Una GPU de 48 GB (A6000, L40S, A100 40GB con margen limitado) o superior es el escenario natural; en GPUs de 24 GB no cabe en una sola unidad.
- GPUs recomendadas: A100 80GB, H100, L40S, RTX A6000 (48 GB). En consumer, solo configuraciones multi-GPU o GPUs con 48 GB o mas.
- Cabe en consumer GPU: no en una sola GPU de 24 GB; si en configuraciones con suficiente VRAM agregada.
- Opciones de despliegue: exllamav3 (script `examples/chat.py -mode qwen4`), TabbyAPI como servidor compatible con OpenAI. No es compatible con llama.cpp ni Ollama en este formato (para ello existe la variante GGUF en SolsticeAI/Qwen4-35B-A3B-GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.5bpw (esta ficha) | 35B totales / ~3B activos | no disponible | EXL3 safetensors | Apache-2.0 | Cuantizacion 3,5 bpw, PPL wikitext-2 7,5310 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors (precision original) | Apache-2.0 | Modelo sin cuantizar; mayor huella de memoria |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | GGUF | Apache-2.0 | Variante para llama.cpp/Ollama |
| SolsticeAI/Qwen4-35B-A3B-EXL3 (multi-quant) | 35B totales / ~3B activos | no disponible | EXL3 safetensors | Apache-2.0 | Agrupa todas las anchuras EXL3 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,5 bpw introduce perdida de calidad respecto al modelo base; la unica metrica publicada es la perplejidad en wikitext-2, sin benchmarks de tareas.
- Requiere exllamav3 v1.7.0 o superior y `trust_remote_code` para cargar el tokenizer y el processor; no funciona con llama.cpp, Ollama ni TGI.
- El repositorio no incluye informacion sobre sesgos, riesgos de alucinacion ni limitaciones de idioma del modelo base; deben consultarse en la model card de Qwen/Qwen4-35B-A3B.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del build.
- El repositorio ocupa 39,2 GB; la descarga y el almacenamiento requieren planificacion.
- No se documentan capacidades de tool calling, agentes ni modo thinking en la informacion disponible; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Variante GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3 (GitHub): https://github.com/turboderp-org/exllamav3
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub Solstice-Labs: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
