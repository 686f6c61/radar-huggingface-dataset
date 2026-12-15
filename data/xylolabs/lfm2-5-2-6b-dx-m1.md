# Xylolabs/LFM2.5-2.6B-DX-M1

## Resumen

LFM2.5-2.6B-DX-M1 es un paquete de pesos cuantizados en INT8 del modelo LiquidAI/LFM2.5-2.6B, preparado por Xylolabs para su ejecución en el acelerador de borde DEEPX DX-M1 mediante el formato DXNN v9 y el runtime dx-open-runtime. No se trata de un modelo entrenado desde cero, sino de una conversión de un modelo base de 2,6 mil millones de parámetros a un formato específico de NPU orientado a inferencia en dispositivos de borde.

El paquete está pensado para despliegues embebidos con requisitos de memoria reducidos y sin GPU dedicada, empleando cuantización INT8 y un runtime en Rust que compila el binario dx_open_llm. El repositorio ocupa 7,0 GB e incluye los grafos y el pack necesarios para la ejecución, junto con datos de benchmark medidos sobre hardware DX-M1 en formato M.2.

Su relevancia radica en que permite ejecutar un LLM de 2,6B en un NPU de bajo consumo con un footprint de decodificación de 2,52 GiB, lo que habilita casos de uso en edge computing donde no es viable desplegar modelos en GPU. La licencia heredada del modelo base es lfm1.0 (etiquetada como "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM2.5-2.6B; el paquete es una cuantización INT8 en formato DXNN v9 para NPU DEEPX DX-M1) |
| Parametros totales | 2,6 mil millones (según el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea --ctx 512) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face; los pesos permanecen bajo la licencia upstream) |
| Formato de pesos | DXNN v9 (pack y grafos para dx-open-runtime); no se indica safetensors ni GGUF |
| Libreria | dxrt |
| Tamano del repositorio | 7,0 GB |
| Modelo base | LiquidAI/LFM2.5-2.6B (commit 7141b56cd465) |
| Hardware objetivo | DEEPX DX-M1 (M.2) |
| Runtime | dx-open-runtime (Rust, binario dx_open_llm) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base LiquidAI/LFM2.5-2.6B ni su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es el proceso de conversión: Xylolabs empaqueta el modelo base en formato DXNN v9 con cuantización INT8, generando un pack y grafos de ejecución compatibles con el runtime dx-open-runtime para el NPU DEEPX DX-M1.

El paquete incluye grafos de prefill (prefill_s16, con S = 16) y el pack de decodificación. El binario dx_open_llm se compila desde el repositorio dx-open-runtime (rama feat/dx-llm-supergraphs) y se invoca con parámetros como --prefill, --prefill-dir, --ctx, --max-new, --fast, --fast-math y --threads. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva en el NPU DEEPX DX-M1 mediante el runtime dx_open_llm.
- Ejecución con cuantización INT8 y footprint reducido (2,52 GiB en decodificación; 4,80 GiB con prefill S = 16).
- Soporte de prefill por lotes (S = 16) para reducir la latencia de procesamiento de prompts.
- Modo de decodificación codiciosa (greedy) según los benchmarks reportados (128-in / 128-out greedy).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de LLM en dispositivos de borde sin GPU: el paquete está diseñado para ejecutarse en el NPU DEEPX DX-M1 (M.2), lo que permite desplegar un modelo de 2,6B en hardware embebido de bajo consumo con un footprint de decodificación de 2,52 GiB.
- Asistentes locales en kioscos o terminales industriales: al ejecutarse en un NPU dedicado con runtime en Rust, el modelo puede atender consultas de texto en entornos donde no hay acceso a la nube ni GPU.
- Procesamiento de prompts cortos con prefill por lotes: el soporte de prefill S = 16 permite procesar entradas de hasta 16 tokens en paralelo antes de la decodificación, adecuado para consultas breves y comandos.
- Prototipado de pipelines de inferencia en edge con dx-open-runtime: el binario dx_open_llm expone parámetros de contexto (--ctx), longitud máxima (--max-new) y número de hilos (--threads), lo que facilita la integración en aplicaciones de borde.
- Evaluación de cuantización INT8 en NPU: los benchmarks incluidos (WikiText-2 KL, Chat KL, answer check) permiten comparar la fidelidad del paquete cuantizado frente al modelo base en tareas de lenguaje.
- Despliegue en entornos con restricciones de memoria: el footprint de 2,52 GiB en decodificación y 4,80 GiB con prefill S = 16 encaja en dispositivos con memoria limitada donde un modelo de 2,6B en precisión completa no cabría.

## Benchmarks y rendimiento

Datos medidos sobre DEEPX DX-M1 M.2 (dx_open_llm, dxm1-open 3.2.2, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 2,52 GiB decode / 4,80 GiB con prefill S = 16 |
| TTFT / Decode | 1005,3 ms / 11,52 tok/s (86,79 ms/tok) |
| WikiText-2 / Chat KL | 0,14360 (85,5%) / 0,01559 (94,8%) |
| Answer check | 21/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 2,52 GiB en decodificación; 4,80 GiB con prefill S = 16 (según los benchmarks reportados).
- GPU recomendadas: no aplica; el paquete está orientado al NPU DEEPX DX-M1 (M.2).
- Compatibilidad con GPU consumer: no disponible; el formato DXNN v9 y el runtime dx-open-runtime están diseñados para el NPU DEEPX DX-M1, no para GPU convencionales.
- Opciones de despliegue: dx-open-runtime (binario dx_open_llm compilado en Rust desde el repositorio XylolabsInc/dx-open-runtime, rama feat/dx-llm-supergraphs). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1005,3 ms y 11,52 tok/s en decodificación (86,79 ms/tok) sobre DX-M1 M.2 con 128-in / 128-out greedy.
- Requisitos de compilación: cargo build --manifest-path dx-open-runtime/runtime/Cargo.toml --release --bin dx_open_llm.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. El paquete es una cuantización INT8 específica para NPU DEEPX DX-M1, por lo que la comparación natural sería con el modelo base LiquidAI/LFM2.5-2.6B en precisión completa, pero no se han publicado métricas de ese modelo en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-2.6B-DX-M1 | 2,6B (INT8, DXNN v9) | No disponible | lfm1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2.5-2.6B | 2,6B | No disponible | lfm1.0 | Hugging Face (LiquidAI) |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete está ligado al hardware DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU convencionales ni a otros formatos de inferencia sin reconversión.
- La cuantización INT8 introduce pérdida de fidelidad respecto al modelo base, reflejada en los valores de WikiText-2 KL (0,14360) y Chat KL (0,01559).
- El answer check de 21/33 indica que una parte significativa de las respuestas evaluadas no supera la comprobación, lo que sugiere riesgo de errores en tareas de precisión.
- La longitud de contexto no está documentada; el ejemplo de uso emplea --ctx 512, por lo que contextos más largos no están verificados.
- Los idiomas soportados no están documentados.
- La licencia lfm1.0 (etiquetada como "other") impone restricciones que deben revisarse antes de uso comercial; los pesos permanecen bajo la licencia upstream y el empaquetado tiene su propio NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por la comunidad.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar capacidades de razonamiento, código o matemáticas.
- El rendimiento de 11,52 tok/s en decodificación puede ser insuficiente para aplicaciones interactivas de tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/tree/7141b56cd4650af95c7c7b86983443aed050c96a
- Runtime: https://github.com/XylolabsInc/dx-open-runtime (rama feat/dx-llm-supergraphs)
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1/blob/main/BENCHMARKS.md
- MANIFEST: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1/blob/main/MANIFEST
- LICENSE: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1/blob/main/NOTICE
