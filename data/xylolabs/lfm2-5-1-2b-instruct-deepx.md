# Xylolabs/LFM2.5-1.2B-Instruct-DEEPX

## Resumen

LFM2.5-1.2B-Instruct-DEEPX es un empaquetado cuantizado en INT8 del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicado por Xylolabs para su ejecución en el acelerador NPU DEEPX DX-M1 mediante el formato DXNN v9 y el runtime dx-open-runtime. No es un modelo nuevo, sino una conversión optimizada del modelo base de LiquidAI (1.200 millones de parámetros, familia LFM2, orientada a inferencia en el borde) para hardware de bajo consumo.

El paquete incorpora grafos precompilados y un pack de pesos INT8 que permiten ejecutar decodificación a 28,19 tok/s en un módulo DX-M1 M.2 con un footprint de 1,10 GiB en decodificación y 2,06 GiB con prefill de longitud 16. La relevancia radica en que demuestra que un modelo instruct de 1,2B puede desplegarse en NPUs de borde con pérdida de calidad medida (93,2 % de fidelidad KL en WikiText-2 y 95,4 % en chat), lo que habilita casos de uso de IA local en dispositivos sin GPU dedicada.

El proyecto es una iniciativa comunitaria independiente, no afiliada a DEEPX Co., Ltd. Los pesos subyacentes mantienen la licencia upstream lfm1.0; el empaquetado añade avisos propios en el fichero NOTICE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (modelo base LiquidAI/LFM2.5-1.2B-Instruct); empaquetado como DXNN v9 para NPU DEEPX DX-M1 |
| Parámetros totales | 1,2 B (modelo base) |
| Parámetros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantización | INT8 (pack DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (upstream); empaquetado con NOTICE adicional |
| Formato de pesos | Pack DXNN v9 (grafos + pesos INT8) para dx-open-runtime; no safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-1.2B-Instruct, de la familia LFM2 de LiquidAI, con 1.200 millones de parámetros y ajuste instructivo. La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, datos de entrenamiento, número de tokens, uso de RLHF/DPO ni innovaciones técnicas concretas), por lo que esos datos deben consultarse en la model card del modelo upstream.

El empaquetado DEEPX consiste en una cuantización INT8 del modelo base (commit `b9d816ab510f`) compilada a DXNN v9 para el acelerador DX-M1, acompañada de grafos de prefill (`prefill_s16`) y un manifiesto. El runtime dx-open-runtime (Rust, binario `dx_open_llm`) ejecuta el pack con soporte de `--fast` y `--fast-math`. La calidad de la cuantización se evalúa mediante divergencia KL frente al modelo original: 0,01501 (93,2 %) en WikiText-2 y 0,05048 (95,4 %) en chat.

## Capacidades

- Generación de texto e instrucciones en inglés (idiomas no especificados en la información disponible).
- Razonamiento y respuesta conversacional propia de un modelo instruct.
- Ejecución en NPU de borde DEEPX DX-M1 con decodificación a 28,19 tok/s.
- Prefill optimizado para secuencias cortas (S = 16 en el benchmark).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 1,10 GiB de footprint en decodificación sobre un módulo DX-M1 M.2, lo que permite desplegar un asistente conversacional en hardware embebido sin GPU.
- Procesamiento de prompts cortos en tiempo real: con TTFT de 428,8 ms y prefill S = 16, es adecuado para interacciones de baja latencia en aplicaciones de borde como electrodomésticos inteligentes o terminales industriales.
- Clasificación y extracción de información en flujo: la fidelidad KL del 95,4 % en chat indica que las respuestas mantienen la distribución del modelo original, útil para tareas de resumen y extracción estructurada.
- Prototipado de pipelines de IA en NPU: el runtime dx-open-runtime y el formato DXNN permiten integrar el modelo en aplicaciones Rust con control fino de contexto (`--ctx`) y longitud de generación (`--max-new`).
- Evaluación de cuantización INT8 en hardware específico: el pack incluye BENCHMARKS.md y MANIFEST.json, lo que facilita reproducir métricas de calidad y rendimiento en DX-M1.
- Investigación en despliegue de LLM en aceleradores de bajo consumo: sirve como referencia para comparar cuantización INT8 en NPU frente a GPU en modelos de 1,2B.

## Benchmarks y rendimiento

Resultados publicados en la model card para DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128 de entrada / 128 de salida, greedy, mediana de 10 ejecuciones):

| Métrica | Valor |
|---|---|
| Footprint | 1,10 GiB decodificación / 2,06 GiB con prefill S = 16 |
| TTFT / Decode | 428,8 ms / 28,19 tok/s (35,47 ms/tok) |
| WikiText-2 / Chat KL | 0,01501 (93,2 %) / 0,05048 (95,4 %) |
| Answer check | 23/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,10 GiB en decodificación y 2,06 GiB con prefill S = 16 (footprint del pack en DX-M1).
- Hardware objetivo: NPU DEEPX DX-M1, en formato módulo M.2.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para ejecución con llama.cpp, vLLM, Ollama o TGI: el formato DXNN v9 es específico de dx-open-runtime.
- Despliegue: compilación del binario `dx_open_llm` desde dx-open-runtime (Rust, commit `c0595df1a3b64ea366f1dc179c3c0d321cd18400`) y ejecución con `--pack`, `--graphs`, `--prefill`, `--prefill-dir`, `--ctx`, `--max-new`, `--threads`.
- Latencia y throughput: TTFT 428,8 ms y 28,19 tok/s en DX-M1 M.2 con configuración greedy y 128/128 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-DEEPX | 1,2 B | no disponible | 28,19 tok/s en DX-M1; KL 93,2 % / 95,4 % | lfm1.0 | Hugging Face (pack DXNN) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2 B | no disponible | referencia upstream | lfm1.0 | Hugging Face |
| Otros modelos de 1,2B en NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El pack solo es ejecutable en hardware DEEPX DX-M1 con dx-open-runtime; no es portable a GPU ni a runtimes estándar (llama.cpp, vLLM, Ollama, TGI).
- La cuantización INT8 introduce pérdida de calidad medible: 93,2 % de fidelidad KL en WikiText-2 y 95,4 % en chat, y 23/33 en answer check.
- La licencia lfm1.0 puede imponer restricciones de uso comercial; debe revisarse el fichero LICENSE upstream y el NOTICE del empaquetado.
- No se documentan idiomas soportados ni longitud de contexto máxima; el ejemplo usa contexto 512, lo que sugiere ventanas cortas en la práctica.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Riesgo de alucinación propio de un modelo de 1,2B: adecuado para tareas acotadas, no para razonamiento complejo o generación de código en producción sin validación.
- No se documenta soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST.json (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Aviso de empaquetado: NOTICE (en el repositorio de Hugging Face)
