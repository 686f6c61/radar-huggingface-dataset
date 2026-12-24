# Xylolabs/LFM2.5-1.2B-Thinking-DX-M1

## Resumen

LFM2.5-1.2B-Thinking-DX-M1 es un empaquetado cuantizado en INT8 del modelo LiquidAI/LFM2.5-1.2B-Thinking, preparado por Xylolabs para ejecutarse en el acelerador de IA de borde DEEPX DX-M1 mediante el formato DXNN v9 y el runtime dx-open-runtime. El modelo original es un modelo de razonamiento ("thinking", con etiquetas think) de 1.2B parametros desarrollado por Liquid AI, pensado para tareas de razonamiento paso a paso en entornos con recursos limitados.

El problema que resuelve este paquete es la ejecucion de un modelo de razonamiento de 1.2B en hardware NPU de borde sin GPU dedicada: el pack incluye grafos precompilados, tokenizer y pesos cuantizados, y se distribuye como un repositorio de 3.0 GB. Es relevante ahora porque permite desplegar inferencia de razonamiento con un footprint de decodificacion de solo 1.10 GiB en una placa M.2 (DX-M1), con un throughput medido de 26.18 tok/s y un TTFT de 451.7 ms.

Al tratarse de una cuantizacion de un modelo existente, las especificaciones de arquitectura, contexto e idiomas heredan las del modelo base; no se han publicado en la informacion disponible datos especificos del modelo base mas alla de su identificador y su licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM2.5-1.2B-Thinking; pack DXNN v9) |
| Parametros totales | 1.2B (segun nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ejemplo de uso del pack con `--ctx 512`) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (license_name), con cambios de empaquetado bajo NOTICE |
| Formato de pesos | DXNN v9 (pack + grafos); no safetensors ni GGUF |

| Parametro adicional | Valor |
|---|---|
| Hardware objetivo | DEEPX DX-M1 (M.2) |
| Formato del pack | DXNN v9 con `pack/`, `graphs/` y `prefill_s16/` |
| Footprint | 1.10 GiB en decodificacion; 2.06 GiB con prefill `S = 16` |
| Libreria | dxrt |
| Runtime | dx-open-runtime v0.3.1 |
| Modelo base (commit) | LiquidAI/LFM2.5-1.2B-Thinking, revision `fa4681e33c27` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (transformer denso, MoE, hibrido, etc.), ni datos de entrenamiento como numero de tokens, composicion del dataset, RLHF o DPO. El nombre del modelo base indica que se trata de un modelo de 1.2B de parametros con modo de razonamiento ("Thinking"), lo que implica generacion de una traza de razonamiento antes de la respuesta (etiquetas think).

La innovacion tecnica de este repositorio es el empaquetado y la cuantizacion: un pack INT8 DXNN v9 compilado para la NPU DX-M1, con grafos separados para prefill y decodificacion y un directorio `prefill_s16` para prefill con secuencia de 16. Los cambios de empaquetado respecto al modelo original estan documentados en NOTICE. El modelo se distribuye como un proyecto de comunidad independiente y no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think) heredado del modelo base.
- Razonamiento paso a paso en tareas de respuesta corta y check de respuestas (se reporta Answer check 22/33 en la benchmark del autor).
- Ejecucion en NPU de borde DX-M1 en formato INT8 con runtime Cargo `dx_open_llm`.
- Soporte de plantilla de chat: el autor indica que, para respuesta de chat, hay que aplicar la plantilla de chat del modelo antes de codificar.
- Prefill y decodificacion chunked disponibles (`--prefill`, `--prefill-dir`, `--ctx`, `--max-new`).
- Capacidades de tool calling, function calling, agentes, vision, audio y multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en hardware de borde: el pack se ejecuta en una tarjeta DX-M1 M.2 con 1.10 GiB de footprint en decodificacion, lo que permite razonamiento local en dispositivos sin GPU.
- Respuesta a preguntas con razonamiento: el modo thinking del modelo base es adecuado para preguntas de dominio acotado donde se requiere una cadena de razonamiento antes de responder.
- Despliegue integrado en Linux de borde con runtime Cargo: el flujo `dx_open_llm` admite `--ctx 512 --max-new 128 --threads 6`, util para generacion de respuestas de longitud moderada en placas embebidas.
- Prototipado de aplicaciones de razonamiento en hardware de bajo consumo: el prefill chunked (`S = 16`) y el TTFT medido de 451.7 ms permiten construir front-ends interactivos con latencias inferiores a un segundo para el primer token.
- Evaluacion de cuantizacion INT8 en NPU: el autor publica metricas de WikiText-2 y Chat KL (92.7% y 96.4% de retencion respectivamente), utiles para validar la calidad del pack antes de producción.
- Despliegue de modelos base alternativos: los cambios de empaquetado se documentan en NOTICE, por lo que este repo sirve como referencia de como empaquetar modelos LFM2.5 para DX-M1 con dx-open-runtime.

## Benchmarks y rendimiento

Datos publicados por el autor en el repositorio (DX-M1 M.2, `dx_open_llm`, `dxm1-open 3.2.2`, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint (decode) | 1.10 GiB |
| Footprint (prefill S=16) | 2.06 GiB |
| TTFT | 451.7 ms |
| Velocidad de decodificacion | 26.18 tok/s (38.20 ms/tok) |
| WikiText-2 (retencion) | 0.02003 (92.7%) |
| Chat KL (retencion) | 0.02484 (96.4%) |
| Answer check | 22/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos en el repositorio.

## Requisitos de hardware

- Hardware objetivo: DEEPX DX-M1 en formato M.2; no esta pensado para GPU de consumo ni para CPU generica con este formato DXNN.
- Memoria: footprint de 1.10 GiB en decodificacion y 2.06 GiB con prefill `S = 16`; el repositorio ocupa 3.0 GB.
- GPU recomendadas: no aplica; la ejecucion es sobre NPU DEEPX DX-M1.
- Opcion de despliegue: dx-open-runtime v0.3.1 (compilacion con Cargo, binario `dx_open_llm`) y guia del Model Zoo de Xylolabs.
- Runtime de ejemplo: `--ctx 512 --max-new 128 --fast --fast-math --threads 6`.
- Latencia y throughput: TTFT de 451.7 ms y 26.18 tok/s medidos a 128 tokens de entrada y 128 de salida.
- Dependencia de tokenizacion: libreria `tokenizers<1` para codificar prompt con `tokenizer.json` del pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Hardware |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-DX-M1 (este) | 1.2B | No disponible | lfm1.0 | DXNN v9 INT8 | DEEPX DX-M1 |
| LiquidAI/LFM2.5-1.2B-Thinking | 1.2B | No disponible | lfm1.0 | No disponible en la informacion | GPU / CPU (no confirmado) |

No se dispone de informacion suficiente para comparar con modelos de terceros de tamano o tarea similares; la unica comparacion directa es con el modelo base, del que este pack es cuantizacion INT8.

## Limitaciones y advertencias

- El modelo depende exclusivamente del runtime dx-open-runtime y del hardware DX-M1; no es portable a llama.cpp, vLLM, TGI ni Ollama en su formato DXNN.
- La cuantizacion a INT8 introduce perdida de calidad: WikiText-2 0.02003 (92.7% de retencion) y Chat KL 0.02484 (96.4%).
- El Answer check es 22/33, lo que indica un porcentaje significativo de respuestas incorrectas en el banco de pruebas del autor.
- El ejemplo de uso emplea `--ctx 512`, por lo que el contexto efectivo recomendado con este pack es corto; la longitud de contexto maxima del modelo base no esta publicada.
- La licencia lfm1.0 impone restricciones de uso comercial; es necesario revisar LICENSE antes de uso en produccion. Los cambios de empaquetado se documentan en NOTICE.
- No se ha publicado informacion sobre sesgos del modelo, idiomas soportados ni riesgo de alucinacion mas alla de lo inherente al modo de razonamiento.
- Proyecto de comunidad independiente; no afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.
- El aviso del modelo base indica que se debe aplicar la plantilla de chat antes de codificar el prompt; usar el tokenizer sin plantilla de chat puede degradar la calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Revision base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-deepx/
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Repositorio de tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks y manifiesto: BENCHMARKS.md y MANIFEST.json dentro del repositorio
