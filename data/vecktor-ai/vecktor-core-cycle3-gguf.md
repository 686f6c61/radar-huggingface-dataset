# VecKtor-AI/VecKtor-Core-Cycle3-GGUF

## Resumen

VecKtor-Core-Cycle3-GGUF es una adaptación en formato GGUF del modelo Gemma 4 26B A4B IT de Google DeepMind, publicada por VecKtor-AI bajo el nombre de proyecto "VecKtor-Core 28+ — Cycle 3 Community Preview". El sufijo "28+" es únicamente el nombre del proyecto y no un recuento de parámetros medido; los metadatos del Hub indican 28.089.242.366 parámetros totales, coherentes con el modelo base. La distribución está pensada para usarse sin el LoRA separado de Cycle 3 y se publica bajo licencia Apache 2.0.

El modelo resuelve el problema de ejecutar un modelo de tipo MoE (26B de parámetros totales con 4B activos, según la nomenclatura del base) en hardware de consumo mediante cuantización GGUF con imatrix. Es relevante ahora porque incluye un conjunto de evidencias medidas en un host de referencia concreto (Radeon RX 9060 XT de 16 GB), con tasas de acierto, latencia y consumo de VRAM documentados, aunque el motor de referencia (VecKtor V8 BALANCED) no se ha publicado públicamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de google/gemma-4-26B-A4B-it); detalles internos no disponibles |
| Parámetros totales | 28.089.242.366 (metadatos del Hub) |
| Parámetros activos | no disponible (la nomenclatura del base indica A4B, es decir, 4B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 32.768 tokens configurados en las pruebas publicadas |
| Tipos de cuantización | GGUF; se menciona uso de imatrix, pero no se detallan los niveles de cuantización disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo verificado: `vecktor-core-28b-v3-cycle3.gguf`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Los únicos datos disponibles son que se trata de una adaptación GGUF de Gemma 4 26B A4B IT de Google DeepMind, con cuantización asistida por imatrix, y que la distribución Community está diseñada para funcionar sin el adaptador LoRA de Cycle 3. No se especifican tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación destacable de esta ficha no es arquitectónica, sino de empaquetado y validación: el autor publica un archivo GGUF concreto y un conjunto de ajustes de inferencia (temperatura 0, top_p 1, semilla 314159, máximo 1.024 tokens generados, contexto de 32.768 tokens y `chat_template_kwargs.enable_thinking=false` para reproducir el comportamiento de API) medidos sobre un motor propietario no liberado. La compatibilidad con otros motores o GPU no se ha establecido.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla nativa de Gemma.
- Razonamiento de tipo "thinking" desactivable mediante el parámetro `enable_thinking` de la plantilla de chat.
- Recuperación de información en contextos largos: en el piloto RC1 se procesaron 27.693 tokens de entrada sin truncamiento y se recuperaron tres marcadores.
- Capacidad de seguir instrucciones y responder en formato estructurado, evaluada con 100 prompts en un A/B controlado.
- Generación de código evaluada de forma estática (no ejecutada) según la model card.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto configurados, lo que permite incluir historial extenso y documentación de soporte en la misma ventana.
- Procesamiento de documentos largos: el piloto RC1 demuestra recuperación de marcadores en entradas de casi 28.000 tokens sin truncamiento, útil para resumen y extracción sobre contratos o informes extensos.
- Asistente local en estación de trabajo: con unos 13 GiB de VRAM dedicada en el host de referencia, puede ejecutarse en una GPU de consumo de 16 GB mediante un runtime GGUF con soporte de plantilla Gemma.
- Generación de código asistida en local: la model card indica evaluación estática de respuestas de código; es adecuado para autocompletado y revisión en entornos sin conexión, aunque no se ha validado la ejecución del código generado.
- Evaluación y benchmarking de motores de inferencia: el conjunto de ajustes publicados (temperatura 0, semilla fija, 1.024 tokens) permite reproducir comparativas entre runtimes GGUF.
- Prototipado de agentes conversacionales con modo thinking desactivable: el interruptor `enable_thinking` permite alternar entre respuestas rápidas y razonamiento extendido según la tarea.
- Despliegue con endpoints compatibles: el tag `endpoints_compatible` indica que el repositorio sigue el formato esperado por los endpoints de inferencia del Hub.

## Benchmarks y rendimiento

Los datos publicados corresponden a un único host de referencia (Windows 11 x64, Radeon RX 9060 XT 16 GB, Intel Core i9-11900K, 64 GB RAM) con el motor VecKtor V8 BALANCED, no liberado públicamente:

| Prueba | Resultado observado |
|---|---|
| A/B controlado, 100 prompts, sin LoRA | 831/1.000; 62 respuestas perfectas; 0 respuestas incompletas; 0 errores técnicos |
| Rendimiento sin LoRA en el A/B | 43,01 tokens/s extremo a extremo; primer token visible ~265 ms; ~13 GiB de VRAM dedicada |
| Piloto RC1 en navegador (separado) | 27.693 tokens de entrada sin truncamiento; 3/3 marcadores recuperados; 110/130 en 13 ítems nuevos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores describen un PC y un corpus concretos, no una especificación mínima de hardware.

## Requisitos de hardware

- VRAM estimada: ~13 GiB dedicados observados en el host de referencia con el archivo GGUF publicado.
- GPU recomendadas: el único hardware validado es una Radeon RX 9060 XT de 16 GB; no se ha establecido compatibilidad con otras GPU.
- GPU de consumo: cabe en GPU de 16 GB según la medición del autor; no hay datos para tarjetas de 8, 12 o 24 GB.
- CPU y RAM del host de referencia: Intel Core i9-11900K y 64 GB de RAM.
- Opciones de despliegue: runtime GGUF con soporte de la plantilla nativa de Gemma; el motor probado (V8 Vulkan BALANCED) no es público. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,01 tokens/s extremo a extremo y ~265 ms hasta el primer token visible en el host de referencia.
- Tamaño del repositorio: 18,7 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VecKtor-Core-Cycle3-GGUF | 28.089.242.366 totales (metadatos Hub) | 32.768 configurados en pruebas | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it | Modelo base; parámetros activos A4B según nomenclatura | no disponible | no disponible en la información proporcionada | Modelo base en Hugging Face |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo puede malinterpretar instrucciones y producir afirmaciones sin respaldo, según advierte la propia model card.
- Las respuestas de código se evaluaron de forma estática, no ejecutada; no hay garantía de corrección funcional.
- Las mediciones provienen de un único PC y un corpus de prueba concreto; no constituyen una especificación mínima de hardware ni garantizan el rendimiento en otros equipos.
- No existe validación en Windows limpio ni con red desconectada.
- La compatibilidad con otros motores GGUF o GPU distintas a la del host de referencia no se ha establecido.
- El motor de referencia (VecKtor V8 BALANCED) no es público, lo que limita la reproducibilidad de las cifras publicadas.
- Los idiomas soportados no están documentados.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4 de Google DeepMind; conviene revisar los términos del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por la comunidad.
- El nombre "28+" no corresponde a un recuento de parámetros medido y puede inducir a confusión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VecKtor-AI/VecKtor-Core-Cycle3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Model card del autor: https://huggingface.co/VecKtor-AI/VecKtor-Core-Cycle3-GGUF/blob/main/MODEL_CARD.md
- Créditos: https://huggingface.co/VecKtor-AI/VecKtor-Core-Cycle3-GGUF/blob/main/CREDITS.md
- Modificaciones: https://huggingface.co/VecKtor-AI/VecKtor-Core-Cycle3-GGUF/blob/main/MODIFICATIONS.md
- Avisos legales: https://huggingface.co/VecKtor-AI/VecKtor-Core-Cycle3-GGUF/blob/main/NOTICE
