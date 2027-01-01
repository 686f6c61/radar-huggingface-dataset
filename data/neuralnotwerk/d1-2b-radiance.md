# NeuralNotwerk/d1-2B-Radiance

## Resumen

d1-2B-Radiance es un empaquetado del modelo de decisión LiquidAI/d1-2B para el motor de inferencia Radiance, orientado a GPUs AMD RDNA4 (gfx1201). El modelo base, desarrollado por Liquid AI, no genera texto libre: lee un estado y responde preguntas tipadas devolviendo probabilidades calibradas. El repositorio lo distribuye en dos formatos propietarios de Radiance (`.rad`): un tronco BF16 de 3,56 GB y un tronco int8 W8A8 (IQ8R con transformada fwht128) de 2,11 GB, ambos sin torre de visión.

Su relevancia es doble. Por un lado, ofrece una alternativa de servidor propia para infraestructura AMD, con latencia y memoria reducidas frente a HF transformers en bf16 (4,18 s y 3,25 s frente a 9,52 s en 120 peticiones sobre una Radeon AI PRO R9700). Por otro, documenta de forma explícita el estado de paridad funcional: atiende preguntas de tipo `noul`, `choice` (incluido `multiple`), `score` y estimaciones `number` con `range`, pero rechaza lecturas de span, `box`/`boxes` y media porque el pointer head no está portado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de conjunto (set attention) en las capas de atención completa de Radiance, más capas de ventana deslizante y convolución causales; modelo de decisión sin generación de texto |
| Parametros totales | 2B (según el nombre del modelo base LiquidAI/d1-2B; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se empaquetan el estado y hasta 16 preguntas en una sola secuencia, leída en una pasada) |
| Tipos de cuantizacion | BF16 e int8 W8A8 (IQ8R, fwht128); en IQ8R, gate de atención, normas y embedding permanecen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (restricción de uso comercial para organizaciones con ingresos anuales de 10 M USD o más) |
| Formato de pesos | `.rad` (Radiance): `d1-2b-bf16.rad` (3,56 GB) y `d1-2b-iq8r.rad` (2,11 GB) |

## Arquitectura y entrenamiento

El modelo se sirve mediante el endpoint `POST /v1/systemone`, con forma de petición compuesta por `state`, `questions` y un `score_readout` opcional, y forma de respuesta con `answers` y `usage`. Se aplican las temperaturas y tablas de calibración del `calibration.json` publicado en la versión original.

En Radiance, la atención de conjunto de d1 se ejecuta en las capas de atención completa: el estado y hasta 16 preguntas se empaquetan en una secuencia y se leen en una sola pasada, de modo que el estado ve toda la fila y cada pregunta ve el estado más sí misma. Las capas de ventana deslizante y convolución mantienen el comportamiento causal del release original.

No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El integrador indica que los pesos son un trabajo derivado de LiquidAI/d1-2B; las modificaciones respecto al original figuran en el archivo `NOTICE` del repositorio.

## Capacidades

- Clasificación y decisión tipada sobre estados en texto: respuestas `noul` (sí/no calibrado), `choice` con 2 a 30 opciones, `multiple` con umbral 0,5, `score` con 3 a 10 niveles y estimaciones `number` con `range` y `step` opcional.
- Probabilidades calibradas: aplica las temperaturas y tablas de `calibration.json` del release.
- Estados de entrada variados: JSON, logs, texto con tokens especiales y tickets largos (en la evaluación de 120 estados).
- Procesamiento por lotes de hasta 16 preguntas junto a un estado en una sola pasada.
- No soportado por el puerto actual: lecturas de span (texto, número o fecha sin `range`), `box`/`boxes` y entrada multimedia; el servidor devuelve error explícito.
- No hay generación de texto libre, tool calling, capacidades de agente ni modo de razonamiento: el modelo es exclusivamente de decisión.
- Multilingüismo: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: con preguntas `choice` sobre categorías (2 a 30 opciones) y `multiple` para etiquetado multilabel, usando una única pasada por ticket y su conjunto de preguntas; la latencia medida (p50 26 ms en IQ8R) encaja en línea de servicio.
- Detección de cargos duplicados o fraudes en texto libre: consultas `noul` con umbral 0,5 sobre descripciones de estado; el ejemplo de la propia documentación (`"My card was charged twice."`) es representativo.
- Triaje por severidad o prioridad: preguntas `score` de 3 a 10 niveles sobre el estado del ticket, con niveles calibrados en lugar de umbrales ad hoc.
- Extracción de cantidades aproximadas con incertidumbre: estimaciones `number` con `range` (por ejemplo, importes o duraciones) y `step` cuando la cuantización en rejilla es aceptable; la evaluación reporta medianas exactas en 197/237 casos (IQ8R) y 212/237 (BF16).
- Monitorización de logs de infraestructura: los estados de la evaluación incluyen logs y JSON, de modo que el modelo puede responder preguntas de estado operativo sin parser dedicado.
- Inferencia local en estaciones AMD RDNA4: el paquete IQ8R (2,11 GB) se sirve con Radiance compilado para gfx1201 mediante Docker con `/dev/kfd` y `/dev/dri/renderD128`, útil en entornos con GPU AMD sin CUDA.
- Evaluación reproducible y auditoría de deriva: los scripts y resultados sin procesar quedan en `eval/`, lo que permite comparar contra HF transformers en bf16 sobre la misma tarjeta y medir flips cerca del límite de decisión.

## Benchmarks y rendimiento

| Metrica | Radiance BF16 | Radiance IQ8R | HF transformers (bf16) |
|---|---|---|---|
| Tiempo total, 120 peticiones | 4,18 s (p50 32 ms, p90 51 ms) | 3,25 s (p50 26 ms, p90 40 ms) | 9,52 s (p50 40 ms, p90 77 ms) |
| Flips de respuesta vs HF (choice / multiple / score / noul) | 1 / 4 / 2 / 5 (de 260 / 271 / 251 / 254) | 2 / 6 / 3 / 4 | referencia |
| Máx. \|Δp\| (todo salvo estimaciones) | 0,038 | 0,038 | — |
| Estimaciones: mediana exacta / dentro de un paso (de 237) | 212 / 21 | 197 / 35 | — |
| Conteos de tokens de entrada idénticos | 120 / 120 | 120 / 120 | — |

Protocolo: 120 peticiones con 1.273 preguntas (noul, choice con 2 a 30 opciones, multiple, score con 3 a 10 niveles y estimaciones sobre cinco rejillas), ejecución serial (una petición a la vez) en una AMD Radeon AI PRO R9700. Los flips se producen cerca del límite de decisión (noul en 0,5, argmax de choice, multiple en 0,5, nivel de score). Las estimaciones más alejadas (hasta 5 pasos en una rejilla de 128 valores en [0, 200]) corresponden a distribuciones casi planas con intervalos del 80 % de aproximadamente [0, 97], donde p10 y p90 coinciden.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,56 GB de pesos en BF16 y 2,11 GB en IQ8R, más las activaciones y el búfer KV del estado y las preguntas empaquetadas; la cifra exacta de activaciones no está publicada.
- GPU medida: AMD Radeon AI PRO R9700 (RDNA4, gfx1201). No hay resultados publicados para A100, H100 ni RTX 4090.
- Tamaño compatible con GPU de consumo por volumen de pesos (2 a 3,6 GB), pero Radiance solo se compila para gfx1201; no se documenta soporte de otro hardware.
- Opciones de despliegue: Radiance (compilado con `docker/build.sh -t gfx1201` a partir del commit base `acd90986892f8c6da16342989a24fc4850191d2a`, versión 2.9.0, con los parches de la PR #1106), servido con `serve/radiance.yaml` y `docker run` con acceso a `/dev/kfd` y `/dev/dri/renderD128` en el puerto 8000. Para la referencia, HF transformers cargando el original con `trust_remote_code` en bf16.
- Latencia y throughput: 120 peticiones seriales en 3,25 s (IQ8R) y 4,18 s (BF16); p50 de 26 ms y 32 ms y p90 de 40 ms y 51 ms. No se informa throughput con concurrencia porque la prueba fue serial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LiquidAI/d1-2B (original) | Modelo de decisión | 2B | no disponible | Referencia: 9,52 s en 120 peticiones en R9700 vía HF transformers | LFM Open License v1.0 | Hugging Face |
| d1-2B-Radiance BF16 | Modelo de decisión empaquetado para Radiance | 2B | no disponible | 4,18 s, 11 flips totales frente a la referencia | LFM Open License v1.0 (obra derivada) | Hugging Face |
| d1-2B-Radiance IQ8R | Igual, cuantizado int8 W8A8 | 2B | no disponible | 3,25 s, 15 flips totales frente a la referencia | LFM Open License v1.0 (obra derivada) | Hugging Face |

No se dispone de terceros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cobertura funcional parcial: no se atienden lecturas de span (texto, número o fecha sin `range`) porque el pointer head no está portado; `box`/`boxes` y media se rechazan explícitamente.
- Sin torre de visión: solo estados de texto.
- Restricción comercial: la LFM Open License v1.0 limita el uso comercial a organizaciones por debajo de 10 M USD de ingresos anuales; hay que leer `LICENSE` antes de un uso comercial.
- Dependencia de hardware: Radiance se compila para gfx1201 (RDNA4); no hay soporte documentado para otras arquitecturas.
- Dependencia de repositorio: el repositorio upstream de Radiance en Codeberg es inaccesible a fecha de diciembre de 2026 y los enlaces apuntan a una copia no oficial de mantenimiento; la disponibilidad de la cadena de compilación no está garantizada a largo plazo.
- Ligera pérdida de precisión en IQ8R: más flips cerca del límite de decisión (15 frente a 11 en BF16) y menos estimaciones exactas (197 frente a 212 de 237), además de desviaciones de hasta 5 pasos en rejillas finas con distribuciones casi planas.
- Riesgo de alucinación de probabilidades: al devolver distribuciones y no texto, el riesgo se traslada a sobreconfianza cerca del umbral; la calibración depende del `calibration.json` del release y no debe alterarse sin revalidar.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Idiomas: no disponibles; no hay garantía de cobertura multilingüe.
- Este repositorio no está afiliado ni respaldado por Liquid AI.

## Enlaces

- Repositorio del modelo: https://huggingface.co/NeuralNotwerk/d1-2B-Radiance
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Copia de mantenimiento de Radiance: https://github.com/NeuralNotwerk/StillDeadcode-Radiance
- Rama con el código del motor (PR upstream #1106): https://github.com/NeuralNotwerk/StillDeadcode-Radiance/tree/d1set
- Repositorio upstream citado (inalcanzable): https://codeberg.org/StillDeadcode/radiance
