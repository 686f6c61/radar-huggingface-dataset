# Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix

## Resumen

Hy-MT3-7B-Tenstorrent-Tensix es una distribucion de pesos cuantizados del modelo base tencent/Hy-MT3-7B, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent con la pila TT-Metal/TT-NN. El modelo base es un transformer de 7.000 millones de parametros orientado a generacion de texto, y esta variante no modifica la arquitectura ni el entrenamiento original: reescribe las matrices lineales para que caigan de forma bit-exacta en la rejilla de block-floating-point (BFP) que TT-NN espera, de modo que el hardware pueda empaquetarlas sin perdida adicional de cuantizacion.

El repositorio ofrece dos carpetas con compromisos distintos de tamano y fidelidad: `bfp4/`, que cuantiza MLP y expertos a `bfloat4_b` y la atencion a `bfloat8_b` (5,647 GB empaquetados, KL medio frente a BF16 de 0,079170 y Top-1 del 88,83%), y `bfp8/`, que mantiene todas las capas lineales del decodificador en `bfloat8_b` (8,466 GB, KL de 0,002095 y Top-1 del 98,45%). Las normas y los embeddings se conservan en BF16 en ambas carpetas.

Su relevancia es practica: permite desplegar un modelo de 7B en hardware Tenstorrent (arquitectura Tensix) con pesos ya calibrados para el formato nativo del acelerador, evitando el paso de conversion en tiempo de carga. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque la informacion disponible no detalla la composicion del dataset ni los idiomas soportados por el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy-MT3-7B); pesos reempaquetados para TT-NN en block-floating-point |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b` (block-floating-point); normas y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla BFP4/BFP8) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo tencent/Hy-MT3-7B, un transformer de 7.000 millones de parametros para generacion de texto. Esta publicacion no entrena el modelo: parte del checkpoint `769b1a2c` del modelo base y aplica una calibracion de cuantizacion post-entrenamiento basada en Hessian OBS combinada con descenso por coordenadas, con el objetivo de que cada matriz lineal cuantizada coincida exactamente con la rejilla `ttnn.bfloat4_b` o `ttnn.bfloat8_b`.

La innovacion tecnica es el empaquetado bit-exacto: al alinear los valores con la rejilla BFP del hardware, TT-NN carga los pesos sin recuantizar, lo que reduce el error acumulado y el coste de preparacion en el dispositivo. La carpeta `bfp4/` aplica 4 bits a las capas MLP y de expertos y 8 bits a la atencion, mientras que `bfp8/` usa 8 bits en todas las capas lineales del decodificador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Hy-MT3-7B.
- Razonamiento y respuesta a instrucciones en la medida en que lo soporte el modelo base (no verificado en esta publicacion).
- Ejecucion en hardware Tenstorrent Tensix mediante TT-NN, con pesos preempaquetados en BFP4/BFP8.
- Carga directa con `transformers` o con la pila TT-NN a traves de tensix-bfp-gptq y tensix-runner.
- Dos perfiles de fidelidad: `bfp4/` prioriza memoria (5,647 GB) y `bfp8/` prioriza calidad (8,466 GB, Top-1 98,45%).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` en una tarjeta Tensix para servir generacion de texto en produccion con pesos ya empaquetados, evitando conversion en tiempo de carga.
- Servicio de inferencia con restriccion de memoria: usar `bfp4/` cuando el presupuesto de memoria del dispositivo sea ajustado, aceptando una caida de fidelidad medida (Top-1 88,83% frente a BF16).
- Evaluacion comparativa de cuantizacion: emplear ambas carpetas para medir el impacto real de BFP4 frente a BFP8 sobre la misma carga, usando las metricas KL y Top-1 publicadas como referencia.
- Integracion en pipelines TT-Metal: incorporar tensix-bfp-gptq y tensix-runner en flujos de CI para validar que los pesos cargan y generan de forma consistente en cada version de TT-NN.
- Prototipado de asistentes conversacionales: servir el modelo con `transformers` en una maquina de desarrollo para iterar sobre prompts antes de pasar al hardware Tensix.
- Investigacion en formatos block-floating-point: utilizar el checkpoint como caso de estudio de calibracion Hessian OBS con descenso por coordenadas aplicada a un modelo de 7B.
- Benchmarking de hardware: comparar throughput y latencia de `bfp4/` y `bfp8/` en distintas configuraciones de tarjetas Tenstorrent.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente al modelo en BF16, no benchmarks de tareas estandar.

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 |
|---|---|---:|---:|---:|
| `bfp4/` | MLP/expertos `bfloat4_b`, atencion `bfloat8_b`, normas/embeddings `bf16` | 5,647 | 0,079170 | 88,83% |
| `bfp8/` | Capas lineales del decodificador `bfloat8_b`, normas/embeddings `bf16` | 8,466 | 0,002095 | 98,45% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria del dispositivo: aproximadamente 5,7 GB para `bfp4/` y 8,5 GB para `bfp8/` en pesos empaquetados, mas memoria para activaciones y cache KV.
- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix y soporte de `ttnn.bfloat4_b` / `ttnn.bfloat8_b` en TT-Metal.
- GPU consumer: no se documenta soporte; el formato esta pensado para Tensix. La carga con `transformers` requiere convertir los pesos BFP a un formato estandar, no descrito en la informacion disponible.
- Opciones de despliegue: TT-NN mediante tensix-runner; `transformers` para carga directa de las carpetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-Tenstorrent-Tensix (este) | 7B | no disponible | BFP4/BFP8 para Tensix | apache-2.0 | Hugging Face |
| tencent/Hy-MT3-7B (base) | 7B | no disponible | BF16 | apache-2.0 | Hugging Face |
| Otras variantes cuantizadas de 7B (GPTQ, AWQ, GGUF) | 7B | segun base | 4/8 bits enteros o mixtos | segun base | Hugging Face |

La comparacion con alternativas de cuantizacion para GPU no puede completarse con datos de rendimiento porque esta publicacion solo aporta metricas de fidelidad frente a BF16, no resultados de tareas.

## Limitaciones y advertencias

- La cuantizacion BFP4 en `bfp4/` reduce la fidelidad de forma notable: KL medio de 0,079170 y Top-1 del 88,83%, lo que puede degradar tareas sensibles a precision.
- Los pesos estan disenados para la rejilla de TT-NN; usarlos fuera de hardware Tenstorrent exige conversion y puede introducir perdida adicional no medida.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- No se especifica la longitud de contexto soportada; planificar despliegues con contexto largo requiere verificar el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base tencent/Hy-MT3-7B y de las herramientas tensix-bfp-gptq y tensix-runner.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente.
- Las metricas KL y Top-1 son del autor y no han sido replicadas de forma externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
