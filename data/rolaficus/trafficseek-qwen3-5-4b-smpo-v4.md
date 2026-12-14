# Rolaficus/trafficseek-qwen3.5-4b-smpo-v4

## Resumen

TrafficSeek Qwen3.5-4B (SMPO v4) es un modelo de lenguaje y visión (VLM) de aproximadamente 4.000 millones de parámetros, desarrollado por el equipo liderado por @AhmadSaeedZaidi para la competición White Circle Halo (pista `ft-hf`). Se construye mediante post-entrenamiento multimodal sobre el modelo base Qwen/Qwen3.5-4B, usando la herramienta Halo (whitecircle/halo). Su propósito es la detección de infracciones de tráfico y la verificación de contacto en pares contrafactuales de colisiones y casi-colisiones.

El modelo aborda un problema específico: reducir las alucinaciones de contacto y de violación en escenarios de tráfico, así como garantizar el cumplimiento estricto de un esquema JSON denominado NFR-SAFE-1. Para ello aplica un entrenamiento en dos etapas: primero un ajuste fino supervisado (SFT) con LoRA en BF16 sobre pares contrafactuales verificados físicamente en BeamNG y clips reales de dashcam de YouTube; después una optimización de preferencias (SMPO) orientada a visión que penaliza falsos positivos.

Es relevante porque demuestra que un modelo de 4B puede alcanzar un F1 de contacto de 0,7778 en BeamNG, frente al 0,4390 del modelo base, y una precisión de cumplimiento JSON del 99,06 %. El checkpoint se distribuye con licencia Apache 2.0 y pesos en safetensors (BF16 fusionados), lo que facilita su uso comercial y su despliegue en infraestructura moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language model) derivado de Qwen3.5-4B; detalles de la torre visual no disponibles |
| Parametros totales | No disponible (el nombre del modelo sugiere ~4B; el recuento no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 fusionados; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal, y se post-entrena en dos etapas dentro de Halo. La etapa 1 consiste en un SFT con LoRA en BF16 sobre un corpus compuesto por pares contrafactuales de colisión y casi-colisión verificados físicamente en el simulador BeamNG, junto con clips reales de infracciones de tráfico grabados con dashcam en YouTube. La etapa 2 aplica Vision-SMPO, una optimización de preferencias orientada a la modalidad visual, cuyo objetivo es reducir las alucinaciones de contacto y de violación y forzar el cumplimiento estricto del esquema JSON NFR-SAFE-1.

Los pesos finales se publican fusionados en BF16. La model card menciona además una ablación adicional en Modal (Stage-3 SDPG-OPD v5) que alcanzó 0,7969 de F1 en BeamNG y 0,5850 en DrivingVQA, pero ese resultado no corresponde al checkpoint publicado. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF adicional más allá del SMPO.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y clips de tráfico.
- Comprensión de escenas de conducción: detección de contacto entre vehículos y clasificación de infracciones.
- Razonamiento contrafactual: comparación de pares de imágenes para determinar si un evento cambia la categoría de contacto o violación.
- Cumplimiento estricto de esquemas JSON estructurados (NFR-SAFE-1) con alta tasa de adherencia (99,06 % en el conjunto de evaluación).
- Clasificación de violaciones de tráfico con macro-F1 de 0,4826 en YouTube y control de falsos positivos (85,85 % de precisión).
- Capacidad general retenida tras el post-entrenamiento (85,00 % en el conjunto de retención de capacidades generales).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras modalidades: no disponibles.

## Casos de uso

- Verificación de colisiones en aseguradoras: el modelo puede analizar pares de imágenes de un siniestro y determinar si hubo contacto real, usando su F1 de 0,7778 en BeamNG para reducir falsos positivos en la tramitación de partes.
- Auditoría de infracciones de tráfico: procesar clips de dashcam y emitir una clasificación estructurada en JSON conforme a NFR-SAFE-1, adecuada para integrarse en sistemas de gestión de multas o revisiones automatizadas.
- Validación de simulaciones de conducción: comparar pares contrafactuales generados en BeamNG para comprobar la coherencia física de los escenarios y detectar discrepancias entre simulaciones.
- Análisis forense de vídeo: extraer conclusiones sobre contacto y tipo de violación en grabaciones reales de YouTube, con una precisión de falsos positivos del 85,85 % que lo hace apto para triaje previo a revisión humana.
- Etiquetado asistido de datasets de tráfico: usar el modelo para preanotar clips y pares contrafactuales, reduciendo el coste de anotación manual en pipelines de datos para conducción autónoma.
- Control de calidad en flotas: desplegar el modelo en un servicio de inspección de vídeo de vehículos de empresa para detectar incidentes y generar informes JSON auditables.
- Investigación en robustez multimodal: emplear el checkpoint como referencia para estudiar cómo el SMPO afecta a la retención de capacidades generales y a la consistencia contrafactual.

## Benchmarks y rendimiento

Resultados verificados con `seed=42` en 1× NVIDIA H100, según la model card:

| Métrica | Base (Qwen3.5-4B) | SFT v4 | SMPO v4 (este checkpoint) |
|---|---:|---:|---:|
| BeamNG Contact F1 (n=114) | 0,4390 | 0,7581 | 0,7778 |
| BeamNG Contact Accuracy (n=114) | 0,5965 | 0,7368 | 0,7544 |
| BeamNG Counterfactual Pair Consistency (n=34) | 0,2941 | 0,4706 | 0,5000 |
| YouTube NFR-SAFE-1 JSON/Rule Compliance (n=106) | 0,7075 | 0,9906 | 0,9906 |
| YouTube Violation Macro-F1 (n=106) | 0,3019 | 0,4702 | 0,4826 |
| YouTube False-Positive Accuracy (n=106) | 0,4340 | 0,8491 | 0,8585 |
| DrivingVQA Out-of-Domain Accuracy (n=200) | 0,4400 | 0,5600 | 0,5600 |
| General Capability Retention (n=80) | 0,7625 | 0,8250 | 0,8500 |

La model card menciona una ablación adicional (Stage-3 SDPG-OPD v5) con 0,7969 de F1 en BeamNG y 0,5850 en DrivingVQA, pero no forma parte de este checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 9,1 GB en safetensors BF16, lo que sugiere que la inferencia en BF16 requiere al menos esa cantidad más el overhead de activaciones y de la torre visual.
- GPU recomendadas: la evaluación se realizó en 1× NVIDIA H100. Para un modelo de esta escala, GPU de 24 GB o más (RTX 4090, A10G, L40S) serían suficientes en BF16, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un VLM con pesos safetensors, requeriría un runtime compatible con Qwen3.5-4B y su torre visual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrafficSeek Qwen3.5-4B SMPO v4 | ~4B (no verificado) | No disponible | BeamNG F1 0,7778; JSON 99,06 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | BeamNG F1 0,4390; JSON 70,75 % | No disponible en la información | Hugging Face |
| Alternativas de VLM para tráfico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tráfico y conducción; su rendimiento fuera de ese dominio (DrivingVQA out-of-domain: 0,5600) es limitado y no debe extrapolarse a otras tareas visuales.
- El F1 de violaciones en YouTube (0,4826) sigue siendo moderado; en producción conviene mantener revisión humana para clasificaciones de infracción.
- La consistencia contrafactual es solo del 50,00 %, lo que indica que la comparación de pares aún falla en la mitad de los casos.
- Riesgo de alucinación residual en escenas ambiguas o con baja calidad de imagen; el SMPO reduce falsos positivos pero no los elimina.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su comportamiento multilingüe o con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar antes de desplegar.
- El recuento de parámetros no está verificado y el tamaño del repo (9,1 GB) no debe usarse para inferir VRAM exacta.
- No hay evidencia de soporte de tool calling ni de agentes multi-paso, por lo que no debería asumirse en pipelines que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rolaficus/trafficseek-qwen3.5-4b-smpo-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Write-up público: https://huggingface.co/spaces/Rolaficus/trafficseek-vlm-writeup
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/Rolaficus/trafficseek-v4-halo
- Herramienta Halo: whitecircle/halo (referencia en la model card; no se proporciona URL directa)
