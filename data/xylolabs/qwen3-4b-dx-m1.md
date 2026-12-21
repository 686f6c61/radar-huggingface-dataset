# Xylolabs/Qwen3-4B-DX-M1

## Resumen

Qwen3-4B-DX-M1 es un paquete de pesos cuantizados en INT8 del modelo Qwen/Qwen3-4B, publicado por Xylolabs en formato DXNN v9 para su ejecución en el acelerador NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No se trata de un modelo entrenado desde cero, sino de una conversión (quantized) del modelo base de Qwen, empaquetada específicamente para hardware de borde (edge NPU) con el objetivo de habilitar inferencia local de un LLM de 4B parámetros en un dispositivo M.2 de bajo consumo.

El paquete incluye grafos precompilados y un pack de pesos de aproximadamente 10,3 GB en el repositorio, con un footprint de ejecución declarado de 3,76 GiB en decodificación y 7,16 GiB con prefill de longitud 16. Su relevancia radica en que demuestra la viabilidad de ejecutar Qwen3-4B en NPUs de borde con cuantización INT8 y métricas de fidelidad frente al modelo original (KL de 0,00959 en WikiText-2, es decir, 96,5 % de fidelidad).

La ficha se basa en la información disponible en Hugging Face y en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; detalles internos del base no disponibles en la ficha) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 pack + grafos precompilados (librería `dxrt`) |

## Arquitectura y entrenamiento

El modelo es una cuantización INT8 del Qwen/Qwen3-4B original (commit `1cfa9a720891`), empaquetada como DXNN v9 para el NPU DEEPX DX-M1. La cuantización se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs (según la referencia en la model card), lo que sugiere un esquema de cuantización post-entrenamiento basado en GPTQ. El paquete incluye pesos, grafos de inferencia y un directorio de prefill (`prefill_s16`) para acelerar la fase de prefill con longitud 16.

No se dispone de información sobre el entrenamiento del modelo base en esta ficha (número de tokens, composición del dataset, RLHF/DPO). El modelo base Qwen3-4B es un transformer decoder-only de 4B parámetros; la conversión a DXNN v9 no modifica la arquitectura, solo el formato y la precisión numérica de los pesos para su ejecución en la NPU.

## Capacidades

- Generación de texto en el modelo base Qwen3-4B (capacidades heredadas del original; no se detallan en la model card).
- Razonamiento, código y matemáticas: capacidades propias de Qwen3-4B, no verificadas específicamente en esta cuantización.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponibles; la model card no menciona modos de pensamiento ni etiquetas think.
- Ejecución en NPU DEEPX DX-M1 mediante `dx-open-runtime` (binario `dx_open_llm`).

## Casos de uso

- Inferencia local en dispositivos de borde con NPU DEEPX DX-M1: el paquete está diseñado para ejecutarse en un acelerador M.2 de bajo consumo, lo que permite desplegar un LLM de 4B en equipos sin GPU dedicada.
- Asistentes embebidos en kioscos o dispositivos industriales: con un footprint de 3,76 GiB en decodificación, el modelo cabe en memoria de un sistema embebido con NPU DX-M1 y puede atender consultas locales sin conexión a la nube.
- Procesamiento de texto en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre la NPU, los datos no salen del dispositivo, lo que es adecuado para aplicaciones sanitarias o industriales con datos sensibles.
- Prototipado de pipelines de IA en borde: el runtime `dx-open-runtime` y el ejemplo de uso con `--ids prompt.ids --ctx 512 --max-new 128` permiten integrar el modelo en scripts de generación por lotes.
- Evaluación de cuantización INT8 en hardware específico: las métricas de fidelidad (KL de 0,00959 en WikiText-2 y 0,01233 en Chat) permiten comparar el impacto de la cuantización frente al modelo original en tareas de generación.
- Investigación en despliegue de LLMs en NPUs: el paquete sirve como referencia reproducible (con `MANIFEST.json` y `BENCHMARKS.md`) para estudiar el rendimiento de Qwen3-4B en aceleradores de borde.

## Benchmarks y rendimiento

Datos publicados en la model card para DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 3,76 GiB decode / 7,16 GiB con prefill S=16 |
| TTFT / Decode | 1434,4 ms / 7,94 tok/s (125,90 ms/tok) |
| WikiText-2 KL | 0,00959 (96,5 %) |
| Chat KL | 0,01233 (95,2 %) |
| Answer check | 29/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,76 GiB en decodificación y 7,16 GiB con prefill S=16 (footprint declarado en la model card).
- GPU recomendadas: no aplica; el paquete está diseñado para NPU DEEPX DX-M1 (formato M.2).
- Cabe en consumer GPU: no disponible; el formato DXNN v9 es específico para DX-M1 y no es directamente ejecutable en GPU convencionales.
- Opciones de despliegue: `dx-open-runtime` (binario `dx_open_llm`, compilado con Cargo/Rust) sobre DEEPX DX-M1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1434,4 ms y 7,94 tok/s en decodificación (125,90 ms/tok) según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-DX-M1 (este) | 4B (INT8) | no disponible | 7,94 tok/s en DX-M1; KL 0,00959 | Apache 2.0 | Hugging Face, formato DXNN v9 |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face, safetensors |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo; no se dispone de datos de rendimiento de alternativas en el mismo hardware DX-M1.

## Limitaciones y advertencias

- El paquete es específico para el NPU DEEPX DX-M1 y el runtime `dx-open-runtime`; no es portable a GPU o CPU sin reconversión.
- La cuantización INT8 introduce pérdida de fidelidad frente al modelo original (KL de 0,00959 en WikiText-2 y 0,01233 en Chat), lo que puede afectar a tareas sensibles a la precisión numérica.
- El throughput de 7,94 tok/s es bajo para aplicaciones interactivas en tiempo real; el TTFT de 1434,4 ms limita la experiencia conversacional.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta cuantización; se heredan los del modelo base Qwen3-4B.
- La licencia Apache 2.0 permite uso comercial, pero el aviso de marcas indica que el proyecto no está afiliado ni respaldado por DEEPX Co., Ltd.
- La model card no detalla restricciones de contexto más allá del ejemplo con `--ctx 512`; no se confirma la longitud máxima soportada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST.json: referenciados en la model card del repositorio de Hugging Face.
