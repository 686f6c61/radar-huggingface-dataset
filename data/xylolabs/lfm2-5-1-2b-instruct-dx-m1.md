# Xylolabs/LFM2.5-1.2B-Instruct-DX-M1

## Resumen

LFM2.5-1.2B-Instruct-DX-M1 es un empaquetado en formato DXNN v9 con cuantización INT8 del modelo LiquidAI/LFM2.5-1.2B-Instruct, preparado por Xylolabs para ejecutarse en el acelerador NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo ni un reentrenamiento: se trata de una conversión de pesos orientada a despliegue en hardware de borde (edge NPU), manteniendo la semántica del modelo base.

El paquete está pensado para inferencia de LLM en un módulo DX-M1 en formato M.2, con un footprint de 1,10 GiB en decodificación y 2,06 GiB cuando se habilita el prefill con S=16. Según los datos del autor, alcanza 28,19 tok/s en decodificación con un TTFT de 428,8 ms en configuración greedy de 128 tokens de entrada y 128 de salida.

Su relevancia radica en demostrar que un modelo de 1,2B parámetros de la familia LFM2 puede ejecutarse en NPU de bajo consumo con cuantización INT8, lo que abre la puerta a asistentes locales, agentes embebidos y aplicaciones de borde sin depender de GPU ni de servicios en la nube. El proyecto se declara independiente y no afiliado a DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1,2B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (formato DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | DXNN v9 (pack y graphs para dx-open-runtime); no safetensors ni GGUF |
| Tamano del repo | 3,0 GB |
| Libreria | dxrt |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct (commit b9d816ab510f) |
| Hardware objetivo | DEEPX DX-M1 (modulo M.2) |
| Runtime | dx-open-runtime (rama feat/dx-llm-supergraphs) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. Se sabe que el modelo original es LiquidAI/LFM2.5-1.2B-Instruct, de 1,2B parámetros, y que este repositorio es una cuantización a INT8 empaquetada en DXNN v9 para el NPU DEEPX DX-M1. El empaquetado incluye artefactos separados de decodificación (`pack`, `graphs`) y de prefill (`prefill_s16`), lo que sugiere un grafo de ejecución con etapa de prefill optimizada para secuencias de 16 tokens.

No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas del modelo base. Cualquier afirmación al respecto sería especulativa y no se incluye.

## Capacidades

- Generación de texto en el modelo base LFM2.5-1.2B-Instruct; las capacidades específicas del modelo base no se detallan en la model card.
- Inferencia en NPU DEEPX DX-M1 con cuantización INT8 y runtime dx-open-runtime.
- Ejecución con prefill separado (`--prefill`, `--prefill-dir prefill_s16`) para reducir latencia en prompts cortos.
- Modo greedy de decodificación en los benchmarks publicados (128 tokens de entrada, 128 de salida).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde: el paquete está diseñado para ejecutarse en un módulo DX-M1 M.2 con un footprint de 1,10 GiB en decodificación, lo que permite integrar un LLM de 1,2B en equipos embebidos con NPU dedicada sin GPU.
- Procesamiento de prompts cortos en tiempo real: con un TTFT de 428,8 ms y 28,19 tok/s en decodificación, es adecuado para tareas interactivas de respuesta breve (clasificación, extracción, resúmenes cortos) en el propio dispositivo.
- Automatización industrial y domótica: al ejecutarse en NPU de bajo consumo, puede gestionar comandos y diálogos multi-turno locales sin enviar datos a la nube, reduciendo latencia y cumpliendo requisitos de privacidad.
- Evaluación de modelos en hardware de borde: sirve como referencia para medir calidad tras cuantización INT8 (WikiText-2 KL de 0,01501 y Chat KL de 0,05048 según el autor) frente al modelo base en FP.
- Prototipado de pipelines de inferencia con dx-open-runtime: el repositorio incluye instrucciones para compilar `dx_open_llm` en Rust y ejecutar con `--fast --fast-math --threads 6`, útil para desarrolladores que integran LLM en firmware o sistemas embebidos.
- Investigación en cuantización y empaquetado para NPU: el proyecto documenta métricas de fidelidad (KL en WikiText-2 y chat) y un answer check de 23/33, lo que permite comparar estrategias de cuantización sobre el mismo modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor en DEEPX DX-M1 M.2 con `dx_open_llm`, `dxm1-open 3.2.2`, configuración greedy de 128 tokens de entrada y 128 de salida, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Footprint (decode) | 1,10 GiB |
| Footprint con prefill S=16 | 2,06 GiB |
| TTFT | 428,8 ms |
| Velocidad de decodificacion | 28,19 tok/s (35,47 ms/tok) |
| WikiText-2 KL | 0,01501 (93,2 %) |
| Chat KL | 0,05048 (95,4 %) |
| Answer check | 23/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,10 GiB en decodificación y 2,06 GiB con prefill S=16 según el footprint publicado; el repositorio ocupa 3,0 GB en disco.
- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2; no está pensado para GPU convencional.
- GPU recomendadas: no aplica; el paquete DXNN v9 solo se ejecuta en DX-M1 con dx-open-runtime.
- Compatibilidad con GPU de consumo: no disponible; el formato no es GGUF ni safetensors, por lo que no se carga directamente en llama.cpp, Ollama o vLLM.
- Opciones de despliegue: dx-open-runtime (Rust, binario `dx_open_llm`), compilado desde la rama `feat/dx-llm-supergraphs`. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: TTFT de 428,8 ms y 28,19 tok/s en decodificación con la configuración indicada; el ejemplo de uso emplea `--ctx 512 --max-new 128 --threads 6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Instruct-DX-M1 | 1,2B | No disponible | DXNN v9 INT8 | DEEPX DX-M1 | lfm1.0 |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | No disponible | safetensors (modelo base) | GPU/CPU | lfm1.0 |
| Otras cuantizaciones INT8 del modelo base | 1,2B | No disponible | No disponible | GPU/CPU | lfm1.0 |

La comparativa se limita al modelo base y a variantes del mismo; no se dispone de datos de rendimiento de alternativas en el mismo hardware NPU para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El paquete solo es ejecutable en DEEPX DX-M1 con dx-open-runtime; no es portable a GPU, CPU ni a runtimes estándar como llama.cpp o vLLM.
- La cuantización INT8 introduce pérdida de fidelidad respecto al modelo base: el autor reporta KL de 0,01501 en WikiText-2 y 0,05048 en chat, y un answer check de 23/33.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas en la información proporcionada.
- La licencia lfm1.0 (license: other) puede imponer restricciones de uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- El proyecto se declara independiente y no afiliado a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- La longitud de contexto real del modelo base no se indica en la model card; el ejemplo de uso emplea `--ctx 512`, lo que sugiere que el despliegue de referencia está limitado a contextos cortos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
- Manifiesto: MANIFEST.json (referenciado en la model card del repositorio)
