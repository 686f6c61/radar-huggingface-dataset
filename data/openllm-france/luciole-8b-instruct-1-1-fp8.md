# OpenLLM-France/Luciole-8B-Instruct-1.1-FP8

## Resumen

Luciole-8B-Instruct-1.1-FP8 es la versión cuantizada a FP8 del modelo instructivo Luciole-8B-Instruct-1.1, desarrollado por LINAGORA dentro del consorcio OpenLLM-France, un proyecto de investigación financiado por Bpifrance en el marco de France 2030. El modelo está orientado a generación de texto y conversación en francés e inglés, y su propósito es ofrecer una alternativa soberana europea a los modelos generativos de gran escala, con licencia permisiva y pesos abiertos.

La arquitectura declarada en los metadatos es `nemotron_h`, un diseño híbrido (transformer con componentes de estado recurrente) que se distribuye con código personalizado. El modelo cuenta con 8.075.686.912 parámetros totales (aproximadamente 8,08 mil millones) y un repositorio de 9,1 GB en formato safetensors. Esta variante FP8 está pensada para servirse con vLLM y aprovechar la aceleración nativa de FP8 en GPUs NVIDIA Hopper, Ada Lovelace o Blackwell.

La relevancia de esta ficha radica en que se trata de una cuantización oficial en formato compressed-tensors, generada con LLM Compressor, que reduce el peso del modelo manteniendo la fidelidad respecto al modelo base. Es una opción práctica para despliegues en producción con vLLM sobre hardware moderno, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (híbrida, código personalizado) |
| Parametros totales | 8.075.686.912 (~8,08 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato compressed-tensors, generado con LLM Compressor) |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors para FP8) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea la arquitectura `nemotron_h`, un diseño híbrido que combina capas transformer con mecanismos de estado recurrente, y que requiere código personalizado (`custom_code`) para su carga. El modelo base es Luciole-8B-Instruct-1.1, del que esta variante es una cuantización FP8 realizada con LLM Compressor en el formato compressed-tensors, orientada a la inferencia con vLLM.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO en la información proporcionada. Tampoco se detallan innovaciones técnicas específicas más allá de la propia cuantización FP8. Toda esta información figura como no disponible.

## Capacidades

- Generación de texto y conversación multi-turno en francés e inglés.
- Modelo instructivo, ajustado para seguir instrucciones y mantener diálogos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a francés e inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Inferencia acelerada en FP8 sobre GPUs con soporte nativo (Hopper, Ada Lovelace, Blackwell).

## Casos de uso

- Atención al cliente en francés: el modelo puede gestionar conversaciones multi-turno en francés con un tono instructivo, adecuado para asistentes virtuales en mercados francófonos donde se prioriza la soberanía del dato.
- Asistencia a la redacción administrativa: generación y reformulación de textos en francés para entornos públicos o empresariales, aprovechando su orientación al idioma francés.
- Traducción asistida francés-inglés: dado su soporte bilingüe, puede emplearse en pipelines de traducción o posedición dentro de flujos documentales.
- Despliegue en producción con vLLM: al estar cuantizado en FP8 y empaquetado en compressed-tensors, se integra directamente con `vllm serve` para servir el modelo con alto rendimiento en GPUs modernas.
- Chatbot interno para empresas europeas: la licencia Apache 2.0 permite uso comercial sin restricciones, lo que facilita su adopción en entornos corporativos con requisitos de cumplimiento.
- Investigación en IA abierta: sirve como base para experimentos de ajuste fino, evaluación de cuantizaciones o estudios comparativos sobre modelos europeos de 8B parámetros.
- Generación de contenido en francés para medios o educación: puede asistir en la creación de borradores, resúmenes o material didáctico en francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,1 GB en FP8, por lo que se requiere al menos ese espacio en VRAM para los pesos, más overhead de KV cache y activaciones.
- GPU recomendadas: NVIDIA Hopper (H100), Ada Lovelace (L40S, RTX 4090) o Blackwell, ya que la aceleración FP8 requiere soporte nativo de FP8.
- ¿Cabe en GPU consumer? Sí, en GPUs Ada Lovelace como la RTX 4090 (24 GB), dado el tamaño de ~9 GB de pesos FP8.
- Opciones de despliegue: vLLM es el método recomendado por el autor (`vllm serve OpenLLM-France/Luciole-8B-Instruct-1.1-FP8`). Otros motores no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Luciole-8B-Instruct-1.1-FP8 | ~8,08B | no disponible | Apache 2.0 | safetensors (FP8) | Hugging Face |
| Luciole-8B-Instruct-1.1 (base) | ~8,08B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas comparables de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones específicas.
- Limitaciones de contexto o idioma: el soporte se limita a francés e inglés según los metadatos; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de mantener el aviso de copyright y la licencia.
- La aceleración FP8 requiere hardware con soporte nativo (Hopper, Ada Lovelace, Blackwell); en GPUs sin soporte FP8 el rendimiento puede degradarse.
- El modelo requiere código personalizado (`custom_code`) para su carga, lo que puede complicar la integración con herramientas que no soporten dicha arquitectura.
- Es una cuantización: puede presentar ligeras diferencias de calidad respecto al modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1-FP8
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1
- OpenLLM-France: https://openllm-france.fr/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
