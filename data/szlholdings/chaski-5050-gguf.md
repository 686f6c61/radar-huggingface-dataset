# SZLHOLDINGS/chaski-5050-GGUF

## Resumen

chaski-5050-GGUF es un artefacto de cuantización en formato GGUF (Q4_K_M, 4 bits) derivado del adaptador de origen SZLHOLDINGS/chaski-5050, publicado por SZLHOLDINGS. No es un modelo entrenado desde cero, sino una conversión del adaptador original producida durante la campaña interna "estate acceleration campaign 1" sobre un clúster de GPUs A6000 el 2 de diciembre de 2026. Su propósito es permitir la ejecución del modelo en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm) sin necesidad de infraestructura de inferencia propietaria.

El repositorio declara 752.393.024 parámetros en los metadatos del Hub y un tamaño total de 0,5 GB, lo que sitúa al modelo en la categoría de modelos pequeños (sub-1000M) orientados a generación de texto conversacional. La cuantización Q4_K_M reduce el peso aproximadamente 4 veces respecto a fp16 a cambio de una pérdida menor de precisión. El autor advierte explícitamente de que no se ha publicado ninguna evaluación por cuantización y recomienda usar el adaptador de origen en casos sensibles a la precisión.

La relevancia de esta ficha radica en que el artefacto es un ejemplo de publicación con trazabilidad de procedencia (recibos, auditorías de cobertura y enlaces a registros internos del "estate"), pero con documentación técnica mínima: no se detallan arquitectura, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, pero no se declara como contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium); el repositorio solo contiene este artefacto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `chaski-5050-GGUF-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base ni del adaptador de origen. No se especifica si se trata de un transformer denso, un MoE, un modelo híbrido o una arquitectura SSM, ni se detallan capas, dimensión de ocultación, número de cabezas de atención ni función de activación. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT.

El único dato técnico verificable sobre el proceso es el de la cuantización: Q4_K_M, un esquema K-quant de 4 bits con mezcla de bloques de precisión (algunos tensores en 4 bits y otros en 6 bits) que busca un equilibrio entre tamaño y calidad. El autor indica que esta cuantización reduce el tamaño aproximadamente 4 veces respecto a fp16 y que introduce una pérdida de precisión menor. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) ni se publican recibos de evaluación del artefacto cuantizado.

## Capacidades

- Generación de texto conversacional: la etiqueta `pipeline_tag` es `text-generation` y el modelo se describe como "conversational" en los tags del Hub.
- Ejecución mediante API compatible con OpenAI: el ejemplo de la model card levanta `llama-server` en el puerto 8080 y expone `/v1`, lo que permite integrarlo con clientes que hablen el protocolo OpenAI.
- Compatibilidad con runtimes GGUF: llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el campo de idiomas del Hub está vacío y la model card no menciona idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en estación de trabajo: el artefacto de 0,5 GB puede cargarse en llama.cpp con `llama-server` y servir respuestas en el puerto local 8080, lo que permite integrarlo en aplicaciones de escritorio o scripts personales sin depender de APIs externas.
- Prototipado rápido de aplicaciones con API OpenAI-compatible: al exponer `/v1`, cualquier cliente que use el esquema de OpenAI (SDKs de Python, Node, etc.) puede apuntar a `http://127.0.0.1:8080/v1` para validar flujos de chat antes de migrar a un modelo mayor.
- Experimentación en entornos con recursos limitados: con 752 millones de parámetros y cuantización de 4 bits, el modelo cabe en GPUs de consumo y en CPU con RAM moderada, lo que lo hace adecuado para pruebas de concepto en portátiles o máquinas sin GPU dedicada.
- Evaluación de pipelines de cuantización: el repositorio sirve como caso de estudio para comparar el comportamiento de un adaptador en fp16 frente a su versión Q4_K_M, siempre que el equipo realice sus propias mediciones, tal como recomienda el autor.
- Generación de texto en aplicaciones de nicho con requisitos de licencia permisiva: la licencia apache-2.0 permite uso comercial y modificación sin obligaciones de copyleft, lo que facilita su incorporación en productos propietarios.
- Integración en flujos de CI/CD para pruebas de regresión de prompts: al ser un artefacto pequeño y determinista en formato GGUF, puede ejecutarse en runners con CPU para validar que los cambios en prompts o plantillas no rompen el formato de salida esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe un recibo de evaluación por cuantización y recomienda medir el artefacto frente al adaptador de origen antes de hacer afirmaciones sobre calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 0,5 GB en disco; en memoria, el modelo requiere del orden de 0,6-1,0 GB de VRAM o RAM dependiendo del runtime y del contexto configurado (el ejemplo usa `-c 8192`).
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU con al menos 2 GB de VRAM puede alojarlo; el autor menciona que la cuantización se produjo en un clúster de A6000, pero esa es la infraestructura de conversión, no un requisito de inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Ollama, text-generation-webui, mlc-llm y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de su adaptador de origen, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo orientativo, se comparan características estructurales con alternativas de tamaño similar en formato GGUF:

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| chaski-5050-GGUF | 752 M | no disponible | apache-2.0 | GGUF Q4_K_M | no disponible |
| Qwen2.5-0.5B-Instruct (GGUF) | ~494 M | 32 768 | apache-2.0 | GGUF | sí (MMLU, GSM8K, etc.) |
| Llama-3.2-1B-Instruct (GGUF) | ~1,2 B | 131 072 | Llama 3.2 Community | GGUF | sí |
| SmolLM2-360M-Instruct (GGUF) | ~360 M | 8 192 | apache-2.0 | GGUF | sí |

La comparativa debe interpretarse con cautela: los modelos de referencia tienen documentación pública de arquitectura, datos de entrenamiento y benchmarks, mientras que chaski-5050-GGUF carece de ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No se documenta la composición del dataset de entrenamiento ni análisis de sesgo.
- Riesgo de alucinación: no cuantificado. Al ser un modelo de 752 M de parámetros, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño, pero no hay mediciones publicadas.
- Limitaciones de contexto o idioma: el contexto nativo no está declarado; el ejemplo de la model card usa `-c 8192`, que es una configuración de runtime, no una garantía de ventana efectiva. Los idiomas soportados no están documentados.
- Restricciones de licencia: apache-2.0 permite uso comercial, modificación y redistribución con atribución y sin obligaciones de copyleft. No se identifican restricciones adicionales en la información disponible.
- Pérdida de precisión por cuantización: el autor advierte de que Q4_K_M introduce una pérdida de precisión menor frente a fp16 y recomienda usar el adaptador de origen en casos críticos para la precisión.
- Ausencia de evaluación: no existe recibo de evaluación del artefacto cuantizado; cualquier afirmación de calidad de despliegue debe respaldarse con mediciones propias.
- Documentación incompleta: no se detallan arquitectura, datos de entrenamiento, benchmarks ni requisitos de hardware específicos, lo que dificulta la evaluación técnica rigurosa.
- Procedencia interna: el artefacto proviene de una campaña interna de SZLHOLDINGS con trazabilidad a registros del "estate"; la reproducibilidad externa de esa procedencia no está verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050-GGUF
- Adaptador de origen: https://huggingface.co/SZLHOLDINGS/chaski-5050
- Repositorio GitHub de origen: https://github.com/szl-holdings/szl-forge
- Registro de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
