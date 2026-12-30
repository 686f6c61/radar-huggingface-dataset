# Xylolabs/Llama-3.2-1B-Instruct-DX-M1

## Resumen

Llama-3.2-1B-Instruct-DX-M1 es una distribucion empaquetada y cuantizada de `meta-llama/Llama-3.2-1B-Instruct` publicada por Xylolabs para ejecutarse en la NPU de borde DEEPX DX-M1. No se trata de un modelo entrenado desde cero, sino de un pack DXNN v9 con dos variantes de precision (W8 y W6) generadas con tecnicas de cuantizacion post-entrenamiento del proyecto Tensix BFP-GPTQ del propio autor, pensadas para inferencia local sobre acelerador de bajo consumo.

El repositorio ocupa 4,5 GB e incluye grafos de prompt de 64 filas para la variante W8 y de 16 filas para la W6, junto con el tokenizador y los ficheros de pesos. La propuesta es relevante para desarrolladores que quieren desplegar un LLM conversacional de 1B parametros en hardware embebido con un runtime propio (`dxrt` / `dx-open-runtime`), sin depender de GPU convencional.

La informacion disponible no detalla la longitud de contexto nativa del modelo base ni los tipos de cuantizacion mas alla de las etiquetas W8 y W6; el ejemplo oficial de ejecucion usa una ventana de 512 tokens con 128 tokens nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 1B Instruct); empaquetado como grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 1B (modelo base); no se detalla el desglose tras cuantizacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `--ctx 512` |
| Tipos de cuantizacion | W8 (int8) y W6 (6 bits), etiquetadas como int8 y 6-bit |
| Idiomas soportados | No disponibles de forma explicita; heredados del modelo base Llama 3.2 (ingles y multilingue segun la model card original, no detallado aqui) |
| Licencia | Llama 3.2 Community License (con Llama 3.2 Acceptable Use Policy) |
| Formato de pesos | DXNN v9 (packs propios del runtime `dxrt`); no se indica safetensors ni GGUF |
| Libreria | dxrt |
| Tamano del repositorio | 4,5 GB |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct (relacion: quantized) |
| Hardware objetivo | DEEPX DX-M1 (NPU de borde) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 1B Instruct, un transformer decoder-only de 1.000 millones de parametros entrenado por Meta con datos multilingues y ajustado con instrucciones. Xylolabs no ha reentrenado los pesos: ha aplicado cuantizacion post-entrenamiento (la card enlaza el proyecto `tensix-bfp-gptq` como base tecnica) y ha compilado el grafo en formato DXNN v9 para la NPU DX-M1.

El empaquetado incluye grafos de prompt de distinta granularidad: 64 filas para W8 y 16 filas para W6, lo que condiciona el tamano de batch de prefill. El historial de cambios muestra iteraciones significativas de calibracion: el 24 de diciembre de 2026 se reemplazaron 83 ficheros de pesos y la KL sobre WikiText-2 bajo de 0,0160 a 0,0021; el 28 de diciembre de 2026 el tiempo al primer token paso de 377,7 ms a 269,1 ms con el runtime v0.7.4.

## Capacidades

- Generacion de texto conversacional en formato chat (la card muestra el uso de las etiquetas especiales de Llama 3: `start_header_id`, `end_header_id`, `eot_id`).
- Razonamiento basico y respuesta a preguntas en ingles y otros idiomas del modelo base (no detallado en la card).
- Generacion de codigo y texto tecnico heredada del modelo base (no verificada con benchmarks especificos en la card).
- Inferencia en modo prefill y decodificacion secuencial sobre NPU DX-M1, con opciones `--fast`, `--fast-math` y control de spin.
- Soporte de dos precisiones (W8 y W6) para intercambiar calidad por memoria y velocidad.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo razonamiento extendido en esta distribucion.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo se ejecuta en la NPU DX-M1 con 1,29 GiB de memoria NPU en W8 y una ventana de contexto configurable (512 tokens en el ejemplo), adecuado para cajas de voz, kioscos o paneles industriales con presupuesto de memoria ajustado.
- Clasificacion y enrutado de intenciones en local: con 1B parametros y decodificacion a 35,75 ms/token, permite responder en tiempo real a peticiones de un usuario sin salir del dispositivo, reduciendo dependencia de la nube.
- Generacion de respuestas cortas en herramientas de campo: resumenes, reformulaciones y respuestas de soporte de menos de 128 tokens generados, dentro de la latencia tipica de un asistente interactivo.
- Prototipado de aplicaciones agenticas sobre `dx-open-runtime`: la card incluye un quickstart pensado para lanzar el modelo desde agentes, lo que facilita integrarlo en pipelines de desarrollo iterativo con scripts versionados.
- Despliegues con restricciones termicas o energeticas: al ejecutarse en una NPU de borde en lugar de GPU, encaja en equipos sin ventilacion activa o con fuentes de alimentacion limitadas.
- Evaluacion comparativa de cuantizacion W8 vs W6: el repositorio incluye dos variantes con metricas KL y top-1, util para equipos que quieren medir el impacto de bajar de 8 a 6 bits antes de elegir variante en produccion.
- Inferencia offline en entornos aislados: al no requerir GPU ni conexion, sirve para escenarios con datos sensibles que no deben salir del dispositivo.

## Benchmarks y rendimiento

Rendimiento de inferencia (W8, 128 tokens de prompt y 128 de salida, `dx-open-runtime` v0.7.4, 28 de diciembre de 2026):

| Prompt rows | First token (ms) | Decode (ms/token) | Memoria NPU |
| --- | ---: | ---: | ---: |
| 64 | 269,1 | 35,75 | 1,29 GiB |

Referencia externa: DEEPX v0.4.3 alpha reporta 249 ms al primer token en su PC.

Calidad de cuantizacion:

| Cuantizacion | WikiText-2 KL / top-1 (4.088 filas) | Chat KL / top-1 (484 filas) |
| --- | ---: | ---: |
| Xylolabs W8 | 0,0021 / 96,9% | 0,0149 / 94,0% |
| Xylolabs W6 | 0,0081 / 94,7% | 0,0424 / 93,4% |

La card indica que, de las 22 preguntas sobre 33 que FP32 responde correctamente, W6 falla una y W8 ninguna. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 obligatoria para ejecutar los packs DXNN v9; el consumo de memoria NPU en W8 es de 1,29 GiB.
- CPU host con Ubuntu 26.04 x86-64, soporte AVX2/FMA y acceso a la instalacion de `dxm1-open`; el ejemplo usa 6 hilos.
- No cabe en GPU consumer convencional porque el formato de pesos es propietario de la NPU; no se distribuyen pesos en safetensors ni GGUF.
- Tamano del repositorio: 4,5 GB, dominado por los dos packs (W8 y W6) y los grafos de prompt.
- Opciones de despliegue: `dx-open-runtime` v0.7.4 (instalacion via script oficial), `dx_open_llm` con parametros `--prefill`, `--ctx`, `--max-new`, `--fast`, `--spin-us`, `--fast-math`, `--threads`.
- Latencia reportada: 269,1 ms al primer token y 35,75 ms por token en decodificacion con W8 y grafos de 64 filas.
- Alternativa W6: usa `model/w6/pack`, `model/w6/graphs` y `--prefill-dir model/w6/prefill_s16` (grafos de 16 filas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Llama-3.2-1B-Instruct-DX-M1 (este) | 1B | No disponible (ejemplo 512) | 269,1 ms TTFT, 35,75 ms/token en DX-M1 | Llama 3.2 Community | Hugging Face, formato DXNN v9 |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128.000 tokens (segun model card original de Meta; no incluido en esta ficha) | No disponible aqui | Llama 3.2 Community | Hugging Face, safetensors |
| Otros packs para DX-M1 | No disponible | No disponible | Comparativa directa con DEEPX v0.4.3 alpha: 249 ms TTFT | No disponible | No disponible |

La comparativa con modelos de tamano similar fuera de la plataforma DX-M1 no se puede establecer con los datos proporcionados (no hay benchmarks comunes como MMLU o GSM8K).

## Limitaciones y advertencias

- El modelo esta acoplado al hardware y runtime DEEPX DX-M1 (`dxm1-open`, `dx-open-runtime`); no es portable a GPU ni CPU sin reconvertir pesos, y esos pesos originales no se incluyen.
- El contexto efectivo usado en el ejemplo es de 512 tokens; no se documenta el maximo soportado por los grafos DXNN, por lo que conversaciones largas pueden no funcionar correctamente.
- La cuantizacion W6 degrada la calidad frente a FP32 (KL 0,0424 en el conjunto de chat frente a 0,0149 en W8); en tareas sensibles a matices conviene validar antes de elegir W6.
- La licencia Llama 3.2 Community impone restricciones de uso (incluida la Acceptable Use Policy) y requiere conservar avisos de atribucion; no es una licencia permisiva tipo Apache 2.0.
- No se garantiza soporte de tool calling, function calling ni agentes multi-paso en esta distribucion, aunque el modelo base original pueda tener ciertas capacidades conversacionales.
- Es un proyecto comunitario independiente de DEEPX Co., Ltd.; no hay respaldo oficial del fabricante de la NPU.
- Publicado el 14 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy joven y poca validacion comunitaria.
- La card advierte que los grafos y pesos se han reemplazado varias veces (por ejemplo, 83 ficheros el 24 de diciembre de 2026); conviene fijar version y verificar hashes antes de usar en produccion.
- No se detalla composicion de datos de entrenamiento ni sesgos especificos; hereda los del modelo base Llama 3.2, incluidos posibles sesgos linguisticos hacia el ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-DX-M1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime dx-open-runtime v0.7.4: https://github.com/XylolabsInc/dx-open-runtime
- Foro DEEPX (benchmark de referencia): https://community.deepx.ai/t/88
- Politica de uso Llama 3.2: https://www.llama.com/llama3_2/use-policy
- Ficheros del repositorio: `BENCHMARKS.md`, `MANIFEST.json`, `LICENSE`, `USE_POLICY.md`, `NOTICE` (dentro del propio repositorio de Hugging Face)
