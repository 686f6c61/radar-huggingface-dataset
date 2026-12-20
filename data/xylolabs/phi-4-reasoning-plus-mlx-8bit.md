# Xylolabs/Phi-4-reasoning-plus-MLX-8bit

## Resumen

Phi-4-reasoning-plus-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería ml-explore/mlx-lm. El modelo base es un modelo de razonamiento de la familia Phi-4 orientado a tareas de razonamiento multi-paso y generación de texto conversacional, y esta versión concreta aplica cuantización afín de 8 bits con grupo de 64 (g=64) y normas, escalas y sesgos en BF16.

El artefacto está empaquetado en safetensors con la librería MLX y ocupa 15,58 GB en disco, lo que permite ejecutarlo en equipos Mac con memoria unificada de 24 GB o superior, con ventanas de contexto de 8K en configuraciones de 24 GB y de hasta 32K en configuraciones de 36 GB o más. La cuantización reporta una divergencia KL media de 0,000669 y una coincidencia top-1 del 98,35 % frente a la referencia BF16 en WikiText-2, lo que indica una degradación mínima respecto al modelo original.

Es relevante porque ofrece una vía práctica para desplegar localmente un modelo de razonamiento de la familia Phi-4 en hardware Apple sin GPU dedicada, con una alternativa de 4 bits (8,57 GB) para equipos con menos memoria. La licencia es MIT, lo que facilita su uso comercial y su integración en flujos de trabajo de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Phi-4 (tag `phi3` en el repositorio); detalles internos no disponibles en la información proporcionada |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32K según la tabla de hardware del autor; 8K en configuraciones de 24 GB de memoria unificada |
| Tipos de cuantizacion | 8 bits afín con grupo de 64 (g=64), normas, escalas y sesgos en BF16; existe variante de 4 bits (OBS) del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning-plus, es un modelo de la familia Phi-4 especializado en razonamiento, según la información del repositorio. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención, número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El tag `phi3` del repositorio indica compatibilidad con la arquitectura Phi-3/Phi-4 tal como la implementa MLX.

La innovación técnica destacable de esta ficha es el proceso de cuantización: cuantización afín de 8 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,000669 y coincidencia top-1 del 98,35 % en WikiText-2, y divergencia KL de 0,000452 y coincidencia top-1 del 98,73 % en prosa reservada (held-out). La variante de 4 bits del mismo autor, con cuantización OBS, reporta 0,01966 de KL y 93,26 % de top-1 en WikiText-2, y 0,01127 de KL y 95,0 % de top-1 en held-out.

## Capacidades

- Generación de texto conversacional y de razonamiento multi-paso, heredadas del modelo base Phi-4-reasoning-plus.
- Modo de razonamiento extendido propio de la familia reasoning-plus (etiquetas think en la model card del modelo base, según la información disponible).
- Generación de código y matemáticas: no se detalla en la información proporcionada; se asume lo propio del modelo base, sin datos concretos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a razonamiento, aunque no se detallan capacidades de agente en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Razonamiento local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro o Mac mini con 24 GB de memoria unificada para tareas de razonamiento con contexto de hasta 8K, sin necesidad de GPU dedicada ni conexión a la nube.
- Asistente de análisis con contexto largo: en equipos con 36 GB o más de memoria unificada, aprovechar la ventana de 32K para resumir documentos extensos, analizar contratos o extraer conclusiones de informes largos en local.
- Prototipado de aplicaciones de razonamiento: integrar el modelo en scripts Python mediante mlx-lm para validar pipelines de razonamiento antes de migrar a un despliegue en servidor con el modelo BF16 o con otra cuantización.
- Desarrollo en entornos con requisitos de privacidad: al ejecutarse completamente en local en Apple Silicon, permite procesar datos sensibles (código propietario, documentación interna) sin enviarlos a servicios externos.
- Evaluación de cuantizaciones: usar las métricas de KL y top-1 publicadas por el autor para comparar el impacto de 8 bits frente a 4 bits en una carga de trabajo concreta antes de elegir el tamaño de despliegue.
- Generación de texto conversacional en aplicaciones de escritorio: el pipeline text-generation y el formato MLX facilitan la integración en apps macOS nativas que necesiten un motor de texto local con licencia MIT.
- Investigación sobre razonamiento: reproducir experimentos de razonamiento multi-paso en hardware de consumo Apple, con la ventaja de que el modelo base y la cuantización son de acceso abierto.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afín g=64, BF16 en normas/escalas/sesgos) | 15,58 GB | 0,000669 | 98,35 % | 0,000452 | 98,73 % |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,01966 | 93,26 % | 0,01127 | 95,0 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 15,58 GB; el autor indica que cabe en 24 GB de memoria unificada con contexto de 8K, y en 36 GB o más con contexto de 32K.
- GPU recomendadas: hardware Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra); no se mencionan GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 24 GB o superior; no se indica compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Phi-4-reasoning-plus-MLX-8bit --prompt "Hello"`); el autor enlaza la guía de Model Zoo en modelzoo.xylolabs.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Contexto | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs/Phi-4-reasoning-plus-MLX-8bit | 8 bits afín g=64 | 15,58 GB | 8K–32K según memoria | MIT | Fidelidad alta frente a BF16 (KL 0,000669 en WikiText-2) |
| Xylolabs/Phi-4-reasoning-plus-MLX-4bit | 4 bits OBS | 8,57 GB | No disponible | MIT | Menor tamaño, mayor degradación (KL 0,01966 en WikiText-2) |
| microsoft/Phi-4-reasoning-plus | BF16 (referencia) | No disponible | No disponible | No disponible en la información proporcionada | Modelo base del que derivan ambas cuantizaciones |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible aunque pequeña: KL de 0,000669 y top-1 del 98,35 % en WikiText-2, lo que implica que aproximadamente un 1,65 % de tokens difieren de la referencia BF16.
- El modelo está empaquetado exclusivamente para MLX; no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- La longitud de contexto efectiva depende de la memoria unificada disponible: 8K en equipos de 24 GB y 32K en equipos de 36 GB o más.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación en la información proporcionada.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- Aunque la licencia es MIT, el modelo base microsoft/Phi-4-reasoning-plus puede tener sus propios términos; conviene revisar la licencia del modelo base antes de un uso comercial.
- El número de descargas (195) y de likes (0) indica una adopción limitada, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Variante de 4 bits: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
