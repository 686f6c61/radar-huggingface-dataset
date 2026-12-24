# Xylolabs/LFM2.5-1.2B-Thinking-DEEPX

## Resumen

LFM2.5-1.2B-Thinking-DEEPX es un empaquetado en formato DXNN v9 con cuantizacion INT8 de LiquidAI/LFM2.5-1.2B-Thinking (commit `fa4681e33c27`), preparado por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. El modelo base es un modelo de razonamiento de 1,2 mil millones de parametros de la familia LFM2.5 (arquitectura no detallada en la informacion disponible), y este paquete no modifica los pesos mas alla de la conversion a INT8 y su empaquetado en grafos DXNN.

El artefacto resuelve un problema muy concreto: llevar un modelo de razonamiento a una NPU de bajo consumo (DX-M1 en formato M.2) con un footprint de 1,10 GiB en decodificacion y 2,06 GiB con prefill (`S = 16`), y con metricas de fidelidad frente al modelo original (KL de 0,02003 en WikiText-2 y 0,02484 en chat, es decir, 92,7% y 96,4% de retencion). Es relevante porque muestra que la cuantizacion a INT8 sobre hardware NPU especifico es viable en el rango de 1B-2B de parametros, un tamano que hasta hace poco se reservaba a GPU consumer.

La licencia es `lfm1.0` (etiquetada como `other` en la model card) y el repo tiene un tamano de 3,0 GB. No se han publicado descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM2.5-1.2B-Thinking; el paquete es un grafo DXNN v9) |
| Parametros totales | 1,2B (segun nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de uso de la model card ejecuta con `--ctx 512`) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | No disponibles |
| Licencia | lfm1.0 (etiquetada como `other` en HF) |
| Formato de pesos | DXNN v9 (grafos precompilados para NPU), con `pack/` y `graphs/`; tamano de repo 3,0 GB |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura del modelo base (LiquidAI/LFM2.5-1.2B-Thinking). Lo que si describe la model card es la capa de despliegue: se trata de un paquete en formato DXNN v9 generado para la NPU DEEPX DX-M1, dividido en un directorio `pack/` (con tokenizer y metadatos) y un directorio `graphs/`, mas un `prefill_s16` para el prefill con tamano `S = 16`. El runtime de inferencia es `dx-open-runtime` (Rust, binario `dx_open_llm`, version `v0.3.1`), con flags `--fast`, `--fast-math` y `--threads 6` en el ejemplo de la model card.

El proceso de conversion es una cuantizacion a INT8 con empaquetado en grafos; la model card no especifica tecnicas de cuantizacion post-entrenamiento (GPTQ, AWQ, etc.), ni datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). Tampoco se indica si se aplico destilacion de razonamiento, aunque el sufijo `-Thinking` del nombre sugiere un modo de razonamiento con etiquetas think, sin que la informacion disponible lo confirme de forma explicita.

## Capacidades

- Generacion de texto autoregresiva sobre NPU, con bucle de decodificacion gestionado por `dx_open_llm`.
- Razonamiento en modo "thinking" (el nombre del modelo base lo indica; no se detallan capacidades especificas).
- Prefill en bloques de 16 tokens (`prefill_s16`) y decodificacion token a token con contexto configurable (`--ctx 512` en el ejemplo).
- Ejecucion en hardware de bajo consumo: DX-M1 en formato M.2, con `--fast` y `--fast-math` para priorizar velocidad.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni multilingues.

## Casos de uso

- Inferencia en el borde (edge) con restricciones de potencia: el paquete cabe en 1,10 GiB de memoria de decodificacion y 2,06 GiB con prefill, lo que lo hace adecuado para dispositivos que no pueden albergar una GPU pero si una NPU DX-M1 en formato M.2.
- Despliegue en cajas industriales y equipos embebidos: al no requerir CUDA ni librerias de GPU, se puede integrar en sistemas con Linux y el binario `dx_open_llm` compilado en Rust.
- Generacion de texto de baja latencia en el dispositivo: con un TTFT de 451,7 ms y 26,18 tok/s de decodificacion (38,20 ms/tok), el modelo es util para asistentes locales de respuestas cortas.
- Evaluacion de cuantizacion INT8 sobre NPU: el paquete incluye metricas de KL frente al modelo de referencia (0,02003 en WikiText-2 y 0,02484 en chat), lo que permite comparar fidelidad sin reproducir el entrenamiento.
- Prototipado de modelos de razonamiento en entornos sin GPU: el flujo `hf download` + compilacion de `dx-open-runtime` + ejecucion del binario es reproducible y no depende de frameworks como PyTorch o vLLM.
- Investigacion academica sobre despliegue heterogeneo: permite comparar rendimiento en NPU frente a GPU consumer con el mismo modelo base, sin modificar la arquitectura original.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card para DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 1,10 GiB (decode) / 2,06 GiB (con prefill `S = 16`) |
| TTFT | 451,7 ms |
| Velocidad de decodificacion | 26,18 tok/s (38,20 ms/tok) |
| WikiText-2 KL (fidelidad) | 0,02003 (92,7%) |
| Chat KL (fidelidad) | 0,02484 (96,4%) |
| Answer check | 22/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- GPU: no aplica; el paquete esta pensado para la NPU DEEPX DX-M1, no para GPU.
- NPU objetivo: DEEPX DX-M1 en formato M.2.
- Memoria: 1,10 GiB para el grafo de decodificacion y 2,06 GiB adicionales en el escenario de prefill con `S = 16`.
- Runtime: `dx-open-runtime` v0.3.1 (Rust; compilacion con `cargo build --release --locked`).
- Lanzador: binario `dx_open_llm`, que acepta `--pack`, `--graphs`, `--prefill`, `--prefill-dir`, `--ids`, `--ctx`, `--max-new`, `--fast`, `--fast-math`, `--threads` y `--output`.
- Dependencias en Python: `pip install 'tokenizers<1'` para tokenizar el prompt con `tokenizer.json`.
- Latencia y throughput: 451,7 ms de TTFT y 26,18 tok/s (38,20 ms/tok) segun la model card.

## Comparativa con modelos similares

La informacion disponible no incluye una comparativa con el modelo base LiquidAI/LFM2.5-1.2B-Thinking mas alla de las metricas de fidelidad KL, y no se identifican otros empaquetados DXNN de modelos equivalentes en los datos proporcionados.

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-DEEPX | 1,2B | No disponible | DXNN v9 INT8 | DEEPX DX-M1 | lfm1.0 |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,2B | No disponible | No disponible | GPU/CPU | lfm1.0 |

## Limitaciones y advertencias

- Contexto de ejecucion limitado en el ejemplo (`--ctx 512`); no se documenta la longitud de contexto maxima del modelo base.
- No se han publicado datos sobre sesgos, idiomas soportados ni calidad en tareas fuera del conjunto `Answer check` (22/33).
- Riesgo de alucinacion: no evaluado en la model card; el paquete no anade calibracion ni verificacion.
- Dependencia hardware: el paquete solo funciona en NPU DEEPX DX-M1 con `dx-open-runtime` v0.3.1; fuera de ese entorno no es utilizable.
- Licencia `lfm1.0` (etiquetada como `other` en Hugging Face): conviene revisar el archivo `LICENSE` y `NOTICE` antes de uso comercial, ya que la model card remite a ellos.
- Descargas y likes: 0 en el momento de redactar la ficha; el proyecto es comunitario y no oficial de DEEPX.
- Marcas: la model card indica que es un proyecto independiente no afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DX-M1 y DEEPX son marcas de DEEPX Co., Ltd.
- Calidad de la cuantizacion: la fidelidad frente al modelo original es del 92,7% (WikiText-2) y 96,4% (chat) en KL, por lo que se esperan diferencias respecto al modelo de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets e informacion de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST.json: referenciados en la model card dentro del repositorio de Hugging Face.
