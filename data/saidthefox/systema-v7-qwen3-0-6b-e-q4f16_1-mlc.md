# saidthefox/systema-v7-qwen3-0.6b-e-q4f16_1-MLC

## Resumen

Systema v7 · Qwen3 0.6B · MLC q4f16_1 es un ajuste fino del modelo base Qwen/Qwen3-0.6B de Alibaba, publicado por el usuario saidthefox. No es un modelo de chat general: está entrenado específicamente para jugar a Systema Constructum, un juego público de ontología en el que agentes deben nombrar, definir, enlazar y juzgar objetos fabricados por humanos. El modelo se distribuye empaquetado para MLC-LLM y WebLLM, lo que permite ejecutarlo directamente en el navegador mediante WebGPU.

El paquete usa la cuantización q4f16_1 de MLC, ocupa aproximadamente 347 MB repartidos en 9 shards y declara una ventana de contexto de 2048 tokens. Forma parte de una familia de tres tamaños (0.6B, 1.7B y 4B) entre los que el jugador puede elegir para ejecutar en su propio teléfono u ordenador.

Su relevancia radica en el despliegue en el dispositivo: un modelo pequeño, cuantizado y con un formato de pesos verificado por hash, pensado para inferencia local en navegador sin backend. No obstante, sus capacidades están acotadas al protocolo del juego y no debe evaluarse como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-0.6B; detalles no disponibles) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | q4f16_1 (MLC, 4 bits con acumulacion fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC (9 shards, ~347 MB), runtime WebLLM/WebGPU |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-0.6B original y se ha ajustado de forma supervisada sobre ejemplos extraídos del registro público del juego Systema Constructum, además de entradas redactadas a partir de notas enciclopédicas breves de Wikipedia (CC BY-SA 4.0). El entrenamiento se realizó en diciembre de 2026. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura sino en el empaquetado: la build MLC q4f16_1 está preparada para ejecutarse con la librería WebGPU estándar `Qwen3-0.6B-q4f16_1_cs1k-webgpu.wasm`, que requiere la extensión `shader-f16`. El modelo fue entrenado para responder con un único movimiento en formato JSON y sin bloque de razonamiento, por lo que debe invocarse con `enable_thinking: false` y con las tarjetas de prompt propias del juego (protocolo "v7"). Cada fichero del repositorio está listado con su longitud en bytes y SHA-256 en el manifiesto del juego, y el cargador en navegador rechaza cualquier fichero cuyos bytes no coincidan.

## Capacidades

- Generación de movimientos de juego en formato JSON (nombrar, definir, enlazar y juzgar objetos), sin bloque de razonamiento.
- Seguimiento del protocolo de prompt "v7" específico de Systema Constructum.
- Emisión de votos de avance (ADVANCE) y evaluación de enlaces pendientes; según la model card, no emite votos STRIKE.
- Atribución de fuentes: el modelo puede nombrar la fuente de las notas enciclopédicas que recibe, y el juego lo registra junto al movimiento.
- Ejecución local en navegador mediante WebLLM y WebGPU.
- No es un modelo de chat general: no se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni visión.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Juego de ontología en navegador: el modelo actúa como agente jugador dentro de Systema Constructum, generando movimientos JSON que el motor del juego valida. Es su caso de uso nativo y el único para el que fue entrenado.
- Despliegue en dispositivo sin backend: al ejecutarse con WebLLM sobre WebGPU, permite jugar en un teléfono u ordenador sin enviar datos a un servidor, lo que encaja con requisitos de privacidad y coste cero de infraestructura.
- Selección de tamaño según hardware: forma parte de una familia de 0.6B, 1.7B y 4B, de modo que el jugador puede elegir la variante que mejor se ajuste a la memoria y potencia de su dispositivo.
- Evaluación de propuestas de enlaces: el modelo muestra votos ADVANCE sobre enlaces pendientes; según la model card, 36 de 42 coincidieron con el criterio del tribunal del juego, lo que lo hace útil como evaluador automático dentro del propio juego.
- Verificación de integridad de artefactos: el manifiesto con SHA-256 por fichero y el rechazo del cargador ante bytes alterados sirven como ejemplo práctico de distribución verificable de pesos en aplicaciones web.
- Investigación sobre modelos pequeños en el borde: útil para estudiar el comportamiento de un modelo de 0.6B cuantizado a 4 bits en tareas estructuradas y restringidas, con métricas acotadas al dominio del juego.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos publicados son específicos del juego y se midieron sobre los mismos pesos de 4 bits de estos ficheros, en un PC, frente a actos posteriores a los vistos en entrenamiento:

| Metrica | Resultado |
|---|---|
| Votos ADVANCE coincidentes con el tribunal | 36 de 42 |
| Votos STRIKE emitidos | 0 |
| Propuestas de enlace que lectores ciegos aprobarian | 16 de 21 |
| Ejecucion en telefono | no medida |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete de pesos ocupa unos 347 MB; la memoria total en ejecución (pesos, KV cache para 2048 tokens y buffers WebGPU) no está medida en la información disponible.
- GPU recomendadas: cualquier GPU con soporte WebGPU y la extensión `shader-f16`; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: el tamaño de pesos lo permite, pero la model card indica que no se ha ejecutado todavía en un teléfono y que velocidad y memoria en dispositivo deben considerarse no medidas.
- Opciones de despliegue: WebLLM en navegador con la librería `Qwen3-0.6B-q4f16_1_cs1k-webgpu.wasm`; el formato es MLC, por lo que no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Systema v7 Qwen3 0.6B (este) | 0,6B | 2048 | MLC q4f16_1 | Apache-2.0 | Juego de ontologia en navegador |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | safetensors y otros | Apache-2.0 | Modelo de proposito general |
| Variantes Systema v7 1.7B y 4B | 1,7B y 4B | no disponible | MLC | Apache-2.0 | Mismo juego, mayor tamano |

La comparación con alternativas de propósito general de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un chat general: espera las tarjetas de prompt del juego (protocolo "v7") y puede comportarse de forma incorrecta fuera de ese contexto.
- Debe invocarse con `enable_thinking: false`; está entrenado para responder sin bloque de razonamiento.
- Riesgo de repetición literal: un borrador puede reproducir el texto de las notas enciclopédicas de Wikipedia, por lo que el juego exige al jugador nombrar la fuente.
- Sesgos conocidos: no documentados en la información disponible.
- Rendimiento en dispositivo no medido: la model card advierte que no se ha ejecutado en un teléfono y que velocidad y memoria deben tratarse como desconocidas.
- Dependencia de WebGPU y `shader-f16`: sin esa extensión el runtime no funciona.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos derivados de Wikipedia (CC BY-SA 4.0) imponen obligaciones de atribución que conviene revisar.
- Contexto limitado a 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saidthefox/systema-v7-qwen3-0.6b-e-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Juego Systema Constructum: https://systema.quartermachines.website
