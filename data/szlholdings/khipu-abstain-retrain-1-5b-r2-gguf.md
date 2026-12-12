# SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2-GGUF

## Resumen

khipu-abstain-retrain-1.5b-r2-GGUF es la versión cuantizada en GGUF Q4_K_M del adaptador SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2, publicada por SZLHOLDINGS. Se trata de un artefacto de inferencia derivado, no de un modelo entrenado desde cero: la model card indica explícitamente que se produjo durante la "estate acceleration campaign 1" sobre un clúster de GPUs A6000 el 2 de diciembre de 2026, y que el modelo original se distribuye como adaptador (adapter). El nombre "abstain" sugiere un modelo afinado para abstenerse de responder, aunque la model card no documenta esa capacidad de forma explícita.

El modelo tiene 1.543.714.304 parámetros (aproximadamente 1.5B), lo que lo sitúa en la categoría de modelos pequeños aptos para hardware de consumo. El repositorio ocupa 1.0 GB, coherente con una cuantización de 4 bits sobre un modelo de 1.5B. La model card no proporciona información sobre arquitectura base, longitud de contexto, idiomas soportados ni datos de entrenamiento.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el autor declara explícitamente "facts only; no capability claims" y advierte de que no se ha publicado ninguna evaluación del artefacto cuantizado. Por tanto, cualquier afirmación sobre calidad o rendimiento debe considerarse no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base no documentado; artefacto GGUF derivado de un adaptador) |
| Parametros totales | 1.543.714.304 (aprox. 1.5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo fuente, según el dato de parámetros) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. La model card del artefacto GGUF no describe si el modelo subyacente es un transformer denso, un MoE, un modelo híbrido o cualquier otra variante. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste por preferencias.

El artefacto en sí es el resultado de una cuantización Q4_K_M realizada con llama.cpp sobre el adaptador fuente. Según la model card, esta cuantización reduce el tamaño aproximadamente 4 veces respecto a fp16 a cambio de "un pequeño margen de precisión". No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` indican uso previsto para diálogo, aunque no se detallan capacidades concretas.
- El nombre "abstain" sugiere un comportamiento orientado a abstenerse o declinar respuestas ante incertidumbre, pero la model card no lo confirma ni lo describe.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

Debido a la ausencia de evaluaciones publicadas y de documentación sobre capacidades, los casos de uso deben plantearse como hipótesis a validar, no como usos recomendados.

- Prototipado local de chat: al ser un GGUF de 1.5B en Q4_K_M, puede ejecutarse en portátiles y estaciones de trabajo modestas mediante llama.cpp u Ollama para experimentar con interfaces conversacionales antes de invertir en modelos mayores.
- Despliegue en entornos con recursos limitados: su tamaño de 1.0 GB permite servirlo en contenedores pequeños o dispositivos edge donde un modelo de 7B o superior no cabría.
- Filtrado o clasificación de consultas: si el comportamiento "abstain" se confirma empíricamente, podría emplearse como primera capa para decidir si una consulta debe derivarse a un modelo mayor o a un humano.
- Pruebas de integración con APIs compatibles con OpenAI: el ejemplo de `llama-server` expone un endpoint `/v1`, útil para validar pipelines que luego se apunten a modelos mayores.
- Evaluación comparativa interna: sirve como línea base pequeña contra la que medir modelos más grandes en tareas concretas del equipo.
- Experimentación educativa: útil para estudiar el efecto de la cuantización Q4_K_M frente al adaptador fuente en un modelo de 1.5B.

En todos los casos, el autor exige explícitamente comparar el artefacto cuantizado contra el adaptador fuente en las métricas propias antes de cualquier afirmación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica literalmente que "no per-quant eval receipt has been published for this artifact" y que la doctrina del estate prohíbe "manufacturing green" (fabricar resultados favorables).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.0-1.5 GB en Q4_K_M (el repositorio ocupa 1.0 GB); con overhead de contexto y KV cache, un valor práctico ronda 2-3 GB para 8K de contexto.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso iGPU recientes son suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna y en muchas integradas.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, text-generation-webui, mlc-llm, y cualquier runtime compatible con GGUF y API OpenAI.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 1.5B en 4 bits, se espera un throughput alto en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parámetros y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| khipu-abstain-retrain-1.5b-r2-GGUF | 1.5B | no disponible | other | GGUF Q4_K_M | Sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct (GGUF) | 1.5B | 32K | Apache 2.0 | GGUF | Benchmarks públicos, amplia adopción |
| Llama 3.2 1B Instruct (GGUF) | 1.2B | 128K | Llama 3.2 Community | GGUF | Benchmarks públicos, ecosistema maduro |
| SmolLM2-1.7B-Instruct (GGUF) | 1.7B | 8K | Apache 2.0 | GGUF | Benchmarks públicos, orientado a edge |

La comparación de rendimiento con estos modelos no es posible con la información disponible.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks del artefacto cuantizado ni del adaptador fuente en la información proporcionada.
- Licencia "other": no se especifican los términos. Es imprescindible revisar la licencia del modelo fuente antes de cualquier uso comercial; la model card no la detalla.
- La cuantización Q4_K_M introduce una pérdida de precisión no cuantificada respecto a fp16. Para casos sensibles a la exactitud, el autor recomienda el adaptador fuente.
- Idiomas soportados no documentados: no puede asumirse un buen rendimiento en castellano ni en ningún otro idioma concreto.
- Longitud de contexto no confirmada: el `-c 8192` del ejemplo es un parámetro de llama.cpp, no una garantía del contexto nativo del modelo.
- Riesgo de alucinación: no evaluado; en modelos pequeños de 1.5B es habitualmente elevado, pero no hay datos para este artefacto.
- Sesgos: no documentados.
- El nombre "abstain" no está respaldado por documentación de comportamiento; no debe asumirse que el modelo se abstenga de forma fiable.
- Procedencia: el artefacto se generó en un clúster interno ("Massed A6000") y la model card contiene referencias a un ecosistema interno ("SZL estate", "wave-logs") sin documentación pública de metodología.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2-GGUF
- Modelo fuente (adaptador): https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2
- Registro de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
