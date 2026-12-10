# SZLHOLDINGS/chaski-GGUF

## Resumen

chaski-GGUF es la versión cuantizada en formato GGUF del modelo SZLHOLDINGS/chaski, publicada por el mismo autor (SZLHOLDINGS) el 2 de diciembre de 2026. Se trata de un artefacto de cuantización Q4_K_M (4 bits, K-quant medium) generado en lo que la model card denomina "estate acceleration campaign 1" sobre un clúster de GPUs A6000. El modelo subyacente cuenta con 772.845.888 parámetros totales (aproximadamente 773 millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en hardware de consumo.

El propósito del artefacto es permitir la ejecución directa del modelo en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), reduciendo el tamaño de los pesos aproximadamente 4 veces respecto a fp16. El repositorio ocupa 0,5 GB y declara licencia Apache 2.0. La model card es explícita en su alcance: "facts only; no capability claims", es decir, no se publican afirmaciones de capacidad ni resultados de evaluación del artefacto cuantizado.

La relevancia de esta ficha es limitada desde el punto de vista técnico: la información disponible sobre arquitectura, datos de entrenamiento, idiomas y rendimiento es prácticamente nula. Lo que sí queda documentado es el proceso de cuantización, la procedencia (source adapter SZLHOLDINGS/chaski) y las advertencias del propio autor sobre la ausencia de "per-quant eval receipt".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 772.845.888 (dato real de safetensors del modelo fuente) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`, pero no se declara como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (4 bits K-quant medium); se menciona fp16 como referencia del modelo fuente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo fuente SZLHOLDINGS/chaski: la model card no especifica si se trata de un transformer denso, un modelo MoE, una arquitectura híbrida o un SSM, ni detalla la composición del dataset de entrenamiento, el número de tokens vistos o si se aplicaron técnicas de alineación como RLHF o DPO. El único dato estructural confirmado es el recuento de parámetros (772.845.888), obtenido de los safetensors del modelo fuente.

La innovación técnica documentada se limita al proceso de cuantización: Q4_K_M aplicado sobre el adaptador fuente en un clúster de A6000, con una reducción de tamaño aproximada de 4x respecto a fp16. El autor advierte explícitamente que no se ha publicado ninguna evaluación por cuantización y que, en casos críticos para la precisión, debe usarse el adaptador fuente en lugar de este artefacto.

## Capacidades

- Generación de texto conversacional: la pipeline declarada es text-generation y el tag `conversational` aparece en los metadatos del repositorio.
- Compatibilidad con llama.cpp y runtimes GGUF: LM Studio, Ollama, text-generation-webui y mlc-llm.
- Exposición mediante API compatible con OpenAI a través de `llama-server` en el puerto 8080 (`/v1`).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Etiquetas think: no consta que la model card las mencione.

## Casos de uso

- Despliegue local de un chatbot conversacional ligero: con 773 millones de parámetros y cuantización Q4_K_M, el modelo cabe en equipos de consumo y puede servirse con `llama-server` para prototipos de atención al cliente o asistentes internos de bajo coste.
- Pruebas de integración con clientes OpenAI-compatible: el endpoint `/v1` de llama.cpp permite validar pipelines que luego se migrarán a modelos mayores, sin cambiar el código del cliente.
- Evaluación comparativa de cuantizaciones: sirve como artefacto de referencia para medir la degradación de Q4_K_M frente al adaptador fuente en las "gates" propias del equipo, tal como recomienda el autor.
- Entornos con recursos limitados (edge, portátiles, CI): el tamaño de 0,5 GB del repositorio facilita su distribución y almacenamiento en caché dentro de pipelines automatizados.
- Experimentación académica con modelos pequeños: útil para estudiar el comportamiento de modelos de menos de 1.000 millones de parámetros en tareas de generación de texto, siempre que se validen los resultados contra el modelo fuente.
- Despliegue en LM Studio u Ollama para uso personal o demos: la compatibilidad declarada con estos runtimes permite arrancar el modelo sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe "per-quant eval receipt" para este artefacto y que cualquier afirmación de calidad de despliegue debe validarse contra el adaptador fuente en las puertas de evaluación propias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del artefacto (0,5 GB en Q4_K_M), la huella de pesos ronda los 0,5 GB, a lo que hay que sumar la caché KV según el contexto configurado.
- GPU recomendadas: no disponible en la documentación; el proceso de cuantización se realizó en un clúster de A6000, pero ello no implica requisitos de inferencia.
- GPU de consumo: por el tamaño del modelo, es plausible que quepa en GPUs de consumo con suficiente VRAM, pero el autor no lo confirma.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de la misma categoría (modelos de ~700-800 millones de parámetros).

## Limitaciones y advertencias

- Ausencia de evaluación del artefacto cuantizado: el autor prohíbe explícitamente fabricar resultados favorables ("estate doctrine forbids manufacturing green") y exige validar contra el adaptador fuente antes de cualquier afirmación de calidad.
- Pérdida de precisión por cuantización: Q4_K_M sacrifica un margen de exactitud a cambio de una reducción de tamaño de aproximadamente 4x frente a fp16; para casos críticos debe usarse el modelo fuente.
- Información técnica incompleta: no se documentan arquitectura, idiomas, contexto nativo ni datos de entrenamiento, lo que impide evaluar sesgos y alucinaciones de forma fundamentada.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no puede acotarse.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo fuente mantiene la misma licencia y que no existen restricciones adicionales no reflejadas en la card.
- Madurez del proyecto: la card ha sido ampliada en varias pasadas ("card-sweep lap", "handle-it-all lap") y el repositorio tiene 0 likes y 457 descargas, lo que sugiere un proyecto en fase temprana y con poca validación externa.

## Enlaces

- Hugging Face (artefacto GGUF): https://huggingface.co/SZLHOLDINGS/chaski-GGUF
- Modelo fuente: https://huggingface.co/SZLHOLDINGS/chaski
- Registro de receipts (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Home de receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
