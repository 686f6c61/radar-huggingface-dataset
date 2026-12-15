# Xylolabs/Ling-3.2-air-NVFP4

## Resumen

Ling-3.2-air-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal y MoE inclusionAI/Ling-3.2-air, publicada por Xylolabs. Se trata de un checkpoint de 77,89 GB en 17 ficheros safetensors que aplica cuantizacion OBS/GPTQ a las 62.976 proyecciones de expertos enrutados del MoE (capas 2 a 41 mas la capa MTP 42), manteniendo en BF16 sin perdida el encoder de vision, el proyector, las capas densas 0 y 1, la atencion KDA y Gated MLA, los expertos compartidos, los routers, los embeddings y el `lm_head`.

El modelo resuelve el problema de servir un MoE multimodal de gran tamano con requisitos de memoria reducidos en hardware Blackwell, usando FP4 E2M1 con escalas de bloque FP8 E4M3 y grupo de 16. La relevancia actual radica en que es una de las primeras builds NVFP4 calibradas (no RTN) de un modelo de la familia bailing_moe_v3_vl, con metricas de fidelidad frente al checkpoint BF16 publicadas (KL medio de 0,0397 en W4A16 y 0,0746 en W4A4).

El modelo base pertenece a inclusionAI, se distribuye bajo licencia MIT y esta orientado a tareas image-text-to-text y conversacionales. No se dispone de datos publicados sobre numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE multimodal con atencion KDA y Gated MLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16, escalas FP8 E4M3); W4A16 y W4A4; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (17 shards, 77,89 GB), compressed-tensors `nvfp4-pack-quantized`; existe build GGUF |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere `--trust-remote-code`) |
| Modelo base | inclusionAI/Ling-3.2-air (relacion: quantized) |
| Descargas / likes | 54 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal de la familia `bailing_moe_v3_vl`, con 512 expertos enrutados por capa en las capas 2 a 41 y en la capa MTP (multi-token prediction) 42, sumando 62.976 proyecciones de experto (`gate_proj`, `up_proj`, `down_proj`). Incluye atencion KDA y Gated MLA, expertos compartidos, routers, capas densas en las capas 0 y 1, y un tower de vision con proyector lineal de 333 tensores. La cuantizacion se aplica exclusivamente a las proyecciones de expertos enrutados; el resto de componentes se conserva en BF16.

El proceso de cuantizacion es OBS/GPTQ con calibracion sobre un corpus bilingue, partiendo de la release upstream en FP8 con bloque 128, que se dequantiza a BF16 como referencia. Se usan escalas globales unificadas por experto para `gate_proj` y `up_proj` (`w1_weight_global_scale == w3_weight_global_scale`) para compatibilidad exacta con FusedMoE de vLLM. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento multimodal: entrada conjunta de imagen y texto.
- Modo conversacional multi-turno.
- Razonamiento multi-paso mediante la capa MTP (multi-token prediction) del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el corpus de calibracion se describe como bilingue, pero no se detallan los idiomas).
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Analisis de documentos con imagenes: el modelo acepta pares imagen-texto, por lo que puede extraer informacion de capturas, diagramas o formularios escaneados y responder preguntas sobre ellos en una misma conversacion.
- Asistentes conversacionales multimodales: la naturaleza conversacional del checkpoint permite gestionar dialogos multi-turno donde el usuario adjunta imagenes; la cuantizacion NVFP4 reduce el coste de servir el modelo en produccion.
- Despliegue en infraestructura Blackwell con vLLM: el checkpoint esta preparado para `vllm serve Xylolabs/Ling-3.2-air-NVFP4 --trust-remote-code`, con escalas unificadas por experto para FusedMoE, lo que simplifica la integracion en pipelines de inferencia de alta concurrencia.
- Evaluacion de cuantizacion en investigacion: los datos de KL y top-1 frente al BF16 publicados (WikiText-2, Chat, Held-out) permiten usar esta build como referencia para estudiar el impacto de NVFP4 en un MoE multimodal.
- Generacion de codigo o matematicas: no disponible como capacidad verificada en la informacion proporcionada.
- RAG multimodal: combinando el tower de vision en BF16 (sin perdida) con el MoE cuantizado, puede indexar y consultar corpus con imagenes manteniendo alta fidelidad en la parte visual.
- Fine-tuning o adaptacion: al conservar embeddings, routers, expertos compartidos y `lm_head` en BF16, la build es mas adecuada para adaptaciones ligeras que una cuantizacion agresiva de todos los tensores.

## Benchmarks y rendimiento

Metricas de fidelidad frente al checkpoint BF16 (posiciones 256..510), publicadas por el autor:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 77,89 GB | 0,063899 | 90,82% | 0,023379 | 94,62% | 0,031913 | 92,73% | 0,039730 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 77,89 GB | 0,116903 | 87,78% | 0,045701 | 92,86% | 0,061222 | 90,07% | 0,074609 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 77,89 GB | 0,074006 | 90,07% | 0,036533 | 93,28% | 0,042286 | 92,03% | 0,050942 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 77,89 GB | 0,130589 | 86,80% | 0,055889 | 91,84% | 0,071427 | 89,35% | 0,085969 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 77,89 GB en disco; en BF16 los tensores no cuantizados (vision, atencion, routers, embeddings, `lm_head`) requieren memoria adicional. No se proporciona una estimacion oficial de VRAM.
- GPU recomendadas: hardware con soporte NVFP4 (familia Blackwell, p. ej. B200); no se detallan modelos concretos en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible; el tamano de 77,89 GB descarta GPUs consumer de gama alta actuales en un solo dispositivo.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code`) es la via documentada; existe build GGUF para llama.cpp, pero no se detalla su uso.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-air-NVFP4 | no disponible | no disponible | NVFP4 (W4A16/W4A4) | MIT | Hugging Face (54 descargas) |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | FP8 bloque 128 | MIT (segun modelo base) | Hugging Face |
| Xylolabs/Ling-3.2-air-GGUF | no disponible | no disponible | GGUF | MIT | Hugging Face |
| RTN NVFP4 mismo tamano | no disponible | no disponible | NVFP4 RTN | no disponible | Referencia en benchmarks del autor |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad medible: KL medio de 0,0397 en W4A16 y 0,0746 en W4A4 frente al BF16, con top-1 de 90,82% y 87,78% en WikiText-2 respectivamente.
- En el test de respuestas ("Answers") la build W4A16 acierta 6 de 7; no se detalla el fallo.
- El modelo base solo se distribuye en FP8 bloque 128, por lo que la referencia BF16 se obtiene por dequantizacion, no de un checkpoint BF16 oficial.
- Requiere `--trust-remote-code` en transformers y vLLM, con el riesgo de seguridad que implica ejecutar codigo remoto.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; aplica el riesgo general de los modelos generativos.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no se detallan restricciones adicionales del modelo base.
- Caveat de produccion: la cuantizacion solo cubre las proyecciones de expertos enrutados; el resto de tensores en BF16 eleva el consumo de memoria por encima de lo que sugiere el peso en disco.
- Solo 54 descargas y 0 likes: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Build GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Detalles de benchmark: BENCHMARKS.md (en el repositorio)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio)
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
