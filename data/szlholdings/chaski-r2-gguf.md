# SZLHOLDINGS/chaski-r2-GGUF

## Resumen

chaski-r2-GGUF es la versión cuantizada en formato GGUF del modelo SZLHOLDINGS/chaski-r2, publicada por el mismo autor (SZLHOLDINGS) como parte de su "estate acceleration campaign 1", ejecutada sobre un clúster de GPUs A6000 el 2 de diciembre de 2026. Se trata de un artefacto de cuantización Q4_K_M (4 bits, K-quant medium), el punto estándar de equilibrio entre calidad y tamaño, que reduce el peso del modelo aproximadamente 4 veces respecto a fp16. El modelo base cuenta con 752.393.024 parámetros (unos 752 millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en hardware de consumo.

El propósito de este artefacto es ofrecer una versión ejecutable directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), con una API compatible con OpenAI a través de `llama-server`. El repositorio ocupa 0,5 GB, coherente con la cuantización de 4 bits de un modelo de 752 millones de parámetros.

La relevancia de esta ficha es limitada por la escasez de información técnica publicada: la model card no documenta arquitectura, datos de entrenamiento, idiomas ni resultados de benchmarks, y el propio autor advierte explícitamente de que no se ha publicado ningún "eval receipt" para esta cuantización. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 752.393.024 (aprox. 752 M) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`, pero no se confirma como contexto nativo) |
| Tipos de cuantización | Q4_K_M (4 bits, K-quant medium); el repo contiene el artefacto GGUF cuantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto cuantizado); el modelo fuente se distribuye aparte |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. La model card del artefacto GGUF no describe si chaski-r2 emplea un transformer denso, una arquitectura MoE, SSM o híbrida, ni detalla el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. El dato objetivo disponible es el recuento de parámetros del modelo fuente (752.393.024), registrado en los safetensors.

La única información técnica verificable se refiere al proceso de cuantización: Q4_K_M aplicado sobre el adaptador fuente SZLHOLDINGS/chaski-r2, producido en el clúster "Massed A6000" durante la campaña de aceleración del estate. El autor indica que Q4_K_M sacrifica un margen pequeño de precisión a cambio de una reducción de tamaño de aproximadamente 4 veces frente a fp16, y recomienda usar el adaptador fuente si el caso de uso es crítico en precisión. No se documentan innovaciones arquitectónicas ni técnicas de decodificación específicas.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` indican uso previsto para diálogo.
- Servido mediante API compatible con OpenAI: `llama-server` expone un endpoint `/v1` que acepta clientes compatibles con la API de OpenAI.
- Ejecución en runtimes GGUF: llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible (no documentado).

## Casos de uso

- Prototipado local de asistentes conversacionales: con 752 M de parámetros y un artefacto de 0,5 GB, el modelo puede levantarse en un portátil con llama.cpp u Ollama para validar flujos de diálogo antes de migrar a un modelo mayor; el endpoint compatible con OpenAI simplifica la integración con SDKs existentes.
- Inferencia en dispositivos con recursos limitados: la cuantización Q4_K_M permite ejecutar el modelo en CPU o en GPUs de gama baja, útil para demos en entornos sin acelerador dedicado.
- Backend de pruebas en pipelines de CI: al ser un artefacto pequeño y de arranque rápido, sirve como servidor de texto simulado en tests de integración que consumen una API compatible con OpenAI, sin coste de GPU de datacenter.
- Generación de texto de baja latencia en edge: para tareas de autocompletado o respuestas cortas donde el coste por token importa más que la calidad máxima, el tamaño reducido del modelo favorece el throughput.
- Evaluación comparativa de cuantizaciones: útil como caso de estudio para medir la degradación de Q4_K_M frente al adaptador fuente en las puertas de calidad propias, tal como recomienda el autor.
- Experimentación educativa: modelo de escala manejable para estudiar el efecto de la cuantización de 4 bits en la calidad de generación sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe un "eval receipt" por cuantización para este artefacto y que cualquier afirmación de calidad debe validarse contra el adaptador fuente en las propias puertas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto GGUF ocupa aproximadamente 0,5 GB en disco; en memoria, Q4_K_M para 752 M de parámetros requiere del orden de 0,5-0,7 GB para los pesos, más la memoria del contexto (KV cache), que crece con la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede alojar el modelo; no se requiere A100 ni H100. El propio autor menciona que la cuantización se produjo en A6000, pero eso se refiere al proceso de cuantización, no al despliegue.
- ¿Cabe en GPU de consumo? Sí, con holgura: cabe en GPUs de gama de entrada y en iGPU con memoria unificada suficiente; también es viable en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm. El ejemplo de la model card usa `llama-server -m ./chaski-r2-GGUF-Q4_K_M.gguf -c 8192 --host 127.0.0.1 --port 8080`.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de arquitectura del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. A continuación se indica únicamente lo que puede afirmarse con la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| chaski-r2-GGUF (Q4_K_M) | 752 M | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas de ~700 M-1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables concretos con datos verificables; la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Sin evaluación publicada: no existe un "eval receipt" para esta cuantización; el autor prohíbe explícitamente fabricar resultados verdes y recomienda evaluar contra el adaptador fuente antes de cualquier afirmación de calidad en despliegue.
- Degradación por cuantización: Q4_K_M introduce una pérdida de precisión frente a fp16; para casos críticos en exactitud, el autor recomienda usar el adaptador fuente SZLHOLDINGS/chaski-r2.
- Sesgos conocidos: no disponible (no documentados).
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluación de fidelidad, debe asumirse el riesgo habitual de un modelo generativo sin datos que lo acoten.
- Limitaciones de contexto e idioma: no se declara longitud de contexto nativa ni idiomas soportados; el `-c 8192` del ejemplo es una configuración de arranque, no una garantía de contexto entrenado.
- Licencia: Apache 2.0, permite uso comercial y modificación con atribución; no se identifican restricciones adicionales en la información disponible.
- Gobernanza del artefacto: la model card menciona que la auditoría de cobertura del 6 de diciembre de 2026 marcó la tarjeta como "stub GGUF sin enlace de receipts", corregido el 9 de diciembre; conviene contrastar la procedencia en el ledger de receipts del estate antes de confiar en el artefacto para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r2-GGUF
- Modelo fuente (adaptador original): https://huggingface.co/SZLHOLDINGS/chaski-r2
- Ledger de receipts (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
- Auditoría de cobertura de receipts (2026-12-06): mesh/2026-12-06/ouroboros/dec6-receipts-coverage-20261206/RECEIPTS_COVERAGE.md (referencia interna citada en la model card, sin URL pública)
