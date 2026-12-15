# SZLHOLDINGS/khipu-r3-GGUF

## Resumen

khipu-r3-GGUF es un artefacto cuantizado en formato GGUF (Q4_K_M) derivado del modelo base SZLHOLDINGS/khipu-r3, publicado por el autor SZLHOLDINGS. Se trata de una cuantización de 4 bits en formato K-quant medio, generada el 2 de diciembre de 2026 en un clúster de GPUs A6000 dentro de la denominada "estate acceleration campaign 1". El artefacto está pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF, como LM Studio, Ollama, text-generation-webui o mlc-llm.

El modelo cuenta con aproximadamente 752 millones de parámetros en los pesos completos según los metadatos del Hub, y el repositorio ocupa unos 0,5 GB, lo que refleja la reducción de tamaño típica de una cuantización de 4 bits frente a los pesos en fp16. La model card indica que la cuantización Q4_K_M sacrifica un pequeño margen de precisión a cambio de una reducción de tamaño de aproximadamente 4x respecto a fp16, y recomienda usar el adaptador fuente si el caso de uso es crítico en precisión.

La relevancia de esta ficha radica en que permite evaluar rápidamente un artefacto cuantizado listo para despliegue local en hardware de consumo, con soporte para servidor compatible con OpenAI a través de llama-server. No obstante, la información pública disponible es escasa: no se detallan arquitectura, datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa -c 8192, pero no se confirma como contexto máximo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base khipu-r3 en la documentación disponible. La model card del artefacto GGUF no describe si se trata de un transformer denso, un modelo MoE, una arquitectura híbrida o un SSM. Tampoco se indican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica concreta es el proceso de cuantización: Q4_K_M, un esquema K-quant de 4 bits con precisión media, aplicado sobre el adaptador fuente SZLHOLDINGS/khipu-r3 en un clúster de GPUs A6000. La model card advierte explícitamente de que no se ha publicado ningún "receipt" de evaluación por cuantización, por lo que no hay datos verificables sobre la degradación de calidad introducida por la cuantización.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (text-generation) y la etiqueta "conversational".
- Compatibilidad con endpoints OpenAI a través de llama-server, lo que permite integrarlo con clientes existentes.
- Ejecución en runtimes GGUF: llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües ni idiomas soportados.

## Casos de uso

- Despliegue local en estación de trabajo: el artefacto Q4_K_M de ~0,5 GB puede cargarse en llama.cpp con `llama-server -m ./khipu-r3-GGUF-Q4_K_M.gguf -c 8192` y exponerse como API compatible con OpenAI en localhost, adecuado para prototipado rápido sin dependencia de la nube.
- Integración con Ollama o LM Studio: al ser un GGUF estándar, puede importarse directamente en estas herramientas para pruebas de conversación interactiva en equipos de desarrollo.
- Servicio de generación de texto en entornos con recursos limitados: con 752 millones de parámetros en 4 bits, el modelo cabe en GPUs de consumo y permite servir texto generado en portátiles o estaciones sin GPU dedicada de gama alta.
- Evaluación comparativa de cuantizaciones: el artefacto sirve como referencia para medir la degradación de calidad frente al adaptador fuente en tareas concretas antes de decidir un despliegue en producción.
- Backend de chat conversacional en aplicaciones internas: la etiqueta "conversational" y la compatibilidad con clientes OpenAI permiten conectarlo a interfaces de chat existentes con cambios mínimos.
- Pruebas de integración en pipelines de CI: el tamaño reducido del repositorio (0,5 GB) facilita incluirlo en entornos de test para validar flujos de inferencia sin aprovisionar GPUs grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe un "receipt" de evaluación por cuantización y recomienda evaluar el artefacto cuantizado frente al adaptador fuente en los propios criterios de calidad antes de hacer afirmaciones de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB en Q4_K_M; con overhead de contexto (por ejemplo, 8192 tokens) el consumo real será algo mayor, pero no se publican cifras exactas.
- GPU recomendadas: no se especifican; el proceso de cuantización se realizó en GPUs A6000, pero el artefacto está pensado para ejecutarse en cualquier runtime GGUF.
- Cabe en GPU de consumo: sí, por el tamaño del artefacto (0,5 GB) es compatible con GPUs de consumo y con ejecución en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, text-generation-webui, mlc-llm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base khipu-r3 no incluye datos de arquitectura, contexto ni rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría (modelos de ~750M parámetros en GGUF). No disponible.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas no se detallan en la model card, por lo que el uso comercial requiere revisar los términos del modelo base SZLHOLDINGS/khipu-r3.
- La cuantización Q4_K_M introduce una pérdida de precisión frente a fp16; la model card recomienda usar el adaptador fuente en casos críticos de precisión.
- No hay evaluación publicada del artefacto cuantizado, por lo que no se puede afirmar su calidad en producción sin evaluarlo en los propios criterios.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- No se documenta la longitud de contexto máxima real; el valor 8192 del ejemplo de quickstart es solo una configuración de servidor, no una especificación confirmada.
- La información sobre arquitectura, entrenamiento y capacidades es muy escasa, lo que limita la evaluación técnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-r3-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/khipu-r3
- Receipts ledger (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Estate receipts home: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
