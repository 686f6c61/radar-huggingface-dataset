# OpenLLM-France/Luciole-1B-Instruct-1.1-FP8

## Resumen

Luciole-1B-Instruct-1.1-FP8 es una versión cuantizada a FP8 del modelo Luciole-1B-Instruct-1.1, desarrollado por LINAGORA dentro del consorcio OpenLLM-France (proyecto France2030 financiado por Bpifrance). Se trata de un modelo de generación de texto de tipo decoder-only orientado a conversación, con 1.319.309.312 parámetros totales, afinado para instrucciones y con soporte nativo de francés e inglés. Su propósito es ofrecer un modelo compacto y de licencia permisiva que pueda desplegarse en infraestructura europea con requisitos de hardware moderados.

La relevancia de esta variante concreta reside en la cuantización FP8: reduce el peso del repositorio a 1,6 GB y permite servir el modelo con vLLM aprovechando las unidades de cómputo FP8 nativas de las GPU NVIDIA Hopper (H100), Ada Lovelace (L40S, RTX 4090) y Blackwell. Esto lo convierte en una opción práctica para entornos de producción con latencia baja y coste de VRAM contenido, manteniendo la licencia Apache 2.0 del modelo base.

El modelo se publica en formato compressed-tensors, el estándar de cuantización del ecosistema vLLM/Neural Magic, lo que simplifica su integración en pipelines de servicio existentes sin necesidad de conversión adicional. La información pública disponible no detalla la longitud de contexto ni la composición exacta del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiquetado como "nemotron" en los tags del repositorio) |
| Parametros totales | 1.319.309.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (formato compressed-tensors, generado con LLM Compressor); el modelo base está disponible en precisión completa |
| Idiomas soportados | Francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un transformer decoder-only de aproximadamente 1.300 millones de parámetros, etiquetado con la familia "nemotron" en los tags del repositorio de Hugging Face. El modelo base Luciole-1B-Instruct-1.1 es un ajuste de instrucciones del modelo Luciole-1B, orientado a conversación y generación de texto en francés e inglés. No se dispone de datos públicos sobre el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o DPO en el ajuste de instrucciones.

La innovación técnica de esta variante es la cuantización FP8 realizada con LLM Compressor y empaquetada en el formato compressed-tensors. Este formato permite servir el modelo directamente en vLLM con kernels de cuantización nativos, reduciendo el uso de VRAM a la mitad respecto a BF16/FP16 y aprovechando el throughput FP8 de las arquitecturas Hopper, Ada Lovelace y Blackwell. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en francés e inglés.
- Seguimiento de instrucciones (modelo ajustado para instrucciones, variante Instruct).
- Generación de código y respuestas a preguntas generales, dentro de las capacidades esperadas de un modelo de 1.300 millones de parámetros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a francés e inglés según los metadatos.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistentes conversacionales en francés para atención al cliente: el modelo puede gestionar diálogos multi-turno con un coste de VRAM reducido gracias a la cuantización FP8, adecuado para despliegues con muchas réplicas concurrentes en GPU Ada Lovelace o Hopper.
- Generación de texto en aplicaciones web con presupuesto de hardware ajustado: con 1,6 GB de pesos en FP8, cabe en GPU de consumo como la RTX 4090, lo que permite prototipado local y despliegue en estaciones de trabajo.
- Clasificación y resumen de documentos en francés: útil para pipelines de procesamiento de textos administrativos o periodísticos donde se requiere un modelo ligero con buen dominio del francés.
- Preprocesado y enriquecimiento de datos en pipelines de IA: el modelo puede generar descripciones, reformular consultas o etiquetar contenido antes de pasarlo a modelos mayores, reduciendo coste computacional.
- Chatbots de soporte interno para organizaciones francófonas: la licencia Apache 2.0 permite uso comercial sin restricciones y despliegue on-premise con vLLM.
- Generación de borradores de código y respuestas técnicas en entornos de desarrollo: adecuado para autocompletado o asistencia ligera donde no se requiere un modelo de gran tamaño.
- Servicio de inferencia de alto throughput con vLLM: la cuantización FP8 y el formato compressed-tensors permiten aprovechar los kernels nativos de vLLM para maximizar tokens por segundo en H100 o L40S.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para los pesos en FP8, más overhead de caché KV y activaciones; se recomienda un mínimo de 4-6 GB de VRAM en la práctica, dependiendo de la longitud de contexto y el tamaño de batch.
- GPU recomendadas: NVIDIA H100 (Hopper), L40S y RTX 4090 (Ada Lovelace), o GPUs Blackwell, ya que la aceleración FP8 requiere soporte nativo de FP8. En GPU sin soporte FP8 nativo (Ampere, Turing) el modelo puede ejecutarse pero sin las ventajas de rendimiento de la cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en otras GPU Ada Lovelace con suficiente VRAM; también en GPU Ampere con VRAM suficiente, aunque sin aceleración FP8.
- Opciones de despliegue: vLLM es el método recomendado por el autor (`vllm serve OpenLLM-France/Luciole-1B-Instruct-1.1-FP8`). El formato compressed-tensors está integrado en el ecosistema vLLM; no se documenta soporte para llama.cpp u Ollama en esta variante FP8.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Luciole-1B-Instruct-1.1-FP8 | 1,32 B | No disponible | Apache 2.0 | safetensors (FP8, compressed-tensors) | Enfoque francés/inglés, servido con vLLM |
| Luciole-1B-Instruct-1.1 (base) | 1,32 B | No disponible | Apache 2.0 | safetensors (precisión completa) | Mismo modelo sin cuantizar; mayor VRAM |
| Alternativas de ~1B multilingües | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos de la misma categoría; los datos de rendimiento de alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; como modelo entrenado principalmente con datos en francés e inglés, puede reflejar sesgos presentes en esos corpus.
- Riesgo de alucinación: inherente a los modelos de 1.300 millones de parámetros; la capacidad de razonamiento y verificación factual es limitada en comparación con modelos de mayor tamaño.
- Limitaciones de contexto e idioma: solo se declaran francés e inglés; el rendimiento en otros idiomas no está garantizado. La longitud de contexto no está documentada, lo que dificulta planificar despliegues con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se imponen restricciones adicionales conocidas.
- Caveats para producción: la aceleración FP8 requiere GPU con soporte nativo (Hopper, Ada Lovelace, Blackwell); en hardware anterior el modelo funcionará pero sin las ventajas de rendimiento. El formato compressed-tensors está orientado a vLLM, por lo que otros runtimes pueden requerir conversión. No se documentan garantías de calidad para tareas críticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1-FP8
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- OpenLLM-France (proyecto): https://openllm-france.fr/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
