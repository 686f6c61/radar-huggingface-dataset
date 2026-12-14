# Xylolabs/Qwen3-1.7B-DX-M1

## Resumen

Qwen3-1.7B-DX-M1 es un paquete cuantizado en INT8 del modelo Qwen/Qwen3-1.7B, preparado por Xylolabs para ejecutarse sobre el acelerador DEEPX DX-M1 mediante el formato DXNN v9 y el runtime dx-open-runtime. No es un modelo nuevo: es una redistribución optimizada para inferencia en hardware de borde (edge NPU), con pesos convertidos a un formato propietario consumible por la NPU DX-M1 en factor de forma M.2.

El interés practico reside en que demuestra la portabilidad de un transformer de 1.7B parametros a un acelerador de bajo consumo, con un footprint de 1.61 GiB en decodificacion y 2.93 GiB con prefill de secuencia 16, y una tasa de decodificacion de 18.67 tok/s sobre el DX-M1. Es relevante para desarrolladores que quieran desplegar LLMs locales en dispositivos embebidos o estaciones con NPU dedicada sin depender de GPU convencional.

El modelo hereda la licencia Apache 2.0 del modelo base y la arquitectura Qwen3, pero la ejecucion practica queda ligada al runtime y al SDK de DEEPX, por lo que su utilidad fuera de ese ecosistema es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (modelo base), empaquetado en formato DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 1.7B (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack y graphs propietarios de DEEPX); no safetensors ni GGUF |
| Libreria | dxrt |
| Modelo base | Qwen/Qwen3-1.7B (commit 70d244cc86cc) |
| Tamano del repositorio | 4.5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-1.7B, un transformer decoder-only denso de 1.7B parametros. Sobre esa base, Xylolabs ha aplicado un pipeline de cuantizacion a INT8 y compilacion al formato DXNN v9, generando un pack de pesos y grafos de ejecucion especificos para la NPU DEEPX DX-M1. El repositorio incluye separadamente el pack de decodificacion y un directorio de prefill (`prefill_s16`) para secuencias de hasta 16 tokens en la fase de prefill.

No se dispone de informacion sobre el proceso de cuantizacion (calibracion, metodo de cuantizacion por capa, perdida de precision), ni sobre datos de entrenamiento adicionales. El modelo base Qwen3-1.7B fue entrenado por Alibaba Qwen; esta ficha no dispone de detalles del dataset ni de si hubo RLHF o DPO en el modelo base. La innovacion tecnica del paquete es la compilacion a DXNN v9 y la integracion con dx-open-runtime, que expone un binario `dx_open_llm` con opciones de `--fast`, `--fast-math` y control de hilos.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (el benchmark usa 128-in / 128-out greedy).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-1.7B (no verificados en esta ficha).
- Ejecucion en NPU DEEPX DX-M1 en factor de forma M.2, orientada a inferencia local de bajo consumo.
- Soporte de prefill y decodificacion separados mediante grafos dedicados (`--prefill`, `--prefill-dir`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Inferencia local en dispositivos con NPU DEEPX DX-M1: el paquete esta disenado para ejecutarse con `dx_open_llm` sobre el acelerador M.2, permitiendo generar texto en equipos sin GPU dedicada con un footprint de 1.61 GiB en decodificacion.
- Prototipado de asistentes embebidos: con 18.67 tok/s de decodificacion y 638.1 ms de TTFT, es adecuado para asistentes de baja interactividad en kioscos, paneles o dispositivos industriales.
- Clasificacion y resumen de textos cortos en el borde: el prefill de secuencia 16 (`prefill_s16`) y el contexto de ejemplo de 512 tokens encajan con tareas de resumen o extraccion sobre entradas breves.
- Validacion de pipelines de cuantizacion INT8: el paquete reporta metricas de fidelidad (WikiText-2 KL 0.01008, Chat KL 0.00884, answer check 29/33) utiles para evaluar la perdida de calidad frente al modelo base.
- Despliegue en entornos con restricciones de consumo energetico: al ejecutarse en una NPU M.2, evita el consumo de una GPU convencional en aplicaciones de inferencia continua.
- Integracion en pipelines CI/CD de compilacion de modelos: el flujo documentado (descarga con `huggingface-cli`, compilacion de `dx_open_llm` con Cargo y ejecucion con `--output`) permite automatizar la generacion de artefactos DXNN para la NPU.

## Benchmarks y rendimiento

Datos publicados por el autor sobre DEEPX DX-M1 M.2, `dx_open_llm`, `dxm1-open 3.2.2`, 128-in / 128-out greedy, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Footprint | 1.61 GiB (decode) / 2.93 GiB (con prefill S = 16) |
| TTFT | 638.1 ms |
| Decode | 18.67 tok/s (53.55 ms/tok) |
| WikiText-2 KL | 0.01008 (95.4%) |
| Chat KL | 0.00884 (97.5%) |
| Answer check | 29/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: 1.61 GiB en decodificacion y 2.93 GiB con prefill de secuencia 16, segun el footprint reportado para el pack.
- Hardware objetivo: NPU DEEPX DX-M1 en factor de forma M.2. No se documenta ejecucion en GPU convencional.
- GPU recomendadas: no disponible; el paquete no esta pensado para CUDA ni ROCm.
- Cabe en consumer GPU: no disponible; el formato DXNN v9 no es compatible con runtimes de GPU estandar.
- Opciones de despliegue: dx-open-runtime (rama `feat/dx-llm-supergraphs`), binario `dx_open_llm` compilado con Cargo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 638.1 ms y 18.67 tok/s en decodificacion sobre DX-M1 M.2 con 128-in / 128-out greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-DX-M1 | 1.7B | no disponible | DXNN v9 / NPU DX-M1 | Apache 2.0 | 18.67 tok/s en DX-M1 M.2 |
| Qwen/Qwen3-1.7B | 1.7B | no disponible | safetensors / GPU o CPU | Apache 2.0 | Modelo base sin cuantizar |
| Qwen3-1.7B en GGUF (cuantizaciones comunitarias) | 1.7B | no disponible | GGUF / llama.cpp | Apache 2.0 | Ejecutable en CPU y consumer GPU; no verificado en esta ficha |

No se dispone de datos de rendimiento del modelo base ni de otras cuantizaciones en la informacion proporcionada, por lo que la comparativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el pack solo es consumible por el runtime dx-open-runtime sobre NPU DEEPX DX-M1; no es portable a GPU ni CPU sin reconversion.
- Perdida de precision por cuantizacion INT8: las metricas KL reportadas (0.01008 en WikiText-2, 0.00884 en Chat) y el answer check de 29/33 indican degradacion respecto al modelo base.
- Contexto de ejemplo limitado a 512 tokens en la invocacion documentada; la longitud de contexto maxima soportada no esta disponible.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion inherente a un modelo de 1.7B parametros; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: los pesos mantienen la licencia Apache 2.0 del modelo base; los cambios de empaquetado se detallan en NOTICE. El uso comercial del runtime dx-open-runtime debe verificarse en su propio repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.
- La rama de runtime referenciada (`feat/dx-llm-supergraphs`) es una rama de desarrollo, no una version estable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1/blob/main/BENCHMARKS.md
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1/blob/main/MANIFEST
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1/blob/main/NOTICE
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1/blob/main/LICENSE
