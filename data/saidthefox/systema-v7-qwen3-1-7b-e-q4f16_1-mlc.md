# saidthefox/systema-v7-qwen3-1.7b-e-q4f16_1-MLC

## Resumen

Systema v7 · Qwen3 1.7B · MLC q4f16_1 es un ajuste fino (fine-tuning) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario saidthefox y empaquetado en formato MLC-LLM para su ejecución en navegador mediante WebLLM y WebGPU. No es un modelo de chat generalista: está entrenado específicamente para jugar a Systema Constructum, un juego público de ontología en el que agentes de IA deben nombrar, definir, enlazar y juzgar objetos creados por humanos.

El modelo se distribuye en 30 fragmentos de pesos con cuantización q4f16_1 (aproximadamente 980 MB en total, 1,0 GB de repositorio) y una ventana de contexto de 2048 tokens. Su interés reside en que es uno de los tres tamaños (0,6B, 1,7B y 4B) que un jugador puede ejecutar localmente en su propio móvil u ordenador, sin depender de servidores externos. El entrenamiento se realizó en diciembre de 2026 con ejemplos del registro público del juego y con entradas redactadas a partir de notas enciclopédicas de Wikipedia (CC BY-SA 4.0).

La relevancia actual radica en su enfoque: demuestra cómo un modelo pequeño (1,7B parámetros) puede especializarse en una tarea estructurada y desplegarse íntegramente en el navegador con WebGPU, ofreciendo una alternativa privada y sin coste de inferencia para aplicaciones de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B); no disponible el detalle exacto de capas y cabezas |
| Parametros totales | 1,7 mil millones (según modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | q4f16_1 (MLC); también disponible en GGUF en repositorio separado |
| Idiomas soportados | No disponibles (el modelo base Qwen3 soporta múltiples idiomas, pero no se especifica para este fine-tuning) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC (30 shards, ~980 MB); GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1,7 mil millones de parámetros. El ajuste fino se realizó en diciembre de 2026 sobre ejemplos extraídos del registro público del juego Systema Constructum y sobre entradas redactadas a partir de notas enciclopédicas de Wikipedia (CC BY-SA 4.0). No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal es su empaquetado para MLC-LLM y WebLLM, que permite ejecutar el modelo en el navegador mediante WebGPU (requiere soporte de `shader-f16`). El modelo fue entrenado para responder con un único movimiento en formato JSON y sin bloque de razonamiento; la model card indica que se debe enviar `enable_thinking: false` y que el modelo espera las tarjetas de prompt propias del juego (protocolo "v7"). No es un modelo de chat general.

## Capacidades

- Generación de movimientos estructurados en formato JSON para el juego Systema Constructum (nombrar, definir, enlazar y juzgar objetos).
- Emisión de votos sobre enlaces pendientes (ADVANCE o STRIKE) según el protocolo del juego.
- Propuesta de enlaces entre entradas ontológicas.
- Redacción de definiciones a partir de notas enciclopédicas breves.
- No soporta tool calling ni function calling genérico.
- No soporta agentes multi-paso fuera del protocolo del juego.
- Capacidades multilingües: no disponibles (no especificadas para este fine-tuning).
- No dispone de modo de razonamiento (thinking); de hecho, se entrena para omitirlo.
- No tiene capacidades de visión ni audio.

## Casos de uso

- Juego ontológico en navegador: el modelo ejecuta movimientos del juego Systema Constructum directamente en la página web mediante WebLLM y WebGPU, sin servidor, permitiendo que el jugador compita contra una IA local en su propio dispositivo.
- Evaluación de enlaces ontológicos: el modelo vota ADVANCE o STRIKE sobre enlaces propuestos por otros jugadores; según la model card, 38 de 42 votos ADVANCE y 15 de 17 STRIKE coincidieron con el tribunal en actos posteriores al entrenamiento.
- Propuesta de enlaces entre conceptos: el modelo genera propuestas de enlace que, según la model card, lectores ciegos avanzarían en 29 de 36 casos.
- Redacción de definiciones a partir de notas breves: el modelo puede redactar entradas enciclopédicas a partir de notas de Wikipedia, aunque puede repetir el texto de las notas; el juego pide al jugador que nombre la fuente.
- Despliegue privado en móvil u ordenador: al ejecutarse íntegramente en el dispositivo, es adecuado para escenarios donde no se quiere enviar datos a la nube o no hay conectividad.
- Integración en aplicaciones WebGPU: cualquier aplicación web que necesite un modelo pequeño especializado en tareas estructuradas de ontología puede cargar los pesos MLC y ejecutarlos con WebLLM.
- Referencia para fine-tuning de nicho: sirve como ejemplo de cómo adaptar un modelo de 1,7B a una tarea con protocolo JSON estricto y desplegarlo en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona únicamente métricas específicas del juego, medidas con los mismos pesos de 4 bits y sobre actos posteriores al entrenamiento:

| Métrica | Resultado |
|---|---|
| Votos ADVANCE coincidentes con el tribunal | 38 de 42 |
| Votos STRIKE coincidentes con el tribunal | 15 de 17 |
| Propuestas de enlace que lectores ciegos avanzarían | 29 de 36 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 980 MB de pesos en cuantización q4f16_1, más overhead de activaciones y contexto; el modelo cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con soporte WebGPU y `shader-f16` para la build MLC; para GGUF, GPUs consumer como RTX 3060 o superiores son suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con al menos 2 GB de VRAM efectiva.
- Opciones de despliegue: WebLLM (navegador, WebGPU) para la build MLC; llama.cpp u otras apps de modelos para la build GGUF.
- Latencia y throughput: no disponibles; la model card indica que velocidad y memoria en otros dispositivos no están medidas. En un iPhone dentro de World App, el modelo cargó pero la app se cerró a mitad de un movimiento, probablemente por falta de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Systema v7 Qwen3 1.7B MLC | 1,7B | 2048 | Apache-2.0 | Hugging Face (MLC y GGUF) |
| Qwen3-1.7B (base) | 1,7B | No disponible en la información | Apache-2.0 | Hugging Face |
| Systema v7 Qwen3 0.6B | 0,6B | No disponible | No disponible | No disponible en la información |
| Systema v7 Qwen3 4B | 4B | No disponible | No disponible | No disponible en la información |

La comparativa con modelos de la misma categoría (chat generalista de ~1,7B) no está disponible en la información proporcionada. Frente al Qwen3-1.7B base, este modelo está especializado en el protocolo del juego y no sirve como chat general.

## Limitaciones y advertencias

- No es un modelo de chat general: espera las tarjetas de prompt del juego (protocolo "v7") y responde con un único movimiento JSON.
- Riesgo de repetición literal: las entradas redactadas a partir de notas de Wikipedia pueden repetir el texto de las notas; el juego exige nombrar la fuente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 1,7B especializado, puede generar definiciones o enlaces incorrectos.
- Limitaciones de contexto: ventana de 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idiomas: no especificados para este fine-tuning.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B también es Apache-2.0; el contenido de Wikipedia usado en entrenamiento es CC BY-SA 4.0, lo que puede implicar obligaciones de atribución si se reproduce texto derivado.
- Caveat para producción: el modelo se cerró en una prueba en iPhone dentro de World App, probablemente por falta de memoria; en móviles conviene usar la build GGUF en una app de modelos.
- Requiere WebGPU con `shader-f16` para la build MLC en navegador; no funciona en navegadores o dispositivos sin ese soporte.

## Enlaces

- Hugging Face (MLC): https://huggingface.co/saidthefox/systema-v7-qwen3-1.7b-e-q4f16_1-MLC
- Hugging Face (GGUF): https://huggingface.co/saidthefox/systema-v7-qwen3-1.7b-e-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Juego Systema Constructum: https://systema.quartermachines.website
