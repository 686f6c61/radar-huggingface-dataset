# Nexuss0781/SmolLM2-135M-Instruct-GGUF

## Resumen

Repositorio de conversiones no oficiales a GGUF del modelo SmolLM2-135M-Instruct, publicado por el usuario Nexuss0781. No se trata de un modelo entrenado por el autor del repositorio, sino de una redistribución en formato llama.cpp de los pesos originales de HuggingFaceTB, orientada a inferencia local en CPU. El modelo subyacente es un transformer de 134.515.008 parámetros (aproximadamente 135 millones) con ajuste por instrucciones, pensado para tareas conversacionales y de generación de texto en inglés.

La relevancia de esta conversión radica en su huella mínima: los ficheros GGUF (F16 de 258 MiB y Q6_K de 132 MiB) permiten ejecutar el modelo en prácticamente cualquier equipo, incluidos sistemas sin GPU dedicada, mediante `llama.cpp` o `llama-server` con API compatible con OpenAI. Es una opción adecuada para prototipado rápido, pruebas de pipelines de inferencia local y entornos con restricciones severas de memoria.

El repositorio conserva la licencia Apache-2.0 del modelo upstream y no declara autoría ni propiedad sobre SmolLM2. La información técnica disponible se limita a los metadatos del Hub y a la model card del conversor; los detalles de entrenamiento, contexto nativo y benchmarks no están documentados en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base SmolLM2; detalles concretos no disponibles en la información proporcionada) |
| Parametros totales | 134.515.008 (aproximadamente 135M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `--ctx-size 2048` |
| Tipos de cuantizacion | F16 y Q6_K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente, SmolLM2-135M-Instruct, es un transformer de aproximadamente 135 millones de parámetros publicado por HuggingFaceTB con ajuste por instrucciones. La conversión a GGUF se realizó con el conversor oficial de llama.cpp a partir del checkpoint de Hugging Face, generando primero la variante F16 (258 MiB) y cuantizando después a Q6_K (132 MiB) con `llama-quantize`. El repositorio incluye un `conversion-metadata.json` con los metadatos del artefacto y un fichero `CHECKSUMS.sha256` para verificación de integridad.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni de innovaciones técnicas específicas del modelo base. Para esos detalles habría que consultar la model card oficial de HuggingFaceTB/SmolLM2-135M-Instruct.

## Capacidades

- Generación de texto en inglés con ajuste para conversación multi-turno.
- Inferencia local en CPU mediante `llama.cpp` (`llama-cli`) y servidor compatible con OpenAI (`llama-server`).
- Ejecución con memoria mínima gracias a las variantes F16 (258 MiB) y Q6_K (132 MiB).
- Compatible con endpoints de la plataforma (tag `endpoints_compatible`).
- Razonamiento complejo, matemáticas avanzadas, generación de código, tool calling, agentes y capacidades multimodales: no documentados en la información disponible para este tamaño de modelo.

## Casos de uso

- Prototipado de chatbots conversacionales en local: el modelo puede mantener diálogos simples en inglés ejecutándose en CPU, útil para validar la integración con `llama-server` antes de pasar a modelos mayores.
- Pruebas de pipelines de inferencia con API OpenAI-compatible: al exponer `llama-server` en `127.0.0.1:8080`, se puede integrar en aplicaciones que ya hablan el protocolo de OpenAI sin cambiar código de cliente.
- Entornos con restricciones extremas de memoria: con 132 MiB en Q6_K, cabe en dispositivos embebidos, Raspberry Pi o contenedores con límites de RAM muy bajos.
- Educación y experimentación con llama.cpp: sirve para aprender el flujo de conversión, cuantización y despliegue con un modelo cuyo tamaño de descarga (0,4 GB de repo) es manejable.
- Clasificación o generación de texto corto en inglés dentro de aplicaciones offline: completar plantillas, resúmenes breves o respuestas a preguntas sencillas sin conexión a red.
- Generación de datos sintéticos a pequeña escala para pruebas de evaluación: permite iterar rápidamente sobre prompts y respuestas con latencia baja en CPU.
- Sanity check de infraestructura: verificación de que un entorno de despliegue (contenedor, CI, máquina virtual) funciona correctamente con un modelo GGUF antes de desplegar modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en modo CPU (el autor recomienda `--n-gpu-layers 0`); en GPU, aproximadamente 0,3 GB para F16 y 0,15 GB para Q6_K, más overhead de contexto.
- GPU recomendadas: no son necesarias; cualquier GPU con más de 1 GB de VRAM puede alojar el modelo, pero el diseño apunta a ejecución en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, iGPU, etc.) y también en CPU sin aceleración.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF (Ollama, por ejemplo, aunque no está listado explícitamente en la model card).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nexuss0781/SmolLM2-135M-Instruct-GGUF (esta conversión) | 135M | No disponible (ejemplo usa 2048) | Apache-2.0 | GGUF en el Hub |
| HuggingFaceTB/SmolLM2-135M-Instruct (modelo base) | 135M | No disponible en esta ficha | Apache-2.0 | Pesos originales en el Hub |
| Otras conversiones GGUF de SmolLM2-135M-Instruct | 135M | No disponible | Apache-2.0 | No verificado en la información disponible |

El único comparable directo identificable en la información proporcionada es el checkpoint original de HuggingFaceTB, del que esta conversión deriva. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con otras alternativas.

## Limitaciones y advertencias

- Es una conversión no oficial: no procede de HuggingFaceTB ni de Ethiel, y el autor no reclama autoría sobre el modelo base.
- El modelo solo está documentado para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al tratarse de un modelo de 135M parámetros, es esperable una calidad limitada en razonamiento complejo, matemáticas, código y conversaciones largas; no hay benchmarks publicados que cuantifiquen esto.
- Riesgo de alucinación y de respuestas incoherentes en contextos largos o dominios especializados, inherente al tamaño del modelo.
- La longitud de contexto nativa no está documentada; el ejemplo de `llama-server` usa 2048 tokens como configuración, pero no confirma el máximo.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar la atribución al modelo upstream y consultar la model card de HuggingFaceTB para condiciones y limitaciones detalladas.
- El repositorio tiene pocas descargas (289) y ningún like, por lo que no hay evidencia comunitaria de calidad o estabilidad más allá de la verificación de checksums proporcionada.
- Para producción en dominios críticos se recomienda validar exhaustivamente las salidas y considerar modelos de mayor tamaño.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nexuss0781/SmolLM2-135M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
