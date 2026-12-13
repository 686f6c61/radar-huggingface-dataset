# SZLHOLDINGS/willay-r1-GGUF

## Resumen
willay-r1-GGUF es la versión cuantizada en formato GGUF (Q4_K_M) del modelo SZLHOLDINGS/willay-r1, publicada por el mismo autor (SZLHOLDINGS) como parte de su "estate acceleration campaign 1", ejecutada sobre un clúster de GPUs A6000. El artefacto está pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), sin necesidad de infraestructura de GPU dedicada. El modelo base cuenta con 494.032.768 parámetros (aproximadamente 494 millones), lo que lo sitúa en la categoría de modelos pequeños.

El modelo resuelve el problema de desplegar un modelo de generación de texto conversacional en entornos con recursos limitados, ofreciendo una reducción de tamaño de aproximadamente 4x respecto a fp16 a cambio de una pequeña pérdida de precisión. La cuantización Q4_K_M es el punto estándar de equilibrio calidad/tamaño dentro de la familia de cuantizaciones K-quant de 4 bits.

Es relevante ahora porque permite ejecutar inferencia local en hardware de consumo y porque el autor mantiene una doctrina de "verdad medida" (measured truth doctrine), publicando los límites honestos del artefacto: no se ha publicado ninguna evaluación específica de esta cuantización, por lo que se recomienda validar contra el adaptador original antes de cualquier afirmación de calidad en producción. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 494 M de parámetros; arquitectura no especificada en la información) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `-c 8192`, pero no se confirma como contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium); disponible en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura interna del modelo base (transformer, MoE, SSM u otra), ni sobre el volumen de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF/DPO. La model card del artefacto GGUF no incluye detalles arquitectónicos ni de entrenamiento; se limita a documentar la procedencia de la cuantización (campaña de aceleración sobre clúster A6000, fecha 2026-12-02) y a preservar el banner original del modelo base.

La innovación técnica destacable de este artefacto es la propia cuantización Q4_K_M, que reduce el tamaño del modelo aproximadamente 4x respecto a fp16 manteniendo un equilibrio razonable de calidad. No se documentan otras innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecución en llama.cpp y runtimes compatibles con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que permite servir el modelo mediante una API estilo OpenAI.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (thinking mode, visión, audio): no documentadas.

## Casos de uso
- Prototipado local de chatbots: al ser un modelo de ~494 M de parámetros cuantizado a Q4_K_M, puede ejecutarse en un portátil o estación de trabajo sin GPU dedicada, lo que permite iterar sobre prompts y flujos conversacionales antes de escalar a un modelo mayor.
- Servicio de inferencia ligero con API OpenAI: el quickstart con `llama-server` expone un endpoint `/v1` compatible con clientes OpenAI, adecuado para integrar el modelo en aplicaciones existentes sin cambiar el código de cliente.
- Pruebas de integración en pipelines de CI/CD: el tamaño reducido del artefacto (0,4 GB de repositorio) facilita incluirlo en imágenes de contenedor o entornos de test para validar flujos de generación de texto de extremo a extremo.
- Generación de texto en dispositivos con recursos limitados: la cuantización Q4_K_M permite desplegar el modelo en Raspberry Pi, mini-PC o entornos edge donde un modelo fp16 no cabría.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la degradación de calidad de Q4_K_M frente al adaptador original en tareas concretas, tal como recomienda la propia model card.
- Demostraciones y entornos educativos: su pequeño tamaño y su licencia Apache 2.0 permiten usarlo en talleres, cursos y demos sin restricciones de uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe un "per-quant eval receipt" para este artefacto y recomienda evaluar la cuantización contra el adaptador original antes de hacer afirmaciones de calidad de despliegue.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repositorio (0,4 GB) y los 494 M de parámetros en Q4_K_M, el artefacto ocupa del orden de unos cientos de MB, por lo que cabría en GPUs de consumo con 4 GB o menos, aunque no se confirma en la información.
- GPU recomendadas: no especificadas; la campaña de cuantización se ejecutó en un clúster de A6000, pero eso corresponde al proceso de cuantización, no a la inferencia.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del artefacto, pero no se dispone de confirmación oficial.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm, y cualquier runtime compatible con GGUF y con endpoints OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de información suficiente sobre modelos comparables de la misma categoría (modelos conversacionales de ~500 M de parámetros) en la información proporcionada. Se indica "no disponible".

## Limitaciones y advertencias
- No se ha publicado ninguna evaluación específica de esta cuantización; la model card advierte que hay que evaluar el artefacto contra el adaptador original antes de afirmar calidad de despliegue.
- Q4_K_M sacrifica un pequeño margen de precisión a cambio de una reducción de tamaño de aproximadamente 4x respecto a fp16; para casos críticos de precisión, la propia card recomienda usar el adaptador original.
- Idiomas soportados no documentados; riesgo de comportamiento deficiente en castellano u otros idiomas no confirmados.
- Longitud de contexto nativa no confirmada; el valor `-c 8192` del quickstart es un parámetro de servidor, no una especificación del modelo.
- Riesgo de alucinación y sesgos: no documentados, pero inherentes a modelos de generación de texto de este tamaño.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y procedencia.
- El modelo base tiene solo ~494 M de parámetros, por lo que su capacidad de razonamiento complejo, código y matemáticas es limitada en comparación con modelos de mayor escala.

## Enlaces
- Hugging Face (artefacto GGUF): https://huggingface.co/SZLHOLDINGS/willay-r1-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/willay-r1
- Receipts ledger (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Estate receipts home: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
