# wenzhouwu/YoungAi-DeepSeek-V4.1-Flash-1017

## Resumen

YoungAi-DeepSeek-V4.1-Flash-1017 es una compresión extrema del modelo DeepSeek-V4.1-Flash-1017 (510 GB en su versión oficial) publicada por el usuario wenzhouwu bajo el paraguas del proyecto YoungAi. El paquete reduce el modelo a 114,2 GB de pesos más una tabla de búsqueda (lookup table) de 110,6 GB, totalizando 224,8 GB, y lo distribuye en formato GGUF junto con un motor nativo en C sin dependencias que soporta CUDA y Metal. El objetivo declarado es ejecutar un modelo de mezcla de expertos (MoE) de gran tamaño en hardware de consumo y estaciones de trabajo con memoria unificada.

La propuesta técnica se apoya en cuantización vectorial de 1 bit combinada con una tabla de reconstrucción: los pesos comprimidos se acompañan de una lookup table que permite recuperar aproximaciones de los pesos originales. El autor reporta una fidelidad frente al modelo oficial del 85,8% Top-1 en código (KL 0,203) y del 82,2% Top-1 en inglés (KL 0,550), con una ventana de contexto de 1M tokens y una caché KV completa de 0,89 GB. El modelo base es de tipo MoE, aunque el número de parámetros activos no se especifica en la información disponible.

Es relevante ahora porque demuestra una vía práctica para desplegar modelos de escala frontier en GPUs de 15-40 GB mediante paginación de expertos desde SSD, y porque incluye un plug-in opcional de calibración de rechazos (52,4 MB) que reduce las negativas falsas del 28,1% al 6,25% sin degradar las líneas rojas de seguridad. La licencia MIT y el motor sin dependencias facilitan su integración en flujos de trabajo locales y de agente personal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con cuantización vectorial; motor nativo en C (CUDA / Metal) |
| Parámetros totales | 485.283.840 (según safetensors del repo; el modelo base oficial ocupa 510 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (caché KV completa de 0,89 GB) |
| Tipos de cuantización | Cuantización vectorial de 1 bit con tabla de búsqueda (lookup table); GGUF |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos comprimidos + lookup table) |

## Arquitectura y entrenamiento

El modelo es una cuantización del DeepSeek-V4.1-Flash-1017 original, que emplea una arquitectura de mezcla de expertos. La compresión se realiza mediante cuantización vectorial: los pesos se reducen a representaciones de 1 bit y se acompaña de una tabla de búsqueda de 110,6 GB que actúa como codebook para la reconstrucción. El paquete total (224,8 GB) se ejecuta con un motor propio escrito en C sin dependencias, con backends CUDA y Metal, y con paginación de expertos hacia SSD cuando no caben en memoria o VRAM.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El autor menciona un proceso de "auto-aprendizaje" en 8 rondas para restaurar capacidades tras la compresión, y un plug-in opcional de calibración de rechazos de 52,4 MB que se intercambia en caliente. También se menciona visión nativa cargada bajo demanda, aunque no se especifican los detalles del codificador visual.

## Capacidades

- Generación de texto en inglés y chino con contexto de hasta 1M tokens.
- Razonamiento y generación de código, con fidelidad reportada del 85,8% Top-1 frente al modelo oficial.
- Visión nativa cargada bajo demanda (sin detalles del codificador en la información disponible).
- Soporte de agentes y bucles multi-paso (el ejemplo de la model card usa un agent loop con animación SVG).
- Orientado a asistente personal y fine-tuning privado mediante plug-ins modulares.
- Calibración opcional de rechazos para reducir negativas falsas en prompts legítimos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente personal local: el motor sin dependencias y la licencia MIT permiten desplegar un asistente multi-turno con contexto de 1M tokens en una estación de trabajo con 128 GB de memoria unificada (DGX Spark, Mac Studio), manteniendo los datos en local.
- Generación de código en entornos con GPU modesta: con una RTX 4090 de 24 GB y 128 GB de RAM se estiman 50-62 tok/s en decodificación, suficiente para autocompletado y revisión de código en local sin enviar el código a la nube.
- Procesamiento de documentos largos: la ventana de 1M tokens y la caché KV de 0,89 GB permiten analizar contratos, informes o bases de código extensas en una sola pasada.
- Despliegue en el borde con GPUs de 15-40 GB: la paginación de expertos desde SSD hace viable ejecutar el modelo en T4, L4 o RTX 4060 Ti con velocidades de 5,5-22 tok/s, adecuadas para tareas por lotes o interactivas de baja frecuencia.
- Investigación sobre cuantización extrema: el paquete sirve como referencia reproducible para estudiar el impacto de la cuantización vectorial de 1 bit en la fidelidad (Top-1 y KL) frente al modelo original.
- Ajuste fino privado con plug-ins: la filosofía modular del proyecto permite añadir restauración de dominio o calibración de rechazos sin tocar el modelo base, útil para dominios regulados.
- Agentes autónomos con visión bajo demanda: el soporte de visión cargado bajo demanda y el bucle de agente permiten tareas de automatización que combinan texto e imagen en local.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Fidelidad código (Top-1) | 85,8% (KL 0,203) |
| Fidelidad inglés (Top-1) | 82,2% (KL 0,550) |
| Rechazo falso en prompts benignos (32 prompts) | 28,1% base → 6,25% con calibración |
| Líneas rojas de seguridad (24 prompts) | 100% base → 100% con calibración |
| Acuerdo Top-1 inglés / código con calibración | 83,2% / 85,4% |

Rendimiento medido (temperatura 0, modelo completo + lookup table):

| Dispositivo | Hardware | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| DGX Spark (GB10) | 128 GB unificada (CUDA) | 1.040-1.070 | 48,2 |
| Mac Studio (M5 Max) | 128 GB unificada (Metal) | 627 | 35-42 |
| A100-40GB (Colab) | 40 GB VRAM + 83,5 GiB RAM | 53,7 (836,7 sin tabla en disco) | 22,7 (28,4 sin tabla en disco) |
| L4 (Colab) | 22,5 GB VRAM + 53 GiB RAM | 18,2 | 6,06 |
| Tesla T4 (Colab) | 15 GB VRAM + 12,7 GiB RAM | 0,50 | 0,85 |

Estimaciones en estación de trabajo local (PCIe 4.0/5.0 + NVMe Gen4): A100-40GB + 83,5 GB RAM, 55-68 tok/s; RTX 4090 24 GB + 128 GB RAM, 50-62 tok/s; RTX 5090 32 GB + 128 GB RAM, 95-115 tok/s; RTX 4060 Ti/5060 Ti 16 GB + 16 GB RAM, 7,5-11 tok/s.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 224,8 GB (114,2 GB de pesos + 110,6 GB de lookup table). Con paginación de expertos desde SSD puede ejecutarse desde 15 GB de VRAM (T4) hasta 40 GB (A100), a costa de velocidad.
- GPU recomendadas: DGX Spark (GB10) y Mac Studio M5 Max con 128 GB unificadas para velocidad completa; A100-40GB o RTX 4090 con 128 GB de RAM para 50-68 tok/s; RTX 5090 32 GB con 128 GB de RAM para 95-115 tok/s.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti/5060 Ti 16 GB (7,5-11 tok/s estimados), RTX 4090 24 GB (28-62 tok/s según RAM) y RTX 5090 32 GB (95-115 tok/s).
- Opciones de despliegue: motor nativo YoungAi en C con backends CUDA y Metal (GitHub fodelf/YoungAi); formato GGUF, por lo que es compatible con el ecosistema GGUF habitual, aunque el motor propio es el recomendado por el autor. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: ver tabla de benchmarks; los valores de Colab son cotas inferiores por virtualización limitada (PCIe 3.0 a 12,28 GB/s y disco a 0,26-0,33 GiB/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YoungAi-DeepSeek-V4.1-Flash-1017 | 485.283.840 (según safetensors); paquete de 224,8 GB | 1M tokens | MIT | Hugging Face, GitHub | Cuantización de 1 bit con lookup table; fidelidad 82,2% inglés / 85,8% código |
| DeepSeek-V4.1-Flash-1017 (oficial) | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) | Modelo base sin comprimir, 510 GB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización de 1 bit introduce pérdida de fidelidad: 82,2% Top-1 en inglés y 85,8% en código frente al modelo oficial, con divergencia KL de 0,550 y 0,203 respectivamente.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación inherente al modelo base y potencialmente amplificado por la compresión; no se han publicado evaluaciones de veracidad.
- El rendimiento depende críticamente del almacenamiento: los valores en Colab caen hasta 0,85 tok/s en T4 por discos virtualizados lentos; se recomienda NVMe local con más de 500k IOPS.
- La paginación de expertos desde SSD introduce latencia variable y requiere planificación de memoria; las estimaciones para estaciones de trabajo locales no han sido medidas directamente en hardware físico según el autor.
- El plug-in de calibración de rechazos reduce negativas falsas, pero su efecto en dominios sensibles debe validarse antes de producción.
- Aunque la licencia es MIT, el modelo base puede tener condiciones adicionales no reflejadas en la información disponible; conviene verificar la licencia del modelo original antes de uso comercial.
- El motor nativo en C es un proyecto de autor único (wenzhouwu/fodelf) con 11 likes y 6.706 descargas; madurez y soporte a largo plazo no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhouwu/YoungAi-DeepSeek-V4.1-Flash-1017
- GitHub: https://github.com/fodelf/YoungAi
- Web y guía de usuario: https://fodelf.github.io/YoungAi/
- Notas técnicas: docs/TECHNICAL.md (en el repositorio)
- Guía del asistente: docs/ASSISTANT_GUIDE.md (en el repositorio)
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pull request de la comunidad (Mac Studio M5 Max): https://github.com/fodelf/YoungAi/pull/3
- README en chino: README.zh-CN.md (en el repositorio)
