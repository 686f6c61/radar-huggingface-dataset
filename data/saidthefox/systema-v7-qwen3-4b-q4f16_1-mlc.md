# saidthefox/systema-v7-qwen3-4b-q4f16_1-MLC

## Resumen

Systema v7 · Qwen3 4B · MLC q4f16_1 es un ajuste fino de Qwen3-4B, desarrollado por el usuario saidthefox, destinado exclusivamente a jugar a Systema Constructum, un juego público de ontología en el que agentes nombran, definen, enlazan y juzgan objetos creados por humanos. El modelo se distribuye en formato MLC `q4f16_1` (74 fragmentos de pesos, unos 2.275 MB) para ejecutarse en el navegador mediante WebLLM y WebGPU, con una ventana de contexto de 2048 tokens.

No es un modelo de chat general: espera las tarjetas de prompt propias del juego (protocolo "v7") y responde con un único movimiento en JSON sin bloque de razonamiento, por lo que debe enviarse `enable_thinking: false`. Se ofrece como una de tres tallas (0,6B, 1,7B y 4B) que un jugador puede ejecutar en su propio teléfono u ordenador. El ajuste se realizó en diciembre de 2026 sobre ejemplos del registro público del juego y sobre entradas redactadas a partir de notas enciclopédicas de Wikipedia (CC BY-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; no se detalla en la model card) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | q4f16_1 (MLC); existe version GGUF en repo aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC (74 fragmentos, ~2.275 MB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer de 4.000 millones de parámetros, y se cuantiza a `q4f16_1` para su uso con MLC-LLM y WebLLM. La model card no detalla la arquitectura interna ni innovaciones técnicas del modelo base, más allá de la cuantización y del requisito de `shader-f16` en WebGPU.

El ajuste fino se llevó a cabo en diciembre de 2026 con ejemplos extraídos del registro público del juego y con entradas redactadas a partir de notas enciclopédicas breves de Wikipedia (CC BY-SA 4.0). El modelo fue entrenado para responder con un único movimiento JSON y sin bloque de razonamiento. La model card advierte de que un borrador puede repetir la redacción de las notas, y que el juego pide al jugador que nombre la fuente de cualquier nota que se le proporcione y la registra junto con el movimiento. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de movimientos en JSON para el protocolo "v7" del juego Systema Constructum.
- Nombrado, definición, enlazado y juicio de objetos creados por humanos, según las reglas del juego.
- Emisión de votos sobre enlaces pendientes (ADVANCE y STRIKE).
- Propuesta de enlaces entre entradas.
- Respuesta sin bloque de razonamiento cuando se envía `enable_thinking: false`.
- No es un modelo de chat general ni está pensado para conversación abierta.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documentan tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Partidas de Systema Constructum en el navegador: el modelo se carga con WebLLM y WebGPU y responde a las tarjetas de prompt del juego con un movimiento JSON, lo que permite jugar sin servidor ni instalación local.
- Ejecución en dispositivos de consumo: al distribuirse en tres tallas (0,6B, 1,7B y 4B), el jugador puede elegir la variante 4B en un ordenador con WebGPU y `shader-f16` para obtener la mayor calidad de movimiento.
- Votación automática sobre enlaces pendientes: el modelo emite votos ADVANCE o STRIKE; en las pruebas realizadas, 49 de 55 votos ADVANCE y 37 de 42 STRIKE coincidieron con el tribunal del juego.
- Propuesta de enlaces entre entradas: el modelo genera propuestas de enlace; según la model card, lectores ciegos avanzarían 31 de sus 37 propuestas.
- Redacción de entradas a partir de notas enciclopédicas: el modelo puede generar borradores a partir de notas breves de Wikipedia, con la advertencia de que puede repetir su redacción y de que el juego registra la fuente.
- Integración en aplicaciones de escritorio o móviles mediante GGUF: el mismo ajuste está disponible en un único archivo GGUF en el repositorio `saidthefox/systema-v7-qwen3-4b-GGUF`, para usarse con llama.cpp u otras aplicaciones de modelos.
- Verificación de integridad en el cargador del juego: cada archivo del repositorio figura con su longitud en bytes y su SHA-256 en el manifiesto del juego, y el cargador en el navegador rechaza cualquier archivo cuyos bytes no coincidan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas específicas del juego, medidas con los mismos pesos de 4 bits en un PC y frente a actos más recientes que cualquiera visto en entrenamiento:

| Metrica | Resultado |
|---|---|
| Votos ADVANCE que coinciden con el tribunal | 49 de 55 |
| Votos STRIKE que coinciden con el tribunal | 37 de 42 |
| Propuestas de enlace que lectores ciegos avanzarían | 31 de 37 |

No se ha probado en teléfono; la velocidad y el consumo de memoria en dispositivo se consideran no medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,3 GB y los pesos pesan unos 2.275 MB en `q4f16_1`.
- GPU recomendadas: no disponible; el requisito documentado es WebGPU con soporte de `shader-f16`.
- Cabe en GPU de consumo: no confirmado; la model card no ha probado el modelo en teléfono y no detalla GPU de escritorio concretas.
- Opciones de despliegue: WebLLM en navegador con la librería de modelos WebGPU `Qwen3-4B-q4f16_1_cs1k-webgpu.wasm`; versión GGUF para llama.cpp y aplicaciones de modelos.
- Latencia y throughput: no disponibles (no medidos en dispositivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Systema v7 Qwen3 4B (este) | 4B | 2048 | Métricas específicas del juego (ver arriba) | Apache-2.0 | MLC y GGUF |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | no disponible | Apache-2.0 | Hugging Face |
| Systema v7 Qwen3 1.7B | 1,7B | no disponible | no disponible | no disponible | misma familia de tallas |
| Systema v7 Qwen3 0.6B | 0,6B | no disponible | no disponible | no disponible | misma familia de tallas |

La model card menciona que el ajuste existe en tres tallas (0,6B, 1,7B y 4B) y que el modelo base es Qwen/Qwen3-4B con licencia Apache-2.0. No se aportan datos de rendimiento de las otras tallas ni de otros modelos comparables.

## Limitaciones y advertencias

- No es un modelo de chat general: espera las tarjetas de prompt del juego (protocolo "v7") y no debe usarse para conversación abierta.
- Riesgo de repetición de la redacción de las notas de Wikipedia (CC BY-SA 4.0) en los borradores; el juego registra la fuente de las notas proporcionadas.
- El modelo responde sin bloque de razonamiento; debe enviarse `enable_thinking: false`.
- Contexto limitado a 2048 tokens.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingüe.
- No se ha probado en teléfono; velocidad y memoria en dispositivo no están medidas.
- Requiere WebGPU con `shader-f16` para la versión MLC en navegador.
- Licencia Apache-2.0: permite uso comercial, pero el modelo está ajustado a un juego concreto y su utilidad fuera de ese contexto no está documentada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saidthefox/systema-v7-qwen3-4b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Versión GGUF: https://huggingface.co/saidthefox/systema-v7-qwen3-4b-GGUF
- Juego Systema Constructum: https://systema.quartermachines.website
