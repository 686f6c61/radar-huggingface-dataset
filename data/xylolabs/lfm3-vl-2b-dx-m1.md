# Xylolabs/LFM3-VL-2B-DX-M1

## Resumen

LFM3-VL-2B-DX-M1 es una compilación del decodificador de texto del modelo multimodal LiquidAI/LFM3-VL-2B para la NPU DEEPX DX-M1, publicada por Xylolabs (proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.). El modelo no es un checkpoint nuevo: es una conversión de los pesos del modelo base a grafos optimizados para la NPU, con cuantización de 6 bits para la decodificación y grafos INT8 en bloques de 128 tokens para el prefill del prompt. El host (CPU) se encarga de los embeddings, las normalizaciones, las convoluciones cortas, la atención y el muestreo.

La relevancia de esta publicación reside en que demuestra la ejecución de un modelo de 2B parámetros sobre hardware de borde (NPU M.2 PCIe 3.0 x4) con 23,5 tok/s de decodificación y TTFT de 294,6 ms en un Ryzen 5 9600X, además de una fidelidad numérica verificada mediante KL-divergence y una prueba de respuesta de 27/33 frente a 26/33 del modelo original en BF16.

El modelo base es LFM3-VL-2B, de LiquidAI, con licencia LFM Open License v1.0, lo que condiciona el uso comercial de esta compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible el detalle del modelo base; esta compilación incluye grafos neuronales para NPU DX-M1 con 6 bits (decode) e INT8 (prefill por bloques de 128 tokens) |
| Parametros totales | 2B (por el sufijo del nombre del modelo base) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible oficialmente; el ejemplo de uso emplea `--ctx 1024` |
| Tipos de cuantizacion | 6 bits en los grafos de decodificación e INT8 en los grafos de prompt |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | Grafos para DEEPX DX-M1 (`dxrt` / `dxnn`), 2,61 GiB totales (90 grafos de decode y 120 de prompt), con tokenizador en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo: compila el decodificador de texto de LiquidAI/LFM3-VL-2B para la NPU DX-M1. Segun la model card, los grafos de 6 bits se usan durante la decodificacion y los grafos INT8 procesan el prompt en bloques de 128 tokens; la CPU anfitriona ejecuta los embeddings, las normas, las convoluciones cortas, la atencion y el muestreo. No se proporciona informacion sobre la arquitectura interna del modelo base (por ejemplo, tipo de transformer) ni sobre el proceso de entrenamiento.

La compilacion se apoya en la herramienta `dxrt` y el runtime `dx-open-runtime` (v0.5.0), con el driver `dxm1-open`. El proyecto no indica que el modelo base haya recibido modificaciones, por lo que las capacidades serian las heredadas del original.

## Capacidades

- Generacion de texto y decodificacion autoregresiva con muestreo greedy en el ejemplo publicado.
- Procesamiento de prompts por bloques de 128 tokens mediante grafos INT8.
- Vision: el codificador de vision responsable de esta capacidad esta en el modelo hermano `LFM3-VL-2B-Vision-DEEPX` y en el modelo base `LiquidAI/LFM3-VL-2B`.
- Capacidad de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modos especiales (thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el modelo permite ejecutar un LLM de 2B en un modulo M.2 PCIe 3.0 x4 con 23,5 tok/s y TTFT de 294,6 ms, adecuado para equipos con presupuesto energetico y de espacio restringidos.
- Asistentes locales offline: al ejecutarse en el runtime abierto `dx-open-runtime` sobre Linux, es util para aplicaciones donde los datos no deben salir del dispositivo.
- Prototipado de pipelines multimodales: combinando este decodificador con el codificador de vision `LFM3-VL-2B-Vision-DEEPX` se pueden construir aplicaciones de pregunta-respuesta sobre imagen en borde.
- Evaluacion de hardware DEEPX: con los numeros de KL-divergencia (0,0323 en WikiText-2 y 0,0090 en chat) y la prueba de respuesta (27/33), sirve como referencia para medir la fidelidad de la cuantizacion en DX-M1.
- Despliegue con ventana de contexto corta: el ejemplo usa `--ctx 1024`, por lo que encaja en tareas de generacion en una pasada (resumen de fragmentos, extraccion de datos, clasificacion con prompt breve).
- Generacion de texto en pipelines por lotes pequeños: usando `--prefill` y `--threads 4` se reparte el prefill por cuatro hilos en CPU, apropiado para escenarios de baja concurrencia.
- Base para desarrollo de aplicaciones en Rust: el runtime se compila con Cargo, lo que facilita integrarlo en servicios y demonios escritos en Rust.

## Benchmarks y rendimiento

Resultados publicados para DX-M1 M.2 (PCIe 3.0 x4) con Ryzen 5 9600X, firmware 2.8.1 y `dx-open-runtime` v0.5.0, prompt de 128 tokens de WikiText-2 mediante grafos de prompt y 128 tokens greedy de salida, media de 4 ejecuciones:

| Metrica | Valor |
|---|---:|
| Decode | 23,5 tok/s (42,46 ms/tok) |
| TTFT | 294,6 ms |
| Grafos NPU | 2,61 GiB (90 de decode, 120 de prompt) |
| WikiText-2 KL / top-1 | 0,0323 / 91,9 % |
| Chat KL / top-1 | 0,0090 / 98,1 % |
| Answer check | 27/33 (BF16: 26/33, ninguno perdido) |

La model card remite a `BENCHMARKS.md` para las comparaciones con `Q4_K_M` de llama.cpp y con cifras publicadas por DEEPX; esos datos no se incluyen en la informacion disponible. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (modulo M.2 con interfaz PCIe 3.0 x4); los grafos ocupan 2,61 GiB.
- CPU anfitriona: debe ejecutar embeddings, normas, convoluciones cortas, atencion y muestreo; los benchmarks usan un Ryzen 5 9600X.
- Firmware y software: firmware 2.8.1, `dx-open-runtime` v0.5.0, driver `dxm1-open`, `dxm1-open 3.2.2` para los benchmarks. La medicion de KL y la prueba de respuesta se hicieron con firmware 2.7.6 y runtime `e58ceda`.
- Opciones de despliegue: `dx_open_llm` compilado desde `dx-open-runtime` en Linux (Rust/Cargo), con flags `--lfm3`, `--pack`, `--graphs`, `--prefill`, `--threads 4`, `--fast` y `--spin-us 2000`. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU de consumo: el formato de pesos son grafos para DX-M1, no pesos en safetensors ni GGUF.
- Latencia y throughput: 42,46 ms/token en decodificacion y TTFT de 294,6 ms en las condiciones de benchmark.
- Temperatura de operacion en el benchmark: cada ejecucion se inicio a 70 °C o menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-DX-M1 (este) | 2B | No disponible (ejemplo con 1024) | Grafos DX-M1 (6 bits / INT8) | LFM Open License v1.0 | Hugging Face, runtime abierto `dx-open-runtime` |
| LiquidAI/LFM3-VL-2B | No disponible | No disponible | Pesos del modelo base | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-Vision-DEEPX | No disponible | No disponible | Grafos DX-M1 del codificador de vision | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se publica el decodificador de texto: las funciones de vision requieren ademas `LFM3-VL-2B-Vision-DEEPX`.
- El ejemplo de despliegue fija `--ctx 1024`; no consta la longitud maxima de contexto del modelo.
- Licencia LFM Open License v1.0: es necesario revisar el archivo `LICENSE` y `NOTICE` para conocer las condiciones de uso comercial.
- El repo figura con 0 descargas y 0 likes y fue creado el 2026-12-14, por lo que carece de validacion amplia de la comunidad.
- Requiere hardware especifico (NPU DEEPX DX-M1) y una pila de software concreta (firmware, `dx-open-runtime`, `dxm1-open`); no funciona en GPU de consumo.
- La fidelidad tras cuantizacion se midio con KL-divergence (0,0323 en WikiText-2 y 0,0090 en chat) y una prueba de 33 preguntas: existe una degradacion medida frente al modelo base.
- Idiomas soportados no declarados en la informacion.
- El proyecto es independiente y no esta respaldado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha empresa.
- Riesgo de alucinacion: no se aportan datos especificos; al ser un modelo de 2B, debe validarse en la aplicacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Codificador de vision: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dxm1-open
- Repositorio de assets y herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa interna de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
- Aviso legal: `NOTICE` en el repositorio del modelo
