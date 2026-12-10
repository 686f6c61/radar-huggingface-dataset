# RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S

## Resumen

Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S es una cuantización GGUF de muy bajo bitrate (2,75 BPW) del modelo Google Gemma 4 26B A4B IT, un transformer de arquitectura mixture-of-experts con 25.233.142.046 parámetros totales. El autor, RoundRobin237, aplica sobre el checkpoint oficial BF16 una modificación Heretic ARA (ablación de direcciones de rechazo) antes de cuantizar, con el objetivo declarado de reducir las tasas de rechazo del modelo preservando las respuestas normales. El resultado se distribuye en dos variantes GGUF (IQ2_S e IQ3_S) y en safetensors empaquetados que reproducen los mismos tensores cuantizados.

La innovación técnica principal es la combinación de GSQ (Gumbel-Softmax quantization search) con una asignación inspirada en RCO para elegir formatos GGUF por tensor bajo un presupuesto fijo de bytes, priorizando las proyecciones más sensibles según el error de calibración. Esto permite comprimir los 25,2 mil millones de parámetros hasta 8,69 GB (IQ2_S) manteniendo las proyecciones compartidas y las capas críticas en precisiones superiores (Q5_0, Q6_K, Q8_0, BF16 e incluso F32).

Es relevante para desarrolladores que necesitan ejecutar un modelo de escala 26B en hardware de consumo o en entornos con VRAM limitada, aceptando una pérdida de calidad derivada del bajo bitrate de los expertos. La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; no se han publicado benchmarks de calidad en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (Gemma 4); número de expertos y top-k no disponibles |
| Parámetros totales | 25.233.142.046 |
| Parámetros activos | no disponible (el nombre A4B sugiere ~4B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_S (2,75 BPW) e IQ3_S (3,44 BPW); mezcla de IQ2_XXS, IQ2_XS, IQ2_S, Q2_0, Q3_K, IQ3_S, Q4_0, IQ4_NL, Q5_0, Q6_K, Q8_0, BF16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors empaquetados (requieren lector compatible con GGML/GGUF; no cargables con el loader estándar de Transformers) |

## Arquitectura y entrenamiento

El modelo base es Google Gemma 4 26B A4B IT, un transformer con mezcla de expertos (MoE) de 25,2 mil millones de parámetros totales. La model card no detalla el número de expertos, la dimensión oculta, el número de capas ni la composición del dataset de entrenamiento del modelo original; tampoco se especifica si hubo RLHF, DPO u otras etapas de alineación. La información disponible se limita al proceso de cuantización y a la modificación Heretic aplicada por el autor de la cuantización.

La modificación Heretic ARA se aplicó sobre el checkpoint BF16 oficial antes de cuantizar. Se trata de una ejecución de rango 16 que actúa sobre las proyecciones de salida de atención y las proyecciones down del MLP compartido en las capas 14 a 29 (indexación desde cero), modificando 32 tensores de peso. Los cambios quedan incorporados en ambos GGUF. La cuantización usa una adaptación local de GSQ para optimizar los bloques de expertos de bajo bit con búsqueda Gumbel-Softmax, seguida de una asignación inspirada en RCO que elige entre formatos GGUF bajo un presupuesto fijo de bytes, usando el error de calibración para priorizar las proyecciones más sensibles. En la variante IQ2_S, de los 30 tensores gate/up de expertos, 26 usan IQ2_XXS, uno IQ2_XS, dos IQ2_S y uno Q3_K; de las 30 proyecciones down de expertos, 26 usan Q2_0 y cuatro Q4_0. En IQ3_S, 26 tensores gate/up usan IQ2_XXS, uno IQ2_XS y tres IQ3_S; de las down, 27 usan Q4_0 y tres IQ4_NL. Ambos builds mantienen los embeddings en Q8_0, ocho proyecciones down compartidas sensibles en BF16 y 392 tensores en F32.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Gemma 4 26B A4B IT.
- Razonamiento de varios pasos: la model card menciona pruebas con cuatro turnos consecutivos de razonamiento máximo sobre temas técnicos (ESCs de drones, código de ESC, CAN automotriz y código CAN).
- Capacidad multimodal de visión: los GGUF de texto se probaron junto con un proyector de visión BF16 separado del repositorio ggml-org, identificando correctamente el color en una prueba de humo con PNG. La visión no está incluida en estos archivos y requiere el proyector externo.
- Decodificación especulativa: ambos builds aceptaron tokens de borrador bajo MTP4 con el draft Q8_0 del repositorio ggml-org.
- Modificación Heretic ARA orientada a reducir rechazos manteniendo respuestas normales; las mediciones de tasa de rechazo para estas dos cuantizaciones finales no están disponibles.
- Soporte de tool calling, function calling y comportamiento de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en hardware de consumo: con 8,69 GB para IQ2_S, el modelo puede ejecutarse en GPUs consumer con 12 GB o más de VRAM usando llama.cpp u Ollama, permitiendo probar un MoE de 26B en equipos de gama alta domésticos.
- Experimentación con modelos MoE de gran escala en entornos con presupuesto de memoria ajustado: la variante IQ2_S permite cargar la arquitectura completa con una pérdida de calidad controlada, útil para investigación sobre comportamiento de MoE cuantizados.
- Asistencia técnica conversacional con contexto largo: el modelo base está orientado a diálogo multi-turno; la cuantización permite servir conversaciones en una sola GPU consumer, aunque la ventana de contexto efectiva no está documentada.
- Razonamiento técnico sobre dominios de ingeniería: las pruebas del autor cubren ESCs de drones, código de ESC, CAN automotriz y código CAN, lo que sugiere uso en asistentes de diagnóstico y generación de código embebido.
- Evaluación de la modificación Heretic: investigadores interesados en medir el efecto de la ablación de rechazos sobre un modelo alineado pueden usar estos pesos como punto de partida, comparando contra el checkpoint oficial.
- Prototipado de pipelines multimodales: combinando el GGUF de texto con el proyector de visión BF16 de ggml-org, se puede construir un asistente que procese imágenes y texto en un entorno local.
- Pruebas de decodificación especulativa: la compatibilidad con MTP4 y el draft Q8_0 permite evaluar aceleración por speculative decoding en motores con soporte de Gemma 4 GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta validación funcional: cuatro turnos consecutivos de razonamiento máximo en ocho configuraciones por build, sin texto roto ni repetición desbocada detectada, y una prueba de humo de visión con identificación correcta de color. No se proporcionan métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para IQ2_S: aproximadamente 8,7 GB de pesos más overhead de contexto y caché KV; con contexto moderado, un mínimo práctico de 10-12 GB de VRAM.
- VRAM estimada para IQ3_S: aproximadamente 10,9 GB de pesos; mínimo práctico de 12-16 GB de VRAM según longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para ambas variantes con contexto amplio; RTX 4080 (16 GB) para IQ2_S con contexto limitado; A100 y H100 para despliegue con concurrencia.
- Cabe en GPU consumer: sí, IQ2_S en GPUs de 12 GB o más e IQ3_S en GPUs de 16 GB o más, siempre que el motor soporte la arquitectura Gemma 4 MoE.
- Opciones de despliegue: llama.cpp y Ollama como opciones principales para GGUF; se requiere un motor con soporte de Gemma 4 GGUF. Los safetensors empaquetados no son cargables con el loader estándar de Transformers y requieren un lector compatible con GGML/GGUF o el script restore_gguf.py para reconstruir el GGUF.
- Latencia y throughput: no disponibles. La arquitectura MoE con pocos parámetros activos (según el nombre A4B) puede ofrecer throughput superior al de un modelo denso de 26B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S | 25,23B totales | no disponible | IQ2_S (2,75 BPW) e IQ3_S (3,44 BPW) | Apache 2.0 | Hugging Face, GGUF y safetensors empaquetados |
| google/gemma-4-26B-A4B-it (base) | 25,23B totales | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| ggml-org/gemma-4-26B-A4B-it-GGUF | 25,23B totales | no disponible | cuantizaciones GGUF estándar del repositorio ggml-org | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al checkpoint oficial, esta versión añade la modificación Heretic ARA y una asignación de precisión por tensor optimizada con GSQ/RCO, a costa de un bitrate muy bajo en los expertos.

## Limitaciones y advertencias

- Cuantización de muy bajo bitrate: los expertos gate/up en IQ2_XXS y las proyecciones down en Q2_0 en la variante IQ2_S implican una degradación de calidad no cuantificada; no hay benchmarks que la midan.
- La modificación Heretic ARA busca reducir rechazos, lo que puede alterar el comportamiento de seguridad del modelo base; las tasas de rechazo de estas cuantizaciones no se han medido.
- La model card indica que la versión subida el 7 de diciembre de 2026 corrige una omisión accidental de los cambios Heretic en la subida anterior; verificar los checksums SHA-256 antes de usar los archivos.
- Los safetensors empaquetados no son compatibles con el loader estándar de Transformers; requieren un lector GGML/GGUF o el script de restauración.
- La capacidad de visión no está incluida en estos archivos; depende de un proyector externo del repositorio ggml-org.
- Idiomas soportados, longitud de contexto y parámetros activos no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se heredan del modelo base y pueden amplificarse por la cuantización.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoundRobin237/Gemma4-26B-A4B-Heretic-ARA-GSQ-RCO-IQ2_S
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/4d7ae4984b7db7de8f8457170b3f1a419ee76d52
- Repositorio GGUF de referencia: https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF/tree/1ca99aae748b4b01f609fa51eb23682ee5f00b85
- Heretic ARA: https://github.com/p-e-w/heretic/tree/cd315cbceb0232755a1e4402ac42a5ffb10398e1
- GSQ: https://github.com/IST-DASLab/GSQ
- RCO: https://github.com/IST-DASLab/RCO
