# nsrag2030/Qwen4-35B-A3B-Unbound-Styletune-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-Styletune-GGUF es una distribución en formato GGUF de un modelo de lenguaje de la familia Qwen4 con arquitectura MoE (Mixture of Experts), publicado por el usuario nsrag2030. Se trata de un merge que combina nokeepai/Qwen4-35B-A3B-Unbound (versión 1.4) con una mezcla del 0,80 del `lm_head` de Gryphe/Qwen4-35B-A3B-StyleTune. El resultado es un modelo orientado a roleplay, escritura creativa y conversación sin censura, con soporte multimodal imagen-texto.

El modelo parte de una arquitectura Qwen4 MoE de 35B de parámetros totales con 3B activos (según la nomenclatura A3B), y los metadatos del Hub indican 56.376.690.560 parámetros de pesos completos. El repositorio ocupa 268,5 GB e incluye múltiples cuantizaciones GGUF divididas en shards, proyectores de visión (`mmproj`) y tablas de engram independientes para descarga selectiva.

Su relevancia radica en ofrecer una alternativa afinada para escritura creativa y roleplay con licencia Apache 2.0, con opciones de cuantización que permiten ejecución en hardware de consumo (desde 8-10 GB de VRAM con IQ4_XS hasta configuraciones multi-GPU con Q8_0), y con soporte de offloading de engram a SSD para reducir el uso de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (Mixture of Experts), multimodal imagen-texto |
| Parametros totales | 35B (nomenclatura A3B); 56.376.690.560 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; engram independientes IQ4_NL, Q5_0, Q8_0; proyectores de vision BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards divididos en dos ficheros por cuantizacion) y BF16 para el proyector de vision |

## Arquitectura y entrenamiento

El modelo es un merge de dos modelos base: nokeepai/Qwen4-35B-A3B-Unbound (v1.4) y Gryphe/Qwen4-35B-A3B-StyleTune. La mezcla aplica un blend del 0,80 del `lm_head` del modelo StyleTune sobre el modelo Unbound. La arquitectura subyacente es Qwen4 MoE con 35B de parámetros totales y 3B activos, lo que permite un coste de inferencia por token cercano al de un modelo de 3B pese a la capacidad total de 35B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en los modelos base. El repositorio incluye tablas de engram cuantizadas que se cargan como shard adicional (`-00002-of-00002.gguf`) y que pueden sustituirse por versiones de mayor precisión mediante el parámetro `--ple`. También se incluyen proyectores de visión (`mmproj-BF16.gguf` de ~882 MB y `mmproj-Q8_0.gguf` de ~600 MB) para entradas multimodales.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML.
- Escritura creativa y roleplay, con modo de razonamiento (etiquetas think) configurado en esfuerzo bajo para estas tareas.
- Soporte multimodal imagen-texto mediante proyectores de visión `mmproj`.
- Modelo sin censura (uncensored) orientado a contenido que otros modelos rechazan.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Roleplay conversacional: el modelo está afinado específicamente para roleplay, con plantilla ChatML y modo de razonamiento en esfuerzo bajo; se integra en frontends como SillyTavern mediante el preset incluido (`sillytavern_qwen4_unbound_v1_4_styletune.json`).
- Escritura creativa y narrativa: la mezcla del `lm_head` de StyleTune busca mejorar el estilo de prosa; adecuado para generación de ficción, guiones y diálogos con control de tono.
- Asistentes de personaje sin restricciones: el carácter uncensored permite construir personajes y escenarios que modelos con filtros rechazarían, útil en proyectos de entretenimiento y juegos de texto.
- Despliegue en hardware de consumo: con la cuantización IQ4_XS (~28,5 GB) puede ejecutarse con 8-10 GB de VRAM más 32 GB de RAM, lo que permite servir el modelo en equipos domésticos con llama.cpp o LM Studio.
- Procesamiento de imágenes con descripción textual: el proyector de visión permite tareas de image-text-to-text, como describir imágenes o responder preguntas sobre ellas en un contexto conversacional.
- Offloading a SSD para entornos con VRAM limitada: mediante `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU` se puede transmitir la tabla de engram desde NVMe sin consumir VRAM, útil en estaciones de trabajo con GPU modesta.
- Servicio de chat compatible con API: el tag `endpoints_compatible` y la plantilla ChatML facilitan su exposición como endpoint conversacional en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (datos del autor):
  - IQ4_XS (~28,5 GB): 8-10 GB de VRAM + 32 GB de RAM.
  - Q4_K_M (~36,1 GB, opción por defecto): 12-16 GB de VRAM + 32-64 GB de RAM.
  - Q5_K_M (~41,5 GB): 24 GB de VRAM + 64 GB de RAM o Apple Silicon.
  - Q6_K (~51,5 GB): 24-32 GB de VRAM + 64 GB de RAM (casi sin pérdida).
  - Q8_0 (~60,0 GB): 64 GB o más de memoria unificada o multi-GPU.
- Proyector de visión: `mmproj-BF16.gguf` (~882 MB) o `mmproj-Q8_0.gguf` (~600 MB) adicionales.
- Cabe en GPU de consumo: sí, con IQ4_XS o Q4_K_M en tarjetas de 8-16 GB combinadas con RAM del sistema; Q5_K_M y superiores requieren 24 GB o más.
- Opciones de despliegue: llama.cpp, KoboldCpp y LM Studio (según el autor); también se incluye un `Modelfile` para Ollama.
- Offloading: soporte de streaming de la tabla de engram desde SSD con `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nsrag2030/Qwen4-35B-A3B-Unbound-Styletune-GGUF | 35B totales / 3B activos (MoE) | no disponible | Roleplay, escritura creativa, uncensored, multimodal | Apache 2.0 | GGUF en Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos (MoE) | no disponible | Base sin censura del merge | no disponible | Hugging Face |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B totales / 3B activos (MoE) | no disponible | Estilo de escritura creativa | no disponible | Hugging Face |

Los dos modelos base son los comparables directos; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con alternativas de otras familias.

## Limitaciones y advertencias

- Modelo uncensored: no aplica filtros de seguridad, por lo que puede generar contenido inapropiado; requiere supervisión en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que midan su fiabilidad factual.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones largas.
- Idiomas soportados no disponibles: no hay confirmación de cobertura multilingüe.
- Merge experimental: la mezcla del `lm_head` al 0,80 puede degradar capacidades respecto a los modelos base en tareas fuera de roleplay y escritura creativa.
- Tamaño del repositorio elevado (268,5 GB): requiere descarga selectiva de la cuantización deseada y espacio en disco considerable.
- Licencia Apache 2.0: permite uso comercial, pero el carácter uncensored traslada al operador la responsabilidad sobre el contenido generado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Modelo base (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base (StyleTune): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo sin cuantizar del merge: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
