# pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP

## Resumen

Agent-Venus 35B A3B · oQ4e es una conversión independiente en formato oMLX, obra del usuario pastashrimps, del modelo multimodal inclusionAI/Agent-Venus-35BA3B, construido a su vez sobre el backbone Qwen4-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, con codificador de visión, soporte de tool calling y una cabeza nativa de predicción multi-token (MTP). La conversión preserva las 40 capas del decodificador, todos los expertos, el codificador de visión y la cabeza MTP del modelo original.

El interés de esta variante es su huella de memoria reducida: los siete shards safetensors ocupan 35,22 GB (32,80 GiB), un 69,0 % menos que los 141 shards de origen, con una media de 4,958 bits por valor almacenado. Está calibrada específicamente para Apple Silicon y pensada para dejar más margen de memoria a contextos largos u otros modelos. El autor publica además una evaluación cuantitativa frente a BF16 sobre GSM8K (91,58 %), coincidencia de token top (87,4 %), perplejidad y llamadas a herramientas (40/40 correctas).

Es relevante para desarrolladores que quieren desplegar un MoE multimodal con capacidades de agente en equipos Apple sin renunciar a la visión ni a la decodificación especulativa nativa, aceptando las limitaciones de compatibilidad de una conversión oMLX específica.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, backbone Qwen4-35B-A3B, 40 capas de decodificador, 256 expertos enrutados por capa (8 seleccionados por token), codificador de visión y cabeza MTP |
| Parámetros totales | 35.000 millones (nombre de modelo, no verificado); el autor indica además una tabla de lookup n-gram PLE de 20,48 mil millones de valores |
| Parámetros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantización | oQ4e (affine de 4 a 8 bits según componente, media de 4,958 bits por valor almacenado); existe variante oQ8e del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 35,22 GB / 32,80 GiB), librería MLX |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal MoE: 40 capas de decodificador con 256 expertos enrutados por capa y 8 activos por token, más un experto compartido y un codificador de visión completo (333 tensores de visión y 41 routers top-k preservados en BF16). Incluye una tabla PLE de lookup n-gram (128 particiones, 20,48 mil millones de valores) y una cabeza de predicción multi-token (MTP) nativa que actúa como modelo borrador para decodificación especulativa. La conversión no elimina ni poda componentes: mantiene todos los expertos, la visión y la MTP.

El entrenamiento del modelo base Agent-Venus-35BA3B es responsabilidad de inclusionAI y no se detalla en la documentación disponible; no hay datos sobre número de tokens, composición del dataset, RLHF o DPO. La cuantización sí está documentada: oMLX calibró los pesos BF16 originales sobre 524.288 tokens de un corpus propio multilingüe, de código, razonamiento y uso de herramientas, cubriendo 10.457 de los 10.496 expertos enrutados (los 39 restantes usan pesos de importancia uniformes). En una segunda pasada se refinaron 725 tensores con 122.880 posiciones de token. El reparto de precisión es: proyecciones de expertos enrutados a 4 bits (grupos de 64), expertos compartidos a 8 bits (grupos de 128), proyecciones de atención a 8 bits (grupos de 64), embeddings a 8 bits y cabeza de salida a 6 bits, tabla PLE a 4 bits (grupos de 32) y visión/routers en BF16.

## Capacidades

- Generación de texto y conversación multilingüe en inglés y chino.
- Procesamiento de imagen y vídeo (pipeline image-text-to-text, codificador de visión en BF16).
- Tool calling y function calling, validado con 40/40 llamadas correctas y respuestas JSON finales correctas.
- Uso como agente y razonamiento multiturno; el modo de razonamiento admite niveles (por defecto `xhigh`, con opción `low` para respuestas más cortas).
- Razonamiento matemático y aritmético, con 91,58 % en GSM8K en modo zero-shot sin razonamiento.
- Decodificación especulativa mediante la cabeza MTP nativa (Lightning MTP, con profundidad máxima adaptativa de tres en las pruebas).
- Generación de código (el autor recomienda considerar el nivel `low` de razonamiento en código y aritmética).

## Casos de uso

- Agentes de automatización de escritorio en Mac: el modelo puede orquestar flujos con llamadas a herramientas mientras consume imágenes de pantalla, gracias a su combinación de visión y tool calling.
- Asistente multimodal de documentos: extracción y resumen de información de capturas o páginas escaneadas mediante el pipeline image-text-to-text integrado en oMLX.
- Atención al cliente bilingüe inglés/chino: conversaciones multiturno con soporte de function calling para consultar sistemas de reservas o CRM.
- Procesamiento batch de alto rendimiento en Apple Silicon: el autor midió 5,26 s de mediana por lote de ocho clientes simultáneos con 35,20 GiB de memoria MLX pico, lo que permite servir varios clientes en un único modelo.
- Análisis de vídeo o series de imágenes dentro de aplicaciones locales con requisitos de privacidad, manteniendo todo en el equipo y sin llamadas a la nube.
- Generación de código asistida por agente con aritmética y verificación paso a paso activando razonamiento `low` para reducir latencia.
- Inferencia especulativa local aprovechando la cabeza MTP para acelerar la generación en tareas interactivas de chat.

## Benchmarks y rendimiento

Resultados publicados por el autor de la conversión (comparativa oQ4e frente a BF16 en el mismo runtime oMLX):

| Prueba | Resultado oQ4e |
|---|---|
| GSM8K test split, zero-shot, sin razonamiento | 1.208/1.319 (91,58 %) |
| Coincidencia de token top con BF16 | 87,4 % |
| Perplejidad sobre el mismo texto | 10,389 vs. 10,120 en BF16 |
| Divergencia KL media frente a BF16 | 0,0988 nats |
| Llamadas a herramientas y respuestas JSON correctas | 40/40 |
| Tiempo mediano por lote de ocho clientes | 5,26 s |
| Memoria MLX pico en las pruebas de ocho clientes | 35,20 GiB |

La prueba de GSM8K se ejecutó sobre el split de test completo, una respuesta por pregunta y puntuación estricta de la última línea. Las comprobaciones de distribución se hicieron sobre 1.016 posiciones de siguiente token en ocho ejemplos cortos, cargando BF16 y cuantizado de forma secuencial. La prueba de herramientas empleó cinco lotes en caliente de ocho clientes simultáneos compartiendo modelo. Con razonamiento desactivado, tanto oQ4e como BF16 resolvieron 2 de 8 prompts de aritmética Python; con razonamiento `low` ambos resolvieron los 8. No hay comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- Pensado y validado exclusivamente para Apple Silicon mediante MLX. La validación usó una build parcheada de oMLX 0.8.9 con MLX 0.32.5.
- Huella de pesos: 32,80 GiB (35,22 GB) para los siete shards safetensors. El pico de memoria MLX medido en las pruebas con ocho clientes fue de 35,20 GiB, por lo que se recomienda hardware con al menos 48-64 GB unificados para dejar margen a contextos largos, prefill, sistema operativo y otras aplicaciones.
- Memoria adicional necesaria para la tabla PLE (11,92 GiB dentro del cómputo anterior) y los 20,48 mil millones de valores de lookup.
- No hay datos de VRAM para GPU NVIDIA o AMD; compatibilidad con otros loaders no verificada.
- Despliegue: oMLX (buscando el modelo por su ID) o descarga con `hf download` y colocación manual en el directorio de modelos de oMLX. Requiere una build con soporte `qwen4_moe` en el motor VLM.
- Ajustes de inferencia recomendados por el publicador: temperatura 1.0, top-p 0.95, top-k 20; razonamiento por defecto `xhigh`; visión activada y Trust Remote Code desactivado.
- Latencia: mediana de 5,26 s por lote de ocho clientes en las pruebas del autor (sin detallar el equipo exacto). Throughput adicional no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agent-Venus-35BA3B · oQ4e (este) | 35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face (Apple Silicon / MLX) |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B totales, ~3B activos | No disponible | No indicado en la ficha | Hugging Face (pesos BF16, 141 shards) |
| Agent-Venus-35BA3B-oQ8e-Vision-MTP | 35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face (variante 8 bits del mismo autor) |
| Qwen/Qwen4-35B-A3B (backbone) | 35B totales, ~3B activos | No disponible | No indicado en la ficha | Hugging Face |

No hay benchmarks frente a modelos externos en la información disponible; la única comparativa cuantitativa es frente a BF16 del propio modelo (ver sección de benchmarks).

## Limitaciones y advertencias

- Modelo de cuantización independiente, no oficial, del proyecto inclusionAI. El autor no garantiza fidelidad total frente al BF16: la coincidencia de token top es 87,4 %, la perplejidad aumenta de 10,120 a 10,389 y la divergencia KL media es 0,0988 nats.
- Compatibilidad limitada: solo se ha probado en Apple Silicon con MLX y una build parcheada de oMLX; la compatibilidad con otros loaders es desconocida.
- Trust Remote Code debe permanecer desactivado, pero el tokenizer y la plantilla de chat provienen del directorio `tokenizer-compat` del publicador; hay casos límite con tokens de control y el orden de resultados de herramientas con contenido multimedia.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano ni otros idiomas.
- No se detallan sesgos conocidos, riesgo de alucinación ni características del dataset de entrenamiento del modelo base; se assume riesgo de alucinación estándar en tareas de razonamiento y uso de herramientas.
- El razonamiento `xhigh` por defecto dispara coste de cómputo; en código y aritmética conviene bajar a `low`, y con razonamiento desactivado el rendimiento aritmético cae notablemente (2/8 en las pruebas).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base inclusionAI/Agent-Venus-35BA3B podría tener condiciones adicionales no recogidas en la ficha; conviene verificar el README del repositorio original.
- 39 expertos enrutados usan pesos de importancia uniformes por falta de muestras de calibración, lo que puede afectar a dominios poco representados en el corpus de calibración.
- Las pruebas de concurrencia asumen que expertos y tabla PLE permanecen en memoria; con contextos más largos o prefills pesados hay que reservar margen adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Commit del modelo base usado en la conversión: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/tree/b462b7c093d38d35e2fb877cf90a160667fc4a34
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ8e: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP
- Notas de tokenizer (compatibilidad): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/README-tokenizer.md#compatibility
- README original (inferencia y parámetros recomendados): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/README.md#inference
- Detalles de conversión: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP/blob/v1.0.0/CONVERSION.md
- Cambios frente al upstream: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP/blob/v1.0.0/CHANGES.md
- Evaluación: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP/blob/v1.0.0/EVALUATION.md
- Checksums: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP/blob/v1.0.0/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP/blob/v1.0.0/LICENSE
- Motor oMLX: https://github.com/jundot/omlx
