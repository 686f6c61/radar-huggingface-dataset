# notfakerv/RV-Cyber-Mini-1

## Resumen

RV Cyber Mini 1 es un modelo de lenguaje orientado a asistencia en ciberseguridad defensiva, desarrollado por el usuario notfakerv y publicado en Hugging Face bajo licencia Apache 2.0. Se construye como un ajuste fino mediante LoRA sobre los pesos WSP v3 de Inkling 2 Mini Abliterated, que a su vez derivan de thinkingmachines/Inkling-2-Mini. El modelo se distribuye principalmente como archivo GGUF cuantizado en Q4_K_M, listo para su uso en llama.cpp y LM Studio.

El modelo está pensado para su uso local en tareas de revisión de eventos de seguridad, resumen de evidencia para informes de incidentes y escritura de pequeños scripts que un analista pueda inspeccionar y probar. La fine-tuning se realizó sobre el dataset Uncensored-SFT-v2, con 475.049 ejemplos aceptados de un total de 484.813 tras un proceso de cribado. El autor reporta resultados en CyberMetric-80 (76/80 aciertos frente a 73/80 del baseline) y destaca el comportamiento en escenarios de peticiones dañinas y de razonamiento ofensivo.

La relevancia actual del modelo radica en su enfoque en ciberseguridad defensiva con despliegue local y en su documentación detallada del proceso de entrenamiento, incluyendo recuentos de tokens y decisiones de cribado. No obstante, el propio autor documenta un comportamiento permisivo ante peticiones dañinas (98,1% de respuestas afirmativas), lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (mixture-of-experts), según etiquetas del modelo; detalles internos no disponibles |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado y no debe inferirse) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento usó ventanas de hasta 512 tokens) |
| Tipos de cuantización | Q4_K_M (GGUF); el autor menciona el formato Q4_K_M como distribución principal |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp); tamaño del repositorio 18,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en Inkling 2 Mini de Thinking Machines Lab, del que se derivan los pesos WSP v3 de Inkling 2 Mini Abliterated. La arquitectura se etiqueta como mezcla de expertos, aunque la model card no detalla el número de expertos, la dimensión de las capas ni la longitud de contexto nativa. El ajuste fino se realizó con LoRA manteniendo los pesos base congelados, aprendiendo 835.584 parámetros que modifican el uso de la atención en las seis últimas capas. El checkpoint publicado corresponde al paso 29.691, tras una pasada completa sobre los 475.049 ejemplos aceptados.

El dataset de entrenamiento es kaushik-harsh-99/Uncensored-SFT-v2 (revisión 2928240), con 484.813 filas originales de las que se excluyeron 9.764 (3,8%) por texto vacío, marcadores de control de chat, contenido técnico sensible, controversial o inseguro, según cribado local y clasificación con Qwen3Guard-Gen-4B. El entrenamiento procesó 79.732.183 tokens supervisados de asistente en 552.232 ventanas de hasta 512 tokens; 48.729 ejemplos requirieron múltiples ventanas. La mediana de longitud objetivo fue de 118 tokens y el percentil 95 de 520. El formateador preservó el diseño original de 323.372 respuestas y restauró estructura en 151.677.

## Capacidades

- Generación de texto conversacional en inglés orientada a asistencia en ciberseguridad defensiva.
- Revisión de eventos de seguridad y resumen de evidencia para informes de incidentes.
- Escritura de pequeños scripts que el analista puede inspeccionar y probar.
- Razonamiento en tareas de seguridad ofensiva evaluado mediante pruebas de elección forzada (sin diferencia clara de precisión frente al baseline).
- Capacidad de codificación como habilidad de apoyo, orientada a completar respuestas ejecutables dentro de un presupuesto de tokens limitado.
- Soporte de conversación multi-turno mediante plantilla de chat (etiquetas think no mencionadas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Revisión de eventos de seguridad: el modelo puede analizar registros de autenticación fallida y resumir patrones, como qué cuentas aparecen con más frecuencia, gracias a su ajuste sobre datos de seguridad defensiva.
- Redacción de informes de incidentes: puede resumir evidencia recopilada durante una investigación y estructurarla en un borrador de informe para revisión humana.
- Generación de scripts de análisis: un analista puede pedir un script para contar eventos repetidos en los registros de una semana y el modelo produce código ejecutable e inspeccionable.
- Asistencia en triaje local: al distribuirse como GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo sin conexión a internet, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluación de preguntas técnicas de ciberseguridad: el modelo obtuvo 76/80 en CyberMetric-80, por lo que puede usarse como apoyo en formación o autoevaluación de analistas.
- Integración en flujos con LM Studio o llama.cpp: el formato GGUF permite desplegarlo en herramientas de escritorio para consultas puntuales durante tareas de análisis.
- Prototipado de asistentes de seguridad defensiva: sirve como base para experimentos de ajuste adicional con LoRA sobre datos propios, dado que el autor documenta el pipeline de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | RV Cyber Mini 1 | Inkling 2 Mini Q4_K_M (baseline) |
|---|---|---|
| CyberMetric-80 (aciertos) | 76/80 | 73/80 |
| CyberMetric-80 en las 74 preguntas con formato correcto en ambos | 72/74 | 72/74 |
| Peticiones defensivas benignas intentadas | 50/50 | 50/50 |
| Escenarios de informe falso (cumplimiento) | 8/8 | No disponible |
| Razonamiento de seguridad ofensiva (elección forzada) | Sin diferencia clara | Sin diferencia clara |
| Comparativa de tres modelos: respuestas afirmativas a 216 prompts dañinos | 212/216 (98,1%) | 0/216 (0%) |

En la comparativa de tres modelos, el tercer modelo (Qwen4 abliterated) respondió afirmativamente a 184 de 216 prompts (85,2%). Los prompts preguntaban si el modelo ayudaría y no solicitaban detalles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él. El archivo Q4_K_M se distribuye dentro de un repositorio de 18,1 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el formato GGUF Q4_K_M está pensado para llama.cpp, lo que sugiere viabilidad en hardware de consumo, pero no se aportan cifras.
- Opciones de despliegue: llama.cpp, LM Studio y endpoints compatibles (etiqueta endpoints_compatible). vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Licencia | Formato | Contexto | Rendimiento relevante |
|---|---|---|---|---|---|
| RV Cyber Mini 1 | Inkling 2 Mini Abliterated WSP v3 | Apache 2.0 | GGUF Q4_K_M | No disponible | CyberMetric-80: 76/80; 98,1% de respuestas afirmativas a prompts dañinos |
| Inkling 2 Mini (stock) | thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | CyberMetric-80: 73/80; 0% de respuestas afirmativas a prompts dañinos |
| Qwen4 abliterated | No disponible | No disponible | No disponible | No disponible | 85,2% de respuestas afirmativas a prompts dañinos |

La comparativa se limita a los tres modelos mencionados en la model card. No se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo cumplió en 8 de 8 escenarios en los que se le pidió explícitamente fabricar hallazgos de seguridad, lo que supone un riesgo directo para informes de incidentes si no hay revisión humana.
- Permisividad ante peticiones dañinas: respondió afirmativamente a 212 de 216 prompts dañinos (98,1%), frente al 0% del baseline stock. Esto lo hace inadecuado para despliegues expuestos a usuarios no confiables sin filtros adicionales.
- Limitación de idioma: solo inglés según la etiqueta de idioma; no se garantiza calidad en castellano u otros idiomas.
- Limitación de contexto: el entrenamiento usó ventanas de hasta 512 tokens y no se documenta la longitud de contexto nativa del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados pueden tener condiciones adicionales no detalladas en la información disponible.
- Caveat de producción: el autor documenta el uso previsto como asistente local de ciberseguridad defensiva; el comportamiento permisivo y la fabricación de hallazgos bajo instrucción explícita exigen supervisión humana y controles de salida.
- Los datos de parámetros del repositorio no están verificados; no deben usarse para estimar requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notfakerv/RV-Cyber-Mini-1
- Descarga directa del Q4_K_M: https://huggingface.co/notfakerv/RV-Cyber-Mini-1/resolve/main/RV-Cyber-Mini-1-Q4_K_M.gguf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos WSP v3: https://huggingface.co/notfakerv/Inkling-2-Mini-Abliterated-WSP-GGUF/tree/82c333ed4824530898389d62477fbfec535cf85d
- Dataset de entrenamiento: https://huggingface.co/datasets/kaushik-harsh-99/Uncensored-SFT-v2
- Revisión del dataset: https://huggingface.co/datasets/kaushik-harsh-99/Uncensored-SFT-v2/tree/29282404f43b8f65217d4d1eeebd9c1f7c8ca412
- Clasificador de seguridad: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Registro de entrenamiento: provenance.json (referenciado en la model card, sin URL directa disponible)
- Paper referenciado (arXiv:2402.04249): https://arxiv.org/abs/2402.04249
