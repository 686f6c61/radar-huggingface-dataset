# ohmeet-com/paxa-poopeyasr-50m-onnx

## Resumen

Paxa PoopeyASR 50M (ONNX) es una conversión al formato ONNX del modelo de reconocimiento automático del habla `paxalabs/paxa-poopeyasr-50m`, desarrollado originalmente por Paxa Labs. Esta versión la publica ohmeet-com, el equipo de OhMeet, una aplicación de notas de reuniones para macOS que ejecuta los grafos con ONNX Runtime 1.28.2. El modelo está pensado para transcripción en streaming de tailandés e inglés, con un tamano de 50 millones de parametros que lo situa en la gama ultraligera.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue más que de un modelo nuevo: no se han reentrenado ni cuantizado los pesos, solo se ha exportado la red a tres grafos ONNX con el estado de streaming como entradas y salidas explícitas. Esto lo hace adecuado para integrarse en aplicaciones de escritorio o entornos sin PyTorch, aunque con la limitación de que la lógica de estado (buffers de muestras y mel, caché de 12 chunks, colapso CTC) queda a cargo del código anfitrión.

El modelo cubre un nicho concreto: ASR bilingüe th/en de bajos requisitos, con licencia CC BY-SA 4.0 y arquitectura CTC. No hay datos publicados de benchmarks ni de composición del dataset de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red CTC con encoder por frames y lector de caracteres por sílabas (detalles completos en el modelo base) |
| Parametros totales | 50 millones (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el streaming se reinicia en la primera pausa tras 30 s |
| Tipos de cuantizacion | no disponible (los ficheros ONNX no son int8 según la model card) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (mel.onnx, encoder.onnx, reader.onnx) + config.json |
| Tamano del repo | 0.2 GB |
| Runtime | ONNX Runtime 1.28.2 |
| Opset / exportacion | opset 18, torch.onnx.export con dynamo, torch 2.15.0 |
| Revision del modelo base | da328c7a9ef7177a15e8e3e7fedcd6a56fc5629d |

## Arquitectura y entrenamiento

La arquitectura original es un sistema CTC con dos etapas: un encoder que procesa frames de audio y un lector que convierte los estados de frame y los finales de sílaba en caracteres mediante CTC greedy. La exportación ONNX divide el pipeline en tres grafos: `mel.onnx` transforma muestras de 16 kHz en filas log-mel; `encoder.onnx` ejecuta un paso de streaming del encoder de frames (o un clip completo) recibiendo el historial proyectado, las entradas cacheadas de cada bloque, la máscara de chunk, el estado de frame previo y el nivel mínimo, y devolviendo nuevos frames, entradas de bloque, estados de frame y logits de frontera de sílaba; `reader.onnx` traduce estados de frame y finales de sílaba a caracteres.

No se ha reentrenado, cuantizado ni modificado ningún peso en esta conversión. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base `paxalabs/paxa-poopeyasr-50m`. La innovación técnica de esta versión es puramente de despliegue: estado de streaming explícito como entradas y salidas, lo que permite inferencia incremental en ONNX Runtime sin dependencia de PyTorch.

## Capacidades

- Reconocimiento automático del habla en streaming para tailandés e inglés.
- Procesamiento por chunks con caché de 12 chunks gestionada por el código anfitrión.
- Salida CTC con colapso greedy y 101 caracteres definidos en `config.json`.
- Detección de fronteras de sílaba mediante logits dedicados.
- Funcionamiento tanto en modo streaming paso a paso como sobre un clip completo.
- Ejecución en ONNX Runtime sin necesidad de PyTorch en producción.
- No se documenta soporte de tool calling, agentes, visión, audio además del propio ASR ni modo de razonamiento.

## Casos de uso

- Notas de reuniones en macOS: es el caso real de OhMeet, que ejecuta los grafos en ONNX Runtime y mantiene el estado de streaming en su propio código, reiniciando el stream en la primera pausa tras 30 s para evitar acumulación de estado.
- Transcripción bilingüe th/en en aplicaciones de escritorio: el tamano de 50 M y el repo de 0.2 GB permiten empaquetar el modelo dentro de una app sin dependencias pesadas.
- Subtitulado en vivo de baja latencia: el diseno por chunks con estado explícito facilita la inferencia incremental sobre audio capturado en tiempo real.
- Procesamiento por lotes de grabaciones cortas: `encoder.onnx` acepta un clip completo, útil para pipelines offline de transcripción de llamadas o entrevistas.
- Integración en entornos sin PyTorch: equipos que ya usan ONNX Runtime para otros modelos pueden reutilizar la infraestructura y el runtime.
- Prototipado de ASR en tailandés: al ser un modelo pequeño y con licencia CC BY-SA 4.0, sirve para experimentar con pipelines CTC y ajustar la lógica de fronteras de sílaba.
- Transcripción en dispositivos con recursos limitados: el reducido número de parámetros encaja en CPU o GPU de gama baja, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, MMLU, HumanEval ni métricas equivalentes, ni comparaciones con otros sistemas ASR.

## Requisitos de hardware

- VRAM estimada: no disponible; con 50 M de parámetros y pesos no int8, el modelo es muy ligero, pero no se publican cifras exactas.
- GPU recomendadas: no disponibles; por tamano cabría en GPUs consumer, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí por tamano, aunque no confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.28.2 (runtime usado por OhMeet); otros runtimes ONNX no se mencionan.
- Latencia y throughput: no disponibles.
- Nota: el código anfitrión debe gestionar buffers de muestras y mel, caché de 12 chunks, contabilidad de fronteras y colapso CTC.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de otros modelos ASR en la información proporcionada. Se indica "no disponible" para benchmarks y para comparaciones cuantitativas. Como referencia estructural, el modelo base `paxalabs/paxa-poopeyasr-50m` es la alternativa directa en formato PyTorch/safetensors, con los mismos pesos y licencia.

## Limitaciones y advertencias

- Solo cubre tailandés e inglés; no se documentan otros idiomas.
- El streaming se reinicia en la primera pausa tras 30 s, lo que puede afectar a grabaciones continuas sin pausas.
- La lógica de estado (buffers, caché de 12 chunks, colapso CTC) no está incluida en los grafos y debe implementarla el integrador.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige compartir las obras derivadas bajo la misma licencia y atribuir a Paxa Labs.
- No hay datos publicados sobre sesgos, tasas de alucinación o robustez ante ruido; el riesgo de transcripciones erróneas en audio degradado es inherente a un modelo de 50 M.
- No se han publicado benchmarks, por lo que no se puede validar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- La fecha de creación indicada (2026-12-09) es la que consta en Hugging Face; verificar su coherencia antes de citarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ohmeet-com/paxa-poopeyasr-50m-onnx
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paxa Labs: https://huggingface.co/paxalabs
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- ONNX Runtime: https://onnxruntime.ai/
