# saidthefox/systema-v7-qwen3-0.6b-e-q4f16_1-MLC

## Resumen

Systema v7 · Qwen3 0.6B · MLC q4f16_1 es un ajuste fino del modelo Qwen/Qwen3-0.6B (Apache-2.0) realizado por el usuario saidthefox para jugar a Systema Constructum, un juego público de ontología en el que agentes nombran, definen, enlazan y juzgan objetos creados por humanos. El modelo se distribuye en formato MLC `q4f16_1` (9 shards de pesos, unos 347 MB) para ejecutarse en el navegador mediante WebLLM con WebGPU, y existe una versión GGUF equivalente publicada por el mismo autor.

No es un modelo de chat general: espera las tarjetas de prompt propias del juego (protocolo "v7") y fue entrenado para responder con un único movimiento JSON sin bloque de razonamiento (etiquetas think desactivadas mediante `enable_thinking: false`). Su relevancia radica en ser un ejemplo de ajuste fino de un modelo de 0,6B parámetros para una tarea estructurada muy concreta y desplegable íntegramente en cliente (móvil o navegador) sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-0.6B; detalles específicos no disponibles) |
| Parametros totales | 0,6B (según modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | q4f16_1 (MLC); versión GGUF separada publicada por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC (9 shards, ~347 MB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer de 0,6B parámetros, y se ha ajustado en diciembre de 2026 sobre ejemplos extraídos del registro público del juego Systema Constructum y sobre entradas redactadas a partir de notas enciclopédicas breves de Wikipedia (CC BY-SA 4.0). El autor advierte de que un borrador puede repetir la redacción de las notas; el juego pide al jugador que nombre la fuente de cualquier nota que reciba y la registra junto con el movimiento.

El ajuste está orientado a una salida muy restringida: un único movimiento JSON por turno, sin bloque de razonamiento. El runtime previsto es WebLLM con la librería WebGPU estándar `Qwen3-0.6B-q4f16_1_cs1k-webgpu.wasm` (requiere `shader-f16`). No se detallan en la información disponible datos como número de tokens de entrenamiento, composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de movimientos estructurados en JSON para el juego Systema Constructum (protocolo "v7"): nombrar, definir, enlazar y juzgar objetos.
- Emisión de votos ADVANCE sobre enlaces pendientes (sin emitir STRIKE, según las métricas del autor).
- Respuesta sin bloque de razonamiento cuando se envía `enable_thinking: false`.
- Ejecución en navegador mediante WebLLM/WebGPU y en aplicaciones de modelo o llama.cpp mediante la versión GGUF.
- No es un modelo de chat general; no se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá de lo que herede del modelo base.

## Casos de uso

- Juego de ontología en navegador: el modelo actúa como jugador automático en Systema Constructum, recibiendo las tarjetas de prompt del juego y devolviendo un movimiento JSON por turno; su tamaño de 0,6B y su cuantización q4f16_1 permiten ejecutarlo en cliente sin servidor.
- Despliegue en móvil o web: integrado en la página del juego dentro de World App, el modelo corre en un iPhone con WebGPU (probado el 13 de diciembre de 2026), lo que lo hace adecuado para experiencias interactivas sin backend.
- Evaluación de enlaces ontológicos: el modelo vota ADVANCE sobre enlaces pendientes; según el autor, 36 de 42 votos coincidieron con el tribunal del juego, lo que lo hace útil como juez auxiliar en tareas de validación de relaciones entre conceptos.
- Generación de propuestas de enlace: con 16 de 21 propuestas que lectores ciegos avanzarían según el autor, puede emplearse para sugerir relaciones entre entradas del juego antes de la revisión humana.
- Prototipado de agentes estructurados: sirve como ejemplo reproducible de ajuste fino de un modelo pequeño para salidas JSON estrictas y protocolos de prompt propios, útil para desarrolladores que quieran replicar el patrón.
- Distribución verificable en cliente: el manifiesto del juego lista cada fichero con su longitud en bytes y SHA-256, y el cargador en navegador rechaza ficheros que no coincidan, lo que permite usar el modelo en entornos donde se exige integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas específicas del juego, medidas con los mismos pesos de 4 bits y sobre actos posteriores a los vistos en entrenamiento:

| Metrica | Resultado |
|---|---|
| Votos ADVANCE coincidentes con el tribunal | 36 de 42 |
| Votos STRIKE emitidos | 0 |
| Propuestas de enlace que lectores ciegos avanzarían | 16 de 21 |
| Ejecución en dispositivo | Un movimiento en iPhone dentro de World App (13 dic. 2026) |
| Velocidad y memoria en otros dispositivos | No medidas |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 347 MB de pesos en q4f16_1, más overhead del runtime WebGPU; no se publican cifras exactas de memoria total.
- GPU recomendadas: no disponibles; el requisito documentado es soporte de WebGPU con `shader-f16`.
- Cabe en GPU de consumo y en dispositivos móviles: probado en un iPhone dentro de World App; el autor indica que velocidad y memoria en otros dispositivos no están medidas.
- Opciones de despliegue: WebLLM (navegador, con la librería `Qwen3-0.6B-q4f16_1_cs1k-webgpu.wasm`), aplicaciones de modelo o llama.cpp mediante la versión GGUF `saidthefox/systema-v7-qwen3-0.6b-e-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| saidthefox/systema-v7-qwen3-0.6b-e-q4f16_1-MLC | 0,6B | 2048 | MLC q4f16_1 | Apache-2.0 | Ajuste fino para Systema Constructum, salida JSON de un movimiento |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en esta ficha | safetensors (modelo base) | Apache-2.0 | Modelo base generalista de chat; no especializado en el juego |
| saidthefox/systema-v7-qwen3-0.6b-e-GGUF | 0,6B | 2048 | GGUF | Apache-2.0 | Mismos pesos en formato GGUF para llama.cpp o apps de modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: espera las tarjetas de prompt del juego (protocolo "v7") y su comportamiento fuera de ese protocolo no está documentado.
- Riesgo de repetición de texto fuente: un borrador puede reproducir la redacción de las notas de Wikipedia (CC BY-SA 4.0) usadas en el entrenamiento; el juego exige nombrar la fuente y la registra con el movimiento.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: ventana de 2048 tokens; idiomas soportados no disponibles.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el contenido derivado de Wikipedia (CC BY-SA 4.0) puede requerir atribución y compartir igual en los textos generados que reproduzcan esas notas.
- Caveats para producción: las métricas publicadas son específicas del juego y con un conjunto reducido (42 votos, 21 propuestas); velocidad y memoria solo se han medido en un iPhone; el cargador en navegador exige que los bytes de cada fichero coincidan con el manifiesto SHA-256 del juego.

## Enlaces

- Hugging Face: https://huggingface.co/saidthefox/systema-v7-qwen3-0.6b-e-q4f16_1-MLC
- Versión GGUF: https://huggingface.co/saidthefox/systema-v7-qwen3-0.6b-e-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Juego Systema Constructum: https://systema.quartermachines.website
