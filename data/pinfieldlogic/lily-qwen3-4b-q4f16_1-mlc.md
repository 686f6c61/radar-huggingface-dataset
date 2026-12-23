# pinfieldlogic/lily-qwen3-4b-q4f16_1-MLC

## Resumen

Lily es un ajuste fino (fine-tune) de Qwen3-4B, desarrollado por Pinfield Logic, empaquetado como build de WebLLM 0.2.87 en cuantización q4f16_1 para ejecutarse en navegador mediante WebGPU. El modelo está especializado como companero de investigación "spoiler-free" para lectores de la novela *The Source Protocol* de John Harris Coffman, respondiendo preguntas sobre la Biblia, 1 a 3 Enoc, los Manuscritos del Mar Muerto, Jubileos, el Libro de los Gigantes, los Apócrifos y textos religiosos judíos.

El repositorio contiene exclusivamente los artefactos compilados de MLC-LLM (configuración de chat, cachés de tensores y 74 shards de pesos `params_shard_*.bin`), no los pesos en formato estándar. Esto lo hace relevante para desarrolladores que necesitan desplegar un asistente temático directamente en el cliente, sin backend, aprovechando la aceleración WebGPU del navegador.

El modelo base Qwen3-4B aporta la arquitectura transformer densa de 4.000 millones de parámetros, y la licencia Apache 2.0 del modelo original se mantiene en este derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la librería wasm referenciada usa `cs1k`, lo que sugiere contexto de 1024 tokens en el build WebGPU) |
| Tipos de cuantizacion | q4f16_1 (MLC, pesos de 4 bits con activaciones FP16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (`params_shard_*.bin`, `mlc-chat-config.json`, `ndarray-cache.json`, `tensor-cache.json`); existe build GGUF en repositorio separado |

## Arquitectura y entrenamiento

Lily parte de Qwen3-4B, un transformer denso de 4.000 millones de parámetros. Sobre ese modelo base se ha realizado un ajuste fino orientado a un dominio concreto: responder preguntas sobre textos religiosos judíos y sobre la novela *The Source Protocol* sin revelar spoilers. La model card no documenta el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO.

El artefacto publicado es un build compilado con MLC-LLM para WebLLM 0.2.87, cuantizado en q4f16_1 y empaquetado con una librería wasm específica (`Qwen3-4B-q4f16_1_cs1k-webgpu.wasm`) que se carga en el navegador mediante WebGPU. El autor recomienda un system prompt propio del personaje, pasado como primer mensaje `system`, y unos parámetros de muestreo concretos: temperatura 0,4, top_p 0,9 y penalización de repetición 1,05.

## Capacidades

- Generación de texto y respuesta a preguntas en el dominio de textos bíblicos, apócrifos, 1 a 3 Enoc, Manuscritos del Mar Muerto, Jubileos y Libro de los Gigantes.
- Comportamiento "spoiler-free" sobre la novela *The Source Protocol*, guiado por el system prompt.
- Conversación multi-turno en navegador con WebGPU.
- Ejecución completamente en cliente, sin llamadas a servidor.
- Capacidades heredadas de Qwen3-4B (razonamiento, código, matemáticas, tool calling) no verificadas en este ajuste concreto: no disponible.
- Soporte de etiquetas think de Qwen3: no documentado en la model card de este derivado.

## Casos de uso

- Asistente web de estudio bíblico: integrar el modelo en una página con WebLLM para responder dudas sobre libros apócrifos y textos del Mar Muerto sin enviar consultas a un backend, aprovechando la ejecución local en WebGPU.
- Companero de lectura de *The Source Protocol*: el system prompt del personaje permite ofrecer respuestas contextuales que evitan revelar tramas, útil en una comunidad de lectores.
- Demo educativa de inferencia en navegador: sirve como ejemplo reproducible de despliegue WebLLM 0.2.87 con un modelo de 4.000 millones en cuantización q4f16_1.
- Aplicación de escritorio vía Ollama o LM Studio: usando el build GGUF del repositorio hermano `pinfieldlogic/lily-qwen3-4b`, para usuarios que prefieren ejecución local fuera del navegador.
- Chatbot temático embebido en una web de nicho: el tamaño reducido del paquete (2,3 GB en el repo) y la ausencia de costes de servidor lo hacen viable para sitios con tráfico moderado.
- Prototipado de asistentes con personaje: el ajuste sirve de plantilla para crear derivados con system prompt y parámetros de muestreo fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,3 GB en cuantización q4f16_1; se necesita un navegador con WebGPU y memoria de GPU suficiente para cargar los shards (aproximadamente 2-3 GB).
- GPU recomendadas: no disponible en la model card; cualquier GPU con soporte WebGPU (por ejemplo, GPUs integradas modernas o dedicadas de gama media) debería poder ejecutar el build, aunque el rendimiento no está documentado.
- Cabe en GPU de consumo: sí, en principio, al tratarse de un modelo de 4.000 millones en 4 bits; no se especifican modelos concretos.
- Opciones de despliegue: WebLLM 0.2.87 (navegador, WebGPU); build GGUF para Ollama y LM Studio en el repositorio `pinfieldlogic/lily-qwen3-4b`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lily (Qwen3-4B q4f16_1 MLC) | 4.000 M | no disponible (wasm `cs1k`) | Apache 2.0 | MLC + GGUF | Ajuste temático, ejecución en navegador |
| Qwen/Qwen3-4B | 4.000 M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF, MLC | Modelo base generalista |
| pinfieldlogic/lily-qwen3-4b | 4.000 M | no disponible | Apache 2.0 | GGUF | Mismo ajuste, formato para Ollama/LM Studio |

La comparativa con otros modelos de 4.000 millones (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) no está respaldada por datos en la información proporcionada: no disponible.

## Limitaciones y advertencias

- Es un ajuste fino de dominio muy específico; su calidad fuera del ámbito religioso y de la novela no está documentada.
- No hay benchmarks publicados, por lo que el rendimiento real frente al modelo base es desconocido.
- El contexto efectivo del build WebGPU parece limitado a 1024 tokens según el nombre de la librería wasm (`cs1k`); conviene verificarlo antes de usarlo en conversaciones largas.
- El repositorio contiene artefactos MLC compilados, no pesos estándar; no es directamente utilizable con vLLM, TGI o transformers sin reconvertir.
- Requiere un navegador con WebGPU; la compatibilidad y el rendimiento varían según el dispositivo del usuario.
- Riesgo de alucinación inherente a modelos de 4.000 millones, especialmente en citas textuales de escrituras; conviene verificar las referencias.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B y el ajuste deben cumplir sus términos; no se documentan restricciones adicionales del autor.
- El modelo no tiene descargas ni likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su fiabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pinfieldlogic/lily-qwen3-4b-q4f16_1-MLC
- Build GGUF: https://huggingface.co/pinfieldlogic/lily-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Demo en navegador: https://theproofofus.com/lily
- Librería wasm WebLLM: https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/main/web-llm-models/v0_2_87/base/Qwen3-4B-q4f16_1_cs1k-webgpu.wasm
- Paquete WebLLM: https://esm.run/@mlc-ai/web-llm@0.2.87
