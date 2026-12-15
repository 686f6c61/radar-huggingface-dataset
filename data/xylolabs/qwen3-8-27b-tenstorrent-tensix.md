# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix es una cuantización del modelo Qwen3.8-27B de Qwen, preparada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal / tt-nn / tt-forge. El modelo base es un transformer denso de 27.000 millones de parámetros, multimodal de tipo visión-lenguaje (pipeline image-text-to-text), con control flexible del modo de razonamiento y orientado a tareas agénticas de largo horizonte. Esta versión concreta no es un modelo nuevo: son los mismos pesos reempaquetados en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) y dispuestos en tiles nativos de Tensix.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware no-GPU (NPUs Tenstorrent Blackhole/Wormhole) con dos niveles de compresión: BFP4 (19,414 GB empaquetados, KL media de 0,02894 frente a BF16) y BFP8 (32,770 GB, KL media de 0,00074). El repositorio ocupa 47,9 GB en total y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc. Las métricas de rendimiento publicadas se limitan a Blackhole p300c con batch 1 y decodificación trazada sin MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje), con bloques DeltaNet y atención; modelo base Qwen3.8-27B |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la versión hospedada en Qwen Cloud anuncia 1M por defecto) |
| Tipos de cuantizacion | Block floating point: bfloat4_b (BFP4) y bfloat8_b (BFP8); LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | No disponible (los benchmarks de KL usan inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json) en carpetas bfp4-packed/ y bfp8-packed/; safetensors en el repo; desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso multimodal de 27B parámetros construido sobre la base arquitectónica de Qwen3.5, con soporte nativo de imagen y vídeo y control flexible del modo de razonamiento (activado por defecto, desactivable por petición, con parámetros `reasoning_effort` y `preserve_thinking`). La model card del upstream menciona mejoras en código, trabajo profesional, investigación y tareas agénticas de largo horizonte, así como mayor compatibilidad con harnesses y herramientas de desarrollo. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La contribución de Xylolabs es la cuantización con block floating point y el empaquetado en tiles Tensix. Según la model card, en BFP4 se cuantizan atención, DeltaNet y MLP a bfloat4_b, el LM head a bfloat8_b y el resto permanece en bf16; en BFP8, atención, DeltaNet y MLP pasan a bfloat8_b y el resto a bf16. La evaluación de degradación se hace con KL media frente a BF16: 0,02894 para BFP4 (16.240 posiciones de cuatro textos en inglés y coreano, secuencias de hasta 1.024 tokens) y 0,00074 para BFP8 (4.094 posiciones de WikiText-2 y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M. Los pesos se cargan con tensix-runner (commit e4361257 o superior) o se desempaquetan a BF16 con tensix-bfp-gptq.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (activado por defecto, desactivable por petición, profundidad ajustable con `reasoning_effort`).
- Comprensión nativa de imagen y vídeo (pipeline image-text-to-text).
- Codificación y tareas de trabajo profesional e investigación, según las mejoras declaradas en el modelo base.
- Ejecución agéntica autónoma: planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Retención de contexto de razonamiento entre mensajes históricos mediante `preserve_thinking`.
- Compatibilidad con harnesses y herramientas de desarrollo populares (declarado en la model card del upstream).
- Capacidades multilingües: no detalladas; los benchmarks de cuantización cubren inglés y coreano.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada para esta versión; la versión hospedada en Qwen Cloud anuncia herramientas integradas oficiales.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue de un modelo de 27B en Blackhole o Wormhole sin GPU, usando las carpetas bfp4-packed/ o bfp8-packed/ con tensix-runner, lo que permite aprovechar aceleradores de bajo consumo (107,4 W medidos en decodificación con BFP8 en Blackhole p300c).
- Asistente multimodal en el borde: el modelo procesa imagen y vídeo de forma nativa, por lo que puede usarse para descripción de imágenes, preguntas sobre capturas o análisis de vídeo en entornos con NPU dedicada.
- Tareas agénticas de largo horizonte: la planificación autónoma y el manejo de retroalimentación del entorno lo hacen adecuado para pipelines que ejecutan varios pasos con herramientas y necesitan completar objetivos complejos.
- Generación y revisión de código en producción: el modelo base declara mejoras en codificación y compatibilidad con harnesses; puede integrarse en flujos de asistencia a desarrollo, siempre que el backend Tensix soporte las herramientas necesarias.
- Investigación y trabajo profesional asistido: redacción técnica, síntesis de documentos y análisis con razonamiento configurable según la profundidad requerida.
- Evaluación comparativa de cuantización: el repositorio incluye BENCHMARKS.md con KL frente a BF16 y métricas de prefill/decode, útil para decidir entre BFP4 (menor huella, mayor degradación) y BFP8 (mayor huella, KL de 0,00074).
- Desempaquetado a BF16 para otros backends: mediante tensix-bfp-gptq se pueden recuperar pesos BF16 y reutilizarlos fuera del stack Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificación trazada sin MTP, tensix-runner sobre TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | 1.303 | 393,0 | 10,9 | 10,8 | 107,4 |

Calidad de cuantización (KL media frente a BF16):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | Atención, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 19,414 | 0,02894 |
| Xylolabs BFP8 `bfp8-packed/` | Atención, DeltaNet y MLP en bfloat8_b; resto bf16 | 32,770 | 0,00074 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que greedy-32 coincide con transformers.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole), no GPUs convencionales.
- Huella de pesos empaquetados: 19,414 GB (BFP4) y 32,770 GB (BFP8); el repositorio completo ocupa 47,9 GB.
- Configuración medida: Blackhole p300c en TT-QuietBox 2, batch 1, con tensix-runner sobre TT-NN 0.83.0.
- Software necesario: tensix-runner commit e4361257 o superior; tensix-bfp-gptq para desempaquetar a BF16.
- Despliegue en GPU: no disponible en la información proporcionada; los formatos de tiles Tensix no son directamente compatibles con vLLM, llama.cpp u Ollama. El modelo base Qwen3.8-27B sí es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput medidos (BFP8 en Blackhole p300c): 1.303 tok/s de prefill pp512, 393,0 ms hasta el primer token con prompt de 512 tokens, 10,9 tok/s de decode tg128 y 10,8 tok/s a profundidad 4096, con 107,4 W en decodificación.
- No se han publicado métricas para BFP4 ni para Wormhole en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix (BFP4) | 27B | No disponible | Tiles Tensix bfloat4_b, 19,414 GB | Apache 2.0 | Hugging Face, 136 descargas |
| Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix (BFP8) | 27B | No disponible | Tiles Tensix bfloat8_b, 32,770 GB | Apache 2.0 | Hugging Face, 136 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible (versión hospedada anuncia 1M) | Safetensors BF16; Transformers, vLLM, SGLang, TokenSpeed | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (usada como límite KL) | No disponible | No disponible | Cuantización GGUF de 4 bits | No disponible | No disponible |

No se dispone de datos de rendimiento de tareas para comparar directamente con modelos de la misma categoría; la única comparación cuantitativa publicada es la KL frente a BF16 y frente a la referencia Q4_K_M.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible: KL media de 0,02894 frente a BF16, unas 39 veces mayor que la de BFP8 (0,00074). Para tareas sensibles a la precisión conviene usar BFP8 o desempaquetar a BF16.
- Los formatos de tiles Tensix empaquetados no son portables a backends GPU estándar; requieren tensix-runner y TT-NN 0.83.0 o superior, y tensix-runner e4361257 o posterior.
- Las métricas de rendimiento publicadas corresponden a un único entorno (Blackhole p300c, batch 1, sin MTP); no hay datos de BFP4, de Wormhole ni de lotes mayores.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no se puede verificar el rendimiento cualitativo de esta cuantización.
- Los idiomas soportados no están detallados; los benchmarks de KL solo cubren inglés y coreano.
- Riesgo de alucinación inherente a los modelos de lenguaje: no se han publicado evaluaciones específicas de fidelidad para esta versión cuantizada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es comunitario e independiente, sin afiliación ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El modelo base incluye modo de pensamiento activado por defecto, lo que incrementa el consumo de tokens si no se desactiva o se ajusta `reasoning_effort`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model card del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Servicio hospedado del modelo base: https://www.qwencloud.com/models/qwen3.8-27b
