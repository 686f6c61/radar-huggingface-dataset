# Xylolabs/Qwen3-1.7B-DX-M1

## Resumen

Xylolabs/Qwen3-1.7B-DX-M1 es una cuantizacion de 6 bits (formato DXNN) del modelo Qwen3-1.7B de Alibaba, empaquetada especificamente para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime` y la libreria `dxrt`. El objetivo es desplegar un LLM de 1.7B parametros en hardware de borde (edge) con aceleracion NPU, dejando en el host las operaciones de embeddings, normalizacion, RoPE, atencion sobre la cache KV y muestreo, mientras la NPU ejecuta las proyecciones y la LM head.

El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado para entornos Linux con el driver `dxm1-open`. La informacion disponible indica una velocidad de decodificacion de 23.9 tok/s en una DX-M1 M.2 sobre PCIe 3.0 x4 con un Ryzen 5 9600X, y una ventana de contexto limitada a 1,024 tokens en esta configuracion.

Es relevante ahora porque muestra el patron emergente de cuantizaciones especificas para NPUs de borde (no genericas como GGUF o AWQ), con grafos compilados y un runtime propio, lo que permite evaluar si un LLM pequeno puede ejecutarse de forma local en hardware dedicado con latencias interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B); grafos DXNN para NPU DX-M1 |
| Parametros totales | 1.7B (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1,024 tokens (limite explicito en la configuracion de uso) |
| Tipos de cuantizacion | W6 (6 bits) en grafos DXNN; grafos de prefill en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN propios (`graphs/`, `prefill_s16/`) + `pack/` (tokenizer y ficheros auxiliares) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-1.7B original, no un entrenamiento nuevo. La arquitectura subyacente es un transformer decoder-only de 1.7B parametros, con la particularidad de que el despliegue se reparte entre NPU y host: la NPU DX-M1 ejecuta las proyecciones lineales y la LM head a 6 bits (W6), mientras el host se encarga de embeddings, capas de normalizacion, RoPE, atencion sobre la cache KV y el muestreo. Se incluyen ademas grafos de prefill cuantizados a INT8 (`prefill_s16/`) para acelerar el procesamiento del prompt.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre tecnicas de alineacion como RLHF o DPO, ya que corresponden al modelo base Qwen3-1.7B y no se detallan en la informacion proporcionada. La innovacion tecnica destacable es el pipeline de compilacion a grafos DXNN especificos para la NPU DX-M1, con 103 grafos de decodificacion y 112 de prompt, y un reparto explicito de operaciones entre dispositivo y host.

## Capacidades

- Generacion de texto autoregresiva en el modelo base Qwen3-1.7B (razonamiento, codigo, matematicas y conversacion generica, segun el modelo original).
- Ejecucion acelerada en NPU DX-M1 para proyecciones y LM head, con decodificacion de 23.9 tok/s en la configuracion medida.
- Soporte de prefill acelerado con grafos INT8 (`prefill_s16/`).
- Capacidades de tool calling, agentes o modo thinking: no disponibles en esta cuantizacion, ya que el contexto se limita a 1,024 tokens y no se documentan en la model card.
- Capacidades multilingues: no disponibles (los idiomas no estan documentados en la ficha).

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo puede ejecutarse integramente en una NPU DX-M1 de bajo consumo, gestionando conversaciones cortas de hasta 1,024 tokens, adecuado para asistentes embebidos o kioscos.
- Clasificacion y extraccion de informacion en tiempo real: con 23.9 tok/s de decodificacion y un TTFT de 634 ms, es viable para tareas de resumen corto, etiquetado o extraccion de campos en flujos de produccion local.
- Prototipado de pipelines de IA en hardware DEEPX: sirve como referencia para validar el runtime `dx-open-runtime` y el driver `dxm1-open` antes de portar modelos mayores.
- Evaluacion de cuantizacion W6 en NPU: util para investigadores que comparan la fidelidad de la cuantizacion (KL de 0.0304 en WikiText-2, top-1 del 92.6%) frente a BF16.
- Procesamiento offline en entornos sin GPU: al no requerir GPU dedicada, encaja en equipos industriales o embebidos con Linux y una NPU DX-M1 en formato M.2.
- Benchmarking de NPUs de borde: la configuracion documentada (Ryzen 5 9600X, PCIe 3.0 x4, <= 70 °C) permite reproducir comparativas de throughput y latencia entre aceleradores.

## Benchmarks y rendimiento

Resultados publicados en la model card para DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, <= 70 °C; prompt de 128 tokens de WikiText-2 + 128 tokens greedy (media de 5 ejecuciones):

| Metrica | Valor |
|---|---|
| Decode | 23.9 tok/s (41.82 ms/tok) |
| TTFT | 634 ms |
| Grafos NPU | 2.53 GiB (103 decode, 112 prompt) |
| WikiText-2 KL / top-1 | 0.0304 / 92.6% |
| Chat KL / top-1 | 0.0114 / 97.4% |
| Answer check | 30/33 (BF16: 29/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4) con driver `dxm1-open` sobre Linux.
- Memoria para grafos NPU: 2.53 GiB en la configuracion documentada.
- Tamano del repositorio: 5.8 GB (incluye grafos de decodificacion, prefill INT8 y el pack del tokenizer).
- GPU dedicada: no requerida; el modelo esta disenado para ejecutarse en la NPU DX-M1 con el host realizando atencion y muestreo.
- Despliegue: mediante `dx_open_llm` compilado desde `dx-open-runtime` (Rust, `cargo build --release`), con los grafos y el pack descargados desde Hugging Face.
- Latencia y throughput: TTFT de 634 ms y 23.9 tok/s de decodificacion en la configuracion de referencia (Ryzen 5 9600X, `--threads 6 --fast --spin-us 2000`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-DX-M1 | 1.7B | 1,024 | Grafos DXNN (W6) + pack | Apache 2.0 | Hugging Face, runtime `dx-open-runtime` |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en esta ficha | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF de Qwen3-1.7B | 1.7B | segun runtime | GGUF | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al modelo base y a cuantizaciones genericas; no se dispone de datos de otros modelos compilados para NPU DX-M1 en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1,024 tokens: no apto para tareas que requieran ventanas largas, RAG extenso o conversaciones multi-turno largas.
- Cuantizacion W6: introduce perdida de fidelidad frente a BF16 (KL de 0.0304 en WikiText-2), aunque en la prueba de respuesta el modelo cuantizado obtiene 30/33 frente a 29/33 en BF16.
- Dependencia fuerte de hardware y software: requiere NPU DEEPX DX-M1, driver `dxm1-open` y compilacion del runtime `dx-open-runtime` en Linux; no es portable a GPU o CPU sin recompilar.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue en esta cuantizacion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Riesgo de alucinacion inherente a un modelo de 1.7B, no mitigado especificamente en esta ficha.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar `NOTICE` y `LICENSE` del repositorio para obligaciones de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
