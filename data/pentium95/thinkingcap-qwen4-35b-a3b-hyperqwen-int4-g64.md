# Pentium95/ThinkingCap-Qwen4-35B-A3B-HyperQwen-int4-g64

## Resumen

ThinkingCap-Qwen4-35B-A3B-HyperQwen-int4-g64 es una cuantización comunitaria del modelo ThinkingCap-Qwen4-35B-A3B, publicado por el usuario Pentium95. Se trata de un checkpoint de la familia Qwen4 (arquitectura MoE, 35B parámetros totales y 3B activos, según el nombre del modelo) convertido mediante el proyecto HyperQwen para que quepa en una única GPU de 24 GB, como una RTX 3090 o RTX 4090. La cuantización combina expertos enrutados en int4 GPTQ con grupo 64, capas densas y LM head en int8, embeddings en NVFP4 y una torre de visión en bf16.

El modelo base, ThinkingCap-Qwen4-35B-A3B, es un modelo multimodal image-text-to-text de bottlecapai sobre Qwen4, orientado a procesamiento de documentos con imágenes de página, texto genérico y llamadas a funciones. Esta versión re-cuantizada mantiene la licencia Apache-2.0 del original y está pensada para servir con el runtime HyperQwen con decodificación especulativa MTP.

Su relevancia práctica es que permite ejecutar un MoE multimodal de 35B en hardware de consumo de 24 GB con una pérdida de calidad mínima: el autor reporta una NLL por token de 1,9138 frente a 1,9153 de la versión con expertos NVFP4, y 64/65 en QA aritmético en ambos casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (tag `qwen4_moe`), con torre de visión y capa MTP |
| Parametros totales | 35B (según nombre del modelo; recuento de parámetros sin verificar) |
| Parametros activos | 3B (según nombre del modelo; sin verificar) |
| Longitud de contexto | No disponible en la información proporcionada (se mencionan pruebas con prompts de 199k tokens y caché KV de 214k tokens) |
| Tipos de cuantizacion | Expertos enrutados int4 GPTQ (grupo 64, simétrico, sin act-order); capas densas y LM head int8; embeddings NVFP4; proyecciones GDN en int4 GPTQ (sidecar) o int8; torre de visión bf16; capa MTP con expertos NVFP4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 43,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 con 35B parámetros totales y 3B activos, orientado a tareas image-text-to-text. Incluye una torre de visión, proyecciones GDN y una capa MTP (multi-token prediction) para decodificación especulativa. Esta conversión no re-entrena el modelo: solo re-cuantiza los pesos de bottlecapai/ThinkingCap-Qwen4-35B-A3B (revisión `150d187`) mediante el script `qwen4/scripts/int4_experts.py` de HyperQwen.

La cuantización de expertos se realizó con GPTQModel 7.14 en 4 bits simétrico, sin act-order, con grupo 64 y enrutamiento real, sobre aproximadamente 600k tokens de calibración: 63% peticiones de procesamiento de documentos con imágenes de página, 27% texto genérico y 10% llamadas a funciones. Las proyecciones GDN se cuantizaron aparte en un sidecar `w4_gptq.safetensors` con calibración de texto genérico. La capa MTP proviene de Qwen (versión del 2026-12-07, con expertos NVFP4), no de ThinkingCap. El resto del pipeline de entrenamiento del modelo base (número de tokens, RLHF/DPO, composición del dataset) no está disponible en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text.
- Procesamiento de documentos con imágenes de página: el autor reporta 22 imágenes de página en una sola petición.
- Llamadas a funciones (function calling): el 10% del conjunto de calibración corresponde a peticiones de este tipo.
- Decodificación especulativa mediante la capa MTP incluida.
- Contexto largo: se reportan pruebas con prompts de 199k tokens y caché KV de 214k tokens.
- Capacidades multilingües: se mencionan documentos en inglés e italiano en las evaluaciones de KL, pero la lista oficial de idiomas no está disponible.
- Razonamiento aritmético: 64/65 en el conjunto de QA aritmético reportado por el autor.

## Casos de uso

- Procesamiento de documentos escaneados: el modelo acepta múltiples imágenes de página por petición (22 en la prueba del autor) y fue calibrado con un 63% de peticiones de este tipo, lo que lo hace adecuado para extracción y resumen de documentos con OCR visual.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno con imágenes adjuntas gracias al contexto largo (pruebas de hasta 199k tokens) y a la torre de visión en bf16.
- Agentes con function calling: el soporte de llamadas a funciones y la decodificación especulativa MTP permiten integrarlo en flujos de agentes con latencia reducida (245 tok/s de decode reportados en una RTX 3090 Ti).
- Despliegue en estación de trabajo con GPU de 24 GB: el objetivo declarado de la cuantización es ejecutar el modelo completo en una RTX 3090 o RTX 4090, con un pico de VRAM medido de 23,8 GiB con visión y contexto largo.
- Análisis de código y documentación técnica: las evaluaciones de KL frente a NVFP4 incluyen documentos de código (KL 0,021 más allá de 32k tokens), lo que indica preservación de calidad en ese dominio.
- Asistente local de investigación con contexto masivo: un prompt de 199k tokens se procesó en 38 s en la configuración medida, útil para resumir o consultar corpus extensos en local.
- Evaluación y benchmarking de cuantizaciones: el checkpoint sirve como referencia reproducible para comparar esquemas int4 GPTQ frente a NVFP4 en modelos MoE multimodales.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 3090 Ti (350 W), comparando este checkpoint con la versión de expertos NVFP4 del mismo modelo base:

| Metrica | ThinkingCap, expertos NVFP4 | ThinkingCap, int4 g64 (este) |
|---|---|---|
| Pesos en la tarjeta, solo texto | 19,34 GiB | 18,40 GiB |
| NLL por token, conjunto mixto | 1,9153 | 1,9138 |
| QA aritmético | 64/65 | 64/65 |
| KL top-5 frente a NVFP4 más allá de 32k tokens (código / inglés / italiano) | – | 0,021 / 0,49 / 0,07 |

Con caché KV NVFP4 de 1,65 GB (214k tokens), MTP activado, visión activada y LM screen desactivado: prompt de 199k tokens en 38 s, decode de 245 tok/s, 22 imágenes de página en una petición, pico de VRAM de 23,8 GiB.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,40 GiB de pesos solo texto; pico medido de 23,8 GiB con visión, caché KV NVFP4 de 1,65 GB y contexto largo.
- GPU recomendadas: RTX 3090, RTX 3090 Ti y RTX 4090 (24 GB). El autor declara que está pensado para una tarjeta de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB. Con visión y contexto largo en 24 GB hay que ejecutar con `HQ_LM_SCREEN=0`, porque el LM screen (0,5 GB) no cabe junto a los expertos de grupo 64.
- Opciones de despliegue: runtime HyperQwen (`main`, con soporte de expertos int4 desde syv-ai/HyperQwen#521). Comando de servicio: `MODE=mtp MODEL=<directorio> bash qwen4/serve.sh`; para imágenes, `VISION=1`. La variable `HQ_W4=` mantiene las proyecciones GDN en int8 en lugar de int4.
- Latencia y throughput medidos: 199k tokens de prompt en 38 s y decode de 245 tok/s en una RTX 3090 Ti con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-HyperQwen-int4-g64 (este) | 35B totales / 3B activos (sin verificar) | No disponible (pruebas hasta 199k tokens) | int4 GPTQ g64 en expertos | Apache-2.0 | Hugging Face, 19 descargas |
| Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64 | 35B totales / 3B activos (sin verificar) | No disponible | int4 GPTQ g64 en expertos | Apache-2.0 (según el autor) | Hugging Face |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B totales / 3B activos (sin verificar) | No disponible | Pesos originales | Apache-2.0 | Hugging Face |
| ThinkingCap con expertos NVFP4 (referencia de las mediciones) | 35B totales / 3B activos (sin verificar) | No disponible | NVFP4 en expertos | Apache-2.0 | No disponible como enlace concreto en la información |

La diferencia clave frente al checkpoint de Qwen4-35B-A3B-HyperQwen-int4-g64 es el modelo base: ThinkingCap está orientado a procesamiento de documentos con imágenes y function calling, y su calibración refleja esa distribución (63% documentos con imágenes). Frente a la versión NVFP4, este checkpoint ocupa 0,94 GiB menos de pesos y obtiene una NLL ligeramente mejor en el conjunto mixto medido.

## Limitaciones y advertencias

- La cuantización int4 de expertos introduce degradación medible: KL top-5 de 0,49 en documentos en inglés más allá de 32k tokens, frente a 0,021 en código.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La capa MTP no es la de ThinkingCap, sino la de Qwen (2026-12-07, expertos NVFP4); puede haber diferencias de comportamiento respecto al modelo base original.
- En tarjetas de 24 GB con visión y contexto largo es obligatorio desactivar el LM screen (`HQ_LM_SCREEN=0`), lo que reduce funcionalidad.
- El checkpoint solo se ha validado con el runtime HyperQwen; no hay evidencia de compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre la calidad de la cuantización recae en el publicador comunitario; para producción conviene validar contra el modelo base.
- Repositorio con muy poca adopción (19 descargas, 1 like) y creado en diciembre de 2026; no hay garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/ThinkingCap-Qwen4-35B-A3B-HyperQwen-int4-g64
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- Pull request de soporte int4 en HyperQwen: https://github.com/syv-ai/HyperQwen/pull/521
- Checkpoint hermano con el mismo layout: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64
- Perfil del autor del modelo base: https://huggingface.co/bottlecapai
- Organización Qwen: https://huggingface.co/Qwen
