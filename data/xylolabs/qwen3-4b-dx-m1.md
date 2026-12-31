# Xylolabs/Qwen3-4B-DX-M1

## Resumen

Qwen3-4B-DX-M1 (también empaquetado como Qwen3-4B-DEEPX) es una cuantización INT8 en formato DXNN v9 del modelo Qwen/Qwen3-4B, empaquetada por Xylolabs para su ejecución sobre el acelerador NPU DEEPX DX-M1 mediante el runtime dx-open-runtime y la librería dxrt. No es un modelo entrenado desde cero, sino un pack de pesos y grafos de inferencia optimizados para hardware de borde: la arquitectura subyacente es la del transformer Qwen3-4B (4.000 millones de parámetros, atención con sesgo causal y modo de razonamiento con etiquetas think en el prompt).

El problema que resuelve es la ejecución de un LLM de 4B con calidad cercana a FP32 sobre una NPU de bajo consumo (DX-M1 en formato M.2 PCIe 3.0 x4), sin depender de GPU dedicada. En las mediciones publicadas por el autor, el pack alcanza 7,9 tokens/s en decodificación (build principal) y hasta 11,1 tokens/s en la variante `t6/`, con un primer token en 1,4–1,6 s, ocupando entre 2,83 y 3,76 GiB de memoria en la tarjeta y manteniendo una divergencia KL de 0,0096 frente a FP32 en WikiText-2.

Es relevante ahora por su enfoque de cuantización híbrida (8-bit en el build principal, mayoritariamente 6-bit en `t6/`) y por publicar métricas de fidelidad (KL y top-1) además de rendimiento, algo poco habitual en packs para NPU. El repositorio ocupa 16,1 GB y se distribuye con Apache 2.0, aunque el proyecto es una iniciativa comunitaria independiente no afiliada a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B base), con sesgo causal y modo de razonamiento; empaquetado como grafos DXNN v9 |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de ejecución usan `--ctx 512`) |
| Tipos de cuantizacion | INT8 (build principal, grafos 8-bit); build `t6/` mayoritariamente 6-bit |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 (pesos bajo la licencia upstream; cambios de empaquetado en NOTICE) |
| Formato de pesos | Pack DXNN (dxrt): directorios `pack/`, `graphs/` y `prefill_s16/`; tokenizer.json incluido. No se distribuye como safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B original: un transformer denso de 4B parámetros con atención por query-key con sesgo causal y soporte de modo de razonamiento mediante etiquetas think en la plantilla de chat. El pack no aporta entrenamiento nuevo; el autor cuantiza los pesos del checkpoint `Qwen/Qwen3-4B` (revisión `1cfa9a7208912126459214e8b04321603b3df60c`) a INT8 y compila grafos DXNN v9 para la NPU DEEPX DX-M1, con un segundo conjunto de grafos (`t6/`) de mayor compresión.

La innovación técnica destacable es la doble configuración con compromiso explícito entre velocidad y fidelidad: el build principal es más preciso (un tercio de la KL en WikiText-2 respecto a `t6/`) y tiene un primer token más temprano, mientras que `t6/` decodifica aproximadamente un 40 % más rápido. En cuanto a gestión de memoria, el build principal necesita 3,76 GiB para los grafos de decodificación y realiza swap tras el primer token al cargar los grafos de prompt (3,2 s), mientras que `t6/` cabe en 2,91 GiB sin swap. El detalle de cuantización (algoritmo, calibración, número de tokens de entrenamiento del modelo base) no está disponible en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo chain-of-thought mediante etiquetas think en la plantilla de chat, como muestra el ejemplo de quickstart.
- Capacidad de seguir instrucciones con plantilla ChatML (`<|im_start|>user ... <|im_end|>`).
- Decodificación greedy determinista en los benchmarks publicados (128 tokens greedy sobre 128 de prompt).
- Inferencia con KV-cache gestionado por el runtime (`--ctx`, `--max-new`) y prefill separado mediante grafos de prefill (`prefill_s16`).
- Capacidades de código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada para este pack; dependen de las capacidades del Qwen3-4B original, pero el autor no documenta su funcionamiento sobre DX-M1.
- Soporte multilingüe: no disponible en la información proporcionada.
- Aceleración opcional con `--fast` y `--fast-math`, y control de threads (`--threads`) y spin (`--spin-us`) en el runtime.

## Casos de uso

- Asistente conversacional local en hardware de borde: el pack ejecuta un 4B con 512 tokens de contexto a 7,9–11,1 tokens/s sobre una NPU DX-M1 de bajo consumo, suficiente para chat interactivo en dispositivos embebidos o gateways sin GPU.
- Prototipado de aplicaciones LLM en PC con NPU: los scripts de instalación (`install.sh --prebuilt`) y el runtime dx-open-runtime permiten desplegar el modelo en Ubuntu x86-64 con AVX2/FMA y validar prompts de chat con `dx_open_llm`.
- Despliegue con restricciones térmicas: el benchmark publicado mide desde ≤ 70 °C en un M.2 PCIe 3.0 x4 con Ryzen 5 9600X, lo que lo hace adecuado para cajas compactas o fanless donde una RTX no cabe.
- Selección entre precisión y latencia: para aplicaciones sensibles a la fidelidad (por ejemplo, extracción de respuestas sobre datos de dominio) se usa el build principal (KL 0,0096 en WikiText-2); para streaming donde prima el throughput se usa `t6/` (KL 0,0296, 11,1 tokens/s).
- Evaluación de cuantizaciones para pipelines de NPU: el pack sirve como referencia reproducible de cuantización INT8/6-bit con métricas de divergencia frente a FP32, útil para investigadores que comparan esquemas de compresión en hardware de borde.
- Integración en agentes de despliegue: la model card proporciona un prompt para agentes de código ("Slowstart for humans") que automatiza la instalación del runtime y la descarga vía `hf download`, útil en entornos de CI de provisionamiento de dispositivos.
- Banchmarking propio de hardware DX-M1: permite reproducir las métricas de decode, time-to-first-token y uso de memoria de la tarjeta con un script terciario reproducible.

## Benchmarks y rendimiento

DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`: 128 tokens de prompt, 128 tokens greedy, partiendo de ≤ 70 °C. KL y top-1 frente a FP32 sobre 4.088 filas de WikiText-2 y 314 filas de chat (firmware 2.7.6). Velocidades de `t6/` con firmware 2.8.1 y `dx_open_llm` v0.6.0; del build principal con firmware 2.7.6.

| Metric | Main build | `t6/` |
| --- | ---: | ---: |
| Decode | 7.9 tokens/s (125.9 ms) | 11.1 tokens/s (89.9 ms) |
| Time to first token | 1.4 s | 1.6 s |
| WikiText-2 KL / top-1 | 0.0096 / 96.5% | 0.0296 / 93.0% |
| Chat KL / top-1 | 0.0123 / 95.2% | 0.0204 / 93.3% |
| Answers (BF16: 29/33) | 29/33 | 29/33 |
| Card memory, decode graphs | 3.76 GiB, 8-bit | 2.83 GiB, mostly 6-bit |
| Card memory with prompt graphs | swap after first token, 3.2 s | 2.91 GiB, no swap |

## Requisitos de hardware

- VRAM equivalente: 3,76 GiB de memoria en la tarjeta DX-M1 para el build principal (grafos 8-bit) y 2,83–2,91 GiB para `t6/` (mayoritariamente 6-bit). El repo completo ocupa 16,1 GB en disco.
- GPU/NPU: DEEPX DX-M1 en formato M.2 PCIe 3.0 x4, con el driver `dxm1-open` (versión 3.2.2 en los benchmarks) y `dx-open-runtime` v0.7.4.
- CPU y sistema: Ubuntu 26.04 x86-64 con AVX2/FMA; el benchmark usa un Ryzen 5 9600X. No se puede ejecutar en GPU consumer (RTX 4090, etc.) porque los pesos están en formato DXNN, no en safetensors ni GGUF.
- Despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI. La única vía documentada es `dx_open_llm` con los packs `model/pack` y `model/graphs`, o `model/t6/...` para la variante rápida.
- Latencia y throughput: 7,9 tokens/s (125,9 ms por token) en el build principal y 11,1 tokens/s (89,9 ms) en `t6/`; primer token en 1,4 s y 1,6 s respectivamente; 3,2 s de swap tras el primer token al cargar grafos de prompt en el build principal.
- Memoria de host: el runtime requiere Python con `tokenizers<1` para el tokenizador y la CLI `dx_open_llm`; no se publica el consumo de RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-DX-M1 (este pack) | 4B denso, INT8/6-bit | No disponible (ejemplos con 512) | 7,9–11,1 tok/s en DX-M1; KL 0,0096–0,0296 frente a FP32 | Apache 2.0 | Hugging Face, librería dxrt |
| Qwen/Qwen3-4B (upstream) | 4B denso, BF16 | No disponible en la información proporcionada | Referencia FP32/BF16 citada en el pack (29/33 en respuestas) | Apache 2.0 | Hugging Face |
| Otros packs INT8 para NPU de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa solo es posible contra el modelo base Qwen/Qwen3-4B, ya que el pack no publica comparativas con otras cuantizaciones de 4B ni con modelos alternativos de borde. Una comparación con cuantizaciones GGUF/llama.cpp sería pertinente por categoría (4B en hardware de bajo consumo), pero no hay datos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware y del runtime: sin una NPU DEEPX DX-M1 y `dxm1-open`/`dx-open-runtime`, los pesos no son utilizables; no hay exportación a GGUF, safetensors ni formatos de GPU.
- Sesgos: no hay información publicada sobre sesgos del pack; hereda los del Qwen3-4B original, no documentados en esta ficha.
- Alucinación: es un modelo de 4B cuantizado a 8/6 bits; la degradación medida es KL 0,0096–0,0296 frente a FP32 y top-1 de 93,0–96,5 % en WikiText-2, por lo que hay pérdida de fidelidad respecto al modelo original, especialmente en `t6/`.
- Contexto limitado en la práctica: los ejemplos usan `--ctx 512`; no se documenta la longitud máxima soportada por los grafos del pack.
- Idioma: los idiomas soportados no están declarados en el repositorio; no se garantiza un comportamiento multilingüe verificado sobre esta cuantización.
- Licencia: los pesos siguen Apache 2.0 (upstream), pero los cambios de empaquetado se rigen por el NOTICE del proyecto; conviene revisarlo antes de uso comercial.
- Memoria y swap: el build principal hace swap tras el primer token al cargar grafos de prompt, con 3,2 s de penalización; en entornos con requisitos estrictos de latencia inicial, considerar `t6/`.
- Afiliación: proyecto comunitario independiente; no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd. DEEPX y DX-M1 son marcas de DEEPX.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-14 y actualizado el 2026-12-29; la documentación de benchmarks remite a BENCHMARKS.md y a versiones fijadas de firmware y runtime, lo que puede romper la reproducibilidad en el futuro.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-DX-M1
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Revisión del checkpoint base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Script de instalación del runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Instalador de uv: https://astral.sh/uv/0.14.0/install.sh
- Detalles de benchmarks (referenciados en la card, no enlazados): BENCHMARKS.md
