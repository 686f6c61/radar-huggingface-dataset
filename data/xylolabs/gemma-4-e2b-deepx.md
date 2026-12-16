# Xylolabs/Gemma-4-E2B-DEEPX

## Resumen

Gemma-4-E2B-DEEPX es un paquete de pesos cuantizados en INT8 en formato DXNN v9 para el decodificador de texto de google/gemma-4-E2B-it, publicado por Xylolabs y orientado especificamente a las NPU DEEPX DX-M1. No es un modelo nuevo: es una adaptacion de despliegue que compila 334 grafos (proyecciones y cabeza LM) para ejecutarse en la NPU, dejando embeddings, normalizaciones, atencion y muestreo en el host mediante dx-open-runtime.

Su relevancia radica en que demuestra la ejecucion de un modelo de la familia Gemma 4 en aceleradores edge de bajo consumo (tarjeta M.2 con PCIe Gen3 x4), con un consumo de memoria residente en NPU de 2,14 GiB en decodificacion y una velocidad de 12,02 tokens por segundo. Es un ejemplo de cuantizacion post-entrenamiento (INT8) con evaluacion de fidelidad frente a FP32 (KL de 0,07926 en WikiText-2 y 89,41% de coincidencia top-1).

El repositorio ocupa 8,4 GB y se distribuye bajo licencia Apache 2.0 heredada del modelo base. La informacion disponible sobre arquitectura interna, parametros y contexto del modelo original es limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer de la familia Gemma 4; el paquete contiene 334 grafos de proyeccion y cabeza LM) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el modelo base; el ejemplo de ejecucion usa `--ctx 320` |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (paquete `pack` + `graphs` para dx-open-runtime); tokenizer en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it (commit `4adf15748de9`). Esta ficha no dispone de detalles sobre su arquitectura interna, numero de parametros, datos de entrenamiento ni proceso de alineacion (RLHF/DPO). El paquete DEEPX no reentrena el modelo: aplica cuantizacion INT8 al decodificador de texto y compila 334 grafos de proyeccion y cabeza LM para la NPU DX-M1.

La innovacion tecnica del paquete es la particion de ejecucion: todas las proyecciones y la cabeza LM corren en la NPU, mientras que embeddings, normas, atencion y muestreo permanecen en el host. El runtime dx-open-runtime expone la ejecucion mediante la herramienta `dx_open_vlm`, con soporte de prefill por lotes (con `S = 16`) y decodificacion autorregresiva. La fidelidad de la cuantizacion se evalua frente a FP32 con metricas de divergencia KL y coincidencia top-1.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy (el ejemplo usa 128 tokens de prompt y 128 tokens de salida).
- Ejecucion de inferencia en NPU edge DEEPX DX-M1 con el runtime dx-open-runtime en Linux (`/dev/dxrt0`, firmware 2.7.6).
- Prefill por lotes con `S = 16` para reducir el tiempo hasta el primer token (TTFT de 483,2 ms para 128 tokens).
- Soporte de contexto configurable mediante el parametro `--ctx` (el ejemplo emplea 320).
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling, multilingue) no estan documentadas en la informacion disponible de esta ficha.
- No se documenta soporte de vision, audio, modo thinking ni agentes en el material disponible.

## Casos de uso

- Inferencia edge en dispositivos con NPU DEEPX DX-M1: el paquete permite desplegar un modelo de la familia Gemma 4 en tarjetas M.2 de bajo consumo con 2,14 GiB de memoria residente en NPU, adecuado para equipos embebidos o industriales sin GPU.
- Asistentes locales en tiempo real: con 12,02 tokens por segundo en decodificacion y un TTFT de 483,2 ms para 128 tokens, es viable para respuestas conversacionales de baja latencia en local.
- Procesamiento de texto en el borde sin conexion a la nube: al ejecutarse integramente en local con dx-open-runtime, permite tareas de generacion y resumen en entornos con requisitos de privacidad o sin conectividad.
- Evaluacion de cuantizacion y fidelidad: las metricas KL y top-1 frente a FP32 permiten usar el paquete como referencia para validar pipelines de cuantizacion INT8 en NPU.
- Prototipado de aplicaciones con runtime propio: la API de `dx_open_vlm` con ficheros de IDs de tokens y salida a directorio facilita integrar el modelo en scripts de evaluacion o demos.
- Integracion en pipelines de investigacion sobre aceleradores edge: el repositorio npu-benchmarks y BENCHMARKS.md facilitan comparativas entre NPU y GPU para estudios de rendimiento.

## Benchmarks y rendimiento

Medido en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dx_open_vlm` sobre `dxm1-open 3.1.0`, prompt de 128 tokens y 128 tokens greedy de salida (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 | 2,14 GiB decodificacion / 2,68 GiB con prefill `S = 16` |
| TTFT con prefill por lotes (128 tokens) | 483,2 ms |
| Velocidad de decodificacion | 12,02 tokens/s solo decodificacion (11,93 tokens/s con prefill) |
| WikiText-2 KL / top-1 vs FP32 (4.088 filas) | 0,07926 / 89,41% |
| Chat de 8 prompts KL / top-1 vs FP32 (270 filas) | 0,03073 / 93,33% |
| Comprobacion greedy de 33 items | 30/33 (BF16: 30/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en tarjeta M.2 con PCIe Gen3 x4, firmware 2.7.6.
- Memoria residente en NPU: 2,14 GiB en decodificacion; 2,68 GiB con prefill `S = 16`.
- Host: Linux con acceso a `/dev/dxrt0`; el benchmark usa un Ryzen 5 9600X con 6 hilos (`--threads 6`).
- No cabe en GPU consumer: el formato DXNN v9 es especifico de NPU DEEPX y no se ejecuta en CUDA, ROCm ni Metal.
- Opciones de despliegue: dx-open-runtime (`dx_open_vlm`) desde el repositorio de Xylolabs; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 483,2 ms para 128 tokens y 12,02 tokens/s en decodificacion sobre DX-M1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-DEEPX | No disponible | No disponible (ejemplo con `--ctx 320`) | 12,02 tokens/s en DX-M1; KL 0,07926 vs FP32 en WikiText-2 | Apache 2.0 | Hugging Face (Xylolabs) |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face (Google) |
| Otros paquetes NPU edge (DX-M1) | No disponible | No disponible | Comparativa en repositorio npu-benchmarks | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete solo funciona en NPU DEEPX DX-M1 con firmware 2.7.6 y dx-open-runtime en Linux; no es portable a GPU ni CPU convencionales.
- Cuantizacion INT8: la fidelidad frente a FP32 no es exacta (89,41% top-1 en WikiText-2, 93,33% en chat), por lo que puede degradar tareas sensibles a precision.
- Comprobacion greedy de 33 items: 30/33 aciertos, igual que BF16, pero con un margen de error no nulo.
- Repositorio sin descargas ni likes en el momento de la consulta: proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.
- Idiomas soportados no documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos del modelo base no documentados en esta ficha.
- Licencia Apache 2.0 heredada del modelo base; consultar NOTICE y la licencia de Gemma 4 para condiciones adicionales.
- El ejemplo de ejecucion limita el contexto a 320 tokens; no se documenta el contexto maximo real del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Gemma-4-E2B-DEEPX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
