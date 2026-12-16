# Xylolabs/LFM2.5-2.6B-DEEPX

## Resumen

LFM2.5-2.6B-DEEPX es un paquete cuantizado a INT8 en formato DXNN v9 del modelo LiquidAI/LFM2.5-2.6B, preparado por Xylolabs para ejecutarse en el acelerador NPU DEEPX DX-M1 mediante el runtime de codigo abierto dx-open-runtime. No se trata de un modelo entrenado desde cero, sino de una conversión de un modelo base de 2.6B parámetros a un formato de despliegue específico para hardware de borde, con pesos en precisión INT8 y grafos de ejecución precompilados.

El objetivo es habilitar la inferencia de un LLM de 2.6B parámetros en un módulo NPU de bajo consumo (DX-M1 en formato M.2), con un footprint de memoria de 2.52 GiB en decodificación y 4.80 GiB con prefill de secuencia 16. El paquete incluye grafos de decodificación y prefill separados, y se distribuye con el runtime en Rust que compila y ejecuta el modelo sobre el hardware DEEPX.

Es relevante ahora porque demuestra el flujo completo de despliegue de un LLM moderno en NPUs de borde con cuantización INT8 y un runtime propio, un nicho en expansión frente a las soluciones basadas en GPU. La licencia es lfm1.0 (upstream), y el proyecto es una iniciativa comunitaria independiente no afiliada a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-2.6B; empaquetado DXNN v9 para NPU DX-M1) |
| Parametros totales | 2.6B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (upstream); cambios de empaquetado en NOTICE |
| Formato de pesos | DXNN v9 (pack + graphs + prefill_s16), librería dxrt |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura interna del modelo base ni sobre su entrenamiento; los datos disponibles se limitan al proceso de cuantización y empaquetado. El modelo base es LiquidAI/LFM2.5-2.6B, referenciado en el commit `7141b56cd465`, y el paquete se genera para el runtime dx-open-runtime en su commit `c0595df1a3b64ea366f1dc179c3c0d321cd18400`.

El empaquetado produce un pack INT8 con grafos de decodificación y un directorio de prefill para secuencia 16 (`prefill_s16`), ejecutables con el binario `dx_open_llm` compilado en Rust. El runtime acepta parámetros como `--ctx 512`, `--max-new 128`, `--fast`, `--fast-math` y `--threads 6`, lo que indica control explícito sobre longitud de contexto, tokens generados y paralelismo de hilos en CPU host. No se detallan innovaciones técnicas del modelo base (atención, decodificación especulativa, etc.) en la información disponible.

## Capacidades

- Generación de texto autoregresiva en modo greedy (el benchmark usa 128-in / 128-out greedy).
- Inferencia en NPU DEEPX DX-M1 con cuantización INT8 y runtime propio (dx-open-runtime).
- Soporte de prefill separado (secuencia 16) para reducir latencia de arranque.
- Ejecución con control de contexto (`--ctx`), longitud máxima de generación (`--max-new`) y número de hilos (`--threads`).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes, visión o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde con NPU: el paquete está diseñado para ejecutarse en un módulo DEEPX DX-M1 M.2, lo que permite desplegar un LLM de 2.6B en hardware de bajo consumo sin GPU, con un footprint de 2.52 GiB en decodificación.
- Asistentes locales embebidos: con un TTFT de 1005.3 ms y 11.52 tok/s en decodificación, es adecuado para aplicaciones interactivas de baja concurrencia donde la privacidad y el consumo energético priman sobre el throughput.
- Prototipado de pipelines de IA en borde: el runtime en Rust y los grafos precompilados permiten integrar el modelo en sistemas embebidos con control fino de contexto y longitud de salida.
- Evaluación de cuantización INT8 en NPU: el paquete incluye métricas de degradación (WikiText-2 KL 0.14360, Chat KL 0.01559) que permiten comparar la fidelidad del modelo cuantizado frente al base.
- Despliegue en entornos sin conectividad: al ser un paquete local con runtime compilable, puede operar en instalaciones aisladas donde no se dispone de GPU ni de servicios en la nube.
- Investigación en runtime de LLM sobre NPU: el código abierto del runtime y los grafos permiten estudiar el rendimiento de decodificación y prefill en hardware DEEPX con parámetros ajustables (`--fast`, `--fast-math`, `--threads`).

## Benchmarks y rendimiento

DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 2.52 GiB decode / 4.80 GiB con prefill `S = 16` |
| TTFT / Decode | 1005.3 ms / 11.52 tok/s (86.79 ms/tok) |
| WikiText-2 / Chat KL | 0.14360 (85.5%) / 0.01559 (94.8%) |
| Answer check | 21/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2; el paquete está compilado específicamente para `dxm1-open 3.2.2`.
- Memoria: footprint de 2.52 GiB en decodificación y 4.80 GiB con prefill de secuencia 16.
- GPU: no aplica; el despliegue es sobre NPU DEEPX, no sobre GPU NVIDIA/AMD.
- Consumer GPU: no disponible; el paquete no está pensado para GPU de consumo.
- Opciones de despliegue: runtime dx-open-runtime (binario `dx_open_llm` compilado en Rust con `cargo build --release`), con parámetros `--pack`, `--graphs`, `--prefill`, `--prefill-dir`, `--ids`, `--ctx`, `--max-new`, `--fast`, `--fast-math`, `--threads`, `--output`.
- Latencia y throughput: TTFT 1005.3 ms y 11.52 tok/s (86.79 ms/tok) en DX-M1 M.2 con 128-in / 128-out greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-DEEPX | 2.6B | no disponible | DXNN v9 INT8 | lfm1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2.5-2.6B | 2.6B | no disponible | safetensors (base) | lfm1.0 | Hugging Face (LiquidAI) |
| Otros modelos de 2-3B en NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- El paquete está atado a hardware y versión de runtime concretos: NPU DEEPX DX-M1 y `dxm1-open 3.2.2`; no es portable a GPU ni a otras NPU sin reconversión.
- La cuantización INT8 introduce degradación medible: WikiText-2 KL 0.14360 (85.5%) y Chat KL 0.01559 (94.8%) frente al modelo base.
- El rendimiento es bajo en términos absolutos (11.52 tok/s, TTFT de 1005.3 ms), adecuado para baja concurrencia pero no para cargas de producción de alto throughput.
- El ejemplo de uso emplea `--ctx 512`, lo que sugiere un contexto efectivo limitado en este empaquetado; la longitud máxima real no está documentada.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- Licencia lfm1.0 (upstream): es responsabilidad del usuario revisar las restricciones de uso comercial del modelo base; el empaquetado añade cambios documentados en NOTICE.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/tree/7141b56cd4650af95c7c7b86983443aed050c96a
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST.json: referenciados en la model card del repositorio de Hugging Face.
